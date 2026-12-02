"""Exercise bk installation with a fresh Bash environment."""

import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


INSTALL = Path(__file__).resolve().parents[1] / "install.sh"


class InstallTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="agent flow ")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.bin_dir = self.home / ".local/bin"
        self.env = {"HOME": str(self.home), "PATH": os.defpath, "SHELL": "/bin/bash"}

    def command(self, *args):
        result = subprocess.run(args, cwd=self.home, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def test_install_activates_bk_in_current_and_future_terminals(self):
        result = self.command(INSTALL)
        output = result.stdout + result.stderr
        hint = re.search(r"export PATH=[^\n]+", output)
        self.assertIsNotNone(hint, output)
        lookup = 'command -v bk && bk --help >/dev/null'
        current = self.command("bash", "--norc", "-c", hint.group() + "\n" + lookup)
        interactive = self.command("bash", "--noprofile", "-ic", lookup)
        login_profile = self.command("bash", "-c", '. "$HOME/.profile" && ' + lookup)
        for result in (current, interactive, login_profile):
            self.assertEqual(result.stdout.strip(), str(self.bin_dir / "bk"))

    def test_bk_only_install_preserves_profiles_on_rerun(self):
        bashrc = self.home / ".bashrc"
        profile = self.home / ".bash_profile"
        bashrc.write_text("export MY_SETTING=preserved")
        profile.write_text("export LOGIN_SETTING=preserved")
        for name in (".bash_login", ".profile"):
            (self.home / name).write_text("# lower priority")

        self.command(INSTALL, "--bk")
        files = [bashrc, profile]
        contents = [path.read_text() for path in files]
        self.command(INSTALL, "--bk")
        self.assertEqual([path.read_text() for path in files], contents)
        for name in (".bash_login", ".profile"):
            self.assertEqual((self.home / name).read_text(), "# lower priority")
        self.assertFalse((self.home / ".agents").exists())

        result = self.command("bash", "-c", '''
            . "$HOME/.bash_profile" && test "$LOGIN_SETTING" = preserved &&
            bk --help >/dev/null && . "$HOME/.bashrc" && . "$HOME/.bashrc" &&
            test "$MY_SETTING" = preserved && bk --help >/dev/null &&
            echo "$PATH"
        ''')
        self.assertEqual(result.stdout.strip().split(os.pathsep).count(str(self.bin_dir)), 1)

        self.command(INSTALL, "--uninstall")
        self.assertFalse((self.bin_dir / "bk").is_symlink())
        self.assertEqual([path.read_text() for path in files], contents)

    def test_install_with_temporary_path_configures_future_terminals(self):
        self.env["PATH"] += os.pathsep + str(self.bin_dir)
        result = self.command(INSTALL, "--bk")
        self.assertNotIn("export PATH=", result.stdout + result.stderr)
        self.command("bk", "--help")
        self.env["PATH"] = os.defpath
        self.command("bash", "--noprofile", "-ic", "bk --help")

    def test_other_shell_gets_manual_path_instructions(self):
        self.env["SHELL"] = "/bin/zsh"
        result = self.command(INSTALL, "--bk")
        self.assertIn(str(self.bin_dir / "bk"), result.stderr)
        self.assertFalse((self.home / ".bashrc").exists())
        self.assertFalse((self.home / ".profile").exists())
        self.command(self.bin_dir / "bk", "--help")

    def test_conflicting_bk_is_preserved_and_not_activated(self):
        self.bin_dir.mkdir(parents=True)
        existing = self.bin_dir / "bk"
        existing.write_text("unrelated file")
        result = self.command(INSTALL, "--bk")
        self.assertEqual(existing.read_text(), "unrelated file")
        self.assertFalse((self.home / ".bashrc").exists())
        self.assertFalse((self.home / ".profile").exists())
        self.assertNotIn("export PATH=", result.stdout + result.stderr)
