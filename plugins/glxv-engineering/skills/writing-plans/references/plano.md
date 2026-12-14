# Example of a verifiable plan

This hypothetical example extends a profile reader. Use names verified in the project. For automatic extraction, place shared rules before the first task and use numbered Markdown headings as shown below. Keep appendices outside the last task unless they belong to it.

**Goal** — Read legacy profiles without losing entry order. The specification is in `docs/perfis.md`.

**Global constraints** — Python 3.11 on Windows. No new dependencies. Read-only access to the user's file. UTF-8 with or without a BOM.

## Task 1 — Compatible reader

- The format owner changes `app/perfis.py` and `tests/test_perfis.py`. No UI dependencies.
- Accepts `pathlib.Path` and exposes `ler(caminho: Path) -> list[str]`. A missing file propagates `FileNotFoundError`.
- [ ] With the byte fixture `EF BB BF 42 0A 41`, expect `["B", "A"]`. Run `python -m unittest tests.test_perfis` and confirm that the marker incorrectly appears in B.
- [ ] Handle encoding when reading and repeat with additional cases for a file without a marker and a nonexistent path. Check the original bytes as well.

## Task 2 — Selector integration

- Depends on task 1. The UI owner changes `app/menu.py` and `tests/test_menu.py`. Load via `ler`, display entries in the returned order, and show the error without replacing the previous list if the path disappears.
- [ ] Run `python -m unittest tests.test_menu` and open the selector with the same fixture. Expect B, A in that order. Rename only the test copy and reload. The list must remain.
- [ ] Run `python -m unittest discover`. If a regression occurs, restore the previous consumer by undoing only your own changes and preserve the input.

## How to audit the example

The byte test verifies reading. Only the second step demonstrates visible state. A plan that calls for sorting in the menu would contradict the initial requirement. Pinpoint the discrepancy and update affected tests. When handing off execution to others, include shared constraints. Record the last verified task and the evidence without requiring commits.
