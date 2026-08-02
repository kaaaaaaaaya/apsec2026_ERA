# Behavior Summary

## Scope

- Target dependency / stage: `pyright` removal (step 020)

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff):
  - `python -m pip install -e . --no-deps`
  - `python -m unittest discover -s tests -p 'test_tooling_config.py'`
  - `python -m mypy tests/type_check`
  - `pytest tests/test_build_backend.py -q`
  - stdlib `tomllib` inspection of `pyproject.toml`
  - grep of metadata and workflow files for `pyright`
  - step diff in `diff.patch`
- Observed API or behavior changes: repository-local pyright configuration and pyright workflow execution were removed. Covered typing validation remains via mypy, and packaging/build behavior remained intact.
- Behavior checks run: editable install of the root package, tooling-config unittests, mypy typing checks, build-backend regression tests, and metadata/workflow absence checks.
- Known limitations or unverified areas: the rewritten GitHub Actions typing workflow was not executed locally; validation focused on structural file correctness and retained mypy coverage.

## Notes

- This step simplifies the typing toolchain to a single checker, which reduces surface area while preserving existing typed-source validation in the repository.
