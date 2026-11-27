"""Tests for skills/af-backlog/scripts/bk. Run: python3 -m unittest discover -s tests"""

import importlib.machinery
import importlib.util
import os
import re
import select
import subprocess
import sys
import tempfile
import time
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BK = os.path.join(REPO, "skills", "af-backlog", "scripts", "bk")


def load_bk():
    loader = importlib.machinery.SourceFileLoader("bk", BK)
    spec = importlib.util.spec_from_loader("bk", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def git(cwd, *args):
    subprocess.run(["git", "-C", cwd, *args], check=True, capture_output=True, text=True)


class BkTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self._tmp.name)
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.email", "test@example.com")
        git(self.root, "config", "user.name", "Test")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "init")

    def tearDown(self):
        self._tmp.cleanup()

    def bk(self, *args, cwd=None, ok=True):
        result = subprocess.run(
            [sys.executable, BK, *args], cwd=cwd or self.root, capture_output=True, text=True
        )
        if ok:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def new(self, title, *extra):
        path = self.bk("new", title, *extra).stdout.strip()
        return os.path.join(self.root, path)

    def write(self, name, text):
        os.makedirs(os.path.join(self.root, "backlog"), exist_ok=True)
        with open(os.path.join(self.root, "backlog", name), "w", encoding="utf-8") as f:
            f.write(text)

    def edit(self, path, old, new):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        self.assertIn(old, text)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text.replace(old, new))


class NewTest(BkTestCase):
    def test_creates_task_from_template(self):
        path = self.new("Rate-limit the login endpoint", "-p", "p1")
        self.assertRegex(os.path.basename(path), r"^[a-z0-9]{4}-rate-limit-the-login-endpoint\.md$")
        with open(path, encoding="utf-8") as f:
            text = f.read()
        self.assertTrue(text.startswith("---\nstatus: todo"))
        self.assertIn("priority: p1", text)
        self.assertRegex(text, r"created: \d{4}-\d{2}-\d{2}")
        self.assertIn("# Rate-limit the login endpoint", text)
        self.assertIn("# Agent notes", text)
        self.assertNotIn("{", text)

    def test_cyrillic_title_is_transliterated(self):
        path = self.new("Экспорт заказов в CSV")
        self.assertRegex(os.path.basename(path), r"^[a-z0-9]{4}-eksport-zakazov-v-csv\.md$")

    def test_long_title_slug_is_cut_at_word_boundary(self):
        path = self.new("one two three four five six seven eight nine ten eleven")
        slug = os.path.basename(path)[5:-3]
        self.assertLessEqual(len(slug), 40)
        self.assertFalse(slug.endswith("-"))
        self.assertTrue("one two three four five six seven eight".replace(" ", "-").startswith(slug))

    def test_title_without_latin_letters_gives_id_only(self):
        path = self.new("!!!")
        self.assertRegex(os.path.basename(path), r"^[a-z0-9]{4}\.md$")

    def test_braces_in_title_are_kept(self):
        path = self.new("Show {created} and {priority} in UI")
        with open(path, encoding="utf-8") as f:
            self.assertIn("# Show {created} and {priority} in UI", f.read())

    def test_ids_are_unique(self):
        for i in range(40):
            self.new("Task %d" % i)
        ids = [name[:4] for name in os.listdir(os.path.join(self.root, "backlog"))]
        self.assertEqual(len(ids), len(set(ids)))

    def test_works_from_subdirectory(self):
        sub = os.path.join(self.root, "src", "deep")
        os.makedirs(sub)
        path = self.bk("new", "From below", cwd=sub).stdout.strip()
        self.assertTrue(os.path.isfile(os.path.join(sub, path)))
        self.assertEqual(os.path.dirname(os.path.realpath(os.path.join(sub, path))),
                         os.path.join(self.root, "backlog"))

    def test_new_task_passes_check(self):
        self.new("Something")
        self.assertIn("OK: 1 task", self.bk("check").stdout)


class LsTest(BkTestCase):
    def test_empty(self):
        self.assertIn("No backlog/", self.bk().stdout)
        os.makedirs(os.path.join(self.root, "backlog"))
        self.assertIn("No open tasks.", self.bk().stdout)

    def test_sorted_by_priority_and_hides_closed(self):
        low = self.new("Low one", "-p", "p3")
        self.new("High one", "-p", "p1")
        done = self.new("Finished one")
        self.edit(done, "status: todo", "status: done")
        self.edit(low, "status: todo", "status: dropped")
        out = self.bk().stdout
        self.assertIn("High one", out)
        self.assertNotIn("Finished one", out)
        self.assertNotIn("Low one", out)
        out_all = self.bk("ls", "--all").stdout
        self.assertLess(out_all.index("High one"), out_all.index("Finished one"))
        self.assertLess(out_all.index("Finished one"), out_all.index("Low one"))

    def test_branch_marks_task_in_progress(self):
        path = self.new("Branch task")
        task_id = os.path.basename(path)[:4]
        git(self.root, "branch", "t/%s-branch-task" % task_id)
        line = [l for l in self.bk().stdout.splitlines() if task_id in l][0]
        self.assertIn("in progress", line)

    def test_done_task_with_branch_is_to_merge(self):
        path = self.new("Finished on branch")
        task_id = os.path.basename(path)[:4]
        self.edit(path, "status: todo", "status: done")
        self.assertNotIn("Finished on branch", self.bk().stdout)
        git(self.root, "branch", "t/%s-finished-on-branch" % task_id)
        line = [l for l in self.bk().stdout.splitlines() if task_id in l][0]
        self.assertIn("to merge", line)

    def test_plan_progress(self):
        path = self.new("Planned task")
        self.edit(path, "## Plan\n", "## Plan\n\n- [x] one\n- [x] two\n- [ ] three\n")
        self.edit(path, "## Spec\n", "## Spec\n\n- [ ] not a plan item\n")
        self.assertRegex(self.bk().stdout, r"2/3\s+Planned task")


class ShowTest(BkTestCase):
    def test_shows_human_part_only(self):
        path = self.new("Shown task")
        self.edit(path, "## Summary\n", "## Summary\n\nWhy we need it.\n")
        self.edit(path, "## Spec\n", "## Spec\n\nSecret agent detail.\n")
        task_id = os.path.basename(path)[:4]
        out = self.bk("show", task_id).stdout
        self.assertIn("Why we need it.", out)
        self.assertIn("[todo, p2, created", out)
        self.assertNotIn("Secret agent detail.", out)
        self.assertNotIn("<!--", out)
        self.assertIn("Secret agent detail.", self.bk("show", task_id, "--full").stdout)

    def test_accepts_file_name(self):
        path = self.new("By name")
        self.assertIn("By name", self.bk("show", os.path.basename(path)).stdout)

    def test_unknown_id(self):
        result = self.bk("show", "zzzz", ok=False)
        self.assertNotEqual(result.returncode, 0)


VALID = """---
status: todo
priority: p2
created: 2026-11-23
---
# A task

## Summary

---

# Agent notes

## Plan
"""


class CheckTest(BkTestCase):
    def check_fails_with(self, name, text, message):
        self.write(name, text)
        result = self.bk("check", ok=False)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(message, result.stdout)

    def test_valid(self):
        self.write("ab12-a-task.md", VALID)
        self.write("README.md", "Not a task.")
        self.assertIn("OK: 1 task", self.bk("check").stdout)

    def test_bad_status(self):
        self.check_fails_with("ab12-x.md", VALID.replace("status: todo", "status: wip"), "status must be")

    def test_bad_priority(self):
        self.check_fails_with("ab12-x.md", VALID.replace("priority: p2", "priority: high"), "priority must be")

    def test_bad_date(self):
        self.check_fails_with("ab12-x.md", VALID.replace("2026-11-23", "yesterday"), "created must be")

    def test_unknown_field(self):
        self.check_fails_with("ab12-x.md", VALID.replace("priority: p2", "priority: p2\ntags: a"), "unknown frontmatter field")

    def test_missing_agent_heading(self):
        self.check_fails_with("ab12-x.md", VALID.replace("# Agent notes", "# Notes"), "Agent notes")

    def test_unclosed_frontmatter(self):
        self.check_fails_with("ab12-x.md", VALID.replace("---\n# A task", "# A task", 1), "frontmatter is not closed")

    def test_bad_file_name(self):
        self.check_fails_with("My Task.md", VALID, "file name must be")

    def test_duplicate_ids(self):
        self.write("ab12-one.md", VALID)
        self.check_fails_with("ab12-two.md", VALID, "duplicate ID ab12")

    def test_priority_is_optional(self):
        self.write("ab12-x.md", VALID.replace("priority: p2\n", ""))
        self.bk("check")


class BrowserHelpersTest(unittest.TestCase):
    bk = load_bk()

    def test_fit_counts_wide_characters(self):
        self.assertEqual(self.bk.fit("abcdef", 4), "abcd")
        self.assertEqual(self.bk.fit("ログイン", 5), "ログ")
        self.assertEqual(self.bk.fit("ab", 4, pad=True), "ab  ")

    def test_fit_marks_cut_with_ellipsis(self):
        self.assertEqual(self.bk.fit("abcdef", 4, ellipsis=True), "abc…")
        self.assertEqual(self.bk.fit("abc", 4, pad=True, ellipsis=True), "abc ")

    def test_row_parts(self):
        root = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(root, "backlog"))
            path = os.path.join(root, "backlog", "ab12-x.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(VALID.replace("## Plan\n", "## Plan\n- [x] a\n- [ ] b\n"))
            task = self.bk.Task(path)
            self.assertEqual(self.bk.row_parts(task, {"ab12"}), ("◐", "2", "A task", "1/2"))
            self.assertEqual(self.bk.row_parts(task, set())[0], "○")
            task.fields["status"] = "done"
            self.assertEqual(self.bk.row_parts(task, {"ab12"})[::3], ("●", "1/2"))
            self.assertEqual(self.bk.row_parts(task, set())[3], "")
            self.assertEqual(self.bk.row_parts(task, set())[0], "✓")
        finally:
            import shutil
            shutil.rmtree(root)

    def test_wrap_keeps_list_indent(self):
        lines = self.bk.wrap("- [ ] one two three four five six", 16)
        self.assertEqual(lines[0], "- [ ] one two")
        self.assertTrue(all(line.startswith("      ") for line in lines[1:]))
        self.assertEqual(self.bk.wrap("", 10), [""])


@unittest.skipUnless(sys.platform != "win32", "needs a POSIX pty")
class BrowserTest(BkTestCase):
    def run_browser(self, keys, between_keys=None):
        import fcntl
        import pty
        import struct
        import termios
        pid, fd = pty.fork()
        if pid == 0:
            fcntl.ioctl(0, termios.TIOCSWINSZ, struct.pack("HHHH", 24, 100, 0, 0))
            os.chdir(self.root)
            os.environ["TERM"] = "xterm-256color"
            os.execv(sys.executable, [sys.executable, BK])
        output = b""

        def read(seconds):
            nonlocal output
            deadline = time.time() + seconds
            while time.time() < deadline:
                ready, _, _ = select.select([fd], [], [], 0.05)
                if ready:
                    try:
                        chunk = os.read(fd, 65536)
                    except OSError:
                        return False
                    if not chunk:
                        return False
                    output += chunk
            return True

        read(1.0)
        for key in keys:
            os.write(fd, key)
            read(0.2)
        if between_keys:
            between_keys()
            read(3.0)  # longer than the browser's refresh interval
        os.write(fd, b"q")
        read(3.0)
        _, status = os.waitpid(pid, 0)
        os.close(fd)
        return os.WEXITSTATUS(status) if os.WIFEXITED(status) else -1, output.decode("utf-8", "replace")

    def test_browse_and_quit(self):
        self.new("Visible task", "-p", "p1")
        done = self.new("Closed task")
        self.edit(done, "status: todo", "status: done")
        keys = [b"j", b"k", b"\x1b[C", b"\x1b[D",  # list: down, up, right (last), left (first)
                b"\t", b"\x1b[B", b"\x1b[C", b"\x1b[A", b"\x1b[D",  # text: scroll down, bottom, up, top
                b"\t", b"f", b"f", b"d"]  # back to the list, full and back, show done
        code, out = self.run_browser(keys)
        self.assertEqual(code, 0, out)
        self.assertNotIn("Traceback", out)
        self.assertIn("Visible task", out)
        self.assertIn("Closed task", out)  # shown after pressing d

    def test_refreshes_when_tasks_change(self):
        self.new("First task")
        code, out = self.run_browser([], between_keys=lambda: self.new("Added while open"))
        self.assertEqual(code, 0, out)
        self.assertIn("Added while open", out)

    def test_empty_backlog(self):
        code, out = self.run_browser([])
        self.assertEqual(code, 0, out)
        self.assertIn("No tasks", out)


class NoGitTest(unittest.TestCase):
    def test_works_outside_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, BK, "new", "Outside git"], cwd=tmp,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(re.match(r"^backlog/[a-z0-9]{4}-outside-git\.md$", result.stdout.strip()))
            result = subprocess.run([sys.executable, BK], cwd=tmp, capture_output=True, text=True)
            self.assertIn("Outside git", result.stdout)


if __name__ == "__main__":
    unittest.main()
