---
name: verification-before-completion
description: Check the evidence before claiming something was fixed, passed tests, is ready for integration, or was delivered. Use the smallest check that supports the claim.
---

# What the evidence supports

When only compilation passed, report “Build passed. The in-game fix is unverified.” To confirm a fix, reproduce the original failure on the old build and run the same scenario on the new build in the target runtime. A skipped test supplies no evidence.

Link each promise to the observation that proves it. Verify the correct version and environment. Run the relevant check on the final state. Reuse only traceable evidence that remains valid for the same files, dependencies, inputs, and conditions.

Check completion, exit code, counts, omissions, and artifacts. For a fix, repeat the original scenario. For delegated work, inspect the diff and validate the integrated result. When the promise involves a UI, runtime behavior, or performance, observe the corresponding system.

If evidence is missing or the check fails, investigate what you can and limit the report to the observed result. For example, “The package compiled. Startup on the target GPU remains untested.”

Choose only controls that can change the conclusion. When proposing the next check, state the comparison and observable outcome even in a short answer.

- For each claimed environment, validate the final build separately under real load and record a baseline. To attribute an effect, alternate only the factor under study (feature off and on or reference and candidate builds), repeating the same workload and window under equivalent conditions.
- When performance matters, measure on target and report variation across runs. For rendering, capture average FPS, 1% low and the frame time series. For services, choose workload metrics such as throughput, tail latency and errors.
- Individual support does not prove interoperability. Only when joint operation is required, trigger real events between identified versions and check effects and synchronization at both ends. Reverse relevant roles, such as host and participant, when both directions are supported.

For ambiguous reports, see [evidence, filters, and false passes](references/evidencias.md).
