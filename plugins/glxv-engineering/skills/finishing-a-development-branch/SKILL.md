---
name: finishing-a-development-branch
description: Assess how to integrate or preserve a branch when completing an implementation. If the user already selected the Git operation, follow that decision without presenting another menu.
---

# Finish work on a branch

Check the intended base, checkout state, worktree origin, and tested revision. Also check for new files, important ignored files, and uncommitted changes that integration would leave out.

If a decision is missing, explain the relevant options for local integration, publishing with a PR, or preservation. Retain the work until the corresponding action is authorized. Consider discarding work only on explicit request and identify what would be lost.

Test the integrated result before declaring success. If a conflict, rejected push, or broken test occurs, preserve recoverable states and investigate. Keep the worktree for PR review. Clean up only when the target is verified, authorization is in place, and removal is safe.

For detached HEAD, divergence, and removal, see [safe completion](references/integracao.md).
