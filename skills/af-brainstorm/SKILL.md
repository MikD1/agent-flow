---
name: af-brainstorm
description: Think an idea through with the developer before any code is written, from the product (users, scenarios, features, scope) to the technical design (data model, components, integrations). Study the code and similar solutions, ask only the questions that matter, one at a time, compare approaches, show HTML mockups or diagrams when they help, and turn the result into tasks in the backlog. Use when the developer wants to brainstorm, explore, or design a feature, change, or product. Works on its own, even outside an agent-flow project.
---

# af-brainstorm

Goal: the developer knows what they want, and an agent can build it without guessing. Result: one or more tasks in backlog/, each with a short human part and a detailed agent part.

**Language.** Write artifacts (files, code comments, commit messages) in English, or in the artifacts language set in AGENTS.md. Talk to the developer in the language of their request, unless they ask otherwise.

Don't write production code here. Throwaway mockups, or a spike the developer agreed to, are fine.

`bk` is the backlog tool from af-backlog. If `bk` isn't on PATH, it is `../af-backlog/scripts/bk` relative to this skill's folder.

## Size

Pick one and tell the developer which:

- **A feature or a change:** one pass through steps 1–6, usually in one session.
- **A new product or a large area:** two stages, product first. Each stage is a pass through steps 1–5 and ends in a file the developer agrees to. Step 6 comes once, at the end.
  1. **Product:** the users, their scenarios, the features, what the first version includes and leaves out. No technology yet. Result: a short `product.md` in product language.
  2. **Technical**, built on the agreed product.md: data model, components, integrations, key technical decisions. Result: `design.md`.

For a large idea in a project with a backlog, start with a design task: `bk new "Design: <idea>"`. Its folder `backlog/<id>-<slug>/` holds product.md, design.md, mockups and research notes. Its Summary says what is being designed, its Decisions get the key decisions of both stages, and its Spec says it is done with af-brainstorm, not af-work. Its Plan has one checkbox per stage and one for writing the tasks. Commit after each stage. The developer may stop between stages; given the ID of a design task, resume from its Plan.

## 1. Understand before asking

- Read README, docs/ and the code the idea touches. When it could change the design, look at how comparable products or libraries solve it (search the web if you can).
- Delegate wide research to subagents if you can. Keep only the conclusions.
- Form your own view first. Never ask what the code, the docs or common sense already answer.

## 2. Ask, one question at a time

- Ask only questions whose answer changes what gets built: product behaviour, scope, key technical trade-offs.
- One question per message. Offer concrete options, give your recommendation and say why. Use a structured-choice tool if your environment has one.
- Ask why and what for before how.
- Most important first. For a feature, usually 2–5 questions in total; a stage of a large idea may need more. Stop when the remaining unknowns are yours to decide, and state your choices as assumptions the developer can correct.

## 3. Show when telling isn't enough

- If a decision is visual or about interaction (screens, layouts, flows, reports), offer an HTML mockup with variants; see `mockups.md`. Don't make one by default.
- For data and structure, sketch in Mermaid: an erDiagram for the data, a flowchart for components and their links. Put the sketch in design.md, or in the Spec for a feature. It is a sketch; af-architecture builds the real model once the code exists.

## 4. Approaches

When there are real alternatives, present 2–3 in a separate message: the idea of each, its trade-offs, your recommendation. Skip this when one approach is obviously right.

## 5. Agree

Play back the result in a few lines: what we build, the key decisions, what is out of scope. Get a yes or corrections. In a large idea, the stage's file is the playback; ask the developer to read it.

For larger designs, and always after the technical stage, first give the draft to a fresh subagent acting as the implementer (if you can run subagents), and ask what it would still have to guess. Close minor gaps yourself. Bring only important ones to the developer, still one at a time.

## 6. Write the tasks

If the project has no backlog/, or the developer wants something else, don't create one: deliver the same content as a short design doc, in the chat or in a file the developer names. For a large idea, keep product.md and design.md where the developer says.

Otherwise create tasks with `bk new` (af-backlog). Fill in each one:

- **Summary**: 1–2 paragraphs for a human: what and why.
- **Decisions**: 3–7 bullets, what was chosen and why. Product language, no code.
- **Spec** (agent part): design, acceptance criteria, edge cases, which docs change (product, architecture, operations), out of scope, links to mockups and research. For a large idea, link to product.md and design.md instead of copying them, and say which part of them this task builds.
- Leave Plan and Log empty; af-work fills them.
- Move mockups and research notes into `backlog/<id>-<slug>/` and link them from the Spec by relative path.

Split the work into several tasks when the parts can be built and merged independently. Note dependencies in the Spec.

For a large idea, close the design task: `status: done`, and the new task IDs in its Outcome.

Commit the task files and their folders on the current branch, and only those files. Finally, give the developer the task IDs; `af-work <id>` builds a task.
