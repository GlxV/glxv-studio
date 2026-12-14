# Superpowers attribution

The Portuguese-language GLXV Engineering core adapts eleven local skills derived from Jesse Vincent’s [Superpowers](https://github.com/obra/superpowers). The comparison used the [source at tag v5.0.7](https://github.com/obra/superpowers/tree/1f20bef3f59b85ad7b52718f822e37c4478a3ff5/skills) and the copy of the Codex 6.3.0 plugin identified locally by `31d70cc1`.

Copyright (c) 2025 Jesse Vincent. The [original MIT license](Superpowers-MIT.txt) accompanies these adaptations. Retain the notice and the full license text when redistributing the relevant portions.

## Scope

- `brainstorming`, `writing-plans`, `executing-plans`, and `verification-before-completion` incorporate techniques for design, planning, resuming work, and verification.
- `systematic-debugging` and `test-driven-development` adapt techniques for root cause tracing, condition-based waiting, detecting residual state, and test design. Instruction tests draw on principles from `writing-skills`.
- `subagent-driven-development`, `requesting-code-review`, and `receiving-code-review` incorporate review techniques and the criteria from `dispatching-parallel-agents`.
- `using-git-worktrees` and `finishing-a-development-branch` draw on practices for isolation, checkout identification, and integration.
- The three helpers `compare.cjs`, `find_polluter.py`, and `coordination.py` were reimplemented for this package. They reproduce functionality from the visual companion, `find-polluter.sh`, and the `sdd-workspace`, `task-brief`, and `review-package` utilities.

Proportional skill selection and checks for available tools replace the blanket activation of `using-superpowers`. This distribution excludes configuration files for other platforms, the original visual identity, hooks, and Superpowers startup processes.
