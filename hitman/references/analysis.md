# Analysis and selection rules

## Screen and expression QC

Prefer independently supported multiple guides over a single strong guide, without claiming consistency from summary counts. Interpret rank, LFC, p-value, FDR, method-specific score, good guides/total guides and their proportion jointly. Default FDR ≤0.05 unless specified. High LFC/rank/guide support cannot turn high-FDR candidates into significant hits. FDR is not an individual gene's false-positive probability. Rank, score and p-value are correlated evidence. 3/3 is not automatically better than 3/4 or 4/4; good-guide counts do not prove guide or replicate consistency. State when these cannot be independently checked. Preserve method semantics and missing values; never recalculate FDR without appropriate original data and justification. Report significant count, rank confidence changes/gaps, high-LFC weak-FDR candidates and potentially misleading high ranks. Restrict subset conclusions to the supplied universe.

Computationally match all genes, retain original/current symbols and authoritative alias provenance, classify exact/alias/ambiguous/unmatched, detect duplicates/conflicts, never silently resolve ambiguity. Reconcile totals, match counts and measured expression bins. Verify all selected and major backup values against original datasets. Low mRNA need not mean low protein/activity; zero in another dataset does not establish absence in the experimental clone. External cell identity, passage, culture, batch and state matter. Preserve TPM/nTPM/other units; do not apply TPM thresholds to log-transformed values without a documented conversion.

Expression feasibility is perturbation- and condition-dependent. For CRISPRa/gain-of-function, a baseline-silent target can be a valid hit: assess induced expression and activation feasibility, not baseline loss-of-function plausibility. Likewise match stimulus/time/state for inducible genes; an unstimulated zero is not a reason by itself to deprioritize. The following guidance primarily applies to loss-of-function target availability in the relevant condition.

Practical TPM guidance (not universal hard cutoffs): 0 undetected, deprioritize unless justified; >0–<0.1 trace, verify; 0.1–<1 very low, retain with support; 1–<5 detectable, no automatic penalty; ≥5 clear evidence, no added bonus. Unknown/ambiguous is not zero. Never multiply screen scores by TPM or introduce an expression-dependent ranking score. Never exclude solely for positive expression below an arbitrary threshold (including trace and very-low bands) or favor 100 TPM over 3 TPM once expression is plausible. Strong zero-expression candidates can be conditional. Expression does not repair weak statistics.

## Assay interpretation and evidence

Research actual assay specificity, alternate recognized structures/targets, dynamic range and biological determinants before selection. For lectins retain preferred versus exclusive motif, branching/linkage, terminal modifications, accessibility, multivalency/avidity, glycoprotein and glycolipid abundance. For other assays identify analogous measurement-to-mechanism gaps: reporter output versus pathway activity, survival versus drug-specific response, surface abundance versus synthesis, uptake versus binding, secretion versus cell number.

Separate (1) reproduced readout, (2) abundance/accessibility, (3) specific molecular structure/function, (4) direct versus indirect regulation, and (5) general physiology. A successful readout validation alone does not establish mechanism.

Consider viability/apoptosis, proliferation/cycle, cell size/surface area, stress/metabolism, Cas9 DNA damage (where applicable), clonal bottlenecks, guide/off-target effects, staining/autofluorescence and assay interference. For lectins additionally distinguish biosynthesis/precursors/nucleotide sugars/enzymes/luminal conditions; folding/maturation/trafficking/endocytosis/recycling/degradation/retention; membrane lipid/glycolipid/glycocalyx organization/accessibility/avidity. Assign plausible phenotype classes to selected AND major alternatives without forcing a direct mechanism.

For each claim label direct (experimentally demonstrated candidate–relevant phenotype relationship, specifying exact versus related assay), indirect (established function/localization/interaction giving plausible connection), or speculative (unproven explanatory steps). An interaction, dependency, localization or paralog phenotype is not direct evidence for this screen phenotype. Mark each diagram edge accordingly. Different organism/cell type and predictions must be explicit. No meaningful evidence means say so.

Use primary papers for mechanisms plus authoritative gene/protein resources. Verify PMID/DOI/publisher links and claim support; record official names/aliases, functions, domains/substrates, experimental localization, partners/targets, phenotype relationship, novelty/tractability and alternative explanations. Search major alternatives as seriously as selected genes. Lack of a search hit is not proof of novelty. Never transfer paralog functions or treat membrane annotation as ER/Golgi localization.

## Categories and allocation

Default target A1+B1+C2+D2+E2+F2 = 10; these are flexible targets, never quotas. One primary category per selected gene; alternatives may be discussed in several categories but receive a clear primary potential category in the final ledger. Preserve C (nuclear) and E (secretory/endomembrane) identities; adapt their phenotype connection, or mark N/A rather than relabeling unrelated biology. A becomes phenotype-specific positive controls; B, D and F adapt to the assay. Assess applicability of every category and reallocate weak/irrelevant slots. Distinguish category allocation from overall priority and useful pathway corroboration from redundant selections.

### A — Expected hits / phenotype-specific positive controls

Compare all relevant canonical hits by biochemical/functional specificity, statistics and direction. Separate strongest statistical hit from most assay-specific control, direct effector/structure formation from upstream supply or presentation. Neither canonical status nor top rank guarantees selection. Select the strongest representative, separately recommend another significant positive control if available, and discuss unexpectedly weak known controls without inventing explanations. First verify library targeting/coverage: absent or untargeted controls are not weak measured hits. For lectins include substrate enzymes, transferases, glycosidases, transporters and processing machinery.

### B — Biologically intriguing

Compare metabolism, mitochondria, ion homeostasis, signaling, membrane organization, protein modification/homeostasis and stress where assay-relevant. Favor concrete functions, substrates, partners and measurable downstream steps over generic cellular dysfunction. Evaluate mechanistic distance, novelty, reliability and tractability. Distinguish best chance to reproduce phenotype from most interesting research mechanism. Identify stronger-screen/weaker-mechanism and stronger-mechanism/weaker-screen alternatives; broad essentiality alone is insufficient.

### C — Nuclear factors

For assays centered on nuclear biology, canonical nuclear assay effectors may belong primarily in A; retain one primary assignment rather than duplicating A and C slots. Compare TFs/co-regulators, chromatin/epigenetic enzymes and DNA-repair/cycle/apoptosis proteins. Identify established versus hypothetical regulation of assay-relevant targets/metabolism/transport/differentiation. Nuclear or transcription annotation alone is insufficient. Assess DNA-damage, proliferation/stress and clonal confounding, adapted to perturbation. Prefer mechanistically distinct candidates; identify strongest actual target-regulation evidence and state limited confidence/N/A if appropriate.

### D — Pathways / functional modules

Compare ALL reasonably plausible clusters before selecting. For every member include rank, LFC, p-value, FDR, guides and expression; function; positive/negative regulatory role; predicted perturbation consequence; observed phenotype compatibility; activity in this cell; shared experimental readouts; additional members elsewhere in data; uncertainties and confounders. Provide selected and rejected pathway rationales.

Shared location is not a specific pathway: distinguish mitochondrial translation, respiratory-complex assembly, oxidative phosphorylation and metabolite transport. Paralogy does not prove identical function. Opposing regulators yielding the same phenotype require evidence, not an invented linear story. Distinguish linear pathway from broader module. Evaluate collective quality, not number of members, high expression, one spectacular hit or a strong gene plus a very weak quota filler. Identify strongest established pathway, promising novel pathway, strongest alternative, interesting isolated members and groups that should NOT be combined. No coherent pathway is an acceptable result.

Distinguish formal enrichment, literature coherence, exploratory pattern and speculative shared mechanism. Formal enrichment requires appropriate tested gene universe/full data, method/versions and multiplicity correction. A filtered candidate cluster alone is not significant enrichment.

### E — Secretory / endomembrane hits

Compare ER, Golgi, endosomal, lysosomal and plasma membrane-associated machinery: tethering, retrograde transport, luminal ions, organelle homeostasis, processing, quality control and delivery. Separate direct product synthesis/processing from trafficking, surface protein quantity and general organelle dysfunction. For lectins distinguish glycan structure from glycoprotein abundance. Do not automatically assign direct assay effectors/enzymes to E instead of A. Compare established regulators versus less-characterized novel proteins, gene-specific versus paralog evidence, and attractive weak-screen/unknown-expression alternatives. State the likely affected process(es), not merely localization.

### F — Uncharacterized / phenotype-unexplored

Compare domains, experimental localization, conservation, interactions and functional annotations; label predictions. Distinguish genuinely poorly characterized genes from known genes with unexplored assay relationships. When biological evidence is sparse, emphasize screen robustness without treating novelty as merit by itself. Separately identify strongest screen-supported unexplored gene and greatest functional uncertainty. Explain research opportunity versus insufficient evidence. Propose practical phenotype, rescue, localization or interaction characterization without inventing a mechanism.

## Disposition

Use Selected; Additional positive control; Strong runner-up; Backup; Conditional; Deprioritized. Do not conflate narrow budget/category exclusion with fundamental limitations. Weigh robustness, assay relevance, plausibility, tractability, novelty, expression feasibility and confounding qualitatively. More literature is not automatically better. Justify exploratory validation of weak statistics explicitly. Every major competitor gets individual rationale, replacement target and reconsideration condition; no replacement solely for higher TPM.
