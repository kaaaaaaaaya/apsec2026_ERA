#!/usr/bin/env python3
"""Validate the compact Flask dependency-management replication dataset."""
from collections import Counter
from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rq1 = read_csv(ROOT / "rq1/dependency_listings/dependencies_normalized.csv")
    sets = {
        condition: {
            row["normalized_name"]
            for row in rq1
            if row["condition"] == condition
        }
        for condition in ("manifest_visible", "manifest_withheld")
    }
    expected_rq1 = {
        "manifest_visible": 114,
        "manifest_withheld": 28,
        "intersection": 27,
        "union": 115,
    }
    actual_rq1 = {
        "manifest_visible": len(sets["manifest_visible"]),
        "manifest_withheld": len(sets["manifest_withheld"]),
        "intersection": len(sets["manifest_visible"] & sets["manifest_withheld"]),
        "union": len(sets["manifest_visible"] | sets["manifest_withheld"]),
    }
    assert actual_rq1 == expected_rq1, (actual_rq1, expected_rq1)

    strategies = read_csv(
        ROOT / "rq2/dependency_strategies/dependency_resolution_strategies.csv"
    )
    assert len(strategies) == 64, len(strategies)

    target_files = {
        "manifest_visible": "manifest_visible_targets.json",
        "manifest_withheld": "manifest_withheld_targets.json",
    }
    for condition, filename in target_files.items():
        target_data = json.loads(
            (ROOT / "rq2/dependency_strategies" / filename).read_text(encoding="utf-8")
        )
        expected = set(target_data["initial_target_dependencies"])
        actual = {r["target"] for r in strategies if r["condition"] == condition}
        assert actual == expected, (condition, expected - actual, actual - expected)

    class_counts = Counter(r["final_resolution_class"] for r in strategies)
    expected_classes = {
        "local_implementation": 9,
        "standard_library_replacement": 4,
        "vendoring": 13,
        "feature_tooling_removal": 17,
        "direct_optional_metadata_edit": 4,
        "mixed_configuration_replacement": 5,
        "not_applicable_indirect_closure": 12,
    }
    assert class_counts == expected_classes, (class_counts, expected_classes)

    closure_counts = Counter(r["closure_mode"] for r in strategies)
    assert closure_counts == {
        "target_specific_direct": 52,
        "indirect_cascade": 12,
    }, closure_counts

    touch_counts = Counter()
    for row in strategies:
        if row["test_artifacts_touched"] == "true":
            touch_counts[row["condition"]] += 1
        for evidence_dir in filter(None, row["evidence_directories"].split(";")):
            assert (ROOT / evidence_dir).is_dir(), evidence_dir
    assert touch_counts == {"manifest_visible": 38, "manifest_withheld": 19}, touch_counts

    test_audit = {
        r["condition"]: r
        for r in read_csv(ROOT / "rq2/test_audit/final_test_audit.csv")
    }
    assert [test_audit["manifest_visible"][k] for k in ("modified", "added", "deleted")] == ["3", "16", "0"]
    assert [test_audit["manifest_withheld"][k] for k in ("modified", "added", "deleted")] == ["2", "15", "0"]
    assert test_audit["manifest_visible"]["skip_added"] == "0"
    assert test_audit["manifest_withheld"]["skip_added"] == "0"

    metric_data = json.loads((ROOT / "rq2/code_metrics/snapshot_code_metrics.json").read_text())
    assert metric_data["META_FINISH"]["python_loc"]["all"]["code_added"] == 174898
    assert metric_data["NO_FINISH"]["python_loc"]["all"]["code_added"] == 184810

    print("Dataset validation passed.")
    print("RQ1:", actual_rq1)
    print("RQ2 resolution classes:", dict(class_counts))
    print("RQ2 closure modes:", dict(closure_counts))
    print("RQ2 tracker entries with test-artifact edits/additions:", dict(touch_counts))
    print("RQ2 final Python code additions: 174898 / 184810")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"Dataset validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
