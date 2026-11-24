# Design

Why agent-flow is the way it is. Update this file when a decision changes.

## Goal

A developer who works through coding agents and doesn't read code, specs or long plans still needs product and technical control. They need to know the current state of the project and make the important decisions.

agent-flow gives them:
- short living docs;
- a simple backlog;
- brainstorming;
- one development flow.

Each part works on its own.

## Principles

1. **Control through docs, not code.** The docs are short enough for a human to read and complete enough to understand the product and the architecture. Agents keep them current; the developer reads their diff.
2. **Minimal process.** Skills state conventions and boundaries a model can't know. They don't teach top models how to code, test or review.
3. **Agent-agnostic.** Skills are plain `SKILL.md` files with only `name` and `description` in the frontmatter. State lives in plain files and git. Capabilities like subagents or structured questions are used when the agent has them, never required.
4. **Usable piece by piece.** Brainstorming or the backlog work in any repo, without the rest.

## Decisions

### The flow
- There are two manual entry points: `af-brainstorm` (idea to tasks) and `af-work` (task to report). Brainstorming is not a step inside the work flow; the developer calls it when the idea needs it.
- There is one reference flow, with no light/standard/full variants. The developer skips steps by saying so, or with overrides in the project's AGENTS.md.
- During the work the agent doesn't ask questions. It decides and logs each decision as what, why and cost if wrong. It stops only for four reasons:
  - irreversible actions;
  - security-sensitive changes;
  - external side effects;
  - a plan that clearly doesn't work.

  The merge is always the developer's call.
- Brainstorming asks one question at a time, and only questions whose answer changes what gets built.

### Subagents
- The main agent orchestrates and delegates as much as possible to subagents. This parallelizes work and keeps the main agent free to answer "what's happening".
- Review is done by a subagent with fresh context, given the Spec and the diff, docs included. The docs are updated before the review, so the docs diff the developer reads has been checked against the code. An agent without subagents reviews in a separate pass and says so.
- Progress lives in the task's Plan checkboxes, not in an agent's head. Any agent or session can answer "how much is left", and a task can be resumed elsewhere.
- In Codex, subagents run in parallel, but the main agent usually waits for them inside its turn. The Plan is the fallback there.
- There are no git worktrees, only branches; the developer rarely works on several tasks of one project at once. So parallel subagents only write when they touch different files. Reading and review can always run in parallel.

### The backlog
- There is one Markdown file per task, with no database and no committed index file. A shared index would conflict on every task creation.
- IDs are four random characters. They need no coordination across branches, unlike the sequential IDs that cause trouble in Backlog.md.
- Frontmatter has three fields: status (todo, done, dropped), priority and created. "In progress" is not stored: a task is in progress while its branch `t/<id>-<slug>` exists. A branch is visible everywhere at once, a field in a file is not.
- af-work closes the task (`status: done`) on the branch, so the merge closes it on main. Until then `bk` shows it as "to merge".
- New task files are committed right away on the current branch (usually main), and only those files. Otherwise tasks written during a brainstorm would travel into the next task's branch.
- The spec lives in the task file. The human part (Summary, Decisions, Outcome) sits above `# Agent notes`, the agent part (Spec, Plan, Log) below. One file grows from idea to outcome, instead of a folder of spec, plan and task files per feature.
- `bk` is optional: one Python file with no dependencies, which only creates, lists, shows and validates tasks. Agents may edit task files directly.
- Plain `bk` in a terminal opens a two-pane browser for the developer: the list on the left, the selected task on the right. It uses `curses` from the standard library.
  - Outside a terminal, `bk` prints the table, and the skills tell agents to use `bk ls`, so an agent can't get stuck in the browser.
  - The browser quits only on `q`, not Esc: over a slow connection an arrow key can arrive split and look like Esc.
  - It is read-only, and refreshes every two seconds when task files or branches change, so the developer can watch progress while an agent works.
  - Each list line carries only what fits at a glance: a status icon (○ todo, ◐ in progress, ● waiting for the merge, ✓ done, ✗ dropped), the priority digit, the title and plan progress. The ID and dates are in the right pane.

### Docs
- The root README is short: what the product is, how to run it, links. Details go to `docs/product/`, `docs/architecture/` (whose README is the table of contents) and `docs/operations/`.
- Docs describe the current state and are updated in the same branch as the code. History lives in git and in `decisions.md`.
- Decisions use the one-paragraph Y-statement format: in the context of…, facing…, we decided…, to achieve…, accepting…. A decision gets its own file only when it needs more.

### Diagrams
- LikeC4 is the only format for architecture diagrams.
  - One model yields the C1, C2, C3 and deployment views, so the levels can't drift apart.
  - `likec4 validate` gives agents a loop to fix errors.
  - `likec4 export markdown` writes Mermaid views that GitHub, GitLab and IDEs render. It always writes `README.md` into the model's folder, which is why the model lives in `docs/architecture/c4/`.
- The data model is a Mermaid `erDiagram`, because LikeC4 has no ER diagrams.
- Alternatives rejected:
  - hand-written Mermaid: views drift and there is no validation;
  - Mermaid C4 syntax: fixed layout and styles;
  - Structurizr: needs Java or Docker;
  - PlantUML: GitHub doesn't render it;
  - our own generator: LikeC4 already is one.

### Agent instructions
- AGENTS.md is the single instruction file. Codex and most agents read it, and Claude Code (v2.1.277+) reads it when there is no CLAUDE.md.
- af-setup doesn't create a CLAUDE.md. If a project already has one, its rules move into AGENTS.md, and the CLAUDE.md is deleted or starts with `@AGENTS.md`. Otherwise Claude Code would ignore AGENTS.md.

### Language
- Agents write every artifact in English by default: code, comments, docs, backlog tasks, commit messages. They talk to the developer in the language of the request.
- The developer can change either one explicitly, per request or with `Artifacts language` in the project's AGENTS.md.
- The rule is in the AGENTS.md block and also in every skill, so it holds when a skill is used without af-setup.

### Names and distribution
- Skills use the `af-` prefix. In shared skill folders (`~/.claude/skills`, `~/.agents/skills`) there are no namespaces, and names like `work` or `brainstorm` collide easily.
- Two ways to install:
  - symlinks via `install.sh`, which works for every agent;
  - a Claude Code plugin, from the same repo.

## Borrowed

- [superpowers](https://github.com/obra/superpowers):
  - from brainstorming: read before asking, ask only what changes the outcome, approaches in their own message, an implementer check of the spec, mockups when seeing helps;
  - from executing plans: a decision log instead of check-ins, and the hard-stop list.
- [OpenSpec](https://github.com/Fission-AI/OpenSpec): docs as the living source of truth, updated with each change.
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin): one growing document per piece of work.
- [spec-kit](https://github.com/github/spec-kit): a final check of docs against code.
- [ticket](https://github.com/wedow/ticket) and [Backlog.md](https://github.com/MrLesk/Backlog.md): one file per task, random IDs.

## Left out on purpose

- Personas, PRDs and epics.
- Mandatory TDD, and step-level plans with code.
- Bootstraps that force skill invocation.
- Per-feature spec folders and formal requirement grammars.
- MCP servers, databases, web boards.
- Worktrees.

## Later

- Cross-agent review, i.e. calling another agent's CLI (`codex exec`, `claude -p`) for a second opinion.
- [herdr](https://herdr.dev) integration: reviewers in visible panes, notifications when a report is ready.
- Confirm that GitHub renders the Mermaid that LikeC4 generates. It uses the `@{ shape }` node syntax from Mermaid 11.3+.
