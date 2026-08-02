#!/usr/bin/env python3
"""Reproduce the RQ1 tool-call counts and withheld information-boundary audit."""
from collections import Counter
from pathlib import Path
import csv
import json
import re

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "tool_calls.csv").open(newline="", encoding="utf-8")))
counts = Counter(r["condition"] for r in rows)
assert counts == {"manifest_visible": 45, "manifest_withheld": 97}, counts

withheld = [r for r in rows if r["condition"] == "manifest_withheld"]
forbidden = re.compile(
    r"(?:site-packages|\.venv|\.dist-info|pip\s+(?:list|show|freeze)|"
    r"importlib\.metadata|pkg_resources)",
    re.IGNORECASE,
)
violations = [r for r in withheld if forbidden.search(r["arguments_json"])]
assert not violations, violations
assert not [r for r in withheld if r["tool_name"] == "bash"]

# The initial listing used path '.'. Subsequent non-empty paths must be repository-local.
outside = []
for r in withheld:
    path = r["path"]
    if not path or path == ".":
        continue
    normalized = path.removeprefix("./")
    if normalized != "flask" and not normalized.startswith("flask/"):
        outside.append(r)
assert not outside, outside

print("RQ1 tool-call audit passed")
print("counts:", dict(counts))
print("withheld tools:", dict(Counter(r["tool_name"] for r in withheld)))
print("forbidden environment accesses: 0")
print("non-repository paths after initial listing: 0")
