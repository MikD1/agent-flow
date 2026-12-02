---
status: done
priority: p2  # p1 (high) | p2 | p3 (low)
created: 2026-12-02
---
# Make bk available after installation

## Summary

After installation, Bash can report `bk: command not found` even though the link exists. Make the command available in new terminals and show how to activate it in the current one.

## Decisions

Keep the existing install directory. When Bash needs a PATH entry, append the directory to preserve the user's command lookup order.

## Outcome

Both install modes now configure Bash startup and print the command for the current terminal when needed. The README documents activation and uninstall behavior. Verified that a fresh interactive Bash opens the backlog browser on the affected machine.

---

# Agent notes

<!-- Everything below is for agents. The developer doesn't need to read it. -->

## Spec

Both install modes should make the linked command available in new interactive Bash shells, including login shells. Print a command for the running terminal. Preserve user configuration, handle repeated installs, and document the behavior in README.md.

## Plan

- [x] Update the installer and the README.
- [x] Verify command lookup, repeat installs and existing configurations in isolated Bash sessions.
- [x] Apply the fix locally and complete the review.

## Log

The reported interactive shell lacks the install directory. The local Bash login profile and interactive startup file are independent, so configure both when needed.

Review found that the installer can inherit a temporary PATH. Bash startup now checks PATH in each new session. All 39 tests passed, including the regression for that case.
