import json
import unittest
from pathlib import Path

import numpy as np

from rag3 import retrievers as R

ROOT = Path(__file__).resolve().parents[1]
MODELS = all((ROOT / "models" / m / "onnx" / "model.onnx").exists()
             for m in ("all-MiniLM-L6-v2", "ms-marco-MiniLM-L6-v2"))
need_models = unittest.skipUnless(MODELS, "run: python -m rag3.models fetch all")
INDEX = (ROOT / "data" / "text_corpus" / "embeddings.npy").exists()
need_index = unittest.skipUnless(MODELS and INDEX, "run: python -m rag3.index build")

DOCS = {
    "a": "the cat sat on the mat",
    "b": "stock markets fell sharply as interest rates rose",
    "c": "a kitten and a cat played on the rug",
    "d": "salinity sensor drift adjustment in delayed mode",
    "e": "interest rates and stock prices",
}


class BM25(unittest.TestCase):
    def setUp(self):
        self.bm = R.BM25Retriever(list(DOCS), list(DOCS.values()))

    def test_ranks_matching_documents_first(self):
        hits = self.bm.retrieve("cat on the mat", 5)
        self.assertEqual(hits[0].chunk_id, "a")
        self.assertEqual({h.chunk_id for h in hits}, {"a", "c"})

    def test_scores_descend_and_zero_matches_are_dropped(self):
        hits = self.bm.retrieve("interest rates", 5)
        self.assertEqual([h.chunk_id for h in hits], ["e", "b"])  # shorter document wins
        self.assertGreaterEqual(hits[0].score, hits[1].score)
        self.assertEqual(self.bm.retrieve("zebra", 5), [])

    def test_known_score(self):
        # one-term query on a 5-document corpus, checked by hand
        n, df = 5, 1
        idf = np.log(1 + (n - df + 0.5) / (df + 0.5))
        lengths = [len(R.tokenize(t)) for t in DOCS.values()]
        avg = sum(lengths) / n
        tf, dl = 1, len(R.tokenize(DOCS["d"]))
        want = idf * tf * 2.5 / (tf + 1.5 * (0.25 + 0.75 * dl / avg))
        self.assertAlmostEqual(self.bm.retrieve("salinity", 1)[0].score, want, places=9)

    def test_ties_break_by_corpus_order(self):
        bm = R.BM25Retriever(["x", "y"], ["same words", "same words"])
        self.assertEqual([h.chunk_id for h in bm.retrieve("same", 2)], ["x", "y"])


class Fusion(unittest.TestCase):
    def test_rrf_arithmetic(self):
        fused = dict(R.rrf([["a", "b", "c"], ["b", "d", "a"]], k=60))
        self.assertAlmostEqual(fused["a"], 1 / 61 + 1 / 63)
        self.assertAlmostEqual(fused["b"], 1 / 62 + 1 / 61)
        self.assertAlmostEqual(fused["c"], 1 / 63)
        self.assertAlmostEqual(fused["d"], 1 / 62)
        self.assertEqual([c for c, _ in R.rrf([["a", "b", "c"], ["b", "d", "a"]])],
                         ["b", "a", "d", "c"])

    def test_constants_match_the_spec(self):
        self.assertEqual((R.RRF_K, R.POOL), (60, 30))

    def test_hybrid_takes_top_30_of_each(self):
        class Fake:
            def __init__(self, name, ids):
                self.name, self.ids, self.asked = name, ids, None

            def retrieve(self, q, k):
                self.asked = k
                return [R.Hit(i, 1.0) for i in self.ids[:k]]

        ids = [f"c{i:02d}" for i in range(100)]
        bm, de = Fake("bm25", ids), Fake("dense", ids[::-1])
        hy = R.HybridRetriever(bm, type("D", (), {"ids": ids, "retrieve": de.retrieve})())
        out = hy.retrieve("q", 100)
        self.assertEqual(bm.asked, 30)
        self.assertEqual(de.asked, 30)
        self.assertEqual(len(out), 60)  # disjoint pools: 30 + 30
        self.assertEqual(len(hy.retrieve("q", 30)), 30)


@need_models
class Models(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from rag3.onnx_models import CrossEncoder, Embedder
        cls.emb, cls.ce = Embedder(), CrossEncoder()

    def test_embeddings_are_unit_length_and_repeat_exactly(self):
        a = self.emb.encode(list(DOCS.values()))
        b = self.emb.encode(list(DOCS.values()))
        self.assertTrue(np.array_equal(a, b))
        self.assertTrue(np.allclose(np.linalg.norm(a, axis=1), 1, atol=1e-5))

    def test_embedding_is_independent_of_batch_companions(self):
        alone = self.emb.encode([DOCS["a"]])[0]
        mixed = self.emb.encode(list(DOCS.values()))[0]
        self.assertTrue(np.allclose(alone, mixed, atol=1e-5))

    def test_dense_search_is_exact_and_semantic(self):
        vectors = self.emb.encode(list(DOCS.values()))
        dense = R.DenseRetriever(list(DOCS), vectors, self.emb)
        hits = dense.retrieve("a kitten on a mat", 5)
        self.assertEqual(len(hits), 5)  # every vector scored
        self.assertIn(hits[0].chunk_id, {"a", "c"})
        brute = vectors @ self.emb.encode(["a kitten on a mat"])[0]
        self.assertEqual([h.chunk_id for h in hits], [list(DOCS)[i] for i in R.rank_order(brute)])
        self.assertEqual(hits, dense.retrieve("a kitten on a mat", 5))

    def test_long_input_is_truncated_not_rejected(self):
        self.assertEqual(self.emb.encode(["word " * 2000]).shape, (1, 384))

    def test_cross_encoder_prefers_the_relevant_passage(self):
        s = self.ce.score("how is salinity sensor drift handled?",
                          [DOCS["d"], DOCS["b"]])
        self.assertGreater(s[0], s[1])

    def test_rerank_keeps_at_most_8_and_top5_is_a_prefix(self):
        vectors = self.emb.encode(list(DOCS.values()))
        bm = R.BM25Retriever(list(DOCS), list(DOCS.values()))
        hy = R.HybridRetriever(bm, R.DenseRetriever(list(DOCS), vectors, self.emb))
        rr = R.HybridRerankRetriever(hy, self.ce, DOCS)
        top8, top3 = rr.retrieve("cat", 8), rr.retrieve("cat", 3)
        self.assertLessEqual(len(top8), 8)
        self.assertEqual([h.chunk_id for h in top8[:3]], [h.chunk_id for h in top3])


@need_index
class RealIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.all = R.build_all()
        cls.ids = {json.loads(l)["id"] for l in
                   open(ROOT / "data" / "text_corpus" / "chunks.jsonl", encoding="utf8")}

    def test_every_retriever_returns_known_ids_and_repeats(self):
        # Deliberately unlike any benchmark question (see eval/README.md).
        q = "netCDF global attribute naming conventions"
        for name, r in self.all.items():
            first, second = r.retrieve(q, 5), r.retrieve(q, 5)
            self.assertEqual(first, second, name)
            self.assertTrue(first and all(h.chunk_id in self.ids for h in first), name)
            scores = [h.score for h in first]
            self.assertEqual(scores, sorted(scores, reverse=True), name)


if __name__ == "__main__":
    unittest.main()
