---
name: real-runtime-validation
description: "Verify the actual behavior of apps, games, interfaces, or artifacts when a claim depends on execution in the intended environment."
---

# In-App Validation

Turn the claim into an observation that can fail. Identify the exact artifact, version, scenario, and environment. When possible, run the product, trigger the behavior, and compare before and after states against a negative control. Use disposable data. Capture output, exit code, timing, and evidence that distinguishes success from mere startup.

Tie each conclusion to its level of evidence. A build proves artifact generation. A unit test isolates logic. Integration tests check boundaries. E2E tests exercise the workflow but may still use simulated services. Real runtime validation requires the product in the stated environment. Visual evidence requires observing the relevant output. Performance requires measurement. Compatibility requires evidence for each claimed combination in the test matrix.

If the environment blocks progress, record the exact step and what remains unproven. A menu screenshot cannot establish that the HUD appears during gameplay. An error-free log cannot establish that an interaction was delivered.

[Platform-specific evidence and negative controls](references/field.md)

**Example** — Check whether the packaged executable retains the preference across restarts.
