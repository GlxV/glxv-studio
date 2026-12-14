---
name: requesting-code-review
description: Prepare a review of significant changes before integration, after a sensitive fix, or when requesting a second look at a diff. Skip low-risk mechanical changes.
---

# Request a focused review

Scope the review using the request, acceptance criteria, actual files, and versions. Include decisions that affect compatibility and the tests performed. Separate local changes from committed ones. The latest commit may represent only part of the deliverable.

Use an independent review when authorized, available, and proportionate to the risk. Otherwise, review locally and label the review accordingly. Provide enough context to assess the result without steering the verdict. Request a read-only review and demonstrable findings.

Check each requirement, then regressions, effects on consumers, and gaps in testing. Confirm serious findings before proceeding. After adjustments, review the changes since the previous pass and revalidate the affected integration.

Use the [request template and diff selection guide](references/revisor.md) for multiple commits, partial work, or compatibility risks.
