# Behavior Summary

## Scope

- Target dependency / stage: `docutils` removal attempt (step 053)

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff):
  - editable root install output from `python -m pip install -e . --no-deps`
  - `python -m pip uninstall -y docutils`
  - import inspection showing `docutils` resolved to `src/docutils/__init__.py`
  - `importlib.metadata.version("docutils")` returning `0.22.4` from local dist-info metadata
  - `python -m pytest tests/test_docutils_dependency.py tests/test_packaging_dependency.py tests/test_sphinx_dependency.py tests/test_cli.py -q`
  - `python -m unittest discover -s tests -p 'test_docs_conf.py'`
  - `python -m sphinx -W -b dirhtml docs docs/_build/dirhtml`
  - step diff in `diff.patch`
- Observed API or behavior changes: no covered behavior regression was observed. Vendored Sphinx still built the docs successfully after the external docutils wheel was removed, and the new dependency test confirmed that docutils imports now resolve to the local vendored package while `flask_tabs` still depends only on `sphinx.util.docutils`.
- Behavior checks run: root editable install, local docutils import-path and metadata checks after uninstalling the external wheel, targeted vendoring/root pytest validation, docs-conf tests, and a full docs build.
- Known limitations or unverified areas: docutils was vendored wholesale rather than reduced to a smaller subset. No tracked third-party dependencies remain after this step, so the next required phase is whole-run final validation rather than another removal step.

## Notes

- One in-step repair cycle was required only to align the new vendored-license assertion with the actual copied dist-info layout.
