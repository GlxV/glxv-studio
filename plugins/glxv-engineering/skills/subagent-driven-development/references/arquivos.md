# Coordinating through local files

The [coordination helper](../scripts/coordination.py) uses Python 3.10+ and requires Git in `review` mode. Use it when volume or duration warrants files. Run it from the same working root when resuming. Choose an existing private temporary directory outside deliverables and version-controlled files. In PowerShell, set `$skill` to the skill root, `$temporarios` to that directory, and `$plano` to the path of the UTF-8 plan.

```powershell
$tool = "$skill/scripts/coordination.py"
$opcoes = @('--scratch', $temporarios, '--plan', $plano, '--run-id', 'rodada-a')
python -I $tool @opcoes workspace
python -I $tool @opcoes brief 2
python -I $tool @opcoes review $baseSha $pontaSha
```

Check `$LASTEXITCODE` and the JSON from each call. Code 2 indicates an error, including a missing task excerpt, invalid range, or conflicting file. The script neither dispatches agents nor modifies the repository. Outputs contain potentially sensitive local text. Inspect the content before sharing it. Do not use synchronized directories or directories controlled by third parties.

- **workspace** creates a directory identified by the current root, plan path and contents, and run identifier. The first entry in `progress.md` identifies that combination. One coordinator maintains the history, for example “Task 2 | agent A | base and tip | tests | pending finding | next action”. Compare the record with the files before relying on it. Use distinct identifiers for simultaneous runs. Changing the plan produces another directory. Reconcile what still applies.
- **brief** extracts the shared preamble and one task by heading, for example `## Tarefa 2 — Seletor` or `### Task 2: Menu`. Use simple Markdown with all task headings at the same level, positive integers, and closed backtick or tilde fences. Sections of equal or higher rank end the task. Keep secrets out of the preamble. Manually check subsequent constraints and headings outside the expected format.
- **review** requires two full commit hashes obtained before and after the task with `git rev-parse --verify HEAD`. It checks ancestry and collects commits, statistics, and a diff with context. Use a trusted local repository with sufficient history. Each bundle is limited to 8 MiB. If the base has diverged, identify the correct range. If the diff is larger, review it by component. Outputs exclude uncommitted local state and full binary content.

Identical brief and review files are reused. Different content at the same destination stops the write. Use another run in case of conflict. Without commits, review the index, working tree, and new files against the initial inventory. An empty history cannot establish that nothing changed. Preserve useful evidence and clean up only what belongs to the authorized run.
