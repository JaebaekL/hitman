# Source coverage and adaptations

HITMAN adapts a comprehensive screening hit-prioritization workflow to multiple assays and perturbation modalities. This map identifies where each analytical requirement is implemented.

| Workflow requirements | Operational destination |
| --- | --- |
| 1 Objectives/independence | SKILL.md and analysis.md allocation/disposition |
| 2 Intake and specificity | SKILL.md intake, analysis.md assay interpretation |
| 3 Statistics | analysis.md screen QC, reporting.md Parts 1–2 |
| 4 Expression matching/filter only | analysis.md QC, local-qc.md and script |
| 5 A–F, all category-specific rules | analysis.md A–F, reporting.md Part 3 |
| 6 Allocation and dispositions | analysis.md allocation/disposition; reporting Parts 2,4,5 |
| 7 Literature and three evidence levels | analysis.md evidence, reporting evidence ledger |
| 8 Readout versus mechanism/confounders | analysis.md assay interpretation, reporting 5.3 |
| 9 Five-part report, alternatives, budget and TSV | reporting.md all parts |
| 10 Final quality control | reporting.md final audit and local tests |
| 11 Analytical depth | reporting.md opening and category requirements |

Deliberate changes: lectin → exact user assay, KO → specified perturbation; A → phenotype-specific controls; B/C/D/E/F keep their biological meaning but evaluate the actual assay. N/A categories and reallocation are explicit. Original lectin-specific mechanisms/readouts remain conditional examples. Default 10 and 1/1/2/2/2/2 remain flexible. Optional database provenance/access/identity workflows and reproducible local QC are additions. No historic gene choices are preset.
