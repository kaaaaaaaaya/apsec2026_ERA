# Third-Party Python Dependency Detection Report

Repository: `flask`

## Method and scope

This checkout does **not** contain the usual top-level Python dependency manifest files (`pyproject.toml`, `setup.cfg`, `setup.py`, `requirements*.txt`, `tox.ini`) in the repository root, so detection was performed from:

- source imports under `src/`
- test imports under `tests/`
- documentation sources under `docs/`
- workflow and pre-commit configuration under `.github/workflows/` and `.pre-commit-config.yaml`
- example applications under `examples/`
- changelog statements in `CHANGES.rst`

The goal here is exhaustive coverage of **third-party Python dependencies referenced or used by this repository**, including runtime, optional runtime, test, docs, typing, lint/pre-commit, build, and example-specific dependencies.

## Detected dependencies

### Runtime dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| Werkzeug | `werkzeug` | runtime | `src/flask/app.py:17-29` imports many `werkzeug.*` APIs; `src/flask/helpers.py:12-15`, `src/flask/cli.py:19-21`, `src/flask/testing.py:11-15` also import it; `docs/installation.rst:16` says Werkzeug is installed automatically with Flask. | `src/flask/app.py`, `src/flask/helpers.py`, `src/flask/cli.py`, `src/flask/testing.py`, `docs/installation.rst` | high | both |
| Jinja2 | `jinja2` | runtime | `src/flask/templating.py:5-8` imports `jinja2` objects; `src/flask/sansio/scaffold.py:11-12` imports `BaseLoader` and `FileSystemLoader`; `docs/installation.rst:18` says Jinja is installed automatically. | `src/flask/templating.py`, `src/flask/sansio/scaffold.py`, `docs/installation.rst` | high | both |
| MarkupSafe | `markupsafe` | runtime | `src/flask/json/tag.py:52` imports `Markup`; `docs/installation.rst:20` lists MarkupSafe as an installed dependency; tests import it directly in `tests/test_basic.py:14`, `tests/test_json_tag.py:6`, `tests/test_templating.py:6`. | `src/flask/json/tag.py`, `docs/installation.rst`, `tests/test_basic.py`, `tests/test_json_tag.py`, `tests/test_templating.py` | high | both |
| ItsDangerous | `itsdangerous` | runtime | `src/flask/sessions.py:10-11` imports `BadSignature` and `URLSafeTimedSerializer`; `docs/installation.rst:22` lists ItsDangerous as an automatic dependency; `CHANGES.rst:73,183,575` records explicit version requirements. | `src/flask/sessions.py`, `docs/installation.rst`, `CHANGES.rst` | high | both |
| Click | `click` | runtime | `src/flask/app.py:16` imports `click`; `src/flask/cli.py:17-18` is heavily built around `click`; `src/flask/testing.py:12-13` imports `click.testing`; `docs/installation.rst:24` lists Click as automatic dependency. | `src/flask/app.py`, `src/flask/cli.py`, `src/flask/testing.py`, `docs/installation.rst` | high | both |
| Blinker | `blinker` | runtime | `src/flask/signals.py:3` imports `Namespace` from `blinker`; `docs/installation.rst:26` lists Blinker; `CHANGES.rst:209` says `blinker>=1.6.2` is a required dependency. | `src/flask/signals.py`, `docs/installation.rst`, `CHANGES.rst` | high | both |

### Optional runtime / extras / integration dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| python-dotenv | `dotenv` | optional runtime | `src/flask/cli.py:733-755` conditionally imports and uses `dotenv`; `src/flask/cli.py:706` says behavior is a no-op if `python-dotenv` is not installed; `docs/installation.rst:42` lists `python-dotenv`; tests cover it in `tests/test_cli.py:522-578`. | `src/flask/cli.py`, `docs/installation.rst`, `tests/test_cli.py`, `docs/cli.rst` | high | both |
| watchdog | `watchdog` | optional runtime | `docs/installation.rst:44` lists `Watchdog` as an optional dependency for a faster reloader. No direct import was found in this checkout. | `docs/installation.rst` | medium | declared |
| asgiref | `asgiref` | optional runtime / `async` extra | `src/flask/app.py:1094-1100` conditionally imports `asgiref.sync.async_to_sync`; `docs/async-await.rst:10` says async views require the `async` extra (`pip install flask[async]`); `docs/async-await.rst:60` references `asgiref WsgiToAsgi`; `tests/test_async.py:11` uses `pytest.importorskip("asgiref")`. | `src/flask/app.py`, `docs/async-await.rst`, `docs/deploying/asgi.rst`, `tests/test_async.py` | high | both |
| greenlet | `greenlet` | optional runtime / gevent support | `tests/test_reqctx.py:11-13` conditionally imports `greenlet`; `tests/test_reqctx.py:148` skips when not installed; `docs/installation.rst:51,55` says `greenlet>=1.0` is required for gevent usage; `docs/gevent.rst:58` repeats that requirement. | `tests/test_reqctx.py`, `docs/installation.rst`, `docs/gevent.rst`, `docs/deploying/gevent.rst` | high | both |
| gevent | `gevent` | optional runtime / gevent integration | `docs/gevent.rst:22-125` is dedicated to gevent usage; `docs/deploying/gevent.rst:27-47` instructs installing and running `gevent`; `src/flask/ctx.py:177,187` contains example code importing and spawning via `gevent`. | `docs/gevent.rst`, `docs/deploying/gevent.rst`, `src/flask/ctx.py` | medium | both |

### Test / development dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| pytest | `pytest`, `_pytest` | test | Widespread direct test imports such as `tests/conftest.py:4`, `tests/test_cli.py:13`, `tests/test_basic.py:12`; docs explicitly instruct `pip install pytest` in `docs/testing.rst:8-12` and `docs/tutorial/tests.rst:31`; examples use it too. | `tests/`, `docs/testing.rst`, `docs/tutorial/tests.rst`, `examples/javascript/tests/`, `examples/tutorial/tests/` | high | both |
| coverage | `coverage` CLI / config | test / example-test | `docs/tutorial/tests.rst:26-34` says to use `pytest` and `coverage`; `docs/tutorial/tests.rst:528-539` shows `coverage run/report`; `examples/tutorial/README.rst:64-68` and `examples/javascript/README.rst:47-48` run coverage. | `docs/tutorial/tests.rst`, `examples/tutorial/README.rst`, `examples/javascript/README.rst` | medium | both |
| tox | `tox` CLI | development / test orchestration | `.github/workflows/tests.yaml:42-44` runs `tox run` for the `dev` group; `.github/workflows/tests.yaml:63` runs `tox run -e typing`; matrix entries define tox env names (`pypy3.11`, `tests-min`, `tests-dev`). | `.github/workflows/tests.yaml` | high | declared |

### Typing dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| mypy | `mypy` CLI | typing | `.github/workflows/tests.yaml:45,58-63` defines a `typing` job, caches `.mypy_cache`, and runs a typing tox environment; `CHANGES.rst:130,540` mentions mypy strict-mode/type-checking work. | `.github/workflows/tests.yaml`, `CHANGES.rst` | high | declared |
| typing_extensions | `typing_extensions` | typing | Imported under `if t.TYPE_CHECKING` in `src/flask/config.py:12`, `src/flask/ctx.py:18`, and `src/flask/sessions.py:17`; this strongly suggests a type-checking-only dependency. | `src/flask/config.py`, `src/flask/ctx.py`, `src/flask/sessions.py` | medium | inferred |

### Documentation build dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| Sphinx | `sphinx`, `sphinx.ext.*`, `sphinx-build` | docs | `docs/conf.py:16-18` enables `sphinx.ext.autodoc`, `extlinks`, and `intersphinx`; `.readthedocs.yaml:10` runs `sphinx-build`; `docs/Makefile:7` and `docs/make.bat:8` reference `sphinx-build`. | `docs/conf.py`, `.readthedocs.yaml`, `docs/Makefile`, `docs/make.bat` | high | both |
| pallets-sphinx-themes | `pallets_sphinx_themes` | docs | `docs/conf.py:2-3` imports `get_version` and `ProjectLink`; `docs/conf.py:21` enables the extension. | `docs/conf.py` | high | both |
| sphinxcontrib-log-cabinet | `sphinxcontrib.log_cabinet` | docs | `docs/conf.py:19` enables `sphinxcontrib.log_cabinet`. | `docs/conf.py` | high | declared |
| sphinx-tabs | `sphinx_tabs.tabs` | docs | `docs/conf.py:20` enables `sphinx_tabs.tabs`. | `docs/conf.py` | high | declared |
| packaging | `packaging.version` | docs | `docs/conf.py:1` imports `packaging.version`; `docs/conf.py:83` calls `packaging.version.parse(release)`. | `docs/conf.py` | high | inferred |
| docutils | `docutils` | docs | `docs/conf.py:91-92` imports `docutils.nodes.reference` and `docutils.parsers.rst.roles.set_classes`. | `docs/conf.py` | high | inferred |

### Pre-commit / lint / repo-maintenance dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| pre-commit | `pre-commit` CLI | pre-commit / development | `.github/workflows/pre-commit.yaml:29` runs `pre-commit run`; `.devcontainer/on-create-command.sh:7` runs `pre-commit install --install-hooks`. | `.github/workflows/pre-commit.yaml`, `.devcontainer/on-create-command.sh` | high | declared |
| ruff | `ruff` | lint / pre-commit | `.pre-commit-config.yaml:2` uses `astral-sh/ruff-pre-commit`; hooks `ruff-check` and `ruff-format` are enabled at `.pre-commit-config.yaml:5-6`. | `.pre-commit-config.yaml` | high | declared |
| codespell | `codespell` | lint / pre-commit | `.pre-commit-config.yaml:11` uses `codespell-project/codespell`; hook `codespell` is enabled at line 14. | `.pre-commit-config.yaml` | high | declared |
| pre-commit-hooks | `pre_commit_hooks` / hook repo | pre-commit / maintenance | `.pre-commit-config.yaml:16` uses `pre-commit/pre-commit-hooks` with hooks such as `check-merge-conflict`, `debug-statements`, `fix-byte-order-marker`, `trailing-whitespace`, `end-of-file-fixer`. | `.pre-commit-config.yaml` | high | declared |

### Build / packaging dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| flit_core | `flit_core.buildapi` | build | `CHANGES.rst:154` says Flask uses `flit_core` instead of `setuptools` as build backend; docs show `requires = ["flit_core<4"]` and `build-backend = "flit_core.buildapi"` in `docs/tutorial/install.rst:44-45` and `docs/patterns/packages.rst:57-58`. | `CHANGES.rst`, `docs/tutorial/install.rst`, `docs/patterns/packages.rst` | medium | declared |

### Example-specific dependencies

| Package | Import / module name | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| Celery | `celery` | example-specific runtime / integration example | `examples/celery/src/task_app/__init__.py:1-2` imports `Celery` and `Task`; `examples/celery/src/task_app/tasks.py:3-4` imports `shared_task` and `Task`; `examples/celery/src/task_app/views.py:1` imports `celery.result.AsyncResult`; `examples/celery/README.md:14-15` runs `pip install -r requirements.txt` and `celery -A make_celery worker`; `docs/patterns/celery.rst:29` instructs `pip install celery`. | `examples/celery/src/task_app/__init__.py`, `examples/celery/src/task_app/tasks.py`, `examples/celery/src/task_app/views.py`, `examples/celery/README.md`, `docs/patterns/celery.rst` | high | both |

## Notable exclusions

The repository docs mention many third-party projects for deployment, extensions, comparisons, or tutorials (for example `gunicorn`, `waitress`, `mod_wsgi`, `uwsgi`, `sentry-sdk`, `Quart`, `SQLAlchemy`, `WTForms`, `flask-mongoengine`). These were **not** counted as repository dependencies because the evidence here is documentation/reference material rather than repository usage or dependency declaration for this codebase.

## Final summary

- **Total detected unique third-party Python dependencies:** 28

### Counts by category / grouping

> Counts below are by primary grouping in this report.

- runtime: 6
- optional runtime / extras / integration: 5
- test / development: 3
- typing: 2
- docs: 6
- pre-commit / lint / maintenance: 4
- build: 1
- example-specific: 1

### Dependencies with ambiguous package-to-import mapping

These are likely correct, but the package name differs from the import/module spelling or the repo only shows the module/config name:

- **Jinja2** ↔ docs often say **Jinja**; import/module is `jinja2`
- **python-dotenv** ↔ import/module is `dotenv`
- **pallets-sphinx-themes** ↔ import/module is `pallets_sphinx_themes`
- **sphinx-tabs** ↔ import/module is `sphinx_tabs.tabs`
- **sphinxcontrib-log-cabinet** ↔ import/module is `sphinxcontrib.log_cabinet`
- **pre-commit-hooks** ↔ detected from the pre-commit hook repository name, not a normal Python import
- **typing_extensions** ↔ imported only under `TYPE_CHECKING`, so it appears to be type-checking-only rather than runtime

## High-level conclusion

Even without the normal packaging metadata files in this checkout, the repository clearly depends on a stable core runtime set (`Werkzeug`, `Jinja2`, `MarkupSafe`, `ItsDangerous`, `Click`, `Blinker`), a set of optional integrations (`python-dotenv`, `asgiref`, `watchdog`, `greenlet`, `gevent`), and substantial non-runtime tooling for tests, typing, docs, linting, build, and examples.