# HTML mockups

Make a mockup when the developer would understand a choice better by seeing it.

- **One self-contained HTML file.** Inline CSS and JS, no build step, no external requests, so it works offline.
- **Several variants** of the same screen or flow in one file, switchable with tabs. Label each variant with its idea in a few words and its main trade-off.
- **Realistic content:** real field names and plausible data, not lorem ipsum. Show the states that matter: empty, error, a long list.
- **Mock only what is being decided.** It's not production code; don't polish beyond what the decision needs.
- **Where to save it:** a temporary folder while brainstorming. When the task is written, move it to `backlog/<id>-<slug>/mockup.html`. For a large idea, save it straight into the design task's folder. Give the developer the path, and open it in the browser (`xdg-open` or `open`) if you can.
- **Iterate.** Ask the developer to pick a variant or describe changes, then update the same file. Record the chosen variant in Decisions.
