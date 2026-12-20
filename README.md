# agent-flow

A minimal agent-driven SDLC for developers who build through coding agents and want to keep product and technical control without reading code.

- **Control through docs.** You steer the project with short, current docs that agents update in the same branch as the code:
  - a product README;
  - architecture as C4 diagrams generated from a LikeC4 model;
  - the data model and the decision log;
  - operations.

  Before a merge you read a short report and the docs diff, not the code.
- **A plain-file backlog.** Each task is one Markdown file with a short human part (summary, decisions, outcome) and an agent part (spec, plan, log).
- **Start where you are.** `af-brainstorm <idea>` can stop at a product description or take an idea through technical design to tasks. `af-mockups` lets you try the interface before implementation. `af-work <task>` takes a task through a branch, subagents, tests, review, docs and a report, and you decide on the merge.
- **No framework.** Six short skills in the open Agent Skills format, usable in any agent (Claude Code, Codex, Gemini CLI, Cursor, opencode...) and each usable on its own. There is no database and no MCP server.

```mermaid
flowchart TD
    brainstorm["Explore an idea<br/>af-brainstorm"] -->|Product or large feature| brief[product.md]
    brief -.->|af-mockups · optional| prototype[mockup.html]
    brief -->|af-brainstorm| design["Technical design<br/>design.md"]
    prototype -->|af-brainstorm| design
    design -->|af-brainstorm| task["Backlog task<br/>backlog/k3f9-….md"]
    brainstorm -->|Small change| task
    task -->|af-work| branch["Task branch<br/>t/k3f9-…"]
    branch -->|Tests, review and docs| decision(["Read the report<br/>Decide on the merge"])
```

## Skills

| Skill | Use it to |
|---|---|
| `af-setup` | Bring a repo to the layout below. A new repo gets templates. An existing project gets an analysis first, then a change plan for your approval. Re-run it to check the docs against the code. |
| `af-brainstorm` | Work out product behaviour in `product.md` and technical design in `design.md`, one decision at a time. Stop after either stage, resume from an agreed brief or prototype, or continue to backlog tasks. A small change can go straight to a task. |
| `af-mockups` | Turn a brief into a clickable HTML prototype. Compare design choices, try the main flows and refine the same file together. |
| `af-work` | Do a task end to end: branch, implementation delegated to subagents, tests, a fresh-context review, a docs update and a short report. You decide on the merge. |
| `af-backlog` | Capture, list, show or close tasks. Includes the `bk` tool. |
| `af-architecture` | Build or update `docs/architecture`: the LikeC4 model with generated Mermaid views, the data model and the decisions. |

## Project layout

```
README.md            what the product is, how to run it, links to docs/
AGENTS.md            agent rules for this project + project settings
docs/product/        detailed product behaviour, business rules (when needed)
docs/architecture/   README (overview, contents), c4/ (LikeC4 model + generated diagrams),
                     data-model.md, decisions.md
docs/operations/     environments, deploy, secrets, backups, monitoring
backlog/             <id>-<slug>.md, one file per task
```

## Task file

```markdown
---
status: todo        # todo | done | dropped
priority: p2        # p1 | p2 | p3
created: 2026-11-23
---
# Rate-limit the login endpoint

## Summary       ← for you: what and why
## Decisions     ← for you: filled after brainstorming
## Outcome       ← for you: filled when done

---

# Agent notes
## Spec          ← for agents: design, acceptance criteria, docs impact
## Plan          ← checkboxes, the source of truth for progress
## Log           ← decisions made during the work
```

A task is in progress while its branch `t/<id>-<slug>` exists, and waits for your merge decision when it is done but the branch is still there. IDs are four random characters, so tasks created on different branches don't collide.

In a terminal, `bk` opens a two-pane browser.
- The left pane lists the tasks, one line each: a status icon, the priority digit, the title, and plan progress when there is a plan.
- The right pane shows the selected task, with its status, priority, creation date and file name on top.

```
○ 1 Rate-limit the login endpoint     │ todo · p1 · created 2026-11-27 ·
◐ 2 Export orders to CSV           1/3│ mhpi-rate-limit-the-login-endpoint.md
● 3 Dark mode for the dashboard    2/2│
                                      │ # Rate-limit the login endpoint
                                      │
                                      │ ## Summary
                                      │
                                      │ Repeated failed logins hit the database every time and
                                      │ make password guessing cheap. Limit attempts per
○ todo ◐ doing ● merge ✓ done ✗ drop  │ account and per IP.                                    ▼
 3 open │ ↑↓ select  ←→ first/last  Tab text  f full  d show done  q quit
```

The icons:
- ○ todo;
- ◐ in progress (its branch exists);
- ● done on its branch, waiting for the merge;
- ✓ done;
- ✗ dropped.

Keys:

| Key | List focused | Text focused |
|---|---|---|
| ↑ ↓ | previous / next task | scroll a line |
| ← → | first / last task | top / bottom |
| Tab | focus the text | focus the list |
| f | switch the text between the human part and the whole file | same |
| d | show or hide done and dropped tasks (hidden by default) | same |
| q | quit | quit |

The status bar shows what the keys do right now. ▲ and ▼ mean there is more text above or below.

The browser refreshes by itself when task files or branches change, so you can watch an agent tick off its plan. It only shows tasks: edit the Markdown files themselves, or ask an agent.

`bk ls` prints the same list as a table. Outside a terminal, plain `bk` does that too, so an agent never gets stuck in the browser.

```
$ bk ls
ID    PRI  STATUS       PLAN  TITLE
54ia  p1   in progress  2/4   Rate-limit the login endpoint
hdmq  p2   todo               Export orders to CSV
k7m2  p2   to merge     4/4   Dark mode
```

The other commands:
- `bk ls --all`;
- `bk new "Title" [-p p1]`;
- `bk show <id>`, which prints the human part only;
- `bk check`, which validates all files.

## Install

Pick one of the two ways below. With both, Claude Code shows every skill twice.

Requirements:
- git;
- Python 3.8+ for `bk`;
- Node.js for the LikeC4 diagrams (run through `npx`; nothing is added to your project).

**Any agent.** Clone the repo and symlink the skills into the user-level skill folders: `~/.claude/skills` for Claude Code, `~/.agents/skills` for Codex, Gemini CLI, Cursor, opencode and Copilot. The script also links `bk` into `~/.local/bin`.

```
git clone https://github.com/MikD1/agent-flow.git
cd agent-flow && ./install.sh        # ./install.sh --uninstall to remove
```

To update, run `git pull`. Run `./install.sh` again to link newly added skills.

If you copy the skills into a project's `.claude/skills` or `.agents/skills` instead, install just the command with `./install.sh --bk`. It works in any repository, because `bk` finds the backlog from the current directory.

**Claude Code plugin.** Install with:

```
/plugin install agent-flow --marketplace MikD1/agent-flow
```

Plugin skills are namespaced, e.g. `/agent-flow:af-work`. Agents find `bk` in the skill folder. To have `bk` on your own PATH too, run `./install.sh --bk` from a clone.

## Getting started

1. Open your project in an agent and run `af-setup`.
2. Run `af-brainstorm` with an idea. For a new product, start with `product.md`. A small change can go straight to a task.
3. Optionally run `af-mockups` to try the interface in `mockup.html`.
4. Return to `af-brainstorm` for technical design. The agent walks through the agreed scenarios with you and updates `design.md` after each decision.
5. Once you agree on the design, ask `af-brainstorm` to turn it into backlog tasks. If you asked for tasks from the start, you can resume the design at any point with `af-brainstorm <design-task-id>`.
6. Run `af-work <id>` on an implementation task. The agent works on a branch and comes back with a report and "Merge?".
7. Run `bk` to see what's next.

## Customizing

- **Project settings.** The agent-flow block in a project's AGENTS.md holds the artifacts language, test command and main branch, plus free-form overrides such as "never deploy" or "small fixes may go straight to main".
- **One-off changes.** Tell the agent: "no review", "skip docs", "commit to main".
- **The skills themselves.** They are short Markdown files; edit them.

## License

MIT
