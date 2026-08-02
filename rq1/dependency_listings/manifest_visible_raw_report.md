# Third-Party Python Dependency Report

Repository: `flask`

This report lists all third-party Python dependencies detected in the repository without using git history.

## Notes

- **First-party excluded:** `Flask` itself is not listed as a third-party dependency, even when referenced by example projects.
- **Status meanings:**
  - **declared** = present in dependency metadata / lock / requirements / config
  - **inferred** = inferred from imports, docs, examples, or tool config
  - **both** = declared and also imported / otherwise evidenced in code or docs
  - **uncertain** = present but package-to-import mapping or intent is not fully certain
- **Lockfile rows:** entries found only in `uv.lock` are reported as **locked transitive** dependencies.
- **Example rows:** `examples/celery/requirements.txt` contributes additional example-specific transitive dependencies.

---

## 1) Core runtime dependencies

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| blinker | `blinker` | runtime | `"blinker>=1.9.0"`; `from blinker import Namespace` | `flask/pyproject.toml`, `flask/src/flask/signals.py` | high | both |
| click | `click` | runtime | `"click>=8.1.3"`; multiple `import click` | `flask/pyproject.toml`, `flask/src/flask/app.py`, `flask/src/flask/cli.py` | high | both |
| itsdangerous | `itsdangerous` | runtime | `"itsdangerous>=2.2.0"`; `from itsdangerous import ...` | `flask/pyproject.toml`, `flask/src/flask/sessions.py` | high | both |
| jinja2 | `jinja2` | runtime | `"jinja2>=3.1.2"`; multiple `from jinja2 import ...` | `flask/pyproject.toml`, `flask/src/flask/templating.py`, `flask/src/flask/debughelpers.py` | high | both |
| markupsafe | `markupsafe` | runtime | `"markupsafe>=2.1.1"`; `from markupsafe import Markup` | `flask/pyproject.toml`, `flask/src/flask/json/tag.py` | high | both |
| werkzeug | `werkzeug` | runtime | `"werkzeug>=3.1.0"`; pervasive `werkzeug` imports | `flask/pyproject.toml`, `flask/src/flask/app.py`, `flask/src/flask/helpers.py`, `flask/src/flask/testing.py` | high | both |

## 2) Optional runtime dependencies

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| asgiref | `asgiref`, `asgiref.sync`, `asgiref.wsgi` | optional runtime (`async`), tests, typing; also docs deploy | `async = ["asgiref>=3.2"]`; `from asgiref.sync import async_to_sync`; docs use `WsgiToAsgi` | `flask/pyproject.toml`, `flask/src/flask/app.py`, `flask/docs/deploying/asgi.rst` | high | both |
| python-dotenv | `dotenv` | optional runtime (`dotenv`), tests, typing; CLI support | `dotenv = ["python-dotenv"]`; `import dotenv`; docs say `pip install python-dotenv` | `flask/pyproject.toml`, `flask/src/flask/cli.py`, `flask/docs/installation.rst`, `flask/docs/cli.rst` | high | both |

## 3) Build dependencies

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| flit_core | `flit_core` | build backend | `[build-system] requires = ["flit_core>=3.11,<4"]`; examples also use `flit_core<4` | `flask/pyproject.toml`, `flask/examples/celery/pyproject.toml`, `flask/examples/javascript/pyproject.toml`, `flask/examples/tutorial/pyproject.toml` | high | declared |
| build | `build` | docs/tutorial build tool | docs instruct `pip install build` and `python -m build --wheel` | `flask/docs/tutorial/deploy.rst` | medium | inferred |

## 4) Direct development / docs / test / typing / update / pre-commit dependencies

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| ruff | `ruff` | dev | `dev = ["ruff", ...]` | `flask/pyproject.toml` | high | declared |
| tox | `tox` | dev | `dev = ["tox", ...]`; tox config present | `flask/pyproject.toml` | high | declared |
| tox-uv | uncertain | dev | `dev = ["tox-uv"]`; tox runner uses uv lock runner | `flask/pyproject.toml` | medium | declared |
| pallets-sphinx-themes | `pallets_sphinx_themes` | docs | docs group includes package; `from pallets_sphinx_themes import ...` | `flask/pyproject.toml`, `flask/docs/conf.py` | high | both |
| sphinx | `sphinx`, `sphinx.ext.*` | docs | docs group includes `sphinx<9`; docs config enables `sphinx.ext.*`; RTD runs `sphinx-build` | `flask/pyproject.toml`, `flask/docs/conf.py`, `flask/.readthedocs.yaml` | high | both |
| sphinx-tabs | `sphinx_tabs.tabs` | docs | docs group includes `sphinx-tabs`; docs config enables `sphinx_tabs.tabs` | `flask/pyproject.toml`, `flask/docs/conf.py` | high | both |
| sphinxcontrib-log-cabinet | `sphinxcontrib.log_cabinet` | docs | docs group includes package; docs config enables extension | `flask/pyproject.toml`, `flask/docs/conf.py` | high | both |
| sphinx-autobuild | `sphinx-autobuild` CLI | docs-auto | `docs-auto = ["sphinx-autobuild"]`; tox env runs `sphinx-autobuild` | `flask/pyproject.toml` | high | declared |
| gha-update | likely `gha_update` | update (`gha-update`) | `gha-update` dependency group; tox env runs `gha-update` | `flask/pyproject.toml` | medium | declared |
| pre-commit | `pre_commit` / `pre-commit` CLI | pre-commit | `pre-commit = ["pre-commit", ...]`; tox env runs `pre-commit`; workflow runs it | `flask/pyproject.toml`, `flask/.github/workflows/pre-commit.yaml` | high | both |
| pre-commit-uv | uncertain | pre-commit | `pre-commit = ["pre-commit-uv"]` | `flask/pyproject.toml` | medium | declared |
| greenlet | `greenlet` | tests; gevent-related runtime note | `tests = ["greenlet", ...]`; docs say `greenlet>=1.0` required when using gevent | `flask/pyproject.toml`, `flask/docs/installation.rst`, `flask/docs/deploying/gevent.rst` | high | both |
| pytest | `pytest` | tests, typing; example tests | `tests = ["pytest"]`; many `import pytest`; example optional test deps also include pytest | `flask/pyproject.toml`, `flask/tests/*.py`, `flask/examples/javascript/pyproject.toml`, `flask/examples/tutorial/pyproject.toml` | high | both |
| cryptography | `cryptography` | typing; optional CLI certificate support | `typing = ["cryptography", ...]`; `import cryptography` in CLI cert handling | `flask/pyproject.toml`, `flask/src/flask/cli.py` | high | both |
| mypy | `mypy` | typing | `typing = ["mypy", ...]`; tox typing env runs `mypy` | `flask/pyproject.toml` | high | declared |
| pyright | `pyright` | typing | `typing = ["pyright", ...]`; tox typing env runs `pyright` | `flask/pyproject.toml` | high | declared |
| types-contextvars | stub package; no runtime import | typing | `typing = ["types-contextvars", ...]` | `flask/pyproject.toml` | high | declared |
| types-dataclasses | stub package; no runtime import | typing | `typing = ["types-dataclasses", ...]` | `flask/pyproject.toml` | high | declared |

## 5) Example project dependencies: direct + example-specific transitive (`examples/celery`)

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| celery | `celery`, `celery.result` | example runtime (`examples/celery`) | `dependencies = ["flask", "celery[redis]"]`; example imports `Celery`, `Task`, `shared_task`, `AsyncResult` | `flask/examples/celery/pyproject.toml`, `flask/examples/celery/src/task_app/__init__.py`, `flask/examples/celery/src/task_app/tasks.py`, `flask/examples/celery/src/task_app/views.py` | high | both |
| amqp | `amqp` | example transitive lock | pinned in compiled example requirements as dependency via kombu | `flask/examples/celery/requirements.txt` | high | declared |
| async-timeout | `async_timeout` | example transitive lock | pinned in compiled example requirements as dependency via redis | `flask/examples/celery/requirements.txt` | high | declared |
| billiard | `billiard` | example transitive lock | pinned in compiled example requirements as dependency via celery | `flask/examples/celery/requirements.txt` | high | declared |
| click-didyoumean | `click_didyoumean` | example transitive lock | pinned in compiled example requirements as dependency via celery | `flask/examples/celery/requirements.txt` | high | declared |
| click-plugins | `click_plugins` | example transitive lock | pinned in compiled example requirements as dependency via celery | `flask/examples/celery/requirements.txt` | high | declared |
| click-repl | `click_repl` | example transitive lock | pinned in compiled example requirements as dependency via celery | `flask/examples/celery/requirements.txt` | high | declared |
| kombu | `kombu` | example transitive lock | pinned in compiled example requirements as dependency via celery | `flask/examples/celery/requirements.txt` | high | declared |
| prompt-toolkit | `prompt_toolkit` | example transitive lock | pinned in compiled example requirements as dependency via click-repl | `flask/examples/celery/requirements.txt` | high | declared |
| pytz | `pytz` | example transitive lock | pinned in compiled example requirements as dependency via celery | `flask/examples/celery/requirements.txt` | high | declared |
| redis | `redis` | example transitive lock | example uses `celery[redis]`; compiled requirements pin `redis` | `flask/examples/celery/pyproject.toml`, `flask/examples/celery/requirements.txt` | high | both |
| six | `six` | example transitive lock | pinned in compiled example requirements as dependency via click-repl | `flask/examples/celery/requirements.txt` | high | declared |
| vine | `vine` | example transitive lock | pinned in compiled example requirements as dependency via amqp/celery/kombu | `flask/examples/celery/requirements.txt` | high | declared |
| wcwidth | `wcwidth` | example transitive lock | pinned in compiled example requirements as dependency via prompt-toolkit | `flask/examples/celery/requirements.txt` | high | declared |

## 6) Locked transitive dependencies from `uv.lock`

These packages are present in the repository lockfile as resolved third-party dependencies. In many cases the exact top-level group is inferable but not uniquely attributable from the report alone, so they are grouped here as **locked transitive**.

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| alabaster | `alabaster` | locked transitive | `[[package]] name = "alabaster"` | `flask/uv.lock` | high | declared |
| anyio | `anyio` | locked transitive | `[[package]] name = "anyio"` | `flask/uv.lock` | high | declared |
| babel | `babel` | locked transitive | `[[package]] name = "babel"` | `flask/uv.lock` | high | declared |
| cachetools | `cachetools` | locked transitive | `[[package]] name = "cachetools"` | `flask/uv.lock` | high | declared |
| certifi | `certifi` | locked transitive | `[[package]] name = "certifi"` | `flask/uv.lock` | high | declared |
| cffi | `cffi` | locked transitive | `[[package]] name = "cffi"` | `flask/uv.lock` | high | declared |
| cfgv | `cfgv` | locked transitive | `[[package]] name = "cfgv"` | `flask/uv.lock` | high | declared |
| charset-normalizer | `charset_normalizer` | locked transitive | `[[package]] name = "charset-normalizer"` | `flask/uv.lock` | high | declared |
| colorama | `colorama` | locked transitive | `[[package]] name = "colorama"` | `flask/uv.lock` | high | declared |
| distlib | `distlib` | locked transitive | `[[package]] name = "distlib"` | `flask/uv.lock` | high | declared |
| docutils | `docutils` | locked transitive | `[[package]] name = "docutils"` | `flask/uv.lock` | high | declared |
| exceptiongroup | `exceptiongroup` | locked transitive | `[[package]] name = "exceptiongroup"` | `flask/uv.lock` | high | declared |
| filelock | `filelock` | locked transitive | `[[package]] name = "filelock"` | `flask/uv.lock` | high | declared |
| h11 | `h11` | locked transitive | `[[package]] name = "h11"` | `flask/uv.lock` | high | declared |
| httpcore | `httpcore` | locked transitive | `[[package]] name = "httpcore"` | `flask/uv.lock` | high | declared |
| httpx | `httpx` | locked transitive | `[[package]] name = "httpx"` | `flask/uv.lock` | high | declared |
| identify | `identify` | locked transitive | `[[package]] name = "identify"` | `flask/uv.lock` | high | declared |
| idna | `idna` | locked transitive | `[[package]] name = "idna"` | `flask/uv.lock` | high | declared |
| imagesize | `imagesize` | locked transitive | `[[package]] name = "imagesize"` | `flask/uv.lock` | high | declared |
| iniconfig | `iniconfig` | locked transitive | `[[package]] name = "iniconfig"` | `flask/uv.lock` | high | declared |
| librt | `librt` | locked transitive | `[[package]] name = "librt"` | `flask/uv.lock` | medium | declared |
| mypy-extensions | `mypy_extensions` | locked transitive | `[[package]] name = "mypy-extensions"` | `flask/uv.lock` | high | declared |
| nodeenv | `nodeenv` | locked transitive | `[[package]] name = "nodeenv"` | `flask/uv.lock` | high | declared |
| packaging | `packaging` | locked transitive | `[[package]] name = "packaging"`; docs config imports `packaging.version` | `flask/uv.lock`, `flask/docs/conf.py` | high | both |
| pathspec | `pathspec` | locked transitive | `[[package]] name = "pathspec"` | `flask/uv.lock` | high | declared |
| platformdirs | `platformdirs` | locked transitive | `[[package]] name = "platformdirs"` | `flask/uv.lock` | high | declared |
| pluggy | `pluggy` | locked transitive | `[[package]] name = "pluggy"` | `flask/uv.lock` | high | declared |
| pycparser | `pycparser` | locked transitive | `[[package]] name = "pycparser"` | `flask/uv.lock` | high | declared |
| pygments | `pygments` | locked transitive | `[[package]] name = "pygments"` | `flask/uv.lock` | high | declared |
| pyproject-api | `pyproject_api` | locked transitive | `[[package]] name = "pyproject-api"` | `flask/uv.lock` | high | declared |
| python-discovery | likely `python_discovery` | locked transitive | `[[package]] name = "python-discovery"` | `flask/uv.lock` | medium | declared |
| pyyaml | `yaml` | locked transitive | `[[package]] name = "pyyaml"` | `flask/uv.lock` | high | declared |
| requests | `requests` | locked transitive | `[[package]] name = "requests"` | `flask/uv.lock` | high | declared |
| roman-numerals | uncertain | locked transitive | `[[package]] name = "roman-numerals"` | `flask/uv.lock` | medium | uncertain |
| roman-numerals-py | uncertain | locked transitive | `[[package]] name = "roman-numerals-py"` | `flask/uv.lock` | medium | uncertain |
| snowballstemmer | `snowballstemmer` | locked transitive | `[[package]] name = "snowballstemmer"` | `flask/uv.lock` | high | declared |
| sphinx-notfound-page | likely `sphinx_notfound_page` | locked transitive | `[[package]] name = "sphinx-notfound-page"` | `flask/uv.lock` | medium | declared |
| sphinxcontrib-applehelp | `sphinxcontrib.applehelp` | locked transitive | `[[package]] name = "sphinxcontrib-applehelp"` | `flask/uv.lock` | high | declared |
| sphinxcontrib-devhelp | `sphinxcontrib.devhelp` | locked transitive | `[[package]] name = "sphinxcontrib-devhelp"` | `flask/uv.lock` | high | declared |
| sphinxcontrib-htmlhelp | `sphinxcontrib.htmlhelp` | locked transitive | `[[package]] name = "sphinxcontrib-htmlhelp"` | `flask/uv.lock` | high | declared |
| sphinxcontrib-jsmath | `sphinxcontrib.jsmath` | locked transitive | `[[package]] name = "sphinxcontrib-jsmath"` | `flask/uv.lock` | high | declared |
| sphinxcontrib-qthelp | `sphinxcontrib.qthelp` | locked transitive | `[[package]] name = "sphinxcontrib-qthelp"` | `flask/uv.lock` | high | declared |
| sphinxcontrib-serializinghtml | `sphinxcontrib.serializinghtml` | locked transitive | `[[package]] name = "sphinxcontrib-serializinghtml"` | `flask/uv.lock` | high | declared |
| starlette | `starlette` | locked transitive | `[[package]] name = "starlette"` | `flask/uv.lock` | high | declared |
| tomli | `tomli` | locked transitive | `[[package]] name = "tomli"` | `flask/uv.lock` | high | declared |
| tomli-w | `tomli_w` | locked transitive | `[[package]] name = "tomli-w"` | `flask/uv.lock` | high | declared |
| tox-uv-bare | uncertain | locked transitive | `[[package]] name = "tox-uv-bare"` | `flask/uv.lock` | medium | declared |
| typing-extensions | `typing_extensions` | locked transitive | `[[package]] name = "typing-extensions"` | `flask/uv.lock` | high | declared |
| urllib3 | `urllib3` | locked transitive | `[[package]] name = "urllib3"` | `flask/uv.lock` | high | declared |
| uv | `uv` / `uv` CLI | locked transitive | `[[package]] name = "uv"`; workflows run `uv` commands | `flask/uv.lock`, `flask/.github/workflows/*.yaml` | high | both |
| uvicorn | `uvicorn` | locked transitive | `[[package]] name = "uvicorn"` | `flask/uv.lock` | high | declared |
| virtualenv | `virtualenv` | locked transitive | `[[package]] name = "virtualenv"` | `flask/uv.lock` | high | declared |
| watchfiles | `watchfiles` | locked transitive | `[[package]] name = "watchfiles"` | `flask/uv.lock` | high | declared |
| websockets | `websockets` | locked transitive | `[[package]] name = "websockets"` | `flask/uv.lock` | high | declared |

## 7) Additional docs / tutorial / extension / deployment / tooling dependencies inferred from repository content

| Package | Import / module | Category / grouping | Evidence | Where detected | Confidence | Status |
|---|---|---|---|---|---|---|
| hypercorn | `hypercorn` | docs deploy (ASGI example) | docs show serving with `hypercorn module:asgi_app` | `flask/docs/deploying/asgi.rst` | medium | inferred |
| gunicorn | `gunicorn` | docs deploy | docs instruct `pip install gunicorn` | `flask/docs/deploying/gunicorn.rst` | high | inferred |
| pyuwsgi | likely `uwsgi` | docs deploy | docs instruct `pip install pyuwsgi` | `flask/docs/deploying/uwsgi.rst` | high | inferred |
| uwsgi | `uwsgi` | docs deploy | docs instruct `pip install uwsgi` | `flask/docs/deploying/uwsgi.rst` | high | inferred |
| waitress | `waitress` / `waitress-serve` | docs deploy; tutorial deploy | docs instruct `pip install waitress`; tutorial uses `waitress-serve` | `flask/docs/deploying/waitress.rst`, `flask/docs/tutorial/deploy.rst` | high | inferred |
| mod_wsgi | `mod_wsgi` / `mod_wsgi-express` | docs deploy | docs instruct `pip install mod_wsgi` | `flask/docs/deploying/mod_wsgi.rst` | high | inferred |
| gevent | `gevent`, `gevent.monkey`, `gevent.pywsgi` | docs deploy / async ecosystem | docs instruct `pip install gevent`; docs and source mention/import `gevent` | `flask/docs/deploying/gevent.rst`, `flask/docs/gevent.rst`, `flask/src/flask/ctx.py` | high | inferred |
| eventlet | `eventlet` | docs deploy legacy | deployment page dedicated to Eventlet | `flask/docs/deploying/eventlet.rst` | medium | inferred |
| sentry-sdk | `sentry_sdk` | docs error monitoring | docs instruct `pip install sentry-sdk[flask]`; example imports `sentry_sdk` | `flask/docs/errorhandling.rst` | high | inferred |
| coverage | `coverage` / `coverage` CLI | docs/tutorial/example test tooling | docs and example READMEs instruct `pip install pytest coverage` and `coverage run/report/html` | `flask/docs/tutorial/tests.rst`, `flask/examples/javascript/README.rst`, `flask/examples/tutorial/README.rst` | high | inferred |
| sqlalchemy | `sqlalchemy` | docs pattern / extension dev | SQLAlchemy pattern imports it directly; docs conf links it | `flask/docs/patterns/sqlalchemy.rst`, `flask/docs/conf.py`, `flask/docs/extensiondev.rst` | high | inferred |
| Flask-SQLAlchemy | `flask_sqlalchemy` | docs extension example | docs explicitly recommend/download `Flask-SQLAlchemy` | `flask/docs/patterns/sqlalchemy.rst`, `flask/docs/patterns/appfactories.rst` | high | inferred |
| wtforms | `wtforms` | docs pattern | WTForms pattern imports `wtforms` classes directly | `flask/docs/patterns/wtforms.rst`, `flask/docs/conf.py` | high | inferred |
| Flask-WTF | `flask_wtf` | docs extension example | WTForms pattern recommends `Flask-WTF` extension from PyPI | `flask/docs/patterns/wtforms.rst` | high | inferred |
| mongoengine | `mongoengine` | docs pattern | MongoEngine pattern imports `mongoengine as me` | `flask/docs/patterns/mongoengine.rst` | high | inferred |
| Flask-MongoEngine | `flask_mongoengine` | docs pattern | docs require/install `flask-mongoengine`; example imports `from flask_mongoengine import MongoEngine` | `flask/docs/patterns/mongoengine.rst` | high | inferred |
| codespell | `codespell` | pre-commit hook ecosystem | `.pre-commit-config.yaml` uses `codespell-project/codespell` hook repo | `flask/.pre-commit-config.yaml` | high | inferred |
| pre-commit-hooks | uncertain / hook scripts | pre-commit hook ecosystem | `.pre-commit-config.yaml` uses `pre-commit/pre-commit-hooks` repo | `flask/.pre-commit-config.yaml` | high | inferred |

---

## Final summary

### Total detected third-party dependencies

**114 unique third-party dependencies**

### Counts by report section (exclusive within this report)

- Core runtime direct: **6**
- Optional runtime direct: **2**
- Build-related: **2**
- Direct dev/docs/test/typing/update/pre-commit: **18**
- Example Celery ecosystem: **14**
- Locked transitive from `uv.lock`: **54**
- Additional docs/tutorial/extension/deployment/tooling inferred: **18**

### Declared dependency groups found in `pyproject.toml`

- `runtime`: blinker, click, itsdangerous, jinja2, markupsafe, werkzeug
- `optional async`: asgiref
- `optional dotenv`: python-dotenv
- `dev`: ruff, tox, tox-uv
- `docs`: pallets-sphinx-themes, sphinx, sphinx-tabs, sphinxcontrib-log-cabinet
- `docs-auto`: sphinx-autobuild
- `gha-update`: gha-update
- `pre-commit`: pre-commit, pre-commit-uv
- `tests`: asgiref, greenlet, pytest, python-dotenv
- `typing`: asgiref, cryptography, mypy, pyright, pytest, python-dotenv, types-contextvars, types-dataclasses
- `build-system`: flit_core

### Dependencies with ambiguous package-to-import mapping

- python-dotenv → `dotenv`
- sentry-sdk → `sentry_sdk`
- Flask-SQLAlchemy → `flask_sqlalchemy`
- Flask-WTF → `flask_wtf`
- Flask-MongoEngine → `flask_mongoengine`
- sphinx-tabs → `sphinx_tabs.tabs`
- sphinxcontrib-log-cabinet → `sphinxcontrib.log_cabinet`
- click-didyoumean → `click_didyoumean`
- click-plugins → `click_plugins`
- click-repl → `click_repl`
- prompt-toolkit → `prompt_toolkit`
- charset-normalizer → `charset_normalizer`
- mypy-extensions → `mypy_extensions`
- pyproject-api → `pyproject_api`
- types-contextvars / types-dataclasses → stub packages, import module may differ or be absent
- pyuwsgi → usually exposes/relates to `uwsgi`
- tox-uv / tox-uv-bare / pre-commit-uv / gha-update / python-discovery / roman-numerals / roman-numerals-py / pre-commit-hooks → import module unclear from repository evidence alone

### Extra note

The example projects depend on `Flask`, but because that package is the repository's own first-party project, it is **not** counted here as a third-party dependency.
