# Verification record — 2026-12-09

## Executed local checks

- 14 standard-library unittest tests passed after external-review fixes; independent final run: 14 passed in 0.864 seconds.
- Cases cover missing versus zero, exact/alias/ambiguous matches, duplicate identifiers, invalid statistics/guide counts, nonfinite expression, transformed units, TPM boundaries, expression-unavailable mode and reproducibility/order preservation. Additional regressions cover float underflow, exact integer and FDR bounds, large finite means, blank provenance, expression-plus-alias determinism and preservation of native rank/score fields when expression changes.
- Independent review inspected the script, common frontmatter, relative references and source requirement coverage.
- Common `name`/`description` frontmatter and entrypoint body size were checked. Platform-specific runtime installation/discovery has NOT been executed.
- Bundled Codex `quick_validate.py` could not run because this environment lacks PyYAML (`ModuleNotFoundError: yaml`). This is a validator-environment limitation; package scripts require no PyYAML. Manual frontmatter inspection passed; do not claim the bundled validator passed.

## Behavioral review, not platform execution

An independent reviewer walked through missing-assay intake, 100 versus 3 TPM, and opposing pathway regulators: the skill requires intake before selection, grants no TPM bonus, and demands directional justification. These are instruction-level evaluations, not measured validation rates or actual biological analysis.

## Documentation checks versus untested integrations

Official Codex, Claude Code and Antigravity skill location/convention pages were read; README links them. No application installation, handoff, discovery or end-to-end agent execution is claimed.

Official database pages were researched. BioGRID key-authenticated API and bulk download procedures are documented but not executed. DepMap download/terms verification barriers leave current release schemas, exact license/auth and retrieval untested. TheCellMap human Excel exports are documented but not executed; public API/license/auth were not verified. Separate Human Cell Map proximity/localization data is explicitly identified. See databases.md for precise evidence and fallback procedures.

No real experimental screen was processed for this package. No database data or credentials are bundled. Local synthetic tests verify data-handling invariants only; they do not establish biological correctness, clinical utility or phenotype replication.

## Portable connector discovery instructions

The optional runtime capability-discovery reference was added as instructions only. It introduces no hard metadata dependencies and changes no local QC scripts or analytical criteria. No live connector discovery, retrieval or cross-platform connector execution was tested for this addition.
