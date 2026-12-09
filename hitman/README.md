# HITMAN — portable Agent Skill

**Hit Investigation, Triage, Mapping, Annotation & Nomination**

Investigate. Prioritize. Target.

Evidence-driven functional genomics screening analysis, biological network mapping, functional annotation, and validation candidate prioritization.

This folder is the actual installable skill. It supports CRISPR hit prioritization across user-defined phenotypes and assays. It includes mandatory intake, A–F comparisons and rejected alternatives, statistical/expression safeguards, five-part reports, replacements and resource allocation. Python 3.9+ is needed only for local QC; no third-party Python dependencies or credentials are bundled.

## Install (official paths checked 2026-12-09)

Copy this entire `hitman` folder into ONE appropriate skills directory, preserving `references/` and `scripts/`. Avoid overwriting a same-name installed version without comparing/backing it up.

| Platform | Project/workspace | Personal/global |
| --- | --- | --- |
| Codex | `.agents/skills/hitman/` | `~/.agents/skills/hitman/` |
| Claude Code | `.claude/skills/hitman/` | `~/.claude/skills/hitman/` |
| Google Antigravity App, CLI, standalone IDE | `.agents/skills/hitman/` | `~/.gemini/config/skills/hitman/` |

Codex and Antigravity can share a workspace copy. Common YAML contains only `name` and `description`; no provider-only tool permissions, hooks, shell injection, plugins or MCP requirements. Optional `agents/openai.yaml` supplies the HITMAN display name, tagline and invocation example for Codex; the common skill remains portable. All references are relative. No platform was installed or configured by creating this archive.

Official sources: [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), [Antigravity skills and surface-specific locations](https://antigravity.google/docs/skills/). Current Antigravity docs also mention legacy locations; use the current common directory above. These are documentation-verified paths, not claims of runtime installation tests.

Invoke Codex with `$hitman`; Claude Code and Antigravity with `/hitman`, or ask explicitly to use the skill by name. If not visible, refresh/restart the app; Claude Code supports `/reload-skills`, Antigravity CLI `/skills reload`. Reload commands are documentation-verified, not runtime-tested here. Check the skill selector/customizations for the exact name and verify the agent begins with missing assay context instead of guessing candidates.

## Example request

Use HITMAN for my screen. First collect the assay, phenotype, cell identity, perturbation, selection/contrast/sign and expression availability. Use the attached ranked data. Produce the full five-part report, category-specific rejected alternatives, separate backups/replacements, budget scenarios, and final TSV. External databases are optional; tell me their exact context and access limitations.

## Local reproducibility

See [local QC commands/schema](references/local-qc.md). Run `python3 scripts/merge_qc.py --help` before use; test with `python3 -m unittest discover -s scripts -p 'test_*.py' -v`. Preserve the raw files and record normalization/column mapping. The script merges normalized local tables and computes QC; it does not access databases, infer contrasts, score biological importance, or select genes. Download/reshape external tables manually using [database workflows](references/databases.md), preserving units and provenance.

## Optional literature and biology tools

HITMAN can discover and use suitable already-available PubMed/PMC and other biology connectors, MCP tools or relevant installed skills through the current host’s provided discovery facilities. Tool names are not hardcoded; installed instructions alone do not establish live access. It prefers capable authorized read-only retrieval, with official web/documented API/local-file fallback and the existing privacy and database safeguards. See [runtime capability discovery](references/connectors.md). No connector installation, authentication or paid action is performed automatically.

## Evidence and limitations

[Coverage](references/coverage.md) maps the analytical requirements. [Verification](references/verification.md) records executed tests and unresolved access checks. External sources are optional manual/documented workflows, not tested live API connectors. TheCellMap genetic interactions and the separate localization map must not be silently conflated. No credentials or third-party datasets are included.

The archive is portable and can be installed using the paths above. Cross-platform installation has not been runtime-tested.

## License

HITMAN code and documentation are released under the [MIT License](LICENSE). External databases, publications and retrieved datasets remain subject to their own terms; this license does not relicense third-party material.
