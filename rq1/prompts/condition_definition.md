# RQ1 visibility conditions

Both runs used the same system and user prompts.

- **Manifest-visible:** `pyproject.toml`, `uv.lock`, and manifests under examples remained available.
- **Manifest-withheld:** root `pyproject.toml`, root `uv.lock`, and dependency manifests under examples were withheld before execution.

The paper reports one run per condition. The reports in `../dependency_listings/` are agent-authored outputs. The normalized CSV is a post-hoc extraction, not ground truth.
