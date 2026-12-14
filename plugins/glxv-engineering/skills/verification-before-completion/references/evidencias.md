# Minimum evidence and common gaps

| Claim | Relevant evidence | Common gap |
| --- | --- | --- |
| Build produced | Completed command and expected artifact from the current revision | file from an earlier run |
| Test guards against regression | same input fails for the right reason and passes after the fix | test filtered out, disabled, or lacking a useful assertion |
| Integration works | path through the real components and persisted result | a mock absorbed the relevant side effect |
| Application usable | version run, real workflow, and observed final state | process alive with no validated workflow |
| Compatible | matrix of versions and scenarios actually exercised | extrapolation from one combination |
| Faster | same workload and conditions, repeated runs, dispersion, and metric | visual impression or a single average |
| Ready to integrate | complete diff, criteria met, and checks on the intended combination | base advanced after testing |

## Capturing output in PowerShell

With a previously reviewed Python test project and `$log` pointing to a new authorized file, separate execution from output filtering.

```powershell
python -m unittest discover -s tests *> $log
$codigo = $LASTEXITCODE
Get-Content -LiteralPath $log -Tail 30
Select-String -LiteralPath $log -Pattern 'FAILED|ERROR|skipped|Ran [0-9]+ tests'
```

Confirm the command actually started. Save the exit code immediately after the native process exits. Consult the full report if you find failures, inconsistent counts, or truncated output. A zero exit code can accompany zero discovered tests. A running process has no final verdict yet. Remove sensitive data from shared excerpts.

## Closing out a partial delivery

Link the requirement, revision, command or observation, and limitation. A hypothetical example might read “On the local copy, 18 tests ran, 17 passed, and 1 was skipped because no GPU was available. The new package opened. Reproducing the full-screen crash remains pending.” If the package is replaced, repeat the check that depended on it.
