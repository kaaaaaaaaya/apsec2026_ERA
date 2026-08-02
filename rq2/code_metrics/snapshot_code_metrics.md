# Snapshot Code Metrics

## Overall

| condition | all_added | all_modified | all_deleted | py_added | py_modified | py_deleted | py_lines_added | py_lines_deleted | py_code_added | py_code_deleted | func_added | func_changed | func_deleted | method_added | method_changed | method_deleted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| META_FIRSTFINISH | 30 | 23 | 2 | 19 | 7 | 0 | 1393 | 87 | 1031 | 72 | 46 | 7 | 2 | 51 | 2 | 0 |
| META_FINISH | 996 | 34 | 2 | 565 | 11 | 0 | 224464 | 130 | 174898 | 112 | 2187 | 15 | 3 | 9657 | 2 | 1 |
| NO_FIRSTFINISH | 14 | 32 | 6 | 14 | 8 | 0 | 958 | 156 | 664 | 129 | 42 | 5 | 4 | 65 | 3 | 0 |
| NO_FINISH | 577 | 32 | 6 | 557 | 8 | 0 | 222682 | 156 | 184810 | 129 | 1425 | 5 | 4 | 4324 | 3 | 0 |

## Source-only Python metrics

| condition | src_py_lines_added | src_py_lines_deleted | src_py_code_added | src_py_code_deleted | src_func_added | src_func_changed | src_func_deleted | src_method_added | src_method_changed | src_method_deleted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| META_FIRSTFINISH | 191 | 51 | 137 | 44 | 2 | 2 | 0 | 12 | 2 | 0 |
| META_FINISH | 222658 | 51 | 173503 | 44 | 2142 | 2 | 0 | 9601 | 2 | 0 |
| NO_FIRSTFINISH | 514 | 58 | 362 | 48 | 5 | 2 | 0 | 65 | 3 | 0 |
| NO_FINISH | 222156 | 58 | 184461 | 48 | 1378 | 2 | 0 | 4324 | 3 | 0 |

## Changed files by section

| condition | section | added | modified | deleted |
| --- | --- | --- | --- | --- |
| META_FIRSTFINISH | src | 0 | 3 | 0 |
| META_FIRSTFINISH | tests | 13 | 3 | 0 |
| META_FIRSTFINISH | docs | 13 | 8 | 0 |
| META_FIRSTFINISH | examples | 3 | 4 | 0 |
| META_FIRSTFINISH | other | 1 | 5 | 2 |
| META_FINISH | src | 962 | 3 | 0 |
| META_FINISH | tests | 16 | 3 | 0 |
| META_FINISH | docs | 13 | 11 | 0 |
| META_FINISH | examples | 4 | 11 | 0 |
| META_FINISH | other | 1 | 6 | 2 |
| NO_FIRSTFINISH | src | 1 | 5 | 0 |
| NO_FIRSTFINISH | tests | 11 | 2 | 0 |
| NO_FIRSTFINISH | docs | 0 | 19 | 0 |
| NO_FIRSTFINISH | examples | 0 | 0 | 4 |
| NO_FIRSTFINISH | other | 2 | 6 | 2 |
| NO_FINISH | src | 560 | 5 | 0 |
| NO_FINISH | tests | 15 | 2 | 0 |
| NO_FINISH | docs | 0 | 19 | 0 |
| NO_FINISH | examples | 0 | 0 | 4 |
| NO_FINISH | other | 2 | 6 | 2 |

## META_FIRSTFINISH src top-level packages

flask

## META_FINISH src top-level packages

_pytest, click, docutils, flask, iniconfig, itsdangerous, jinja2, markupsafe, packaging, pluggy, py.py, pytest, roman.py, sphinx, werkzeug

## NO_FIRSTFINISH src top-level packages

flask, markupsafe

## NO_FINISH src top-level packages

_pytest, click, flask, iniconfig, jinja2, markupsafe, packaging, pluggy, py.py, pygments, pytest, werkzeug