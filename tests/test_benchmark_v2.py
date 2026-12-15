import collections
import hashlib
import json
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "eval"


def load(name):
    with open(HERE / name, encoding="utf8") as f:
        return [json.loads(line) for line in f]


def sha(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


class Benchmark(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load("questions_v2.jsonl")
        cls.legacy = {q["id"]: q for q in load("questions.jsonl")}
        lines = (HERE / "heldout_ids.txt").read_text(encoding="utf8").splitlines()
        cls.held = dict(l.split("\t") for l in lines if not l.startswith("#"))
        cls.held_lines = lines

    def test_counts(self):
        self.assertEqual(len(self.rows), 150)
        self.assertEqual(collections.Counter(r["category"] for r in self.rows),
                         {"concept": 50, "numeric": 60, "mixed": 25, "unanswerable": 15})
        self.assertEqual(len({r["id"] for r in self.rows}), 150)
        self.assertEqual(len({r["question"] for r in self.rows}), 150)

    def test_split_is_50_development_and_100_held_out(self):
        self.assertEqual(len(self.held), 100)
        dev = [r for r in self.rows if r["id"] not in self.held]
        self.assertEqual(len(dev), 50)
        by = collections.Counter((r["category"], r["id"] in self.held) for r in self.rows)
        self.assertEqual(by[("concept", True)], 33)
        self.assertEqual(by[("numeric", True)], 40)
        self.assertEqual(by[("mixed", True)], 17)
        self.assertEqual(by[("unanswerable", True)], 10)

    def test_paraphrases_stay_on_the_same_side(self):
        sides = collections.defaultdict(set)
        for r in self.rows:
            sides[r["group"]].add(r["id"] in self.held)
        self.assertTrue(all(len(s) == 1 for s in sides.values()))
        pairs = collections.Counter(r["group"] for r in self.rows)
        self.assertGreaterEqual(sum(1 for n in pairs.values() if n == 2), 13)

    def test_held_out_list_matches_the_questions_and_its_own_hash(self):
        by_id = {r["id"]: r for r in self.rows}
        for qid, digest in self.held.items():
            self.assertEqual(digest, sha(by_id[qid]["question"]), qid)
        body = "\n".join(l for l in self.held_lines if not l.startswith("#"))
        self.assertEqual(self.held_lines[-1], "# list sha256 " + sha(body))

    def test_legacy_references_are_unchanged(self):
        for r in self.rows:
            if r.get("source") == "legacy":
                old = self.legacy[r["legacy_id"]]
                self.assertEqual((r["question"], r["reference"], r["method"]),
                                 (old["question"], old["reference"], old["method"]), r["id"])
        self.assertEqual(sum(r.get("source") == "legacy" for r in self.rows), 30)

    def test_profile_retrieval_set_is_the_legacy_one_unchanged(self):
        want = [l for l in open(HERE / "questions.jsonl", encoding="utf8")
                if json.loads(l)["category"] == "retrieval"]
        got = open(HERE / "profile_retrieval.jsonl", encoding="utf8").readlines()
        self.assertEqual(got, want)
        self.assertEqual(len(got), 15)

    def test_styles(self):
        for cat in ("concept", "mixed"):
            styles = collections.Counter(r["style"] for r in self.rows if r["category"] == cat)
            self.assertEqual(set(styles), {"exact", "everyday"})
            self.assertLessEqual(abs(styles["exact"] - styles["everyday"]), 1)
        for r in self.rows:
            if r["category"] in ("numeric", "unanswerable"):
                self.assertIsNone(r["style"])

    def test_unanswerable_covers_the_data_gap_years(self):
        gap = [r for r in self.rows if r["category"] == "unanswerable"
               and "2010 to 2022" in r["reference"]["reason"]]
        self.assertEqual(len(gap), 8)
        for r in gap:
            years = [int(y) for y in re.findall(r"\b(20\d\d)\b", r["question"])]
            self.assertTrue(any(2010 <= y <= 2022 for y in years), r["question"])
        for r in self.rows:
            if r["category"] == "unanswerable":
                self.assertTrue(r["reference"]["refuse"])

    def test_reference_shapes(self):
        for r in self.rows:
            if r["category"] == "concept":
                self.assertIsNone(r["reference"])
            elif r["category"] == "mixed":
                self.assertIn("data", r["reference"])
            elif r["category"] == "numeric":
                self.assertNotEqual(r["reference"], None)
                self.assertFalse(isinstance(r["reference"], float) and r["reference"] != r["reference"])

    @unittest.skipUnless((HERE.parent / "views" / "data" / "raw").exists(), "raw data missing")
    def test_files_are_reproducible_from_the_raw_data(self):
        import subprocess
        import sys
        r = subprocess.run([sys.executable, "-m", "eval.build_questions", "--check"],
                           cwd=HERE.parent, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])


if __name__ == "__main__":
    unittest.main()
