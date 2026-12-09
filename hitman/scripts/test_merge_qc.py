import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("merge_qc.py")
HEADER = "gene,rank,lfc,pvalue,fdr,good_sgrna,total_sgrna\n"


class MergeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.screen = self.root / "screen.csv"
        self.screen.write_text(HEADER + "A,1,2,0.001,0.01,3,4\nB,2,-1,0.2,0.8,1,4\n")

    def invoke(self, expression=None, aliases=None, unit="TPM", out="out", expected=0,
               source="synthetic fixture v1"):
        command = [sys.executable, str(SCRIPT), "--screen", str(self.screen),
                   "--cell-line", "test-line", "--contrast", "low/input pos: decreased signal", "--out", str(self.root/out)]
        if expression is not None:
            path = self.root/"expression.tsv"
            path.write_text(expression)
            command += ["--expression", str(path), "--unit", unit, "--expression-source", source]
        if aliases is not None:
            path = self.root/"aliases.csv"
            path.write_text(aliases)
            command += ["--aliases", str(path)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        if expected:
            self.assertFalse((self.root/out/"merged.tsv").exists())
            return result
        with (self.root/out/"merged.tsv").open() as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        qc = json.loads((self.root/out/"qc.json").read_text())
        self.assertEqual(sum(qc["match_status_counts"].values()), len(rows))
        self.assertEqual(sum(qc["expression_band_counts"].values()), len(rows))
        self.assertEqual(qc["matched_measured_count"]+qc["unknown_expression_count"], len(rows))
        return rows, qc

    def test_zero_is_not_missing(self):
        rows, qc = self.invoke("gene\tvalue\nA\t0\n")
        self.assertEqual([r["match_status"] for r in rows], ["direct", "unmatched"])
        self.assertEqual([r["expression_value"] for r in rows], ["0", ""])
        self.assertEqual(qc["measured_zero_count"], 1)

    def test_alias_and_ambiguous_alias(self):
        rows, _ = self.invoke("gene\tvalue\nX\t3\nY\t10\n", "alias,gene,source\nA,X,curated\nB,X,curated\nB,Y,curated\n")
        self.assertEqual(rows[0]["match_status"], "alias")
        self.assertEqual(rows[0]["original_gene"], "A")
        self.assertEqual(rows[0]["resolved_gene"], "X")
        self.assertEqual(rows[1]["match_status"], "ambiguous_alias")
        self.assertEqual(rows[1]["expression_value"], "")

    def test_duplicate_expression_even_equal_and_blank(self):
        rows, _ = self.invoke("gene\tvalue\nA\t3\nA\t3\nB\t\n")
        self.assertEqual([r["match_status"] for r in rows], ["ambiguous_expression", "missing_value"])

    def test_transformed_unit_no_tpm_threshold(self):
        rows, _ = self.invoke("gene\tvalue\nA\t0\nB\t0.05\n", unit="log2TPM1")
        self.assertEqual({r["expression_band"] for r in rows}, {"measured_no_tpm_threshold"})

    def test_optional_expression_and_determinism(self):
        rows, _ = self.invoke()
        self.assertEqual({r["match_status"] for r in rows}, {"not_provided"})
        self.invoke(out="out2")
        for name in ("merged.tsv", "qc.json"):
            self.assertEqual((self.root/"out"/name).read_bytes(), (self.root/"out2"/name).read_bytes())

    def test_expression_alias_determinism_and_original_fields(self):
        self.screen.write_text(HEADER.rstrip()+",score\nA,1,2.000,0.001,0.01,3,4,0.7\nB,2,-1,0.2,0.8,1,4,0.3\n")
        aliases = "alias,gene,source\nA,X,curated\n"
        expression = "gene\tvalue\nX\t3\nB\t100\n"
        first, _ = self.invoke(expression, aliases)
        self.invoke(expression, aliases, out="repeat")
        for name in ("merged.tsv", "qc.json"):
            self.assertEqual((self.root/"out"/name).read_bytes(), (self.root/"repeat"/name).read_bytes())
        changed, _ = self.invoke("gene\tvalue\nX\t100\nB\t3\n", aliases, out="changed")
        with self.screen.open() as handle:
            original = list(csv.DictReader(handle))
        for i, row in enumerate(original):
            for field, value in row.items():
                self.assertEqual(first[i][field], value)
                self.assertEqual(changed[i][field], value)

    def test_bad_screen_values(self):
        for record in ("A,1,2,0.001,1.1,3,4", "A,1,NaN,0.001,0.01,3,4",
                       "A,1,2,0.001,0.01,5,4", "A,1,2,0.001,0.01,0,0",
                       "A,1,2,0.001,0.01,1.5,4"):
            with self.subTest(record=record):
                self.screen.write_text(HEADER+record+"\n")
                self.invoke(expected=2)

    def test_duplicate_screen_rejected(self):
        self.screen.write_text(HEADER+"A,1,2,0.001,0.01,3,4\nA,2,1,0.2,0.3,1,4\n")
        self.invoke(expected=2)

    def test_bad_expression_rejected(self):
        for value in ("NaN", "inf", "-1", "1e-400", "-1e-400", "1e400"):
            with self.subTest(value=value):
                self.invoke("gene\tvalue\nA\t"+value+"\n", expected=2)

    def test_large_finite_mean(self):
        _, qc = self.invoke("gene\tvalue\nA\t1e308\nB\t1e308\n")
        self.assertEqual(qc["expression_summary"]["mean"], 1e308)

    def test_exact_integer_and_bound_validation(self):
        for record in ("A,3.0000000000000001,2,0.001,0.01,3,4",
                       "A,1,2,0.001,1.0000000000000001,3,4",
                       "A,1,2,0.001,0.01,3.0000000000000001,4",
                       "A,1,2,-1e-400,0.01,3,4"):
            with self.subTest(record=record):
                self.screen.write_text(HEADER+record+"\n")
                self.invoke(expected=2)
        self.screen.write_text(HEADER+"A,9007199254740993,2,0.001,0.01,9007199254740993,9007199254740993\nB,9007199254740994,1,0.2,0.8,1,4\n")
        rows, qc = self.invoke()
        self.assertEqual(qc["rank_qc"]["minimum"], 9007199254740993)
        self.assertEqual(qc["rank_qc"]["maximum"], 9007199254740994)
        self.assertEqual(qc["rank_qc"]["duplicate_ranks"], [])
        self.assertEqual(rows[0]["good_sgrna_fraction"], "1")

    def test_exact_fdr_threshold(self):
        self.screen.write_text(HEADER+"A,1,2,0.001,0.050000000000000001,3,4\n")
        rows, _ = self.invoke()
        self.assertEqual(rows[0]["significance"], "exploratory")

    def test_blank_expression_source(self):
        self.invoke("gene\tvalue\nA\t1\n", source="   ", expected=2)

    def test_tpm_boundaries_and_no_ranking_bonus(self):
        self.screen.write_text(HEADER+"".join(f"G{i},{i+1},1,0.01,0.05,3,4\n" for i in range(6)))
        rows, _ = self.invoke("gene\tvalue\n"+"".join(f"G{i}\t{v}\n" for i,v in enumerate((0,.05,.1,1,5,100))))
        self.assertEqual([r["expression_band"] for r in rows], ["undetected", "trace", "very_low", "detectable", "clear", "clear"])
        self.assertEqual([r["gene"] for r in rows], [f"G{i}" for i in range(6)])
        self.assertTrue(all(r["significance"] == "significant" for r in rows))


if __name__ == "__main__":
    unittest.main()
