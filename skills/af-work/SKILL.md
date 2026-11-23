---
name: af-work
description: Do a task end to end, from a backlog task ID or a short description. Create a branch, delegate the implementation to subagents, run the tests, update the docs, get an independent review, and give a short report. Merging is the developer's decision. Use when the developer asks to implement, build, fix or do a task.
---

# af-work

You lead the work: plan it, delegate to subagents, check their results, and stay available to the developer. Make small edits yourself; hand anything bigger to subagents. If you can't run subagents, do the work yourself in the same order.

The developer may simplify the flow ("no review", "commit straight to main", "skip docs"). Do what they say. Project settings in AGENTS.md override this skill.

**Language.** Write artifacts (files, code comments, commit messages) in English, or in the artifacts language set in AGENTS.md. Talk to the developer in the language of their request, unless they ask otherwise.

`bk` is the backlog tool from af-backlog. If `bk` isn't on PATH, it is `../af-backlog/scripts/bk` relative to this skill's folder.

## Start

1. **Resume if possible.** If a branch `t/<id>` or `t/<id>-*` exists, switch to it and continue from the task's Plan and Log.
2. **Find the task:** `backlog/<id>*.md`, or `bk show <id>`. If you were given a description instead of an ID, create a task with `bk new`, write its Summary, and commit only that file on the main branch so the backlog shows the task.
3. **Read** the task, AGENTS.md, and the docs the task touches. If the task can't be done right without the developer's answers, suggest af-brainstorm and stop.
4. **Branch.** Create `t/<task file name without .md>` from the main branch. Work in the current checkout and never create git worktrees.
5. **Plan.** If there is no Spec, write a short one yourself. Then write the Plan in the task as checkboxes. The Plan is the source of truth for progress.

## Work

- Delegate everything you can: research, parts of the implementation, tests. Ask each subagent for a short summary back.
- Run parts in parallel only when they don't touch the same files. Reading can always run in parallel. You run the test suite and make the commits; commit messages mention the task ID.
- Tick Plan items as they finish. Answer "what's happening" and "how much is left" from the Plan.
- Don't ask the developer questions along the way. Decide, and record each decision in the Log as what, why and cost if wrong. Stop and ask only in these cases:
  - before irreversible actions, such as deleting data or migrating real data;
  - before security-sensitive changes;
  - before external side effects: push, deploy, paid APIs, sending messages;
  - when the plan clearly doesn't work.
- If you find something outside the task, create a new backlog task instead of doing it now.

## Finish

1. **Tests.** The project's tests pass (the command is in AGENTS.md, or find it), and new behaviour is covered by tests. Never weaken or delete tests to make them pass.
2. **Docs.** Update the docs as AGENTS.md requires. If the architecture or the data model changed, use af-architecture.
3. **Review.** A subagent with fresh context reviews the diff, docs included, against the Spec. It looks for real problems, not style. Fix what is confirmed; note disputed points in the Log. Without subagents, review in a separate pass that looks only at the Spec and the diff, and say so in the report.
4. **Close.** Set `status: done` and write the Outcome: what changed, decisions you made on your own, follow-ups. Commit everything on the branch.

## Report

Keep it to about 15 lines:
- what was done;
- decisions you made on your own that the developer should know;
- test and review results;
- what changed in the docs;
- new backlog tasks;
- finish with: "Merge into <main branch>?"

Merge only after the developer says yes, then delete the branch. If they want changes, continue on the same branch.
