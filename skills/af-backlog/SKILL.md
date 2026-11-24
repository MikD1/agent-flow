---
name: af-backlog
description: Manage the project backlog in backlog/, one Markdown file per task. Use to capture a task or idea for later ("add to backlog", "save this for later"), to list or show tasks, to update or close a task, and whenever another skill needs to create a task.
---

# af-backlog

The backlog is a folder of Markdown files, one per task: `backlog/<id>-<slug>.md`. No database, no index file: the files are the backlog.

**Language.** Write artifacts (files, code comments, commit messages) in English, or in the artifacts language set in AGENTS.md. Talk to the developer in the language of their request, unless they ask otherwise.

## Task file

Created from `templates/task.md` (in this skill's folder):

- Frontmatter, only these fields: `status` (todo | done | dropped), `priority` (p1 high | p2 | p3 low), `created` (YYYY-MM-DD).
- Human part, above `# Agent notes`: Summary, Decisions, Outcome. Short and in plain language. The developer reads only this part.
- Agent part: Spec, Plan (checkboxes), Log.
- Headings are fixed because tools rely on them. Replace the `<!-- -->` hints with content.
- Attachments (mockups, research notes) go to a folder with the same name next to the file: `backlog/<id>-<slug>/`.

"In progress" is not stored. A todo task is in progress while a branch `t/<id>-<slug>` exists; a done task with a branch is waiting for the merge.

## The bk tool

`scripts/bk` in this skill's folder; also on PATH as `bk` when agent-flow was installed with its install script. It works from anywhere inside the project and needs Python 3.

- `bk ls`: open tasks by priority, with plan progress and the tasks waiting for a merge. `--all` adds done and dropped. Plain `bk` opens an interactive browser for humans when run in a terminal, so agents use `bk ls`.
- `bk new "Title" [-p p1|p2|p3]`: create a task with a fresh ID and print its path. Then fill in the Summary.
- `bk show <id>`: the human part of a task. `--full` prints the whole file.
- `bk check`: validate all task files.

Without bk, copy the template by hand: pick a random 4-character ID from [a-z0-9] that no file in backlog/ uses yet, and fill in the placeholders.

## Conventions

- Edit task files directly. Don't add frontmatter fields.
- Capturing an idea needs only a title and a Summary of 1–2 paragraphs (what and why).
- Closing a task: `status: done` plus the Outcome. Dropping one: `status: dropped` plus one line in Outcome on why.
- Find a task file with `backlog/<id>*.md` or `bk show <id>`. Titles without Latin or Cyrillic letters give a file name of just `<id>.md`.
- Commit new task files right away, on the current branch, and only those files, so tasks don't travel with unrelated work.
- Never delete task files.
- A task should be one branch's worth of work. Split bigger things into several tasks and note dependencies in the Spec.
- Run `bk check` after editing tasks.
