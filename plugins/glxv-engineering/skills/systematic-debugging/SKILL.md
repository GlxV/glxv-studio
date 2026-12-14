---
name: systematic-debugging
description: Investigate failures with no demonstrated cause, regressions, crashes, broken builds, or flaky tests. Skip extended investigation when both cause and fix are already clear.
---

# Evidence-based debugging

Capture the exact symptom, first relevant failure, and minimal scenario. Record the version, input, frequency, and differences from a working case. Compare recent changes, configuration, and dependencies.

Trace incorrect data or state back to its source. At each boundary, compare what left one layer with what reached the next. Form a falsifiable hypothesis and change one variable. If the result contradicts the prediction, revise the hypothesis before editing more code.

Create a regression case, fix the root cause, and rerun the original scenario and a closely related control. After repeated failures, especially three rejected hypotheses, reassess your model of the system, isolation, and the test itself. If uncertainty remains, distinguish the cause, mitigation, and observations still needed.

- See [tracing the source and distributing validation checks](references/origem.md), including across processes.
- See [race conditions, waits, and tests that leave residual state](references/intermitencia.md) for examples and a Windows diagnostic helper.
