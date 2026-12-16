import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CHUNKS = ROOT / "data" / "text_corpus" / "chunks.jsonl"
MANIFEST = ROOT / "data" / "text_corpus" / "manifest.json"
TOKENIZER = ROOT / "models" / "all-MiniLM-L6-v2" / "tokenizer.json"

need_tokenizer = unittest.skipUnless(TOKENIZER.exists(), "run: python -m rag3.models fetch tokenizers")
need_corpus = unittest.skipUnless(CHUNKS.exists(), "run: python -m rag3.corpus build")


@need_tokenizer
class PackingRules(unittest.TestCase):
    def setUp(self):
        from rag3 import chunking
        self.c = chunking

    def units(self, n, words=25):
        return [(" ".join(f"word{i}x{j}" for j in range(words)) + ".", 1 + i // 5)
                for i in range(n)]

    def test_chunks_fit_and_overlap_is_bounded(self):
        head = self.c.count_tokens(self.c.header("Doc", "1 Section"))
        out = self.c.pack_section(self.units(40), head)
        self.assertGreater(len(out), 3)
        for body, p0, p1 in out:
            self.assertLessEqual(head + self.c.count_tokens(body), self.c.TARGET_TOKENS)
            self.assertLessEqual(p0, p1)

    def test_no_chunk_is_only_overlap(self):
        head = self.c.count_tokens(self.c.header("Doc", "1 S"))
        out = self.c.pack_section(self.units(7), head)
        bodies = [b for b, _, _ in out]
        self.assertEqual(len(bodies), len(set(bodies)))
        last = bodies[-1].splitlines()
        self.assertTrue(any(line not in bodies[-2] for line in last))

    def test_oversize_paragraph_is_split(self):
        long = " ".join(f"w{i}" for i in range(1500)) + "."
        pieces = self.c.split_unit(long, 150)
        self.assertGreater(len(pieces), 5)
        self.assertTrue(all(self.c.count_tokens(p) <= 150 for p in pieces))

    def test_id_depends_on_text(self):
        a = self.c.build_chunk("um", "L", "1 S", "1", 0, "alpha beta", 3, 3)
        b = self.c.build_chunk("um", "L", "1 S", "1", 0, "alpha gamma", 3, 3)
        self.assertNotEqual(a["id"], b["id"])
        self.assertEqual(a["id"], self.c.build_chunk("um", "L", "1 S", "1", 0, "alpha beta", 3, 3)["id"])


class ProfileOrder(unittest.TestCase):
    def test_levels_are_sorted_by_pressure(self):
        from rag3 import profiles
        good = np.array([b"1", b"1", b"1", b"4"])
        arrays = {"PRES": np.array([[500.0, 3.0, 100.0, 1.0]]), "PRES_QC": np.array([good]),
                  "TEMP": np.array([[5.0, 20.0, 12.0, 99.0]]), "TEMP_QC": np.array([good]),
                  "PSAL": np.array([[34.0, 35.0, 34.5, 99.0]]), "PSAL_QC": np.array([good])}
        lv = profiles._levels(arrays, "", 0)
        self.assertEqual(list(lv.p), [3.0, 100.0, 500.0])  # the QC 4 level is dropped
        self.assertEqual(lv.t.iloc[0], 20.0)
        self.assertEqual(lv.t.iloc[-1], 5.0)

    @unittest.skipUnless((ROOT / "views" / "data" / "raw").exists(), "raw data missing")
    def test_summary_matches_benchmark_reference(self):
        from rag3 import profiles
        ref = next(json.loads(l) for l in open(ROOT / "eval" / "questions.jsonl", encoding="utf8")
                   if json.loads(l)["id"] == "q01")
        text = dict(profiles.profile_summaries())["1900121_1"]
        self.assertIn(f"temperature {ref['reference']:g} ", text)


@need_corpus
class CorpusFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chunks = [json.loads(l) for l in open(CHUNKS, encoding="utf8")]
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf8"))

    def test_ids_unique_and_fields_present(self):
        ids = [c["id"] for c in self.chunks]
        self.assertEqual(len(ids), len(set(ids)))
        for c in self.chunks:
            for k in ("id", "source", "page", "section", "text", "embed_text", "n_tokens"):
                self.assertIn(k, c)

    def test_every_chunk_fits_the_embedding_limit(self):
        self.assertLessEqual(max(c["n_tokens"] for c in self.chunks), 254)

    def test_chunks_match_committed_manifest(self):
        rows = [f"{c['id']}\t{hashlib.sha256(c['embed_text'].encode('utf8')).hexdigest()}"
                for c in self.chunks]
        self.assertEqual(rows, self.manifest["chunks"])
        self.assertEqual(hashlib.sha256("\n".join(rows).encode()).hexdigest(),
                         self.manifest["corpus_hash"])

    def test_one_summary_per_profile(self):
        self.assertEqual(sum(c["source"] == "profile" for c in self.chunks),
                         self.manifest["sources"]["profile"]["chunks"])


FROZEN_HASH = "5ba81d4c1c933f78447f53f967574d98c41e33347fc73dc68ac22a4638beadc3"
PDFS = [ROOT / "docs" / "reference" / n for n in
        ("argo-users-manual-v3.44.0.pdf", "argo-qc-manual-ctd-traj-v3.10.pdf")]


class FrozenCorpus(unittest.TestCase):
    def test_committed_manifest_has_the_frozen_hash(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf8"))
        self.assertEqual(manifest["corpus_hash"], FROZEN_HASH)

    @unittest.skipUnless(TOKENIZER.exists() and all(p.exists() for p in PDFS)
                         and (ROOT / "views" / "data" / "raw").exists(),
                         "needs the tokenizer, both reference PDFs and the raw data")
    def test_rebuild_matches_frozen_hash(self):
        r = subprocess.run([sys.executable, "-m", "rag3.corpus", "check"], cwd=ROOT,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class NoTorch(unittest.TestCase):
    def test_rag3_never_imports_torch(self):
        code = ("import sys, rag3.models, rag3.chunking, rag3.profiles, rag3.corpus;"
                "bad=[m for m in sys.modules if m.split('.')[0] in "
                "('torch','transformers','sentence_transformers')];"
                "sys.exit(1 if bad else 0)")
        r = subprocess.run([sys.executable, "-c", code], cwd=ROOT)
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
