# Behavior Summary

## Scope

- Target dependency / stage: `asgiref` removal (step 004)

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff):
  - `pytest tests/test_async.py tests/test_helpers.py tests/test_signals.py -q`
  - `python -m pip uninstall -y asgiref`
  - `python -m pip install -e . --no-deps`
  - `python - <<'PY' ... find_spec("asgiref") ... PY`
  - grep of installed METADATA for `Requires-Dist: asgiref`
  - step diff in `diff.patch`
- Observed API or behavior changes: no covered regression was observed. Async routes, async error handlers, async request hooks, async helper usage, and async signal subscribers all continued to work while `asgiref` was absent.
- Behavior checks run: `tests/test_async.py`, the async view coverage in `tests/test_helpers.py`, and a new regression test in `tests/test_signals.py` that exercises an async signal subscriber from inside an async view.
- Known limitations or unverified areas: the built-in wrapper was validated against the repository's asyncio-based tests; ASGI deployment adapter recommendations in docs were generalized rather than reimplemented in code.

## Notes

- Validation passed with `asgiref` unavailable, which is direct evidence that Flask no longer depends on the third-party package for covered async behavior.
