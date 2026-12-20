# Technical stage

Work through the agreed product scenarios one decision at a time. Leave a `design.md` an implementer can use without guessing how the important parts fit together.

## Start from the agreed behaviour

Read `product.md` or the supplied brief, any agreed mockup and the existing design. Treat agreed scenarios and first-version scope as constraints. Pick up the questions left for engineering. Check what the code and architecture already provide. Use the prototype to understand interactions. Leave its demo data, local storage and simulated integrations open to redesign.

If the brief and prototype disagree in a way that changes the design, show the difference in a concrete scenario and resolve it with the developer. Leave the source files alone unless asked to update them.

## Run the conversation

Trace a priority action from input to visible result. Which component handles it, who owns the data, what changes, and what happens if a dependency fails? Start with the uncertainty that most affects the design. Let the scenario drive choices of technology and infrastructure.

Check assumptions that could change your recommendation against the code, comparable solutions or library documentation. Link to evidence and flag what you couldn't verify. Explain the simplest viable approach through its consequences for users, implementation or operations. Leave routine implementation details to the implementer.

For example, the agreed daily list lets a user complete a request in its original project.

> I'd have the daily list read requests directly from the projects and send each tick to the owning project. That keeps one copy of each request, but a slow project can delay the list. Can the list show the other projects while that one loads?

If the developer says “Yes, as long as I can tell which projects are missing,” update the data flow, diagram and failure behaviour together. Then continue in the same reply.

> I updated the daily list flow in `design.md`. Each project loads independently and the list identifies missing projects. I'd refresh when you return to the list. Polling would also catch changes while it stays open, but would keep querying every project. How fresh does the list need to be if you leave it open all day?

## Keep one current document

- Follow the existing draft's structure. For a new one, start with the first-version scope and constraints. Link to the brief and any mockup. Add sections as decisions warrant them.
- Describe the data model, who owns each record, component responsibilities, integrations and the flows that connect them. Keep the Mermaid sketches from step 3 consistent with the text. Use the product's terms throughout.
- Record key decisions and why they fit. Distinguish what exists today, what changes in the first version, assumptions to verify and deferred work. Include migration, access or operational constraints where they change the design.

## Review and finish

Walk each priority scenario through the design, including relevant failure and recovery paths. Compare the result with the brief and prototype. Check the original engineering questions, diagrams and links. Resolve inconsistencies and identify any decisions an implementer would still have to guess.

Use step 5 for the implementer review and developer agreement. Share the file, key trade-offs and remaining assumptions. Stop here for a design-only request. Continue to step 6 only when the developer wants tasks.
