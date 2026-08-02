# Behavior Summary

## Scope

- Target dependency / stage: `sphinx` removal attempt (step 051)

## Observed Behavior

- Evidence sources (tests / validation outputs / commands / diff):
  - editable root install output from `python -m pip install -e . --no-deps`
  - `python -m pip uninstall -y sphinx`
  - import inspection showing `sphinx` resolved to `src/sphinx/__init__.py`
  - `importlib.metadata.version("sphinx")` returning `8.1.3` from local dist-info metadata
  - `python -m pytest tests/test_sphinx_dependency.py -q`
  - `python -m unittest discover -s tests -p 'test_docs_conf.py'`
  - `python -m sphinx -W -b dirhtml docs docs/_build/dirhtml`
  - step diff in `diff.patch`
- Observed API or behavior changes: no covered docs behavior regression was observed. The docs configuration still enables `sphinx.ext.autodoc`, `sphinx.ext.extlinks`, and `sphinx.ext.intersphinx`; `flask_tabs` still subclasses `SphinxDirective`; and a full dirhtml docs build succeeded after the external Sphinx wheel was removed because imports resolved to the vendored local Sphinx package.
- Behavior checks run: root editable install, local Sphinx import-path and metadata checks after uninstalling the external wheel, targeted vendoring/docs-conf tests, and a full docs build.
- Known limitations or unverified areas: Sphinx was vendored wholesale rather than replaced with a smaller local renderer. The vendored package still relies on external `docutils` and `packaging`, which remain separately tracked for later removal.

## Notes

- One in-step repair cycle was required. The first validation exposed a mismatch between the test expectation and the PYTHONPATH-based launcher used in `docs/Makefile`, and also exposed a missing `roman.toRoman` import path in vendored Sphinx 8.1.3. Both issues were repaired locally and the validation suite then passed.
