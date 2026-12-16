"""`python -m answering` must not call a model or the network unless --live is given."""
import contextlib
import io
import os
import unittest
from unittest import mock

import tests
from answering import __main__ as cli
from db.connection import READ_ONLY_URL, connect
from rag3 import corpus
from rag3.index import EMB
from rag import llm_client

QUESTION = "What does QC flag 4 mean, and how many floats are in the dataset?"


def run(*argv):
    out = io.StringIO()
    out.reconfigure = lambda **kw: None
    with contextlib.redirect_stdout(out):
        code = cli.main(list(argv))
    return code, out.getvalue()


class CliTest(unittest.TestCase):
    def test_default_run_makes_no_network_call_even_with_a_key_set(self):
        try:
            connect(READ_ONLY_URL).close()
        except Exception:
            self.skipTest("database not reachable")
        if not (corpus.CHUNKS.exists() and EMB.exists()):
            self.skipTest("run: python -m rag3.corpus build and python -m rag3.index build")
        before = list(tests.ATTEMPTS)
        # a fake key: if the real client were used it would try to reach Gemini
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "fake-not-a-key"}), \
             mock.patch.object(llm_client, "_client") as client:
            for argv in ((QUESTION,), ("--llm-planner", "Tally up the floats for me")):
                code, out = run(*argv)
                self.assertEqual(code, 0)
                self.assertIn("MOCK LLM", out)
        client.assert_not_called()
        self.assertEqual(tests.ATTEMPTS, before)

    def test_live_without_a_key_runs_nothing(self):
        with mock.patch.object(llm_client, "_api_key", return_value=None), \
             mock.patch.object(llm_client, "_client") as client, \
             mock.patch("db.connection.load_env"), mock.patch("db.connection.connect") as db:
            code, out = run("--live", QUESTION)
        self.assertEqual(code, 2)
        self.assertIn("GEMINI_API_KEY", out)
        client.assert_not_called()
        db.assert_not_called()


if __name__ == "__main__":
    unittest.main()
