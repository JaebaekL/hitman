# Optional external evidence workflows

Checked against official pages on **2026-12-09**. This package contains documented workflows, not tested network connectors. No external database is required to run local merge/QC or make a qualified screen-based assessment. Recheck current release terms before downloading or redistributing data. Never upload a user's ranked list or unpublished data to a website without their authorization.

For available host tools, connectors, MCP services and installed biology skills, follow [runtime capability discovery](connectors.md). A skill instruction file is not proof of live data access; source-specific identity, provenance and access requirements below still apply.

## Identify the resource before interpreting it

**TheCellMap is not the same resource as Human Cell Map.**

| Resource | Verified identity | Appropriate evidence |
|---|---|---|
| [thecellmap.org](https://thecellmap.org/) | Separate yeast and human genetic interaction networks | Genetic interactions and genetic interaction profile similarity |
| [TheCellMap human about](https://thecellmap.org/human/about) | Human **HAP1** CRISPR genetic interaction dataset; yeast resource is *S. cerevisiae* SGA | Context-specific functional relationships; not a localization assay |
| [Human Cell Map, cell-map.org](https://cell-map.org/about) | **HEK293 BioID** map | Proximity-derived interaction/localization evidence; not proof of direct physical binding |

If the user requests “TheCellMap localization,” state this distinction and ask which resource they intend. Offer both as separately labeled optional sources; do not silently substitute them. Confirm URL, organism, cell model, assay, release and publication before use. Do not transfer HAP1, HEK293 or yeast evidence to the screening cell line as though measured there. Ortholog transfers must name the mapping source and uncertainty, including one-to-many mappings.

## Shared provenance and missing-data contract

For every retrieved file/query record: resource name and official URL, exact release/version, retrieval date, source filename, SHA-256, species/taxonomy, cell line/model ID, experimental condition, assay/method, identifier namespace, unit/transform, applied filters, original record ID, publication PMID/DOI, license/terms URL and checked status, access method, and transformation steps. Keep raw files immutable. Keep a separate evidence ledger rather than expanding one screen row into many rows for each interaction.

Use explicit statuses: `measured`, `measured_zero`, `not_measured`, `not_found`, `filtered_out`, `ambiguous_identifier`, `unavailable`, `not_requested`, and `license_unresolved`. An empty API result means only no returned records for that query/filter/release. It is not a measured zero, no expression, no interaction, no dependency, or proof against a mechanism. An HTTP error, HTML interstitial, or auth failure is `unavailable`, never an empty biological dataset.

On unavailable access, retry only transient failures with bounded attempts and documented backoff (at most three attempts); stop on auth, license or verification barriers. Request a lawful local export plus its metadata, or continue without that source and state which conclusions weaken. Do not invent credentials, scrape around verification, guess hidden APIs, or manufacture values. No secrets belong in the package, reports, command history, query logs or provenance. If a service requires a credential, use the platform's existing secret mechanism; otherwise prefer manual/bulk downloads. Redact credential-bearing URLs.

For a local fallback, accept CSV/TSV or a documented workbook export with release notes and provenance. Inspect columns and units; convert only an explicit named sheet to a canonical table and retain the original workbook. The supplied merge/QC script accepts canonical screen/expression/alias tables; it does **not** parse BioGRID files, XLSX exports or arbitrary DepMap matrices automatically. Document any preprocessing and verify representative rows against the raw file. Unsupported or ambiguous formats remain a reported limitation.

## BioGRID: physical and genetic evidence

Official [REST documentation](https://wiki.thebiogrid.org/doku.php/biogridrest) documents `https://webservice.thebiogrid.org/`, including `/interactions/`, `/evidence/`, `/organisms/` and `/version`. REST access requires an application key. Pagination and species/evidence filters are documented; do not assume defaults constrain organisms or only return candidate-to-candidate edges. For bulk work use the [official download repository](https://downloads.thebiogrid.org/BioGRID/Latest-Release/); its data are described as MIT-licensed. Pin a numbered release rather than treating `LATEST` as reproducible, and preserve the license notice and requested attribution. No authenticated API call or bulk-file download was executed in this package's validation.

Workflow:

1. Resolve candidate identifiers and organism before retrieval. Separate candidate-to-candidate relationships from first-neighbor expansion. Record the exact scope and filters.
2. Keep **physical** and **genetic** interaction types separate. Physical-assay support can include association without direct binding; a genetic interaction is a perturbation relationship, not a physical contact.
3. Preserve interaction ID, both identifiers/symbols, organism IDs, experimental system and type, throughput, quantitative score with its original meaning, and publication ID. These are documented in [TAB 2.0](https://wiki.thebiogrid.org/doku.php/biogrid_tab_version_2.0). Its `-` sentinel denotes absent information, not zero.
4. Deduplicate only identical records; do not count the same publication/experiment or imported record as independent replication. Report number of distinct publications and methods separately from number of edges.
5. Inspect the relevant primary papers for cell type, perturbation, measured endpoint and direction. Use interactions to support pathway coherence or a testable hypothesis. They do not establish the screen phenotype. Avoid preferentially selecting heavily studied hubs solely for edge count.

Citation: cite BioGRID release/record and the original interaction publication. A database link alone is insufficient for a direct mechanistic claim.

## DepMap: identity, expression, fitness and copy number

Start at [official data/downloads](https://depmap.org/portal/data_page/) and [all downloads](https://depmap.org/portal/download/all/). Select one named release and inspect its file dictionary and requested citations. The portal directs users to bulk downloads rather than scraping. During this verification, downloads and [terms](https://depmap.org/portal/terms) returned a human-verification page: current file schemas, license text, authentication requirements and actual downloads were not tested. **No stable programmatic DepMap API is asserted by this package.** Use official UI export or local files; do not copy unofficial endpoint recipes.

Licensing requires particular care: [official September 2026 staff clarification](https://forum.depmap.org/t/ccle-depmap-license-clarification/4686) says newer DepMap terms are incompatible with the earlier CC license and warns against an unauthorized mirror. Earlier [official guidance](https://forum.depmap.org/t/license-for-data-found-in-the-depmap-portal/130) says terms can differ by dataset. Do not label all releases CC BY 4.0. Capture the actual file's Data Usage/Terms and requested citation; unresolved terms block redistribution or download-dependent work, not the rest of the analysis.

Workflow:

1. Match exact cell line using release metadata, aliases, lineage and available RRID/Cellosaurus cross-references. Keep the user label and stable model ID. Do not replace a missing cell line with a related line without labeling it a proxy and obtaining agreement. Distinguish derivatives and clones. [Official identifier guidance](https://forum.depmap.org/t/mutations-maf-file-doesnt-contain-cell-line-sample-id/2803/2) distinguishes model-level ACH IDs from profile-level PR IDs and points to `Model.csv` and `OmicsProfiles.csv`; verify their availability in the chosen release. Resolve multiple profiles explicitly rather than choosing the first.
2. Export the exact expression row/profile and stable gene identifiers. Preserve units and transformations. If metadata explicitly specifies log2(TPM+1), retain that value and, if needed, derive TPM as `2**value - 1`, logging the transform. Do not apply linear TPM thresholds directly to transformed values. Do not infer a scale from filenames alone or conflate TPM, nTPM and counts. Expression remains a plausibility filter, never a monotonic ranking bonus.
3. Keep gene effect, dependency probability, common-essential annotation and co-dependency as separate quantities. The [official CRISPR pipeline description](https://forum.depmap.org/t/crispr-pipeline-and-analysis/3393) describes Chronos gene-effect normalization and copy-number correction; common-essential/nonessential reference medians are approximately -1/0. These are reference scales, not per-gene certainty thresholds. Confirm the selected file's actual processing. Strong fitness dependency flags survival/proliferation confounding or conditional validation needs; it is not direct evidence for a reporter, binding, trafficking or drug-specific phenotype.
4. Record copy-number measurement type, reference/ploidy, transformation and correction method from the release dictionary. Never assume zero means gene deletion: it can be the neutral point of a transformed scale. Use amplification/aneuploidy context to flag possible cutting toxicity in nuclease screens; do not declare an artifact solely from copy number. Effects differ by perturbation modality.
5. Summarize cell-context limitations: culture, lineage, mutation, ploidy, clone, passage and assay differences. Cross-line correlations are exploratory, not causal validation. A model missing from a matrix is unavailable for that modality even if present in metadata.

## TheCellMap: genetic interactions and profile similarity

Official entry points: [home](https://thecellmap.org/), [yeast](https://thecellmap.org/yeast/), [human](https://thecellmap.org/human), [human help](https://thecellmap.org/human/help), [human about/publications](https://thecellmap.org/human/about). Official indexed documentation identifies HAP1 for the human resource. The human help documents gene-list downloads as Excel files containing negative interactions, positive interactions and profile similarities. The global graph applies a PCC cutoff, so a gene absent from that graph may still have tabular data. Direct page fetches returned a JavaScript shell; export execution was not tested. No documented public API or dataset-specific license/auth policy was verified. Do not invent endpoints, claim anonymous export tested, or infer dataset licensing from a paper's open-access license. Use official UI export only after checking applicable terms, or a user-supplied lawful local export with metadata; otherwise mark the integration unavailable.

Workflow:

1. Choose yeast or human intentionally. For human data, distinguish query-mutant versus library-gene roles and the single-mutant fitness context. For yeast, retain allele/strain and experimental conditions; do not flatten alleles into identical human-gene evidence.
2. Preserve raw signed genetic interaction scores, uncertainty/significance fields if supplied, fitness measures, profile similarity, export filters, release and original study citation separately. **Profile correlation is not a measured pairwise interaction**. Positive/negative genetic interaction does not directly encode increased/decreased screening phenotype, and “positive interaction” is unrelated to the screen's positive enrichment arm.
3. Compare whether observed regulatory directions agree with the user's perturbation and assay. Consider whether growth effects could explain functional relationships. A coherent module strengthens indirect evidence; it does not rescue high screen FDR or establish pathway enrichment in the user's experiment.
4. If retrieving enrichment/SAFE results, record background/universe and thresholds. Label it enrichment in the reference network/query, not proof of enrichment in the user's complete screen. Check candidate coverage and report omissions.

## Optional distinct localization resource: Human Cell Map

[cell-map.org/about](https://cell-map.org/about) describes a HEK293 BioID map, reports CC BY 4.0 data licensing, and documents a download template `https://cell-map.org/resources/downloads/{type}-{version}.txt` with available types/versions listed on that page. These details were visible in the official indexed page; live page extraction required JavaScript and the downloads page was inaccessible to the browser tool. The template is documented, but actual file retrieval, current inventory and anonymous access were **not tested**. Use only an observed type/version from the current official page, never guessed substitutions. No separate general API was verified.

Retain bait/prey identities, tagging configuration, cell type, assay, significance and localization confidence, original publication and validation evidence. Distinguish expected bait localization, predicted prey localization and experimentally validated localization. Proximity labeling supports spatial association, not necessarily a stable complex or direct binding. HEK293 localization is not automatically localization in the user's cell line. A GO cellular-component annotation or network cluster is not direct imaging evidence. Missing detection can reflect assay coverage or sensitivity. If this resource is not intended or unavailable, use another explicitly identified localization source or leave localization unknown.

## Reporting and integration status

Use an evidence table with `gene_or_pair`, `resource`, `record_id`, `publication_id`, `species`, `cell_model`, `assay`, `evidence_type`, `value/unit`, `direction`, `availability`, `source/release`, `license_status`, `claim_supported`, and `limitations`. Never collapse physical interaction, genetic interaction, co-dependency, localization, expression and direct phenotype evidence into a single unlabeled score.

For each source report one of: not requested; documentation checked; local file supplied and QC passed; live retrieval tested; unavailable/blocked. This package checked documentation/identity only. BioGRID key-based calls, DepMap files, TheCellMap exports and Human Cell Map downloads remain untested. Cite exact official pages and primary evidence beside claims. Report missing coverage and conflicts explicitly, including disagreements with screen direction. Continue selection using the available evidence while making conditional candidates and replacement triggers clear.
