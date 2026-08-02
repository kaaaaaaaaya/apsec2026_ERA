#!/usr/bin/env python3
"""Check the final-validation facts reported in the paper."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
visible = HERE / "manifest_visible"
withheld = HERE / "manifest_withheld"

v_raw = (visible / "test_result.txt").read_text()
v_summary = (visible / "validation_summary.md").read_text().lower()
v_failure = (visible / "failure_log.txt").read_text()
v_commands = (visible / "commands.txt").read_text()
assert "1 failed, 362 passed" in v_raw
assert "test result: passed" in v_summary
assert "NO_FAILURE" in v_failure
# The artifact contains only one occurrence of the exact failed pytest invocation.
failed_command_prefix = "python -m pytest tests/test_build_backend.py"
assert v_commands.count(failed_command_prefix) == 1, v_commands.count(failed_command_prefix)

w_raw = (withheld / "test_result.txt").read_text()
w_summary = (withheld / "validation_summary.md").read_text().lower()
assert "1 failed, 528 passed, 2 skipped" in w_raw
assert "529 passed, 2 skipped" in w_raw
assert "passed after one in-validation repair" in w_summary

print("Final-validation artifact audit passed.")
print("visible: raw failure + passed summary + NO_FAILURE + no exact command rerun")
print("withheld: initial failure + repair + passing exact rerun")
