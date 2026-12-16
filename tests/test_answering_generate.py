"""Answer generation and checks with a mocked LLM client: no key, no network."""
import json
import unittest
from unittest import mock

from answering import checks
from answering.__main__ import show
from answering.generate import NO_EVIDENCE, generate, sql_block
from rag import llm_client
from tests.answering_fakes import TEXTS, declined_outcome, ok_outcome, pipeline

UM, QC = "um:p1:s1:00:aaaaaaaa", "qc:p2:s2:00:bbbbbbbb"


def reply(*sentences, insufficient=False):
    return json.dumps({"insufficient": insufficient,
                       "sentences": [{"text": t, "cites": c} for t, c in sentences]})


def mock_llm(text=None, configured=True, error=None):
    llm = mock.Mock()
    llm.is_configured.return_value = configured
    llm.generate.return_value, llm.generate.side_effect = text, error
    return llm


class CheckTest(unittest.TestCase):
    chunks = {UM: TEXTS[UM], QC: TEXTS[QC]}
    sql = '{"value": 29.4137, "unit": "°C", "n_profiles": 1234, "date": "2009-03-12"}'

    def problems(self, text, cites, sql=None):
        return checks.check([(text, cites)], self.chunks, sql or self.sql)

    def test_supported_numbers_pass(self):
        for text, cites in (("Flag 4 means bad data.", [UM]), ("Accepted: -2.5 to 40.0.", [QC]),
                            ("It was 29.41 °C from 1,234 profiles on 12 March 2009.", ["SQL"]),
                            (f"See {UM}: flag 4.", [UM])):
            self.assertEqual(self.problems(text, cites), [], text)

    def test_unsupported_numbers_fail(self):
        for text, cites in (("It was 30.1 °C.", ["SQL"]), ("It was 29.42.", ["SQL"]),
                            ("Accepted up to 2.5.", [QC]),          # sign changed
                            ("Flag 4.", ["SQL"]),                    # right number, wrong source
                            ("Seven flags exist.", [UM]), ("About 29.4.", [QC])):
            self.assertTrue(self.problems(text, cites), text)

    def test_citations_must_be_retrieved(self):
        self.assertTrue(self.problems("Bad data.", ["um:p9:s9:00:cccccccc"]))
        self.assertTrue(self.problems("Bad data.", []))
        self.assertTrue(checks.check([("Some.", ["SQL"])], self.chunks, None))


class GenerateTest(unittest.TestCase):
    def test_no_evidence_declines_without_calling_the_model(self):
        llm = mock_llm()
        bundle = pipeline(lambda t: declined_outcome()).gather("What was the oxygen for float 1900121?")
        self.assertEqual(generate(bundle, llm).message, NO_EVIDENCE)
        llm.generate.assert_not_called()

    def test_prompt_holds_the_question_chunks_and_sql_only(self):
        llm = mock_llm(reply(("348 profiles.", ["SQL"])))
        bundle = pipeline().gather("What does QC flag 4 mean, and how many profiles are in the dataset?")
        answer = generate(bundle, llm)
        self.assertEqual((answer.status, answer.message), ("answered", "348 profiles. [SQL]"))
        prompt = llm.generate.call_args.args[0]
        for part in (bundle.question, TEXTS[UM], TEXTS[QC], sql_block(bundle)):
            self.assertIn(part, prompt)
        self.assertNotIn(TEXTS["profile:1900121_1"], prompt)

    def test_bad_answers_are_withheld(self):
        bundle = pipeline().gather("What does QC flag 4 mean?")
        for text in (reply(("Flag 9 means bad.", [UM])), reply(("Bad.", ["um:nope"])),
                     "not json", '{"sentences": 3}', None):
            answer = generate(bundle, mock_llm(text))
            self.assertEqual((answer.status, answer.sentences), ("rejected", []), text)

    def test_model_may_say_the_evidence_is_insufficient(self):
        bundle = pipeline().gather("What does QC flag 4 mean?")
        self.assertEqual(generate(bundle, mock_llm(reply(insufficient=True))).status, "declined")

    def test_model_failure_is_not_a_crash(self):
        bundle = pipeline().gather("What does QC flag 4 mean?")
        self.assertEqual(generate(bundle, mock_llm(error=TimeoutError())).status, "error")

    def test_missing_key_shows_evidence_and_a_message(self):
        bundle = pipeline().gather("What does QC flag 4 mean?")
        with mock.patch.object(llm_client, "_api_key", return_value=None), \
             mock.patch.object(llm_client, "_client") as client, \
             mock.patch("builtins.print") as printed:
            answer = generate(bundle)
            show(bundle, answer)
        client.assert_not_called()
        output = "\n".join(str(c.args[0]) for c in printed.call_args_list)
        self.assertEqual(answer.status, "unconfigured")
        self.assertIn("GEMINI_API_KEY", output)
        self.assertIn(UM, output)


if __name__ == "__main__":
    unittest.main()
