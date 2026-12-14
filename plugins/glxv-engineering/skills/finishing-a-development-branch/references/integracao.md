# Deciding based on actual state

Record the current root, SHA, branch, and worktrees before changing directories. Check `git worktree list --porcelain`, `git status --short --branch -uall`, and the target specified in the request or PR. A branch's upstream may simply be its remote counterpart. `git merge-base --all $base $ponta` shows ancestors but cannot establish intent on its own. Examine `git log --oneline --left-right "$base...$ponta" --`.

## Completion options

- **Preserve.** Report the path, branch or detached SHA, uncommitted changes, and missing checks. If the environment is ephemeral, warn about the risk of loss and use only authorized retention methods.
- **Integrate locally.** Verify that the base working tree contains no unrelated changes and that both SHAs match expectations. Use the agreed strategy in the correct checkout. If the intent is a fast-forward, `git merge --ff-only $ponta` rejects divergence. On failure, inspect the state and retain the source. Repeat checks on the result. Diagnose any test that breaks after the merge before publishing or cleaning up.
- **Publish and open a PR.** Confirm the repository, destination, permissions, and content to transmit. Check for an existing PR. Follow the project's workflow and template, reporting actual tests and limitations. Validate the remote SHA and returned URL. If only the push succeeds, record that state before retrying PR creation. If divergence causes rejection, investigate the remote tip. Do not force the update.
- **Detached HEAD.** Check who manages the tree. If the work needs a name, preserve the SHA in an authorized reference or use the host's dedicated action. Publishing a SHA excludes uncommitted changes.

## Cleanup is a separate decision

When discarding work is requested, list unique commits, local changes, new files, and ignored files at risk. Confirm the target and authorization for those losses. A familiar path name does not establish ownership. For an external, shared, or locked checkout or one with submodules, verify who is responsible before acting.

Consider a safe refusal after a merge. `git -C $origem status --porcelain=v1 -uall --ignored=matching` reveals an ignored directory containing evidence. Preserve it before any removal. Check that no processes are using the tree. Only when safe and authorized, run `git -C $repo worktree remove $origem` from outside the tree. If removal is refused, reassess the files without forcing it. Verify the final registry. To remove an already integrated branch, confirm inclusion of its commits in the intended base and use `git branch -d` with the exact name if authorized. Avoid global cleanup of other registrations.
