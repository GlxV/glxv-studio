# Defining the diff the reviewer should see

For linear work, save the SHA from before the task began. For a divergent branch, confirm the intended base and find the common ancestor. If there are multiple merge bases or the history is shallow, explain the ambiguity before treating a comparison as complete. Use trusted references already resolved to commit hashes.

```powershell
git merge-base --all $base $ponta
git log --oneline "$inicio..$ponta" --
git diff --no-ext-diff --no-textconv --stat $inicio $ponta --
git diff --no-ext-diff --no-textconv -U10 $inicio $ponta --
git status --porcelain=v1 -uall
git diff --no-ext-diff --no-textconv --cached --
git diff --no-ext-diff --no-textconv --
```

Check the return code of each call. Set `$inicio` according to the selected range. The last three commands cover the current local state. New untracked files require separate inspection. Compare with the initial state to avoid misattributing other people's changes. Check relevant binaries, submodules, and generated files separately. Redact sensitive information before sharing any bundle.

## Example request

> Perform a read-only review of the profile reader between the two supplied SHAs and the local change to `menu.py`. The requirement is to preserve order when opening a legacy profile on Windows. Check the contract in `docs/perfis.md`, the error path, and the tests listed in the report. Do not modify files, the index, the branch, or HEAD. Work directly without delegation. State what the review excluded.

Ask for the location, triggering input, consequence, evidence, severity, and suggested check. Rank findings by impact. A concrete risk of data loss can block integration. For a missing critical test, explain the possible regression. A style preference is a suggestion. Distinguish a requirements problem, an implementation deviation, and an unproven hypothesis.

## Example of useful feedback

“Important issue in `menu.py`, line 47. Opening B, A produces A, B because the consumer sorts the list after reading it. The reader test passes before this transformation. Test the displayed list with the legacy profile.” If there are no findings, state the scope and residual risk. The integration recommendation also depends on what was exercised.
