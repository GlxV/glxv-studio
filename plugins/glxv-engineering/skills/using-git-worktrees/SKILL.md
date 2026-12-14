---
name: using-git-worktrees
description: Create or reuse a Git worktree to isolate branches, preserve local changes, or test in parallel when isolation is requested or useful. Skip small edits without conflicts.
---

# Isolate a checkout

Confirm the root, owning repository, branch or detached HEAD, local state, and registered worktrees. Distinguish a submodule from a linked checkout. Reuse existing isolation if it meets the task's needs.

Respect the location and session linkage required by the environment. If there is no rule, consider project conventions. For an internal destination, confirm that the exact path is ignored. Validate the base, unused name, and new destination before creation. Never force reuse or switch the branch of another checkout.

Confirm the path, HEAD, and final registration. Prepare only what is needed after reviewing scripts and dependencies. Establish a baseline and separate preexisting failures. If creation or linking fails, inspect the partial state before retrying.

See [Windows commands and exceptions](references/isolamento.md), including submodules and directories with spaces.
