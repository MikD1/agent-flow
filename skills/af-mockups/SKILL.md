---
name: af-mockups
description: Design and refine a clickable HTML prototype with the developer, one UI decision at a time. Use when the goal is to create or continue an interactive mockup of a product, feature or flow.
---

# af-mockups

Build one working example of the agreed experience. The developer should be able to open it locally, try a scenario and see the result. Stop at the prototype unless asked to go further.

Talk to the developer in the language of their request. Use the product's language and terminology in the UI. Follow explicit preferences and project settings.

## Find the starting point

- Read the brief (`product.md` if present), relevant task, screenshots and supplied references. Inspect any existing prototype before editing. A short description is enough to start without project setup.
- Use agreed behaviour and first-version scope as constraints. Identify what the developer values in each reference. Look at comparable interfaces when a specific interaction is unclear. Explain the useful pattern and link to sources you use.
- For each priority scenario, identify the starting state, user action and visible result. Reuse any checks in the brief. Briefly propose an order and start with the first unresolved design choice. On resumption, preserve settled work and pick up where the developer left off.

## Design together

1. **Visual direction.** Show typography, density, colour, contrast and icons together on a representative piece of the product. Build on existing design conventions. Use realistic names, lengths and data so the developer can judge readability.
2. **Layout.** Place that example in the main screen. Show what stays visible, what opens on demand and which element has focus. Check how the layout holds up at the target window sizes.
3. **Interaction.** Extend the same prototype one scenario at a time. Let the developer perform the key action and see its consequences wherever the same data appears. Include relevant intermediate, empty, long-content and recovery states.

Skip choices already made. For each open decision, show a concrete proposal in the file. When alternatives matter, make them switchable in place with the same content and starting state. Keep comparison controls separate from the product UI.

Share the file path and a short action to try. Explain the trade-off, recommend a choice and ask **one question**. Wait for feedback before building dependent screens. If the developer asks why, explain and leave the choice open. A clear choice is enough to update the prototype. Apply it consistently, retire rejected variants and show the next decision. Preserve unrelated edits.

For example, let the developer try moving a task to tomorrow with an inline button or a row menu. Keep the same list in both versions. In either case the task leaves Today and its new date appears in the source note. Ask whether the frequent action is worth the extra space in every row.

## Keep it easy to try

- Use the requested path or continue the existing prototype. Otherwise save `mockup.html` in the design task's folder, beside the brief or in the project root, in that order.
- Default to one self-contained HTML file with inline CSS, JS and assets. It should open offline without a build or server. Simulate integrations with local demo data. Make the starting state easy to restore, for example by reloading.
- Keep design choices in the prototype. If a choice changes agreed product behaviour, surface it for discussion. Update the brief only when asked. Leave technical design, production code, backlog and commits for separate requests.

## Review and hand off

Walk through the agreed scenarios from a fresh start in a browser if available. Check navigation, keyboard focus, shared state and visual consistency across screens. Recheck earlier flows after changes. Fix broken paths and remove temporary comparison controls unless the developer wants to keep them.

Share the file, the steps to try and what you verified. Identify any simulations, untested paths and remaining decisions. If pausing, leave a short HTML comment in the prototype with the last agreed choice and the next open one. Update it on resumption and remove it when finished.
