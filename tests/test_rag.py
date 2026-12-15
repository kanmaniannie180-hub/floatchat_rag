"""Retrieval must work without Gemini. The vector store is faked."""
import importlib
import sys
import unittest
from unittest import mock

RESULTS = {
    "ids": [["1900121_1"]],
    "documents": [["document"]],
    "distances": [[0.5]],
    "metadatas": [[{"region": "Arabian Sea"}]],
}


class RagWithoutLlmTest(unittest.TestCase):
    def setUp(self):
        client = mock.patch("chromadb.PersistentClient").start()
        self.collection = client.return_value.get_collection.return_value
        self.collection.query.return_value = RESULTS
        # Any attempt to import the Gemini SDK fails the test.
        mock.patch.dict(sys.modules, {"google.genai": None}).start()
        self.addCleanup(mock.patch.stopall)
        sys.modules.pop("rag.gemini_rag", None)
        self.rag = importlib.import_module("rag.gemini_rag")

    def test_missing_key_returns_evidence_and_message(self):
        with mock.patch.object(self.rag.llm_client, "_api_key", return_value=None):
            result = self.rag.ask_floatchat("deep profiles")
        self.assertEqual(result["sources"], ["1900121_1"])
        self.assertEqual(result["documents"], ["document"])
        self.assertEqual(result["answer"], self.rag.llm_client.NOT_CONFIGURED)

    def test_mocked_answer_is_returned_with_evidence(self):
        with mock.patch.object(self.rag.llm_client, "generate", return_value="mocked"):
            result = self.rag.ask_floatchat("deep profiles")
        self.assertEqual((result["answer"], result["sources"]), ("mocked", ["1900121_1"]))

    def test_region_filter_is_applied(self):
        self.rag.retrieve("salinity in the Arabian Sea")
        self.assertEqual(self.collection.query.call_args.kwargs["where"], {"region": "Arabian Sea"})

    def test_no_matching_documents_does_not_crash(self):       # KI-12 (Maldives)
        self.collection.query.return_value = {"ids": [[]], "documents": [[]], "distances": [[]],
                                              "metadatas": [[]]}
        result = self.rag.ask_floatchat("profiles near the Maldives")
        self.assertEqual(result["answer"], "No matching documents.")
        self.assertEqual((result["sources"], result["top_profiles"]), ([], []))


if __name__ == "__main__":
    unittest.main()
