# Contributing

Report the version, operating system, minimal prompt, expected and observed behavior. Replace private inputs with fixtures. Use a private channel for sensitive reports.

## Keep the editions together

1. Keep two sibling checkouts named after the branches. For wording corrections, edit only the affected language. For behavior changes, prepare linked pull requests targeting both branches. Copy the same script, asset or workflow to its counterpart. Translate descriptions, prompts and examples in place. Preserve commands, limits, evidence requirements, safety conditions, credits and the user's response language.
2. Update the [catalog](docs/skills.md), both plugin versions and changelogs together for a release. Keep locale.txt specific to each language. Compare the proposed checkouts locally. CI compares against the current opposite branch. Paired changes can show drift until both commits land. Maintainers can push both reviewed tips atomically where permitted. Rerun checks on both tips before tagging.
3. Review meaning manually. Checks compare paths, local link targets, metadata, versions, scripts and assets. They cannot establish translation accuracy. Include positive and negative examples, evidence and skipped checks. For discovery changes use a new session in a disposable profile.

## Offline checks

From `en`, with Python 3.13, PyYAML and Node.js, run the following. From `pt-br`, replace the peer with `../en`. Original contributions are MIT licensed. Document dependencies and permissions.

```sh
python tools/validate.py --peer ../pt-br
python -B -m unittest discover -s examples/cache
python -B -m unittest discover -s examples/jvm -p test_tools.py
python -B -m unittest discover -s tools -p test_validate.py
```
