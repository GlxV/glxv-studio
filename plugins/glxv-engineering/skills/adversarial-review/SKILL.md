---
name: adversarial-review
description: "Look for regressions, concurrency issues, data loss, and false positives in implementations or tests with concrete risks."
---

# Adversarial Review

Reconstruct the contract from the caller and persisted data. Try to disprove it with boundary input, cancellation, an interleaving of operations, or a plausible partial failure. Trace resource acquisition and release on exceptional exits. Check that permissions, logs, and data are limited to what is necessary.

For each finding, report impact, preconditions, file path and line, reproducible evidence, and how to verify the fix. Report unreproduced risks separately. When authorized and an independent review would help, give the reviewer the contract and diff without your conclusion. Reproduce findings before accepting them. If there are no findings, state coverage and residual risk.

[Failure matrix and test effectiveness](references/field.md)

**Example** — Review the concurrent exporter and show whether a partial failure can overwrite the last valid file.
