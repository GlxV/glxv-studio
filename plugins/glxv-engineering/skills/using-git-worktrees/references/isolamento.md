# Identifying the checkout that will receive the work

Run these commands in the target directory. Inspect each command's output and exit code before drawing conclusions. Avoid relying on the name `.git`, which may refer to a file.

```powershell
git rev-parse --show-toplevel
git rev-parse --show-superproject-working-tree
git rev-parse --path-format=absolute --git-dir --git-common-dir
git branch --show-current
git rev-parse --verify HEAD
git worktree list --porcelain
git status --porcelain=v1 -uall
```

A superproject root indicates a submodule context. Decide which repository needs isolation. Compare the absolute paths and the chosen repository's worktree registry. Confirm the physical path, including junctions, and the `branch` or `detached` line. A detached HEAD does not identify who created the checkout. A repository without an initial commit has no ready baseline. Worktrees share references and objects, but each has its own index. Uncommitted local files do not carry over to the new tree.

## Create only when necessary

Follow the host's method and record the link to the conversation when required. If the host specifies `git worktree add` and a dedicated directory, follow that rule for the destination. If a directory inside the repository is allowed, check `git check-ignore -v -- .worktrees/exemplo/` at the root, substituting the actual path. Exit code 1 indicates the path was not ignored. Do not change ignore policy on your own.

This PowerShell example uses previously checked variables. `$repo` and `$destino` are absolute paths, `$baseSha` is a full hash, and `$nova` is an unused branch name.

```powershell
git -C $repo check-ref-format --branch $nova
if ($LASTEXITCODE -ne 0) { throw 'Invalid name' }
if (Test-Path -LiteralPath $destino) { throw 'Destination already exists' }
git -C $repo worktree add -b $nova $destino $baseSha
if ($LASTEXITCODE -ne 0) { throw 'Check registration before retrying' }
git -C $destino rev-parse HEAD
git -C $repo worktree list --porcelain
```

Before adding the worktree, also check repository permissions, hooks, and filters. For an existing branch, use the available name without `-b`. If the branch is already in use, reuse the correct checkout or choose another authorized base. If isolation is essential and unavailable, preserve the original directory.

## Validate the baseline

Check the project's lockfiles, toolchain, and wrapper. Run the baseline test in the new directory with the same parameters as the planned comparison. A shared build cache, port, user configuration file, or game world can invalidate isolation. Redirect task resources to dedicated copies when authorized. Record the source, path, branch, starting SHA, and result to facilitate recovery.
