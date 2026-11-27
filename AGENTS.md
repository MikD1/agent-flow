# agent-flow: notes for agents working on this repo

- Everything in this repo is in English: docs, skills, code, tests, commit messages. Talk to the developer in the language of their request.
- Skills live in `skills/<name>/SKILL.md` (Agent Skills format) with only `name` and `description` in the frontmatter, so they work in any agent. Don't require agent-specific tools; describe capabilities instead ("if you can run subagents…").
- Keep skills short. Write down conventions and boundaries a model can't know; don't teach what top models already do well (coding, testing, reviewing).
- `bk` (`skills/af-backlog/scripts/bk`) is a single-file Python 3.8+ script with no dependencies. Run its tests with `python3 -m unittest discover -s tests`.
- The LikeC4 templates must stay valid. Check them with `npx -y likec4 validate skills/af-architecture/templates/c4`.
- The plugin manifests are checked with `claude plugin validate .`.
- README.md is the only doc of this repo. Keep it in sync with what the skills, templates and `bk` actually do.
