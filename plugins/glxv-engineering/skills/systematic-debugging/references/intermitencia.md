# Separating timing, order, and residual state

Fix the version, seed, scheduling, and degree of parallelism where possible. Compare frequencies across equivalent attempts, including failures. Test the case in isolation, then in reverse order, and again with concurrency. If it fails only in a group, shorten the preceding sequence while preserving order and run the suspect followed by the affected test in a fresh copy. Investigating tests individually can miss effects that depend on two tests.

## Waiting for a condition

Prefer subscribing to events before the action. If you can only read state, use a monotonic clock, a bounded deadline, and fresh state. Filter by operation identifier to discard stale events. This JavaScript example uses a fast synchronous reader that returns the current history.

```js
async function aguardar(ler, corresponde, minimo = 1, prazoMs = 2000) {
  const fim = performance.now() + prazoMs
  let encontrados = []
  for (;;) {
    encontrados = ler().filter(corresponde)
    if (encontrados.length >= minimo) return encontrados
    const restante = fim - performance.now()
    if (restante <= 0) throw new Error('Observed events ' + encontrados.length + '/' + minimo)
    await new Promise(resolve => setTimeout(resolve, Math.min(20, restante)))
  }
}
```

For example, filter with `e => e.id === id && e.tipo === 'quadro'` and wait for two events. If history can be discarded, accumulate events in the subscription and remove the listener in `finally`. If duration is the behavior under test, synchronize the start before advancing a virtual clock or measuring the real interval with a justified tolerance.

## Which test created the file?

The [Python helper](../scripts/find_polluter.py) detects file creation that persists across processes. Use Python 3.10+ in a disposable root directory with no concurrent writers. This PowerShell example assumes `$skill` points to this skill.

```powershell
python -I "$skill/scripts/find_polluter.py" 'temp/estado.json' 'tests/**/test_*.py'
python -I "$skill/scripts/find_polluter.py" 'temp/estado.json' 'tests/**/test_*.py' --run -- python -B -m unittest '{test}'
$LASTEXITCODE
```

The first call only lists matches. Before the second, review the runner and tests. Use a trusted executable, preferably by absolute path. The `{test}` argument occupies a whole argument position and receives a path relative to the root. Configure the runner to accept one file per invocation. The script provides no sandbox, leaves residual state in place, and does not control descendants left behind by the runner.

Exit code 1 means the target appeared, even if the test failed. Check `returncode` as well. Zero with `clean` covers only the selected processes. Zero with `preview` indicates a dry run. Code 2 indicates execution failure, timeout, an empty selection, or unsuitable initial state. A transient file, in-memory change, or cross-test contamination within one process requires instrumenting the runner. Confirm the suspect in a fresh copy, with and without the test.
