---
name: af-brainstorm
description: Brainstorm a product, feature, or change with the developer before implementation. Use to write a product brief (product.md), work out a technical design (design.md) from an agreed brief or mockup, or turn the design into backlog tasks. Study comparable solutions, ask one question at a time, and record agreed decisions as you go. Works outside agent-flow projects too.
---

# af-brainstorm

Agree on what to build and why. The requested outcome determines where to stop.

**Language.** Talk to the developer in the language of their request. Use the artifact language in AGENTS.md, defaulting to English. Follow explicit language requests for either.

Don't write production code here. Throwaway mockups, or a spike the developer agreed to, are fine.

`bk` is the backlog tool from af-backlog. If `bk` isn't on PATH, it is `../af-backlog/scripts/bk` relative to this skill's folder.

## Choose the outcome

State the path briefly. Read any existing draft, agreed prototype or design task first and resume at the next open decision. Skip stages already agreed.

- **Product description only.** Run the product stage and stop with `product.md`, ready for mockups or technical design.
- **Technical design only.** Start from the agreed product description and any prototype, including after af-mockups. Run the technical stage and stop with the reviewed `design.md`.
- **A new product or large area through to tasks.** Run the product stage, get agreement on `product.md`, then run the technical stage. Run step 6 once, after agreement on `design.md`.
- **A feature or change through to tasks.** Use steps 1–6, usually in one session.

For untracked drafts, use the requested path, an existing draft or the project root, in that order. Skip backlog tasks and commits unless requested.

**Tracking a full two-stage design.** If the project uses a backlog and the developer wants tasks, start with `bk new "Design: <idea>"` unless resuming an existing task. Keep the two drafts, mockups and research in `backlog/<id>-<slug>/`. Fill Summary with the goal, Decisions with the choices from each stage, and Spec with instructions to continue via af-brainstorm. Give Plan one checkbox per stage and one for writing tasks. Update the task and commit its files after each agreed stage. Resume by ID from its Plan and drafts.

## Work on either draft

Read the relevant guide before starting each stage. For `product.md`, use step 1 for research, then follow [product-stage.md](product-stage.md) in place of steps 2–5. For `design.md`, follow [technical-stage.md](technical-stage.md) with steps 1–5.

- **Follow a scenario.** Pick the next decision that affects it. Offer a concrete recommendation and explain the trade-off in terms the developer can check. Let them redirect the discussion.
- **Ask one focused question and wait.** If they ask why, explain and leave the proposal open. If they push back, check it against the scenario and adjust when warranted.
- **Write as you go.** Create the draft with the first settled material. Keep proposals in conversation until agreed. A clear answer is enough. Update the same file after each decision, replacing stale details throughout and preserving unrelated edits. In the same reply, briefly say what changed, link to the section when possible and move to the next open decision.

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

- For a single visual decision, offer a [quick HTML sketch](mockups.md). Use af-mockups when the developer wants a clickable prototype as the deliverable.
- For data and structure, sketch in Mermaid: an erDiagram for the data, a flowchart for components and their links. Put the sketch in design.md, or in the Spec for a feature. It is a sketch; af-architecture builds the real model once the code exists.

## 4. Approaches

When there are real alternatives, compare 2–3 ways to handle the same scenario. Explain the trade-offs and recommend one. Skip this when one approach is obviously right.

## 5. Agree

Play back the result in a few lines: what we build, the key decisions, what is out of scope. Get a yes or corrections. In a large idea, the stage's file is the playback; ask the developer to read it.

For larger designs, and always after the technical stage, first give the draft to a fresh subagent acting as the implementer (if you can run subagents), and ask what it would still have to guess. Close minor gaps yourself. Bring only important ones to the developer, still one at a time.

## 6. Write the tasks

If the project has no `backlog/` or the developer declined tasks, stop with the agreed design. For a feature, deliver it in the chat or the requested file. For a large idea, link to the completed drafts.

Otherwise create tasks with `bk new` (af-backlog). Fill in each one:

- **Summary**: 1–2 paragraphs for a human: what and why.
- **Decisions**: 3–7 bullets, what was chosen and why. Product language, no code.
- **Spec** (agent part): design, acceptance criteria, edge cases, which docs change (product, architecture, operations), out of scope, links to mockups and research. For a large idea, link to product.md and design.md instead of copying them, and say which part of them this task builds.
- Leave Plan and Log empty; af-work fills them.
- Move mockups and research notes into `backlog/<id>-<slug>/` and link them from the Spec by relative path.

Split the work into several tasks when the parts can be built and merged independently. Note dependencies in the Spec.

For a large idea, close the design task: `status: done`, and the new task IDs in its Outcome.

Commit the task files and their folders on the current branch, and only those files. Finally, give the developer the task IDs; `af-work <id>` builds a task.
