---
name: af-setup
description: Set up agent-flow in a repository by creating the project docs (README, docs/product, docs/architecture, docs/operations), the backlog and the AGENTS.md rules. A new repo gets them from templates. In an existing project it analyzes what is there, proposes a list of changes, and applies them after approval. Re-run it later to check the docs against the code.
---

# af-setup

Brings a repository to the agent-flow layout:

```
README.md            what the product is (a few lines), how to run it, links to docs/
AGENTS.md            agent rules for this project (the agent-flow block) and project settings
docs/product/        detailed product behaviour and business rules; only when README isn't enough
docs/architecture/   overview, C4 model, data model, decisions (af-architecture)
docs/operations/     environments, deploy, configuration and secrets, backups, monitoring
backlog/             tasks, one file each (af-backlog)
```

**Language.** Write artifacts (files, code comments, commit messages) in English, or in the artifacts language set in AGENTS.md. Talk to the developer in the language of their request, unless they ask otherwise.

Templates are in `templates/` in this skill's folder. docs/architecture is built by af-architecture; its templates are in `../af-architecture/templates/` relative to this skill's folder.

Which flow to use: a **new repository** has no code and no docs yet (at most a stub README and a LICENSE). Everything else is an **existing project**.

## New repository

1. Ask only what you can't infer, one question at a time: what the product is and who it is for (two sentences are enough).
2. Create the files from the templates; never overwrite existing files. Fill in what is known and leave short TODO notes where information is missing.
   - Skip docs/product until there is something to put there.
   - From af-architecture's templates, take only `README.md` and `decisions.md`. The C4 model and the data model come with the first code.
   - Remove links to files that don't exist yet.
   - Create `backlog/` with an empty `.gitkeep`.
3. Commit the files on the main branch, so af-work has a branch to start from.
4. List what was created in a few lines.

## Existing project

1. **Analyze.** Look at README and other docs, notes and wikis in the repo, AGENTS.md, CLAUDE.md and other agent rules, TODO files and task lists, the code structure, the database schema, and deploy and CI configs.
2. **Propose a plan** as a short table with one row per file: path, action (create, update, move or delete), and where the content comes from. Rules:
   - Information is moved, never lost. For every file to delete, say where its content goes.
   - Existing agent rules are merged into AGENTS.md. Claude Code reads AGENTS.md by itself only while there is no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md`. So delete a CLAUDE.md that has nothing Claude-only left, or start it with `@AGENTS.md`.
   - Existing task lists can become backlog tasks. Propose it; don't assume it.
   - Don't touch code.
3. **Wait** for approval or corrections.
4. **Apply** on a branch `af-setup` in one commit, building docs/architecture with af-architecture. Report briefly, and merge only after the developer says yes.

## Re-run: audit

On a project that already follows the layout, the developer may ask to check the docs. Compare them with the code (use af-architecture for docs/architecture). List what is outdated, missing or contradictory, propose fixes the same way, and apply them after approval.

## The AGENTS.md block

Put `templates/AGENTS.md` into the project's AGENTS.md, keeping any other content there. When updating it later, replace only the text between `<!-- agent-flow:start -->` and `<!-- agent-flow:end -->`. Fill in the project settings: artifacts language (English unless the developer asked otherwise), test command, main branch, and anything the developer wants about deploy and merging.
