# Complete five-part report contract

Use the user's language and research-level terminology. Retain comparable depth across A–F; if a category is N/A explain why, do not invent candidates. Use full report files if chat length is limiting, with an inline decision summary and links. Do not omit later categories or alternatives to shorten output.

For method-specific absent statistics use NA with a reason, retain the native score name/scale and avoid inventing FDR or guide counts. Every table must retain contrast identity, expression unit/status and an unambiguous link to original/current symbols in the ledger.

## Part 1 — Screening overview

1. Experimental context: exact assay and specificity, relevant structures/pathways, species/cell/derivative, perturbation, library, timing, controls, replicates, analysis method/version, selection, arms/contrast/sign, phenotype, number supplied, full/subset universe, FDR threshold, expression availability. Include an informative pathway diagram where useful.
2. Selection principles: statistics, biological relevance, novelty, expression as feasibility only, confounding; why higher expression is not better.
3. Computed expression matching: total, direct/alias, unmatched/ambiguous, duplicate conflicts, undetected/detectable, bins/distribution and reconciliation; high-ranking unknown/trace/undetected genes; limitations. Unavailable data get explicit unavailable entries, not invented counts.
4. Statistical table: Gene | Rank | LFC | p-value | FDR | Good guides / Total | Expression (original unit). Discuss strongest signals, rank confidence changes, weak-FDR high ranks, guide support and unavailable guide/replicate checks.
5. Biological overview table: Pathway/process | Genes and ranks | Coherence | Phenotype relevance | Limitations. Explain coherent versus broad/inconsistent clusters and distinguish strongest established from promising novel pathway.

## Part 2 — Final validation candidates

Table: Category | Original gene | Official gene | Rank | LFC | p-value | FDR | Good/total guides | Expression + unit/status | Rationale.

Approximately 10 unless user budget or evidence supports another count. Label significant versus exploratory, additional controls outside main allocation, novelty-driven and coherence-driven choices, weakest evidence and category compromises. Verify every numeric value against original files. Summarize portfolio strengths and weaknesses.

## Part 3 — Category-specific comparisons A–F

Record category N/A reasons and where freed slots go, reconciling Parts 2 and 3. For EACH selected gene: screen statistics/expression; established molecular function; experimental localization; domains/substrates/partners; direct evidence; indirect evidence; speculative hypotheses with marked steps; exact phenotype relevance; novelty/tractability; confounders; candidate-specific initial and mechanistic readouts; primary literature/database links; selection rationale.

For EVERY applicable category, table all reasonably competitive candidates (typically 5–10 when available, >10 when warranted; never invent to reach a count): Gene | Rank | LFC | p-value | FDR | Good/total guides | Expression + unit/status | Established function | Disposition.

Discuss each major alternative individually: known function and phenotype connection, screen strength, principal biological/statistical limitation, why selected gene wins, backup/conditional/deprioritized status and relevant citations. Identify category-budget exclusions, near misses versus unsuitable candidates, expression/functional verification opportunities. Name strongest runner-up and most interesting alternative, selected gene each can replace and explicit conditions. Same gene may occupy both designations.

End EACH category with: selected candidate(s), strongest runner-up, most interesting alternative, best conditional (if any), key rejection reason, category confidence. State why alternatives are absent when applicable.

Apply every category-specific rule in analysis.md. For D add a dedicated comparison of ALL plausible pathways with constituent per-gene statistics (including p-value), expression, function and regulatory direction; discuss each competing pathway, shared phenotype plausibility, shared readouts, confounders and relative merits. Report established/novel/alternative pathways and isolated genes or misleading groups. Part 4 cannot substitute for these comparisons.

## Part 4 — Cross-category alternatives (separate and mandatory)

4.1 Consolidated backup table: Gene | Rank | LFC | p-value | FDR | Good/total guides | Expression + unit/status | Potential category | Function | Reason. No arbitrary cap on genuinely competitive candidates.

4.2 Individually discuss closest near misses: function, screen evidence, phenotype relevance, strengths/weaknesses, novelty/tractability, why excluded, replacement target, reconsideration condition, value of extra slots and citations. Distinguish budget-only, strong-screen/weak-mechanism, strong-mechanism/weak-screen, expression-conditional and pathway-extension candidates.

4.3 Replacement table includes every selected gene; if none is realistic, keep a “None realistic” row with reason: Category | Selected | Replacement | Reason | Conditions. Explain change in statistics, relevance, novelty, tractability, feasibility or coherence; no TPM-only replacements.

4.4 High-ranking deprioritized table: Gene | Rank | LFC | p-value | FDR | Good/total | Expression + unit/status | Function | Reason. Discuss expression uncertainty, inappropriate cell/tissue biology, DNA damage/proliferation/general dysfunction, weak guides, incoherence/direction conflicts or redundancy. Low detectable expression alone is insufficient.

4.5 Conditional/overlooked candidates: concrete mechanisms at moderate ranks, uncertain expression, alternative pathways, unexplored functions. State exact new evidence needed to reconsider each.

## Part 5 — Final recommendation and resources

5.1 Designations, each with rationale (allow overlaps or none): strongest statistical hit; best phenotype-specific control; strongest overall validation candidate; strongest noncanonical; most interesting novel mechanism; strongest established pathway; promising novel pathway; strongest alternative pathway; best unexplored; greatest biological uncertainty; weakest statistical evidence; best additional control; best additional novel candidate; overall runner-up; best conditional.

5.2 Rank final genes by experimental priority independent of A–F: Priority | Gene | Screen evidence | Biological evidence | Novelty | Uncertainty | Rationale. Qualitative synthesis is not a calculated probability. Optional tiers: controls/established, high-priority exploratory, mechanistically interesting uncertain, lower-confidence/conditional. Explain exploratory ordering.

5.3 Practical candidate-specific readouts: separate initial phenotype confirmation from mechanism. Match independent guides/perturbations, rescue and orthogonal phenotype assays to on-target versus guide effects; distinguish molecular target/process change from abundance/trafficking/general physiology; test shared-pathway versus independent effects. For lectins retain flow, viability/FSC/SSC, additional lectins, surface abundance, enzyme expression/localization, ER/Golgi morphology, maturation, structural glycan and candidate-specific signaling/metabolic readouts as relevant. For other assays substitute appropriate orthogonal readouts; do not deliver a generic list.

5.4 Compact A–F final table, separate extra controls, and copy-ready final TSV with category, original/current gene, rank, LFC, p-value, FDR, good and total guide counts, expression/unit/status and rationale. Keep summary, detailed tables, priority and TSV consistent. Blank/NA remains missing, never zero.

5.5 Budget scenarios: a concrete small capacity (ask or explicitly use 5 genes), full default 10 (or agreed budget), +1, +2, +3; first candidate to remove and ordered further removals; pairs/modules best validated together; controls inside versus outside counts. State unique-gene totals and slot tradeoffs. Do not sacrifice a strong gene just to preserve category quotas.

5.6 Limitations: statistical confidence, missing/subset data, expression context, mapping uncertainty, guides/replicates, enrichment universe, search coverage, speculative mechanisms, confounders, allocation compromises and uncompleted checks; optional database availability using the vocabulary in databases.md, separate access-failure reasons and actual integration test scope.

5.7 Two or three research directions: Direction | Genes | Central question | Rationale | Major uncertainty | Initial mechanistic readout. Distinguish established support, novelty, multi-gene coherence and phenotype-first exploratory directions. End with decisive gene priorities and why.

## Final audit before delivery

- Context and direction confirmed; every input gene considered in a disposition ledger (gene, disposition/category, reason, investigated/not reviewed in depth). Use candidate_dispositions.tsv for all input genes; bulk noncompetitive genes may have programmatic Deprioritized reasons and explicit not-reviewed-in-depth labels, while competitive candidates receive individual assessment. Do not claim deep literature review of every gene if only screened computationally.
- Raw numerical checks, exact/alias/ambiguous/missing handling and calculated counts/bins reconcile; final and backups checked; all tables agree.
- FDR claims valid; guide support not replicate proof; TPM neither hard low-expression exclusion nor monotonic bonus.
- Specific pathways/directions and every plausible alternative assessed; no filtered-list enrichment claim; direct/indirect/speculative and paralog/species/cell evidence separated; citations checked.
- Each A–F comparison, individual major rejection, runner-up/interesting/conditional designation and category confidence present or explicitly N/A.
- Consolidated backups, replacements, overlooked/high-ranking deprioritized candidates, reduction/expansion budgets and meaningful readouts included.
- All five parts have comparable analytical depth; no unsupported mechanisms or hidden incomplete verification.

Keep evidence.tsv using the union of the following and databases.md fields (including direction, value/unit, availability and license_status): claim, gene(s), evidence level, exact experiment, species/cell, primary PMID/DOI/URL, database/release/record ID, retrieval date, source file/hash, match status, limits. Keep provenance for raw/normalized inputs and every conversion. A database record's existence is not direct phenotype evidence.

## Machine-readable deliverables

Write final_candidates.tsv with separate headers: `category`, `original_gene`, `official_gene`, `contrast`, `rank`, `lfc`, `pvalue`, `fdr`, `native_score_name`, `native_score`, `good_sgrna`, `total_sgrna`, `expression_value`, `expression_unit`, `expression_status`, `significance`, `experimental_priority`, `allocation_role`, `selection_rationale`. Use `main` or `additional_control` allocation_role; include extra controls explicitly without counting them twice. Use NA for unavailable numeric statistics, never zero. Significant/exploratory requires interpretable FDR; otherwise use `unassessed`. Escape embedded tabs/newlines via a proper TSV writer.

Provide candidate_dispositions.tsv and evidence.tsv separately. Keep primary categories, stable symbols and contrast keys consistent across all files and report tables. Availability describes biological data status; documentation_checked/local_file_qc/live_retrieval_tested describe integration verification, not biological values.
