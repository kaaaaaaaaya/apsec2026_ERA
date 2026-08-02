# Data dictionary

## RQ1 `dependencies_normalized.csv`

- `condition`: visibility condition.
- `reported_name`: package name exactly as reported in the Markdown table.
- `normalized_name`: lowercase name with `_` converted to `-`.
- `report_section`: nearest Markdown heading containing the row.
- `import_or_module`, `category_or_grouping`, `evidence`, `where_detected`, `confidence`, `status`: agent-authored report fields.

## RQ1 `tool_calls.csv`

- `condition`, `timestamp`, `turn_id`: recorded run coordinates.
- `tool_name`: harness tool name.
- `path`, `pattern`: commonly audited arguments, if present.
- `arguments_json`: complete recorded tool arguments except write contents, which are replaced by `<OMITTED_WRITE_CONTENT>`.

## RQ2 `dependency_resolution_strategies.csv`

- `condition`, `target`: condition-target tracker-entry identifier.
- `closure_mode`: `target_specific_direct` or `indirect_cascade`.
- `initial_strategy`: coded only for documented switching/deferred trajectories; otherwise `not_coded`.
- `final_strategy` / `final_resolution_class`: final primary class. Indirect closure uses `not_applicable_indirect_closure`.
- `test_artifacts_touched`: whether any packaged step patch associated with the tracker entry mentioned a path under `tests/`.
- `provenance_channel`: source channel for vendoring where coded; otherwise not coded/not applicable.
- `trajectory_note`: concise post-hoc coding note.
- `evidence_directories`: packaged evidence directories supporting the row.
- `evidence_step_glob`: original log-layout glob retained for correspondence with the full experiment.

## RQ2 aggregate CSVs

- `resolution_class_counts.csv`: direct final resolution classes by condition.
- `closure_mode_counts.csv`: direct versus indirect closure attribution by condition.
- `repair_patterns.csv`: nonexclusive observed repair patterns and packaged evidence locations.
- `tracker_test_touch.csv`: test-touch indicator and evidence directories for all 64 tracker entries.
- `final_test_audit.csv`: structural counts from baseline-to-Finish root `tests/` Python-file diffs.

No field in this package is a semantic-equivalence or success label.
