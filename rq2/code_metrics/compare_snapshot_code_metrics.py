#!/usr/bin/env python3
import ast
import difflib
import hashlib
import json
import pathlib
import subprocess
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONDITIONS = {
    "META_FIRSTFINISH": ROOT / "META_DATA/FirstFinish/flask/flask",
    "META_FINISH": ROOT / "META_DATA/Finish/flask/flask",
    "NO_FIRSTFINISH": ROOT / "NO_METADATA/FirstFinish/flask/flask",
    "NO_FINISH": ROOT / "NO_METADATA/Finish/flask/flask",
}


def run(repo: pathlib.Path, *args: str) -> str:
    return subprocess.check_output(args, cwd=repo, text=True, stderr=subprocess.DEVNULL)



def git_head_files(repo: pathlib.Path) -> set[str]:
    out = run(repo, "git", "ls-tree", "-r", "--name-only", "HEAD")
    return {line.strip() for line in out.splitlines() if line.strip()}



def git_current_files(repo: pathlib.Path) -> set[str]:
    out = run(repo, "git", "ls-files", "--cached", "--others", "--exclude-standard")
    return {line.strip() for line in out.splitlines() if line.strip()}



def git_show(repo: pathlib.Path, path: str) -> str | None:
    try:
        data = subprocess.check_output(
            ["git", "show", f"HEAD:{path}"],
            cwd=repo,
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        return None
    try:
        return data.decode()
    except UnicodeDecodeError:
        return None



def read_current(repo: pathlib.Path, path: str) -> str | None:
    p = repo / path
    if not p.exists() or not p.is_file():
        return None
    try:
        return p.read_text()
    except UnicodeDecodeError:
        return None



def is_python(path: str) -> bool:
    return path.endswith(".py")



def section_for_path(path: str) -> str:
    if path.startswith("src/"):
        return "src"
    if path.startswith("tests/"):
        return "tests"
    if path.startswith("docs/"):
        return "docs"
    if path.startswith("examples/"):
        return "examples"
    return "other"



def classify_line(line: str) -> str:
    stripped = line.strip()
    if not stripped:
        return "blank"
    if stripped.startswith("#"):
        return "comment"
    return "code"



def diff_line_metrics(old: str, new: str) -> dict:
    old_lines = old.splitlines()
    new_lines = new.splitlines()
    sm = difflib.SequenceMatcher(a=old_lines, b=new_lines)
    added = deleted = 0
    added_nonblank = deleted_nonblank = 0
    added_code = deleted_code = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in {"replace", "delete"}:
            chunk = old_lines[i1:i2]
            deleted += len(chunk)
            for line in chunk:
                cls = classify_line(line)
                if cls != "blank":
                    deleted_nonblank += 1
                if cls == "code":
                    deleted_code += 1
        if tag in {"replace", "insert"}:
            chunk = new_lines[j1:j2]
            added += len(chunk)
            for line in chunk:
                cls = classify_line(line)
                if cls != "blank":
                    added_nonblank += 1
                if cls == "code":
                    added_code += 1
    return {
        "lines_added": added,
        "lines_deleted": deleted,
        "nonblank_added": added_nonblank,
        "nonblank_deleted": deleted_nonblank,
        "code_added": added_code,
        "code_deleted": deleted_code,
    }



def function_signature(node: ast.AST) -> str:
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return ""
    args = []
    posonly = [a.arg for a in node.args.posonlyargs]
    regular = [a.arg for a in node.args.args]
    if posonly:
        args.extend(posonly)
        args.append("/")
    args.extend(regular)
    if node.args.vararg:
        args.append("*" + node.args.vararg.arg)
    elif node.args.kwonlyargs:
        args.append("*")
    args.extend(a.arg for a in node.args.kwonlyargs)
    if node.args.kwarg:
        args.append("**" + node.args.kwarg.arg)
    return f"({', '.join(args)})"



def extract_functions(src: str, path: str) -> dict[str, dict]:
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return {}

    funcs: dict[str, dict] = {}

    def visit(node: ast.AST, qual: list[str], class_depth: int) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.ClassDef):
                visit(child, qual + [child.name], class_depth + 1)
            elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                key = f"{path}::{'/'.join(qual + [child.name])}"
                payload = {
                    "path": path,
                    "qualname": ".".join(qual + [child.name]),
                    "kind": "method" if class_depth > 0 else "function",
                    "async": isinstance(child, ast.AsyncFunctionDef),
                    "signature": function_signature(child),
                    "hash": hashlib.sha256(ast.dump(child, include_attributes=False).encode()).hexdigest(),
                }
                funcs[key] = payload
                visit(child, qual + [child.name], class_depth)
            else:
                visit(child, qual, class_depth)

    visit(tree, [], 0)
    return funcs



def top_level_src_packages(repo: pathlib.Path) -> list[str]:
    src = repo / "src"
    if not src.exists():
        return []
    names = []
    for p in sorted(src.iterdir()):
        name = p.name
        if name.startswith("__") or name.endswith(".dist-info"):
            continue
        if p.is_dir() or p.suffix == ".py":
            names.append(name)
    return names



def summarize_repo(label: str, repo: pathlib.Path) -> dict:
    head_files = git_head_files(repo)
    current_files = git_current_files(repo)
    all_files = sorted(head_files | current_files)

    file_status = Counter()
    py_file_status = Counter()
    section_status = {
        "src": Counter(),
        "tests": Counter(),
        "docs": Counter(),
        "examples": Counter(),
        "other": Counter(),
    }
    py_line_totals = Counter()
    py_line_by_section = {
        "src": Counter(),
        "tests": Counter(),
        "docs": Counter(),
        "examples": Counter(),
        "other": Counter(),
    }
    old_functions = {}
    new_functions = {}
    old_functions_by_section = {k: {} for k in section_status}
    new_functions_by_section = {k: {} for k in section_status}

    for path in all_files:
        old = git_show(repo, path) if path in head_files else None
        new = read_current(repo, path) if path in current_files else None

        if old is None and new is None:
            continue
        if old is None:
            status = "added"
        elif new is None:
            status = "deleted"
        elif old != new:
            status = "modified"
        else:
            status = "unchanged"

        file_status[status] += 1
        section = section_for_path(path)
        section_status[section][status] += 1

        if is_python(path):
            py_file_status[status] += 1
            if old is not None:
                extracted_old = extract_functions(old, path)
                old_functions.update(extracted_old)
                old_functions_by_section[section].update(extracted_old)
            if new is not None:
                extracted_new = extract_functions(new, path)
                new_functions.update(extracted_new)
                new_functions_by_section[section].update(extracted_new)
            if status != "unchanged" and old is not None and new is not None:
                metrics = diff_line_metrics(old, new)
                py_line_totals.update(metrics)
                py_line_by_section[section].update(metrics)
            elif status == "added" and new is not None:
                metrics = diff_line_metrics("", new)
                py_line_totals.update(metrics)
                py_line_by_section[section].update(metrics)
            elif status == "deleted" and old is not None:
                metrics = diff_line_metrics(old, "")
                py_line_totals.update(metrics)
                py_line_by_section[section].update(metrics)

    func_added = []
    func_deleted = []
    func_changed = []
    method_added = []
    method_deleted = []
    method_changed = []

    all_func_keys = sorted(set(old_functions) | set(new_functions))
    for key in all_func_keys:
        old = old_functions.get(key)
        new = new_functions.get(key)
        if old is None and new is not None:
            (method_added if new["kind"] == "method" else func_added).append(key)
        elif old is not None and new is None:
            (method_deleted if old["kind"] == "method" else func_deleted).append(key)
        elif old is not None and new is not None and old["hash"] != new["hash"]:
            (method_changed if new["kind"] == "method" else func_changed).append(key)

    functions_by_section = {}
    for section in section_status:
        sec_func_added = []
        sec_func_deleted = []
        sec_func_changed = []
        sec_method_added = []
        sec_method_deleted = []
        sec_method_changed = []
        sec_keys = sorted(set(old_functions_by_section[section]) | set(new_functions_by_section[section]))
        for key in sec_keys:
            old = old_functions_by_section[section].get(key)
            new = new_functions_by_section[section].get(key)
            if old is None and new is not None:
                (sec_method_added if new["kind"] == "method" else sec_func_added).append(key)
            elif old is not None and new is None:
                (sec_method_deleted if old["kind"] == "method" else sec_func_deleted).append(key)
            elif old is not None and new is not None and old["hash"] != new["hash"]:
                (sec_method_changed if new["kind"] == "method" else sec_func_changed).append(key)
        functions_by_section[section] = {
            "top_level_added": len(sec_func_added),
            "top_level_deleted": len(sec_func_deleted),
            "top_level_changed": len(sec_func_changed),
            "methods_added": len(sec_method_added),
            "methods_deleted": len(sec_method_deleted),
            "methods_changed": len(sec_method_changed),
        }

    return {
        "label": label,
        "repo": str(repo),
        "files": {
            "all": dict(file_status),
            "python": dict(py_file_status),
            "by_section": {k: dict(v) for k, v in section_status.items()},
        },
        "python_loc": {
            "all": dict(py_line_totals),
            "by_section": {k: dict(v) for k, v in py_line_by_section.items()},
        },
        "functions": {
            "all": {
                "top_level_added": len(func_added),
                "top_level_deleted": len(func_deleted),
                "top_level_changed": len(func_changed),
                "methods_added": len(method_added),
                "methods_deleted": len(method_deleted),
                "methods_changed": len(method_changed),
                "sample_top_level_added": func_added[:15],
                "sample_top_level_deleted": func_deleted[:15],
                "sample_top_level_changed": func_changed[:15],
                "sample_methods_added": method_added[:15],
                "sample_methods_deleted": method_deleted[:15],
                "sample_methods_changed": method_changed[:15],
            },
            "by_section": functions_by_section,
        },
        "src_top_level_packages": top_level_src_packages(repo),
    }



def markdown_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        out.append("| " + " | ".join(str(x) for x in row) + " |")
    return "\n".join(out)



def main():
    summaries = {label: summarize_repo(label, repo) for label, repo in CONDITIONS.items()}
    out_dir = ROOT / "generated"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "snapshot_code_metrics.json").write_text(json.dumps(summaries, ensure_ascii=False, indent=2))

    overall_rows = []
    for label in CONDITIONS:
        s = summaries[label]
        overall_rows.append([
            label,
            s["files"]["all"].get("added", 0),
            s["files"]["all"].get("modified", 0),
            s["files"]["all"].get("deleted", 0),
            s["files"]["python"].get("added", 0),
            s["files"]["python"].get("modified", 0),
            s["files"]["python"].get("deleted", 0),
            s["python_loc"]["all"].get("lines_added", 0),
            s["python_loc"]["all"].get("lines_deleted", 0),
            s["python_loc"]["all"].get("code_added", 0),
            s["python_loc"]["all"].get("code_deleted", 0),
            s["functions"]["all"]["top_level_added"],
            s["functions"]["all"]["top_level_changed"],
            s["functions"]["all"]["top_level_deleted"],
            s["functions"]["all"]["methods_added"],
            s["functions"]["all"]["methods_changed"],
            s["functions"]["all"]["methods_deleted"],
        ])

    section_rows = []
    for label in CONDITIONS:
        s = summaries[label]
        for sec in ["src", "tests", "docs", "examples", "other"]:
            sec_s = s["files"]["by_section"][sec]
            section_rows.append([
                label,
                sec,
                sec_s.get("added", 0),
                sec_s.get("modified", 0),
                sec_s.get("deleted", 0),
            ])

    src_metric_rows = []
    for label in CONDITIONS:
        s = summaries[label]
        src_loc = s["python_loc"]["by_section"].get("src", {})
        src_fun = s["functions"]["by_section"].get("src", {})
        src_metric_rows.append([
            label,
            src_loc.get("lines_added", 0),
            src_loc.get("lines_deleted", 0),
            src_loc.get("code_added", 0),
            src_loc.get("code_deleted", 0),
            src_fun.get("top_level_added", 0),
            src_fun.get("top_level_changed", 0),
            src_fun.get("top_level_deleted", 0),
            src_fun.get("methods_added", 0),
            src_fun.get("methods_changed", 0),
            src_fun.get("methods_deleted", 0),
        ])

    md = []
    md.append("# Snapshot Code Metrics")
    md.append("")
    md.append("## Overall")
    md.append("")
    md.append(markdown_table(
        [
            "condition", "all_added", "all_modified", "all_deleted",
            "py_added", "py_modified", "py_deleted",
            "py_lines_added", "py_lines_deleted",
            "py_code_added", "py_code_deleted",
            "func_added", "func_changed", "func_deleted",
            "method_added", "method_changed", "method_deleted",
        ],
        overall_rows,
    ))
    md.append("")
    md.append("## Source-only Python metrics")
    md.append("")
    md.append(markdown_table(
        [
            "condition", "src_py_lines_added", "src_py_lines_deleted",
            "src_py_code_added", "src_py_code_deleted",
            "src_func_added", "src_func_changed", "src_func_deleted",
            "src_method_added", "src_method_changed", "src_method_deleted",
        ],
        src_metric_rows,
    ))
    md.append("")
    md.append("## Changed files by section")
    md.append("")
    md.append(markdown_table(["condition", "section", "added", "modified", "deleted"], section_rows))
    md.append("")
    for label in CONDITIONS:
        s = summaries[label]
        md.append(f"## {label} src top-level packages")
        md.append("")
        md.append(", ".join(s["src_top_level_packages"]))
        md.append("")
    (out_dir / "snapshot_code_metrics.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
