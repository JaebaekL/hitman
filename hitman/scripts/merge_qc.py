#!/usr/bin/env python3
"""Offline, deterministic screen/expression join. Python 3.9+, standard library only."""
import argparse
import collections
import csv
from decimal import Decimal, InvalidOperation
import hashlib
import json
import math
from pathlib import Path
import statistics
import sys

VERSION = "1.0.0"
REQUIRED = ("gene", "rank", "lfc", "pvalue", "fdr", "good_sgrna", "total_sgrna")
ADDED = ("screen_row", "original_gene", "resolved_gene", "match_status", "alias_source",
         "expression_rows", "expression_value", "expression_unit", "expression_band",
         "significance", "good_sgrna_fraction")


def read_table(path, required):
    path = Path(path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        first = handle.readline()
        handle.seek(0)
        delimiter = "\t" if "\t" in first else ","
        reader = csv.DictReader(handle, delimiter=delimiter)
        fields = reader.fieldnames or []
        if len(set(fields)) != len(fields):
            raise ValueError(f"{path.name}: duplicate headers")
        if not set(required).issubset(fields):
            raise ValueError(f"{path.name}: required columns: {', '.join(required)}")
        rows = []
        for number, row in enumerate(reader, 2):
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"{path.name}:{number}: malformed row")
            row = {k: v.strip() for k, v in row.items()}
            if not row[required[0]]:
                raise ValueError(f"{path.name}:{number}: empty identifier")
            rows.append(row)
    return fields, rows


def number(value, label, minimum=None, maximum=None, integer=False):
    try:
        exact = Decimal(str(value))
    except (TypeError, ValueError, InvalidOperation):
        raise ValueError(f"{label}: expected a number") from None
    if not exact.is_finite():
        raise ValueError(f"{label}: nonfinite number")
    if minimum is not None and exact < Decimal(str(minimum)):
        raise ValueError(f"{label}: below {minimum}")
    if maximum is not None and exact > Decimal(str(maximum)):
        raise ValueError(f"{label}: above {maximum}")
    if integer:
        if exact != exact.to_integral_value():
            raise ValueError(f"{label}: expected integer")
        return int(exact)
    result = float(exact)
    if not math.isfinite(result):
        raise ValueError(f"{label}: outside finite float range")
    if exact != 0 and result == 0:
        raise ValueError(f"{label}: nonzero value underflows float range")
    return result


def band(value, unit):
    if value is None:
        return "unknown"
    if unit not in ("TPM", "nTPM"):
        return "measured_no_tpm_threshold"
    if value == 0:
        return "undetected"
    if value < .1:
        return "trace"
    if value < 1:
        return "very_low"
    if value < 5:
        return "detectable"
    return "clear"


def fingerprint(path):
    return {"name": Path(path).name, "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest()}


def run(args):
    threshold = number(args.fdr_threshold, "FDR threshold", 0, 1)
    fields, screen = read_table(args.screen, REQUIRED)
    if not screen:
        raise ValueError("screen: no records")
    if set(fields) & set(ADDED):
        raise ValueError("screen: reserved output column present")
    seen, ranks = set(), []
    for row in screen:
        gene = row["gene"]
        if gene in seen:
            raise ValueError(f"screen: duplicate gene {gene}")
        seen.add(gene)
        ranks.append(int(number(row["rank"], f"{gene} rank", 1, integer=True)))
        for key in ("pvalue", "fdr"):
            number(row[key], f"{gene} {key}", 0, 1)
        number(row["lfc"], f"{gene} lfc")
        if row.get("score"):
            number(row["score"], f"{gene} score")
        total = number(row["total_sgrna"], f"{gene} total_sgrna", 1, integer=True)
        number(row["good_sgrna"], f"{gene} good_sgrna", 0, total, integer=True)
    expressions, aliases = collections.defaultdict(list), collections.defaultdict(list)
    provenance = {"screen": fingerprint(args.screen)}
    if args.expression:
        if not args.unit or not args.expression_source or not args.expression_source.strip():
            raise ValueError("expression requires --unit and --expression-source")
        _, rows = read_table(args.expression, ("gene", "value"))
        for index, row in enumerate(rows, 2):
            value = None if row["value"] == "" else number(
                row["value"], f"expression row {index}", None if args.unit == "other" else 0)
            expressions[row["gene"]].append((index, value))
        provenance["expression"] = fingerprint(args.expression)
    elif args.unit or args.expression_source:
        raise ValueError("--unit/--expression-source require --expression")
    if args.aliases:
        _, rows = read_table(args.aliases, ("alias", "gene", "source"))
        for row in rows:
            if not row["gene"] or not row["source"]:
                raise ValueError("alias mappings require nonempty gene and source")
            aliases[row["alias"]].append((row["gene"], row["source"]))
        provenance["aliases"] = fingerprint(args.aliases)
    result, statuses, bands, measured = [], collections.Counter(), collections.Counter(), []
    for index, row in enumerate(screen, 2):
        original = row["gene"]
        resolved, source, expression_rows, value = original, "", "", None
        status = "unmatched" if args.expression else "not_provided"
        if args.expression:
            if original in expressions:
                status = "direct"
            elif original in aliases:
                targets = {target for target, _ in aliases[original]}
                source = "; ".join(sorted({s for _, s in aliases[original]}))
                if len(targets) > 1:
                    status, resolved = "ambiguous_alias", ""
                else:
                    resolved = next(iter(targets))
                    status = "alias" if resolved in expressions else "unmatched"
            if status in ("direct", "alias"):
                entries = expressions[resolved]
                expression_rows = ";".join(str(i) for i, _ in entries)
                if len(entries) > 1:
                    status = "ambiguous_expression"
                elif entries[0][1] is None:
                    status = "missing_value"
                else:
                    value = entries[0][1]
        expression_band = band(value, args.unit)
        statuses[status] += 1
        bands[expression_band] += 1
        if value is not None:
            measured.append(value)
        result.append(dict(row, screen_row=index, original_gene=original,
                           resolved_gene=resolved, match_status=status, alias_source=source,
                           expression_rows=expression_rows,
                           expression_value="" if value is None else format(value, ".17g"),
                           expression_unit=args.unit or "", expression_band=expression_band,
                           significance="significant" if Decimal(row["fdr"]) <= Decimal(str(args.fdr_threshold)) else "exploratory",
                           good_sgrna_fraction=format(int(Decimal(row["good_sgrna"])) / int(Decimal(row["total_sgrna"])), ".17g")))
    qc = {"script_version": VERSION, "cell_line": args.cell_line, "contrast": args.contrast,
          "expression_source": args.expression_source, "expression_unit": args.unit,
          "input_provenance": provenance, "fdr_threshold": threshold,
          "screen_gene_count": len(screen), "match_status_counts": dict(sorted(statuses.items())),
          "expression_band_counts": dict(sorted(bands.items())),
          "matched_measured_count": len(measured), "unknown_expression_count": len(screen)-len(measured),
          "measured_zero_count": sum(v == 0 for v in measured),
          "expression_summary": {"n": len(measured), "min": min(measured) if measured else None,
                                 "max": max(measured) if measured else None,
                                 "mean": statistics.mean(measured) if measured else None},
          "significant_count": sum(r["significance"] == "significant" for r in result),
          "rank_qc": {"minimum": min(ranks), "maximum": max(ranks),
                      "duplicate_ranks": sorted(k for k,v in collections.Counter(ranks).items() if v > 1),
                      "missing_within_observed_range_count": max(ranks)-min(ranks)+1-len(set(ranks))},
          "duplicate_expression_identifiers": sorted(k for k,v in expressions.items() if len(v)>1),
          "limitations": ["Exact case-sensitive identifiers; supplied aliases are not independently verified.",
                          "No guide-level or replicate-level consistency test; no statistical recomputation.",
                          "No expression ranking bonus; no automatic candidate selection.",
                          "Counts describe supplied screen only; rank gaps do not prove missing experiments."]}
    out = Path(args.out)
    if out.exists() and any(out.iterdir()):
        raise ValueError("output directory must be new or empty; refusing overwrite")
    out.mkdir(parents=True, exist_ok=True)
    with (out / "merged.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields + list(ADDED), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    (out / "qc.json").write_text(json.dumps(qc, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
    return qc


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--screen", required=True)
    result.add_argument("--expression")
    result.add_argument("--aliases")
    result.add_argument("--unit", choices=("TPM", "nTPM", "log2TPM1", "counts", "other"))
    result.add_argument("--expression-source", help="Release/file and model ID; exclude credentials")
    result.add_argument("--cell-line", required=True)
    result.add_argument("--contrast", required=True, help="Explicit numerator/denominator, selected arm, phenotype direction")
    result.add_argument("--fdr-threshold", default="0.05")
    result.add_argument("--out", required=True)
    return result


def main():
    args = parser().parse_args()
    if not args.cell_line.strip() or not args.contrast.strip():
        raise SystemExit("error: cell line and contrast cannot be blank")
    try:
        run(args)
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
