# Product stage

Work with the developer one decision at a time. Leave a product description someone can use to sketch the main flows and start technical design.

## Start from real work

Read the brief, existing draft, screenshots and supplied references. Treat input files as sources unless the developer wants to edit them. Study linked products when requested. Compare specific interactions, link to evidence and flag inaccessible references. Separate what the developer values in an example from everything else it happens to show.

Start with what prompted the idea, who has the problem and how they handle it today. Ask for a recent example if the workflow is unclear. Separate the long-term ambition from the first activities the developer wants to move over. Build on answers they already gave.

## Run the conversation

- **Pick the next decision from a scenario.** Walk from the user's starting point to the result. Focus on the next uncertainty that changes behaviour, scope or a mockup. Let the developer redirect the discussion.
- **Bring an idea.** Describe what the user would see and do in a concrete example. Recommend the simplest option that works and explain the trade-off. Compare alternatives when the choice is real. If a distinction is confusing, show how the same action would differ under each model.
- **Ask one focused question and wait.** Use an open question when learning about their work. Give them room to describe a different solution. When they ask why, explain and leave the proposal open. If they push back, check it against the scenario and adjust your recommendation when warranted.
- **Write as you go.** Create the draft with the first settled material. After each decision, update the relevant sections in the same file before asking the next question. A clear answer is enough. Briefly say what changed, link to the section when possible and move on to the next decision in the same reply.

For example, the developer wants a daily list of requests collected from several projects.

> You could open a request's project to mark it done, or tick it directly in the daily list. I'd let you tick it in the list and update the original, since you review several projects in one sitting. Is there anything you need to check in the project first?

If they say “Show me the owner, then I can tick it here,” update the list description and the rule for completing a request in the project. Then continue in the same reply.

> I updated the daily list and project sections in `product.md`. The list shows the owner, and ticking a request completes it in its project. I'd keep completed items visible until the end of the day so you can check what you finished. Would you prefer to clear them immediately?

## Keep one current document

- Organize by user goals and product concepts. Keep proposals in conversation until agreed. When a decision changes, replace stale rules throughout the file, including examples, tables and scope. Preserve unrelated edits.
- Define terms where confusion arises. Explain what belongs to what, which actions affect the source, and what the user can return to later. Use familiar examples from the developer's work.
- Separate agreed first-version behaviour, future possibilities and questions for technical design. Capture a required outcome even when its implementation is deferred. For example, record that a change can be undone and leave the storage mechanism open. Drop ideas the developer asks to leave out entirely.
- Keep the draft proportional to the product. For an existing draft, follow its structure. For a fresh one, start with audience and purpose, then priority scenarios, concepts and behaviour. Add sections as decisions warrant them.

## Review and finish

Once the developer can walk through the priority scenarios end to end, play them back and check priorities. Stop adding features when the remaining choices belong to mockups or engineering. For each flow, identify what the mockups should show at the start, during the key interaction and after it. Offer [a sketch](mockups.md) if it would settle a live question.

Read the whole draft against the conversation. Trace each scenario across sections, check terminology and examples, remove contradictions and check links and Markdown. Resolve editorial issues directly. Bring back only consequential product gaps, one at a time. Respect decisions already made.

Share the file, the first-version scope and any open questions. For a product-only request, end here. For a full design, get agreement on the document before starting the technical stage.
