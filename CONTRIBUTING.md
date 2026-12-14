# Contributing to GLXV Studio

For a bug report, include the plugin version, Codex surface, operating system, a minimal prompt, the observed behavior and the behavior you expected. Replace private paths and data with small fixtures. Never attach credentials, personal logs, game saves or copyrighted assets you cannot share.

## Making a change

1. Fork the repository and create a branch from main. Keep each pull request focused on one observable improvement.
2. Treat the skill description as a discovery contract. Give one prompt that should activate it and a nearby one that should stay lightweight. Move specialist details into a linked reference. Keep deterministic operations in small helpers with explicit input and output paths.
3. Use a disposable workspace. Run the checks relevant to the change. Include the command, runtime version, result, any skipped steps and one failure case. For a visual change, include an authorized before/after sample.
4. Update the catalog for changes to names or counts. Preserve upstream notices and document new dependencies, their licenses and why they are needed. By submitting original contributions you agree to provide them under the MIT license.

## Checks

From the repository root, use Python 3.11 or newer and PyYAML for the structure check. The cache fixture uses only the Python standard library. The media fixture requires FFmpeg and FFprobe with H.264 and AAC encoders.

```sh
python tools/validate.py
python -B -m unittest discover -s examples/cache -v
python tools/test_media.py
```

For a discovery change, install the checkout in a separate Codex profile and start a new session. Check both a matching request and an unrelated one. A manifest check cannot demonstrate runtime behavior.

## Sensitive reports

Avoid posting sensitive material in public issues. Use GitHub private vulnerability reporting if the repository offers it. Otherwise ask the maintainer for a private channel without disclosing technical details publicly.
