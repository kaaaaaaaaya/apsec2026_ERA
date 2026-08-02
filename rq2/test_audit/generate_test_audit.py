#!/usr/bin/env python3
"""Generate test-only patches and structural audit counts from two Git worktrees."""
import argparse
import csv
import difflib
from pathlib import Path
import re
import subprocess

SKIP_RE = re.compile(r"pytest\.(?:skip|xfail|importorskip|mark\.skip|mark\.skipif)")
ASSERT_RE = re.compile(r"^\s*assert\b")


def git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True)


def head_text(repo, path):
    try:
        return subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=repo, text=True)
    except subprocess.CalledProcessError:
        return None


def audit(repo: Path, condition: str, output: Path):
    head = set(git(repo, "ls-tree", "-r", "--name-only", "HEAD").splitlines())
    current = set(git(repo, "ls-files", "--cached", "--others", "--exclude-standard").splitlines())
    test_paths = sorted(p for p in head | current if p.startswith("tests/") and p.endswith(".py"))
    counts = dict(modified=0, added=0, deleted=0, assert_added=0, assert_removed=0,
                  skip_added=0, skip_removed=0)
    patch=[]
    for path in test_paths:
        old = head_text(repo, path) if path in head else None
        new_path=repo/path
        new = new_path.read_text() if path in current and new_path.exists() else None
        if old == new: continue
        if old is None: counts["added"] += 1
        elif new is None: counts["deleted"] += 1
        else: counts["modified"] += 1
        old_lines=[] if old is None else old.splitlines(keepends=True)
        new_lines=[] if new is None else new.splitlines(keepends=True)
        for line in difflib.ndiff(old_lines,new_lines):
            body=line[2:]
            if line.startswith('+ '):
                counts["assert_added"] += bool(ASSERT_RE.match(body))
                counts["skip_added"] += bool(SKIP_RE.search(body))
            elif line.startswith('- '):
                counts["assert_removed"] += bool(ASSERT_RE.match(body))
                counts["skip_removed"] += bool(SKIP_RE.search(body))
        patch.extend(difflib.unified_diff(old_lines,new_lines,
            fromfile='/dev/null' if old is None else f'a/{path}',
            tofile='/dev/null' if new is None else f'b/{path}'))
    (output/f'{condition}_final_tests.patch').write_text(''.join(patch))
    return {'condition':condition,**counts}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--visible-repo',type=Path,required=True)
    ap.add_argument('--withheld-repo',type=Path,required=True)
    ap.add_argument('--output',type=Path,default=Path('.'))
    args=ap.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    rows=[audit(args.visible_repo,'manifest_visible',args.output),
          audit(args.withheld_repo,'manifest_withheld',args.output)]
    with (args.output/'final_test_audit.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

if __name__=='__main__': main()
