# Behavior Summary

## Scope

- Target dependency / stage: `flit-core` removal (step 005)

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff):
  - `pytest tests/test_build_backend.py -q`
  - `python -m pip install -e . --no-deps`
  - `python -m pip install -e examples/tutorial --no-deps`
  - `python - <<'PY' ... find_spec("flit_core") ... PY`
  - repository grep for `flit_core` / `flit-core`
  - step diff in `diff.patch`
- Observed API or behavior changes: no covered packaging regression was observed. The root project still builds as an editable install, and a nested example project also builds as an editable install using the local backend wrapper. The new backend unit tests also show that editable and wheel builds contain expected metadata/package files.
- Behavior checks run: local backend wheel/editable unit tests, root editable install, and tutorial example editable install.
- Known limitations or unverified areas: this step did not exhaustively test every example package or every build hook consumer, though the shared backend and one nested wrapper path were validated directly.

## Notes

- Validation passed with no `flit_core` module installed, which is direct evidence that repository builds no longer depend on the third-party build backend.
