"""Answer generation and checks with a mocked LLM client: no key, no network."""
import json
import unittest
from unittest import mock

from answering import checks
from answering.__main__ import show
from answering.generate import generate, sql_block
from answering.generate import NO_EVIDENCE, generate, sql_block
from answering.pipeline import Bundle, Evidence
from planner.plan import DataPlan, DataResult, Level, Outcome, QueryPlan, Scope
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


class SqlSourceTest(unittest.TestCase):
    """The SQL result as a source, built from the live deepest-level case. Mocked LLM only."""
    QUESTION = "What is the temperature at the deepest level of float 1902669, cycle 3?"
    SENTENCE = "At the deepest level of float 1902669, cycle 3, the temperature was 2.6600000858306885 \u00b0C."

    def bundle(self, result=True, year=None):
        plan = QueryPlan(route="data", question=self.QUESTION, data=DataPlan(
            operation="min", variable="temperature", level=Level(kind="deepest"),
            scope=Scope(float_id="1902669", cycle=3, year=year)))
        res = DataResult(status="ok" if result else "no_match", operation="min",
                         value=2.6600000858306885 if result else None, unit="\u00b0C", n_profiles=1)
        return Bundle(question=self.QUESTION, route="data", outcome=Outcome(plan=plan, result=res),
                      chunks=[Evidence(UM, TEXTS[UM], 1.0, "manual")] if not result else [])

    def ask(self, text, cites=("[SQL]",), **kw):
        return generate(self.bundle(**kw), mock_llm(reply((text, list(cites)))))

    def test_live_case_passes(self):
        for tag in ("[SQL]", "SQL"):
            answer = self.ask(self.SENTENCE, [tag])
            self.assertEqual((answer.status, answer.problems), ("answered", []), tag)

    def test_sql_without_a_data_result_fails(self):
        self.assertTrue(checks.check([("Float 1902669.", ["[SQL]"])], {}, None))
        answer = self.ask("It was 2.66 \u00b0C.", result=False)
        self.assertEqual(answer.status, "rejected")

    def test_number_not_in_the_sql_result_fails(self):
        answer = self.ask("At the deepest level of float 1902669, cycle 3, it was 3.7 \u00b0C.")
        self.assertEqual(answer.status, "rejected")
        self.assertEqual(answer.problems, ["sentence 1: 3.7 is not in a source it cites"])

    def test_float_cycle_and_year_from_the_plan_pass(self):
        answer = self.ask("Asked about float 1902669, cycle 3, in 2019.", year=2019)
        self.assertEqual((answer.status, answer.problems), ("answered", []))

    def test_number_found_nowhere_fails(self):
        for text in ("Float 1902668 was asked about.", "Cycle 4 was asked about.", "In 2020."):
            self.assertEqual(self.ask(text, year=2019).status, "rejected", text)

    def test_chunk_citation_is_unchanged(self):
        chunks = {UM: TEXTS[UM]}
        sql = '{"result": {"value": 4}}'
        self.assertEqual(checks.check([("Flag 4 is bad.", [UM])], chunks, sql), [])
        self.assertTrue(checks.check([("Flag 5 is bad.", [UM])], chunks, sql))
        self.assertTrue(checks.check([("Flag 4 is bad.", [f"[{UM}]"])], chunks, sql))   # no bracket tolerance


class GenerateTest(unittest.TestCase):
    def test_no_evidence_declines_without_calling_the_model(self):
        llm = mock_llm()
        bundle = pipeline(lambda t: declined_outcome()).gather("What was the oxygen for float 1900121?")
        self.assertEqual(generate(bundle, llm).message, "I cannot answer this. not in the data")
        llm.generate.assert_not_called()

    def test_prompt_holds_the_question_and_chunks_only(self):
        llm = mock_llm(reply(("Flag 4 means bad data.", [UM])))
        bundle = pipeline().gather("What does QC flag 4 mean?")
        answer = generate(bundle, llm)
        self.assertEqual((answer.status, llm.generate.call_count), ("answered", 1))
        prompt = llm.generate.call_args.args[0]
        for part in (bundle.question, TEXTS[UM], TEXTS[QC]):
            self.assertIn(part, prompt)
        self.assertNotIn("[SQL]", prompt)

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


MIXED = "What does QC flag 4 mean, and how many profiles are in the dataset?"
CONCEPT_REPLY = reply(("Flag 4 means bad data.", [UM]))
DATA_REPLY = reply(("There are 348 profiles.", ["SQL"]))


def two_replies(concept, data):
    llm = mock_llm()
    llm.generate.side_effect = [concept, data]
    return llm


class MixedTest(unittest.TestCase):
    def test_each_part_gets_only_its_own_evidence(self):
        llm = two_replies(CONCEPT_REPLY, DATA_REPLY)
        bundle = pipeline().gather(MIXED)
        answer = generate(bundle, llm)
        concept, data = [c.args[0] for c in llm.generate.call_args_list]
        self.assertIn(bundle.concept_query, concept)
        self.assertIn(TEXTS[UM], concept)
        self.assertNotIn("[SQL]", concept)
        self.assertNotIn(bundle.data_query, concept)
        self.assertIn(bundle.data_query, data)
        self.assertIn(sql_block(bundle), data)
        for text in TEXTS.values():
            self.assertNotIn(text, data)
        self.assertNotIn(bundle.concept_query, data)
        self.assertEqual(answer.status, "answered")
        self.assertEqual(answer.message, f"Concept part: Flag 4 means bad data. [{UM}]\n"
                                         "Data part: There are 348 profiles. [SQL]")

    def test_a_declined_data_part_leaves_the_concept_answer(self):
        llm = mock_llm(CONCEPT_REPLY)
        bundle = pipeline(lambda t: declined_outcome("cannot apply 'mode'")).gather(MIXED)
        answer = generate(bundle, llm)
        self.assertEqual((answer.status, llm.generate.call_count), ("partial", 1))
        self.assertIn("Flag 4 means bad data.", answer.message)
        self.assertIn("cannot apply 'mode'", answer.parts["data"].message)

    def test_a_missing_concept_part_leaves_the_data_answer(self):
        llm = mock_llm(DATA_REPLY)
        answer = generate(pipeline(score=-9.0).gather(MIXED), llm)
        self.assertEqual((answer.status, llm.generate.call_count), ("partial", 1))
        self.assertEqual(answer.parts["concept"].status, "declined")

    def test_one_part_cannot_borrow_the_other_parts_evidence(self):
        for concept, data, bad in ((reply(("348 profiles.", ["SQL"])), DATA_REPLY, "concept"),
                                   (CONCEPT_REPLY, reply(("Flag 4.", [UM])), "data")):
            answer = generate(pipeline().gather(MIXED), two_replies(concept, data))
            self.assertEqual((answer.status, answer.parts[bad].status), ("partial", "rejected"))
            self.assertTrue(all(p.startswith(bad) for p in answer.problems))


if __name__ == "__main__":
    unittest.main()
