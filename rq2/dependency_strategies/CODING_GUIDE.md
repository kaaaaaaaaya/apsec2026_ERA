# RQ2 resolution-strategy coding guide

## Unit of analysis

One row is a `visibility condition × target tracker entry`. The dataset contains 43 manifest-visible and 21 manifest-withheld entries.

## Closure mode

- `target_specific_direct`: the final resolution included a target-specific/direct code, configuration, or metadata action.
- `indirect_cascade`: the entry became closed through a related parent-stack transformation. These rows are accounting events, not independent transformations.

Twelve Celery-chain entries are coded as indirect. Together with the directly handled Celery and Redis entries, one architecture-level operation closed 14 tracker entries.

## Final resolution classes for direct entries

- `local_implementation`: local code was added without copying a package tree.
- `standard_library_replacement`: required functionality was replaced primarily with Python standard-library functionality.
- `vendoring`: external package code was copied into the repository.
- `feature_tooling_removal`: a supported documentation, CI, typing, lint, or tooling activity was removed or simplified.
- `direct_optional_metadata_edit`: an optional dependency declaration or direct metadata entry was removed without recreating package functionality.
- `mixed_configuration_replacement`: multiple strategies were inseparable, or tooling was replaced through local/configuration mechanisms.
- `not_applicable_indirect_closure`: used only for indirect tracker entries; it is not a transformation class.

## Interpretation limits

The classes describe observed final primary resolutions, not successful dependency internalization or semantic equivalence. Coding was performed post hoc by one coder. A trajectory may include earlier strategies, auxiliary test edits, or repairs not represented by its single final class. No code-similarity or provenance analysis was performed for rows labeled `local_implementation`.
