# Behavior Summary

## Scope

- Target dependency / stage: tox removal step

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff): workflow/docs/config diffs removing tox-specific references, grep showing remaining tox matches only inside regression tests, and the focused regression tests
- Observed API or behavior changes: repository test workflow now invokes pytest directly instead of tox, and extension-development guidance no longer recommends tox-specific invocation
- Behavior checks run: `tests/test_tox_configs.py` and `tests/test_tests_workflow.py`
- Known limitations or unverified areas: no broader runtime checks were needed because `tox` was only present as CI and maintenance tooling in this repository snapshot

## Notes

- The focused tests confirm `.github/workflows/tests.yaml`, `docs/extensiondev.rst`, and `.gitignore` no longer carry active tox references.
