"""The stage 2 harness, with mocks only, and the frozen-file hashes."""
import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from eval import run_phase4 as h
from rag import llm_client
from tests.answering_fakes import declined_outcome, pipeline

ROOT = Path(__file__).resolve().parents[1]


def file_hash(path):
    return hashlib.sha256((ROOT / path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


class HarnessTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        llm = h.MockLlm()
        planner = h.run_planner_arms(lambda q, p: declined_outcome(text=q), llm, "mock")
        v1 = {q["id"]: {"prompt": "Context: 5"} for q in h.run_router.sets()}
        answers = h.run_answer_arms(pipeline(), v1, llm, "mock")
        cls.tmp = tempfile.TemporaryDirectory()
        h.write(Path(cls.tmp.name), planner, answers, "mock")
        cls.files = [p for p in Path(cls.tmp.name).rglob("*") if p.is_file()]

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_mock_is_marked_everywhere(self):
        self.assertEqual(len(self.files), 5)
        for path in self.files:
            self.assertTrue(path.stem.endswith("_mock"), path.name)
            text = path.read_text(encoding="utf8")
            if path.suffix == ".md":
                self.assertTrue(text.startswith("# MOCK LLM"), path.name)
            else:
                self.assertTrue(text)
                self.assertTrue(all(json.loads(l)["llm"] == "mock" for l in text.splitlines()), path.name)

    def test_live_refuses_without_a_key(self):
        out = io.StringIO()
        with mock.patch.object(llm_client, "_api_key", return_value=None), \
             mock.patch.object(llm_client, "_client") as client, \
             mock.patch.object(h, "run_planner_arms") as arms, contextlib.redirect_stdout(out):
            self.assertEqual(h.main(["--live"]), 2)
        self.assertIn("GEMINI_API_KEY", out.getvalue())
        client.assert_not_called()
        arms.assert_not_called()

    def test_reference_value_matching(self):
        self.assertTrue(h.reference_found(29.4137, "It was 29.41 °C."))
        self.assertFalse(h.reference_found(29.4137, "It was 29 °C."))
        self.assertTrue(h.reference_found({"float_ids": ["1900121"], "count": 3}, "1900121 has 3."))


class FrozenFilesTest(unittest.TestCase):
    def test_frozen_files_are_unchanged(self):
        recorded = json.loads((ROOT / "eval" / "frozen_hashes.json").read_text(encoding="utf8"))
        self.assertEqual({p: file_hash(p) for p in recorded["files"]}, recorded["files"])


if __name__ == "__main__":
    unittest.main()
