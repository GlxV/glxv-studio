---
name: test-driven-development
description: Use TDD to implement testable behavior, protect core logic, and fix regressions. Adapt the approach when meaningful evidence depends on integration, images, or actual execution.
---

# Behavior-focused TDD

Define the failure the user would observe. Choose the smallest boundary that exposes it. For a refactor, first characterize the existing working contract.

1. Write a focused test with an independently calculated expected result. Run it and confirm the predicted failure. If it already passes, investigate the fixture, test discovery, and path exercised. An environment failure does not demonstrate the regression.
2. Make the smallest change that satisfies the contract. Run the same test and relevant neighboring tests. Explain discrepancies before relaxing assertions.
3. Refactor while keeping tests green. Imagine a plausible mutation and identify which test would catch it.

If the code already exists, preserve the work and look for an isolated baseline to demonstrate the difference. State whether you were unable to observe the earlier failure.

Depending on the target, see [examples, mocks, and side effects](references/testes.md) or [behavioral testing of skills](references/skills.md).
