---
name: context-handoff
description: "Transfer unfinished work between sessions, agents, or models with evidence and a verifiable point from which to resume."
---

# Session Handoff

Record the minimum state needed to reproduce the next decision. Preserve user constraints, others' prior work, rejected alternatives and reasons, and remaining uncertainties. Distinguish observed results from intentions. Point to files instead of duplicating code. Avoid sensitive data and private records.

When resuming, compare the checkout, revision, local changes, and hashes of essential material. Preserve untracked changes. Reconcile discrepancies before running old commands. For a portable checkpoint of selected files, use [checkpoint.py](scripts/checkpoint.py) in the project directory.

[Checkpoint format and recovery](references/field.md)

**Example** — Prepare a handoff for the audio bug with the tested revision and next experiment.
