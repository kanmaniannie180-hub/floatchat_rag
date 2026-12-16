"""Metrics, and the saved results. No model and no retriever is run here."""
import json
import math
import unittest

from eval import metrics
from eval import run_retrieval as R


class Metrics(unittest.TestCase):
    ranking, relevant = ["a", "x", "b", "y"], {"a", "b", "c"}

    def test_values(self):
        self.assertEqual(metrics.precision_at(self.ranking, self.relevant, 5), 2 / 5)
        self.assertEqual(metrics.recall_at(self.ranking, self.relevant, 2), 1 / 3)
        self.assertEqual(metrics.mrr(["x", "b"], self.relevant, 30), 0.5)
        self.assertEqual(metrics.mrr(["x", "b"], self.relevant, 1), 0.0)
        want = (1 + 1 / math.log2(4)) / (1 + 1 / math.log2(3) + 1 / math.log2(4))
        self.assertAlmostEqual(metrics.ndcg_at(self.ranking, self.relevant, 10), want)
        self.assertEqual(metrics.ndcg_at(["a", "b"], {"a", "b"}, 10), 1.0)

    def test_bootstrap_repeats_and_keeps_pairs_together(self):
        w = metrics.bootstrap_weights(["p", "p", "q", "r"], 200, 1)
        self.assertTrue((w[:, 0] == w[:, 1]).all())
        self.assertTrue((w == metrics.bootstrap_weights(["p", "p", "q", "r"], 200, 1)).all())
        mean, low, high = metrics.mean_ci([1, 1, 1, 1], w)
        self.assertEqual((mean, low, high), (1.0, 1.0, 1.0))

    def test_a_correction_needs_a_date_and_a_reason(self):
        labels = {"c01": ["a", "b"]}
        out = R.apply_corrections(labels, [{"date": "2027-01-01", "id": "c01", "add": ["z"],
                                            "remove": ["a"], "reason": "why"}])
        self.assertEqual(out, {"c01": ["b", "z"]})
        self.assertEqual(labels, {"c01": ["a", "b"]})
        with self.assertRaises(ValueError):
            R.apply_corrections(labels, [{"id": "c01", "add": ["z"]}])


class SavedResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = json.loads(R.SNAPSHOT.read_text(encoding="utf8"))
        cls.config = json.loads(R.CONFIG.read_text(encoding="utf8"))

    def test_labels_were_not_edited_after_the_run(self):
        manifest = json.loads((R.HERE.parent / "data" / "text_corpus" / "manifest.json")
                              .read_text(encoding="utf8"))
        ids = [row.split("\t")[0] for row in manifest["chunks"]]
        self.assertEqual(R.current_labels(ids), self.snapshot["labels"])
        self.assertEqual(R.digest(self.snapshot["labels"]), self.config["labels_sha256"])

    def test_questions_and_corpus_are_the_ones_that_were_run(self):
        text = (R.HERE / "questions_v2.jsonl").read_text(encoding="utf8")
        self.assertEqual(R.hashlib.sha256(text.encode()).hexdigest(), self.config["questions_sha256"])

    def test_saved_metrics_follow_from_the_saved_rankings(self):
        saved = json.loads(R.METRICS.read_text(encoding="utf8"))
        again = json.loads(json.dumps(R.score(R.jsonl(R.RANKINGS), self.snapshot["labels"])))
        for split in R.SPLITS:
            self.assertEqual(again[split]["main"]["per_question"],
                             saved["labels_as_run"][split]["main"]["per_question"])
        self.assertTrue(saved["status"].startswith("provisional"))


if __name__ == "__main__":
    unittest.main()
