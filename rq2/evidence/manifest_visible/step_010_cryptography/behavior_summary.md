# Behavior Summary

## Scope

- Target dependency / stage: `cryptography` removal (step 010)

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff):
  - `python -m pip install -e . --no-deps`
  - `pytest tests/test_cli.py -q -k test_run_cert_adhoc`
  - `python -m mypy tests/type_check`
  - `python -m pip show cryptography`
  - grep of dependency metadata and lock data for direct `cryptography` entries
  - grep of `pyproject.toml` showing the retained `cryptography.*` mypy override
  - step diff in `diff.patch`
- Observed API or behavior changes: no covered regression was observed. The missing-package error for `--cert adhoc` is now asserted explicitly, and typing checks still pass without a declared cryptography dependency.
- Behavior checks run: editable install of the root package, targeted CLI regression coverage, and mypy over the type-check fixtures.
- Known limitations or unverified areas: Flask still supports the optional runtime `cryptography` import path when users install that package themselves; this step did not remove that optional behavior.

## Notes

- The direct dependency was removed from project metadata and lock data, while preserving the optional runtime import contract and the accompanying CLI validation path.
