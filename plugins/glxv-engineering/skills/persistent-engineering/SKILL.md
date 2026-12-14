---
name: persistent-engineering
description: "Manage long-running, resumable, or Persistent Mode work with measurable criteria, reassessment, and clear stopping conditions."
---

# Long-Running Work

Define an observable outcome, boundaries, and a stopping condition. Start with a small portion that tests the biggest uncertainty. At each milestone, record recoverable state, changes to the hypothesis, evidence, and the next decision. Verify integration before expanding the run.

If a failure recurs, identify what new information another attempt could provide. If progress stalls, change the decisive variable or isolate the blocker and advance independent work. For non-idempotent operations, check the previous effect before retrying. Finish when the criterion is met or when remaining work depends on authorization or an unavailable resource.

[Recovery and runtime limits](references/field.md)

**Example** — Resume this conversion batch, process only pending segments, and stop when all segments decode successfully.
