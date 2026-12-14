---
name: verification-before-completion
description: Check the evidence before claiming something was fixed, passed tests, is ready for integration, or was delivered. Use the smallest check that supports the claim.
---

# What the evidence supports

Link each promise to the observation that proves it. Verify the correct version and environment. Run the relevant check on the final state. Reuse only traceable evidence that remains valid for the same files, dependencies, inputs, and conditions.

Check completion, exit code, counts, omissions, and artifacts. For a fix, repeat the original scenario. For delegated work, inspect the diff and validate the integrated result. When the promise involves a UI, runtime behavior, or performance, observe the corresponding system.

If evidence is missing or the check fails, investigate what you can and limit the report to the observed result. For example, “The package compiled. Startup on the target GPU remains untested.”

Distinguish individual support from interoperability. Establish a baseline for each environment. Test the combination only when it is part of the contract and record both sides. Two passing isolated tests leave the interaction unresolved.

For ambiguous reports, see [evidence, filters, and false passes](references/evidencias.md).
