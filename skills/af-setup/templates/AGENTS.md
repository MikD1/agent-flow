<!-- agent-flow:start -->
## Project docs and workflow (agent-flow)

The developer steers this project through short docs, not by reading code. Keep the docs true.

- `README.md`: what the product is, how to run it, links.
- `docs/product/`: detailed product behaviour and business rules (if present).
- `docs/architecture/`: overview, C4 model (`c4/`, LikeC4), data model, decisions.
- `docs/operations/`: environments, deploy, configuration and secrets, backups, monitoring.
- `backlog/`: tasks, one Markdown file each (af-backlog skill and its `bk` tool).

Rules:

- When a change affects product behaviour, architecture, the data model or operations, update the matching doc in the same branch.
- Docs describe the current state. Rewrite and shorten them instead of appending history.
- Diagrams come from the LikeC4 model. Regenerate them with af-architecture; never edit `docs/architecture/c4/README.md` by hand.
- Record decisions that are costly to reverse in `docs/architecture/decisions.md`.
- Work outside the current task goes to the backlog as a new task.
- Language: write every artifact (code, comments, docs, backlog tasks, commit messages, PR descriptions) in the artifacts language below. Talk to the developer in the language of their request, unless they ask otherwise.
- Choose the skill that fits the request.
  - `af-brainstorm` develops a product description (`product.md`), resumes after mockups for technical design (`design.md`) and can turn the agreed design into tasks.
  - `af-mockups` turns a brief into a clickable prototype.
  - `af-work` takes a task through implementation and review.
  - `af-backlog`, `af-architecture` and `af-setup` handle the backlog, architecture and project setup.

### Project settings

- Artifacts language: English
- Main branch: main
- Test command: `<command>`
<!-- Free-form overrides of the af-* skills, e.g. "never deploy, only prepare the command" or "small fixes may go straight to main". -->
<!-- agent-flow:end -->
