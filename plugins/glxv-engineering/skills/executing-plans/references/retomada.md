# Resuming a batch without repeating side effects

Compare the plan revision and current working tree with the last record. Check the branch, HEAD, and local differences, including new files. A commit hash alone cannot identify uncommitted changes. Validate the environment, versions, working directory, and permissions before relying on old records. If a contract changed, invalidate evidence for affected consumers.

A short record might read “Batch 2, compatible reader in `src/perfis.py`. Verified with `python -m unittest tests.test_perfis` on CPython 3.11. Selector integration remains. Batch 3 depends on the new signature.” Link to lengthy output when the project allows it. Compare the record with the actual state before proceeding.

## Example of partial completion

After an interruption while generating three packages, only two files appear at the destination. Check the source, version, digest, and readability of each package. If the last file is incomplete, regenerate it in a new location and validate it before promotion. Do not repeat publication to find out whether it happened. Check the state at the authorized destination or leave the external step pending.

## When to revise the plan

- A tool is missing. Check the project wrapper and an equivalent local alternative. Record any difference in coverage. Avoid global installations for convenience.
- The failure existed in the baseline. Compare using the same command and environment. Separate the preexisting problem from the current regression.
- The new specification conflicts with the task. Update the dependency and its test. If an unresolved choice affects the product, isolate that part and obtain the necessary decision.
- The isolated batch passed but the integrated batch failed. Reproduce the failure in the combined system, test the changed boundary, and update the record. Preserve state useful for diagnosis.
