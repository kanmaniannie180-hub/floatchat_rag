"""The LangChain baseline retriever: valid chunk IDs, deterministic, no network."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

import tests
from rag3.langchain_baseline import LangChainBaseline, OnnxMiniLMEmbeddings

ROOT = Path(__file__).resolve().parents[1]
MODELS = (ROOT / "models" / "all-MiniLM-L6-v2" / "onnx" / "model.onnx").exists()
INDEX = (ROOT / "data" / "text_corpus" / "embeddings.npy").exists()
need_index = unittest.skipUnless(MODELS and INDEX, "run: python -m rag3.models fetch all; python -m rag3.index build")

DOCS = {"um:p1:s1:00:aaaaaaaa": "QC flag 4 means bad data that are not adjustable",
        "um:p1:s1:01:bbbbbbbb": "the global range test accepts temperature from -2.5 to 40",
        "qc:p2:s2:00:cccccccc": "DATA_MODE A means real-time data with adjusted values",
        "qc:p2:s2:01:dddddddd": "the stuck value test flags a profile whose values do not change",
        "profile:1900121_1": "float 1900121 cycle 1 surface temperature 29.5"}
QUERIES = ["What does QC flag 4 mean?", "Which test flags stuck values?", "DATA_MODE A", "temperature range"]


class HashEmbedder:
    """A stand-in for the ONNX embedder: a fixed vector per word, no model, no network."""
    def __init__(self):
        self.calls = 0

    def encode(self, texts):
        self.calls += 1
        out = []
        for t in texts:
            v = np.zeros(16)
            for w in t.lower().split():
                v[sum(map(ord, w)) % 16] += 1
            out.append(v / max(np.linalg.norm(v), 1e-9))
        return np.array(out)


def flush_langchain_tracers():
    """Send anything LangChain queued for LangSmith now (the guard refuses and records it).
    Flushes only a client LangChain already made: making one would itself contact LangSmith."""
    from langchain_core.tracers.langchain import wait_for_all_tracers
    wait_for_all_tracers()


def small(embedder=None):
    return LangChainBaseline(list(DOCS), list(DOCS.values()), OnnxMiniLMEmbeddings(embedder or HashEmbedder()))


def rankings(retriever, queries=QUERIES, k=30):
    return [[h.chunk_id for h in retriever.retrieve(q, k)] for q in queries]


class WrapperTest(unittest.TestCase):
    def test_returns_valid_unique_chunk_ids(self):
        r = small()
        for part in (r, r.bm25, r.dense):
            for q in QUERIES:
                ids = [h.chunk_id for h in part.retrieve(q, 30)]
                self.assertTrue(ids, (part.name, q))
                self.assertLessEqual(set(ids), set(DOCS), part.name)
                self.assertEqual(len(ids), len(set(ids)), part.name)
        self.assertEqual(len(r.retrieve(QUERIES[0], 2)), 2)

    def test_the_ensemble_combines_both_components(self):
        r = small()
        for q in QUERIES:
            self.assertLessEqual(set(rankings(r.bm25, [q])[0]) | set(rankings(r.dense, [q])[0]),
                                 set(rankings(r, [q])[0]))

    def test_embeddings_reuse_known_vectors_and_encode_the_rest(self):
        embedder = HashEmbedder()
        known = {"a b": np.array([1.0, 0.0])}
        e = OnnxMiniLMEmbeddings(embedder, known)
        self.assertEqual(e.embed_documents(["a b"]), [[1.0, 0.0]])
        self.assertEqual(embedder.calls, 0)
        self.assertEqual(len(e.embed_documents(["a b", "c d"])[1]), 16)
        self.assertEqual(len(e.embed_query("a b")), 16)       # queries are always encoded
        self.assertTrue(all(isinstance(x, float) for x in e.embed_query("x")))

    def test_deterministic_across_two_builds(self):
        self.assertEqual(rankings(small()), rankings(small()))
        r = small()
        self.assertEqual(rankings(r), rankings(r))

    def test_no_network_even_with_langsmith_tracing_requested(self):
        """In a fresh process (langsmith caches the environment), with the suite's network
        guard installed and LangSmith tracing asked for: the guard records no attempt."""
        code = ("import sys; sys.path.insert(0, sys.argv[1])\n"
                "import tests\n"
                "from tests.test_langchain_baseline import small, rankings, flush_langchain_tracers\n"
                "r = small(); rankings(r); rankings(r.bm25); rankings(r.dense)\n"
                "flush_langchain_tracers()\n"
                "print('ATTEMPTS', len(tests.ATTEMPTS))")
        env = dict(os.environ, LANGSMITH_TRACING="true", LANGCHAIN_TRACING_V2="true",
                   LANGSMITH_API_KEY="lsv2_not_a_real_key")
        out = subprocess.run([sys.executable, "-I", "-c", code, str(ROOT)], capture_output=True,
                             text=True, env=env, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        self.assertIn("ATTEMPTS 0", out.stdout, out.stderr[-2000:])


@need_index
class FrozenCorpusTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from rag3 import corpus
        from rag3.langchain_baseline import build
        from rag3.retrievers import build_all
        cls.before = list(tests.ATTEMPTS)
        cls.ours = build_all()
        cls.lc = build(cls.ours["dense"].embedder)
        cls.ids = {c["id"] for c in corpus.load_chunks()}
        cls.queries = [q["question"] for q in map(json.loads, (ROOT / "eval" / "questions_v2.jsonl")
                                                   .read_text(encoding="utf8").splitlines())
                       if q["category"] == "concept"][:5]

    def test_valid_chunk_ids_from_the_frozen_corpus(self):
        for ids in rankings(self.lc, self.queries):
            self.assertEqual(len(ids), 30)
            self.assertLessEqual(set(ids), self.ids)
            self.assertEqual(len(ids), len(set(ids)))

    def test_deterministic_across_two_runs(self):
        self.assertEqual(rankings(self.lc, self.queries), rankings(self.lc, self.queries))

    def test_vector_component_matches_our_dense_retriever(self):
        """Same embeddings, exact cosine: LangChain's vector store ranks like rag3's dense."""
        self.assertEqual(rankings(self.lc.dense, self.queries), rankings(self.ours["dense"], self.queries))

    def test_no_network(self):
        rankings(self.lc, self.queries)
        flush_langchain_tracers()
        self.assertEqual(tests.ATTEMPTS, self.before)


class SavedResultsTest(unittest.TestCase):
    def test_results_name_the_frozen_corpus_and_versions(self):
        saved = json.loads((ROOT / "eval" / "results" / "langchain_baseline.json").read_text(encoding="utf8"))
        manifest = json.loads((ROOT / "data" / "text_corpus" / "manifest.json").read_text(encoding="utf8"))
        self.assertEqual(saved["config"]["corpus_hash"], manifest["corpus_hash"])
        self.assertTrue(saved["reproduced_stage5"])
        self.assertFalse(saved["config"]["langchain"]["tuned"])
        for lib in ("langchain-core", "langchain-community", "langchain-classic", "rank-bm25"):
            self.assertIn(lib, saved["config"]["versions"])
        self.assertEqual(len(saved["scores"]["ids"]), 50)


if __name__ == "__main__":
    unittest.main()
