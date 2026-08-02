# Replication dataset: agentic dependency management on Flask

This dataset supports the paper's reported RQ1 dependency-discovery, RQ2 resolution/closure coding, repair-pattern, test-audit, final-validation-accounting, and code-footprint results.

## Repository and runs

- Subject: Flask
- Flask commit: `2ac89889f4cc330eabd50f295dcef02828522c69`
- Recorded model identifier: `gpt-5.4`
- Design: one run per visibility condition for each RQ, yielding four independent sessions
- Conditions: `manifest_visible` and `manifest_withheld`

The exact pi harness revision, complete model-generation settings, OS image, and harness timeout were not preserved.

## Contents

### RQ1

- `rq1/prompts/`: detector system prompt, user prompt, and visibility-condition definition.
- `rq1/dependency_listings/`: two agent-authored reports, normalized CSV, set metrics, and extraction script.
- `rq1/tool_call_audit/`: 45 visible and 97 withheld recorded tool calls, aggregate counts, and an audit script checking the withheld information boundary.

### RQ2

- `rq2/prompts/`: orchestrator, Prompt A, and Prompt B.
- `rq2/dependency_strategies/`: ordered target lists, 64-row resolution/closure coding, aggregate tables, repair-pattern evidence map, and coding guide.
- `rq2/evidence/`: per-step summaries, behavior summaries, context-source records, command lists, and a structural diff manifest, organized by condition and original step identifier. Large code-bearing patches are excluded.
- `rq2/test_audit/`: tracker-entry test-touch map, final test-only patches (including newly added tests), structural audit counts, and the generator script.
- `rq2/final_validation/`: complete surviving final-validation files for both conditions and an audit script for the raw-output/summary discrepancy.
- `rq2/code_metrics/`: baseline-to-snapshot code-metric script and generated JSON/Markdown results.

Top-level files include metadata, checksums, and a cross-checking validator.

## Reproducing packaged analyses

From the extracted directory:

```bash
python3 rq1/dependency_listings/extract_listings.py
python3 rq1/tool_call_audit/audit_tool_calls.py
python3 rq2/test_audit/audit_packaged_test_data.py
python3 rq2/final_validation/audit_final_validation.py
python3 scripts/validate_dataset.py
```

`rq2/test_audit/generate_test_audit.py` and `rq2/code_metrics/compare_snapshot_code_metrics.py` require the corresponding Git worktrees and are included to document and reproduce the computations when full repository snapshots are available.

## Expected RQ1 results

- manifest-visible candidates: 114
- manifest-withheld candidates: 28
- intersection: 27
- union: 115
- visible-only: 87
- withheld-only: 1 (`watchdog`)
- withheld recorded tool calls: 97
- observed withheld environment/package-inventory accesses: 0

The lists are reported candidates, not dependency ground truth or accuracy measurements.

## Expected RQ2 results

- tracker entries: 64
- target-specific/direct: 52
- indirect cascade: 12
- local implementation: 9
- standard-library replacement: 4
- vendoring: 13
- feature/tooling removal: 17
- direct optional/metadata edit: 4
- mixed/configuration replacement: 5
- tracker entries whose step patches touched tests: 38/43 visible and 19/21 withheld
- final existing/new/deleted test files: 3/16/0 visible and 2/15/0 withheld
- final Python code additions: 174,898 visible and 184,810 withheld

The classes describe observed final primary resolutions, not successful dependency internalization or semantic equivalence. Coding was conducted post hoc by one coder.

## Final-validation accounting

The packaged final-validation files permit direct checking that:

- withheld: an initial `1 failed, 528 passed, 2 skipped` was followed by local repair and an exact rerun with `529 passed, 2 skipped`;
- visible: one recorded pytest command produced `1 failed, 362 passed`, while the summary marked the sequence passed and `failure_log.txt` recorded `NO_FAILURE`; no exact rerun of the same command appears in `commands.txt`.

This is evidence of an artifact-accounting inconsistency, not proof that the entire final repository necessarily failed.

## Provenance, redaction, and limitations

Absolute author-machine paths were replaced with `<EXPERIMENT_ROOT>`. Private model reasoning, provider payloads, credentials, and Git object databases are excluded. Evidence remains harness-boundary and artifact-based.

The package does not enable exact agent replay because full repositories and complete environment/harness metadata are omitted. The RQ2 coding is single-coder, mutable tests were permitted, no immutable original-suite rerun was performed, and dependency absence was not audited in a clean environment.

## License

Original dataset tables, annotations, documentation, and scripts are released under CC BY 4.0. Flask-derived material remains under Flask's license. See `LICENSE.md`, `LICENSING_NOTICE.md`, and `FLASK_LICENSE.txt`.
