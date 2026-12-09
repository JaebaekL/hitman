# Offline merge and QC

Requires Python 3.9+ only; no packages, network, credentials or external database connector. The script does not choose candidates, estimate FDR, infer assay direction, or add expression to a ranking score. Run it only after confirming the assay and contrast. It preserves screen order and original numeric text.

## Inputs

CSV or TSV, UTF-8 (BOM accepted), a header and one record per gene. Identifiers are case sensitive, surrounding whitespace is removed. Normalize source files into these schemas explicitly and retain the original files plus conversion provenance. Excel and provider-specific wide matrices must first be exported/transformed with documented column mappings; do not pass them as canonical data.

| File | Required columns | Meaning |
|---|---|---|
| Screen | `gene,rank,lfc,pvalue,fdr,good_sgrna,total_sgrna` | One confirmed arm/contrast; all numeric fields required. Optional `score` validated if nonblank. Additional columns preserved. |
| Expression (optional) | `gene,value` | One verified cell model and measurement unit; empty value is missing, numeric zero is measured zero. |
| Alias map (optional) | `alias,gene,source` | Authoritatively reviewed alias → current symbol, with source/release or citation. Multiple targets are ambiguous. The script does not independently validate authority. |

For MAGeCK-like data map the **confirmed** arm's `pos|rank`/`neg|rank`, `lfc`, `p-value`, `fdr`, `goodsgrna`, and `num` to canonical fields. Preserve the arm in `--contrast`; do not assume `pos` means increased assay signal. Methods without good-guide classifications need a separately justified preprocessing workflow, not fabricated counts to satisfy this schema.

Use `--unit TPM`, `nTPM`, `log2TPM1` (log2(TPM+1)), `counts`, or `other`. Only untransformed TPM/nTPM receive the practical bands 0, (0,0.1), [0.1,1), [1,5), ≥5. nTPM remains labeled nTPM and the bands are heuristic, not assay-independent cutoffs. All other units receive `measured_no_tpm_threshold`; do not equate zero in `other` units with absent expression. Supply unit details in expression provenance for `other`. No inverse transformation is silently performed.

## Run

From the installed skill directory (or use its absolute script path):

```sh
python3 scripts/merge_qc.py --screen screen.tsv --expression expression.tsv \
  --unit TPM --expression-source 'local RNA-seq release1, authenticated model identity' \
  --cell-line 'exact cell-line and species' \
  --contrast 'low/input; positive arm; perturbation reduces assay signal' \
  --out analysis-qc
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

For a deliberate expression-unavailable analysis omit `--expression`, `--unit`, and `--expression-source`. Record that limitation in the report. `--aliases aliases.tsv` and `--fdr-threshold 0.05` are optional. The output directory must be new or empty; existing results are not overwritten.

## Outputs and interpretation

`merged.tsv` keeps source columns, source data-record row numbers (header counted as row 1), original/resolved identifiers, match status, alias provenance, expression-record row numbers, unit, value, band, FDR status and good-guide fraction. Exact expression symbol matches take precedence over aliases. Duplicate expression rows are always `ambiguous_expression`, even if values agree. Alias ambiguity is not resolved by availability of only one target in the expression file. Blank expression values, unmatched genes, ambiguity, and absent expression input stay unknown, never zero. An unmatched alias can still retain its resolved symbol for audit.

`qc.json` records file basenames and SHA-256 hashes, explicit context, threshold, count reconciliation, expression distribution bands and numeric summary, duplicate expression identifiers and rank gaps. Missing values and ambiguities do not enter expression summary statistics. Match-status and band counts each sum to screen gene count; measured plus unknown also reconciles. Duplicate screen identifiers, malformed rows, nonfinite/invalid numeric values, and impossible guide counts fail before writing outputs. Duplicate ranks are flagged rather than rejected because ties can be legitimate. Rank-gap counts concern the supplied range only. Expression files may contain extra genes; the script reports distributions for supplied screen genes only.

The script preserves all extra input columns: prepare sanitized local files and never include credentials in inputs or command arguments. Raw partner lists and database evidence belong in separate provenance-preserving evidence tables, not in this expression join. The JSON uses no timestamps or absolute input paths; identical input bytes and arguments produce identical output bytes regardless of output directory.

Before reporting final and backup candidates, compare their `screen_row`, expression-record rows, identifiers, statistics and values to the original files; hashes establish input identity, not biological correctness. Inspect flagged joins manually. A good-guide fraction is not evidence of guide concordance. Screen significance here means only supplied FDR ≤ configured threshold. This tool does not validate normalization, replicated effects, gene universe completeness, source license, or model identity.
