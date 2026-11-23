---
name: af-architecture
description: Create or update the architecture docs in docs/architecture. These are C4 diagrams (system context, containers, components, deployment) kept as a LikeC4 model with generated Mermaid views, plus the data model and the decision log. Use when setting up docs for a project, after changes to the architecture, infrastructure or data model, or when the developer asks to draw, explain or check the architecture.
---

# af-architecture

The developer understands and steers the system through these docs, not through the code. Keep them short, true and current: they describe what exists now, not history or plans.

**Language.** Write artifacts (files, code comments, commit messages) in English, or in the artifacts language set in AGENTS.md. Talk to the developer in the language of their request, unless they ask otherwise.

## Layout

```
docs/architecture/
  README.md          overview and table of contents; a page a human reads in two minutes
  c4/                LikeC4 model, the single source of all architecture diagrams
    likec4.config.json
    spec.c4          element kinds and styles
    model.c4         people, systems, containers, components, relationships
    deployment.c4    environments and what runs where (when known)
    views.c4         views
    README.md        GENERATED from the model; never edit by hand
  data-model.md      Mermaid erDiagram of the key entities, one line per entity
  decisions.md       decision log
  <topic>.md         other important technical concepts, only when needed
```

Templates for all of these are in `templates/` in this skill's folder. The c4 templates are a valid example model; replace the example with the real system.

## From scratch

1. Find out what really exists: entry points, services and apps, databases, queues, caches, external APIs, auth, deployment configs (Dockerfile, compose, Kubernetes, Terraform, CI). On a large codebase, split this between subagents.
2. Model it top-down: people, our system and external systems; then containers; then components, but only for containers whose inside matters.
3. Views: `index` (C1, system context) and `containers` (C2) always. Add C3 views only for complex containers, and a deployment view when the infrastructure is known.
4. Build the data model from the real schema (migrations, ORM models, SQL), with key entities and relationships only.
5. Write README.md: the main parts with one line each, and key concepts such as auth, data flow, background jobs and integrations. Link only to files that exist.
6. Validate and generate (see below).

## Updating

Change the model where the code changed: added or removed parts, new relationships, changed technologies. Bring README.md, data-model.md and the decisions in line with it. Delete what no longer exists.

## Model conventions

- Use the element kinds from `spec.c4`. Use `external` for systems we don't own.
- Give every element a title and a one-line description. Containers and components also get a `technology`.
- Relationship titles are verbs ("reads orders", "sends emails"). Put the technology in the body: `api -> db 'reads orders' { technology 'SQL' }`. A second string after the title is the description, not the technology.
- Keep views to about 15 elements. Split views rather than cram one.
- For DSL details, use the `likec4-dsl` skill if it's installed (`npx skills add https://likec4.dev/`); otherwise use the docs at https://likec4.dev.

## Validate and generate

You need Node.js. Run these from the project root:

```
npx -y likec4 validate docs/architecture/c4          # fix every error, re-run until valid
npx -y likec4 format docs/architecture/c4
npx -y likec4 export markdown docs/architecture/c4   # regenerates c4/README.md
```

Commit the model and the generated README together.

To show the developer interactive diagrams:
- `npx -y likec4 build docs/architecture/c4 --output-single-file -o <temp dir>`, then open `index.html`;
- or `npx -y likec4 start docs/architecture/c4` for a live server.

## Decisions

`docs/architecture/decisions.md` lists decisions newest first, one entry each:

```
## YYYY-MM-DD: <decision>
In the context of <situation>, facing <concern>, we decided <option> to achieve <goal>, accepting <downside>.
```

- Record decisions that are costly to reverse or would surprise a newcomer, not routine choices.
- Mark a replaced decision "Superseded by <date: title>" instead of deleting it.
- Give a decision its own `<topic>.md` only when it needs more than a few lines.
