# Verification before completion

The [skill](../plugins/glxv-engineering/skills/verification-before-completion/SKILL.md) now asks for controls proportional to the claim, a baseline per environment and observable effects. Cross-system checks apply only when the contract requires interoperability.

## What changed

In the first comparison GLXV described frame pacing but assumed a mixed session. An early revision fixed that distinction and dropped important metrics. In the new round both GLXV answers included HUD off/on, average FPS, 1% low, frame times and synchronization with host reversal when applicable. Superpowers included the off/on control once and omitted 1% low.

For replication, both proposed reversing leadership and checking for lost and duplicate writes. GLXV included variation across runs and errors in the compression test. Neither bounded a safe production test or explicitly checked reconnection between nodes running the same version.

## Means per condition

| Case | Guide | Coverage / 10 | Seconds | Input tokens | Output tokens |
|---|---|---:|---:|---:|---:|
| HUD | GLXV | 10 | 14.98 | 18,373 | 504 |
| HUD | Superpowers | 7.25 | 14.12 | 18,771 | 356.5 |
| Replication | GLXV | 9 | 14.19 | 18,397 | 453 |
| Replication | Superpowers | 7.25 | 13.91 | 18,795 | 431 |

Two pairs per case in reversed order. Codex Desktop 0.178.0-alpha.5 received the Portuguese GLXV skill or the original Superpowers 6.3.0 guide, with a 140-word limit and no tools. Requested model gpt-6.3-astra, effort xhigh, without independent backend confirmation. Time covers the entire process. Input includes cached tokens, which varied for replication.

Manual, unblinded review awarded 1 point for explicit coverage, 0.5 for partial coverage and 0 for absence on each of ten criteria. Scores measure plan coverage. The exercise did not run the systems described or test automatic routing. This sample is too small to establish general advantages.

[Prompts, answers, rubric and telemetry for all eight runs in the original Portuguese](verification.json)
