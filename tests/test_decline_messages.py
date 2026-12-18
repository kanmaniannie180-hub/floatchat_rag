"""Each way of declining says what happened. Real rule planner; fake database and retriever."""
import unittest

from answering.generate import generate
from answering.mock_llm import MockLlm
from answering.pipeline import NUMBERS_ONLY, Pipeline
from planner.plan import DataPlan, DataResult, Outcome, QueryPlan, Scope
from planner.rules import RulePlanner
from tests.answering_fakes import TEXTS, FakeRetriever, declined_outcome, pipeline
from tests.planner_fixtures import fake_context

PLANNER = RulePlanner(fake_context())
CONCEPT = "What does QC flag 4 mean?"


def planned(question):
    """(bundle, answer) for a question the real rules decline. Nothing may be searched."""
    manuals, profiles = FakeRetriever([]), FakeRetriever([])
    bundle = Pipeline(lambda text: Outcome(plan=PLANNER.plan(text)), manuals, profiles, TEXTS).gather(question)
    assert not manuals.queries and not profiles.queries, "a search ran"
    return bundle, generate(bundle, MockLlm())


class PlannerDeclineTest(unittest.TestCase):
    def check(self, question, code, *expected):
        self.assertEqual(PLANNER.plan(question).decline.code, code)
        bundle, answer = planned(question)
        self.assertEqual((bundle.route, answer.status), ("decline", "declined"))
        for text in expected:
            self.assertIn(text, answer.message)
        for claim in ("searched", "manuals"):
            self.assertNotIn(claim, answer.message)

    def test_unsupported_variable(self):
        self.check("What was the average oxygen for float 1900121?", "unsupported_variable", "'oxygen'")

    def test_unknown_region(self):
        self.check("What is the average surface temperature in the Pacific?", "unknown_region", "'pacific'")

    def test_outside_coverage(self):
        self.check("What was the average surface temperature in 1990?", "outside_coverage", "1990 is outside")

    def test_unknown_float(self):
        self.check("How many profiles did float 9999999 record?", "unknown_float", "Float 9999999")

    def test_unknown_cycle(self):
        self.check("What was the surface temperature of float 1900121, cycle 900?", "unknown_cycle",
                   "no cycle 900")

    def test_ambiguous(self):
        self.check("What is the average temperature?", "ambiguous", "Say where")

    def test_unsupported_operation(self):
        self.check("What will the temperature of float 1900121 be, can you forecast it?",
                   "unsupported_operation", "do not forecast")

    def test_a_condition_that_cannot_be_applied_is_named(self):
        self.check("What is the average temperature of float 1902669 at night?", "unsupported_operation",
                   "cannot apply", "'night'")

    def test_a_list_request_says_the_planner_returns_numbers(self):
        question = "List the profiles of float 1902669 with the highest salinity"
        self.check(question, "unsupported_operation", NUMBERS_ONLY)
        self.assertNotIn("'list'", planned(question)[1].message)

    def test_a_list_request_still_names_the_other_condition(self):
        self.check("List the profiles of float 1902669 with the highest salinity at night",
                   "unsupported_operation", NUMBERS_ONLY, "'night'")


class OtherDeclineTest(unittest.TestCase):
    def answer(self, bundle):
        self.assertEqual(bundle.route, "decline")
        return generate(bundle, MockLlm()).message

    def test_weak_search_result_says_what_was_searched(self):
        message = self.answer(pipeline(score=-9.0).gather(CONCEPT))
        self.assertIn("profile summaries were searched, but no passage matched closely enough", message)
        self.assertIn("No data query was run.", message)

    def test_empty_search_result(self):
        empty = Pipeline(None, FakeRetriever([]), FakeRetriever([]), TEXTS)
        self.assertIn("searched and nothing was returned", self.answer(empty.gather(CONCEPT)))

    def test_data_with_no_value_gives_the_data_message(self):
        def empty(text):
            plan = QueryPlan(route="data", question=text, data=DataPlan(
                operation="count", count_of="profiles", scope=Scope(float_id="1900121")))
            return Outcome(plan=plan, result=DataResult(status="no_match", operation="count",
                                                        message="No profile matches."))
        message = self.answer(pipeline(empty).gather("How many profiles did float 1900121 record?"))
        self.assertEqual(message, "I cannot answer this. No profile matches.")

    def test_empty_profile_search(self):
        def text_route(text):
            return Outcome(plan=QueryPlan(route="text", question=text, text_query=text))
        nothing = Pipeline(text_route, FakeRetriever([]), FakeRetriever([]), TEXTS)
        message = self.answer(nothing.gather("Find profiles with low salinity in the Bay of Bengal."))
        self.assertEqual(message, "I cannot answer this. No evidence was found.")

    def test_mixed_with_both_parts_declined_gives_each_its_own_reason(self):
        bundle = pipeline(lambda t: declined_outcome("I cannot apply 'mode'"), score=-9.0).gather(
            "What does DATA_MODE = 'D' mean, and how many profiles in the dataset are in that mode?")
        message = self.answer(bundle)
        self.assertIn("I cannot apply 'mode'", message)
        self.assertIn("For the documentation part: The Argo manuals", message)


if __name__ == "__main__":
    unittest.main()
