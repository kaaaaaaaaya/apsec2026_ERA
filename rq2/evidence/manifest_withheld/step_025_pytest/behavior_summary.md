# Behavior Summary

## Scope

- Target dependency / stage: pytest removal step

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff): the vendored local pytest stack under `src/`, the new `tests/test_pytest_local.py` regression test, the updated tests workflow config, and the targeted self-hosted validation run using only `PYTHONPATH=src:examples/javascript`
- Observed API or behavior changes: none observed in the validated self-hosted test harness surface; pytest functionality is now provided from project-local code under `src/`
- Behavior checks run: `tests/test_pytest_local.py`, `tests/test_tests_workflow.py`, `tests/test_click_local.py`, `tests/test_jinja2_local.py`, `tests/test_werkzeug_local.py`, `tests/test_basic.py`, `tests/test_cli.py`, and `tests/test_templating.py`
- Known limitations or unverified areas: the entire repository test suite was not re-run in this step, only a broad representative slice

## Notes

- The local regression test confirms that `pytest.__file__` resolves to `src/pytest/__init__.py`, and the broader validation slice was executed by that local pytest stack without relying on `/tmp/flask_deps_nomarkupsafe`.
