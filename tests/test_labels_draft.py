import json
import unittest
from pathlib import Path

from eval import labels_draft as D

ROOT = Path(__file__).resolve().parents[1]


class DraftLabels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        manifest = json.loads((ROOT / "data" / "text_corpus" / "manifest.json").read_text(encoding="utf8"))
        cls.ids = [row.split("\t")[0] for row in manifest["chunks"]]
        with open(ROOT / "eval" / "questions_v2.jsonl", encoding="utf8") as f:
            cls.questions = {r["id"]: r for r in map(json.loads, f)}

    def resolve(self, prefix):
        hits = [i for i in self.ids if i.startswith(prefix + ":")]
        self.assertEqual(len(hits), 1, prefix)
        return hits[0]

    def test_every_concept_and_mixed_question_is_labelled_or_listed_as_unsupported(self):
        want = {q for q, r in self.questions.items() if r["category"] in ("concept", "mixed")}
        self.assertEqual(len(want), 75)
        self.assertEqual(set(D.LABELS) | set(D.UNSUPPORTED), want)
        self.assertFalse(set(D.LABELS) & set(D.UNSUPPORTED))

    def test_every_label_resolves_to_exactly_one_frozen_chunk(self):
        for qid, parts in D.LABELS.items():
            for _, labels in parts:
                self.assertTrue(labels, qid)
                for prefix, role, why in labels:
                    self.resolve(prefix)
                    self.assertIn(role, ("answers", "part"))
                    self.assertTrue(why.strip())

    def test_paraphrase_pairs_have_the_same_labels(self):
        by_group = {}
        for qid, r in self.questions.items():
            if r["category"] in ("concept", "mixed") and qid in D.LABELS:
                by_group.setdefault(r["group"], []).append(qid)
        for group, qids in by_group.items():
            if len(qids) == 2:
                a, b = ({p for _, ls in D.LABELS[q] for p, _, _ in ls} for q in qids)
                self.assertEqual(a, b, qids)

    def test_two_near_misses_per_batch_and_never_labelled_for_their_question(self):
        self.assertEqual(sorted(D.NEAR_MISSES), list(range(1, 9)))
        for n, items in D.NEAR_MISSES.items():
            self.assertEqual(len(items), 2, n)
            for qid, prefix, why in items:
                self.resolve(prefix)
                labelled = {p for _, ls in D.LABELS.get(qid, []) for p, _, _ in ls}
                self.assertNotIn(prefix, labelled, (qid, prefix))
                self.assertTrue(why.strip())

    def test_labels_are_ai_checked_and_not_human_reviewed(self):
        records = list(D.records())
        self.assertEqual(len(records), 75)
        self.assertEqual({(r["status"], r["human_reviewed"]) for r in records}, {("ai_checked", False)})

    def test_counts_match_the_readme_and_no_question_lists_a_chunk_twice_in_a_part(self):
        def pairs(labels):
            return {(q, p) for q, parts in labels.items() for _, ls in parts for p, _, _ in ls}
        self.assertEqual(len(pairs(D.DRAFT_LABELS)), 164)
        self.assertEqual(len(pairs(D.LABELS)), 266)
        for qid, parts in D.LABELS.items():
            for _, labels in parts:
                self.assertEqual(len(labels), len({x[0] for x in labels}), qid)

    def test_nothing_is_approved_yet(self):
        self.assertFalse((ROOT / "eval" / "labels.jsonl").exists())


if __name__ == "__main__":
    unittest.main()
