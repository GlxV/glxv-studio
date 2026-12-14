---
name: writing-plans
description: Turn understood requirements into an actionable plan when there are dependencies, risks, multiple deliverables, or an explicit planning request. Skip simple edits.
---

# Implementation plan

Start with the current request and specification. Check the checkout and actual paths. Record the goal, boundaries, exact global constraints, assumptions, and evidence of completion. If the request is for planning only, stop at the plan.

Break the work into outcomes that can be tested and reviewed separately. Group configuration, code, tests, and documentation with the deliverable that needs them. For each task, identify dependencies, owner, files, interfaces used and provided, how to test, and the expected result. Spell out delicate steps and recovery from costly failures.

Map requirements to tasks. Check that signatures, versions, and ordering are compatible across producers and consumers. Resolve impossible steps before execution. Distinguish mandatory dependencies from opportunities for parallel work.

Save the plan only when useful or requested, following project conventions. Prefer direct execution when tasks are coupled. For resumable plans, see the [example with contracts and review](references/plano.md).
