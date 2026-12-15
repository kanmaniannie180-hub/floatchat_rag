"""A mocked LLM planner plugs into the same interface; invalid output falls back to the rules."""
import unittest

from planner.interface import plan_question
from planner.plan import DataPlan, QueryPlan, Scope
from tests.planner_fixtures import fake_context

CTX = fake_context()
QUESTION = "How many floats are in the dataset?"


class FakeLlm:
    def __init__(self, result=None, error=None):
        self.result, self.error, self.calls = result, error, 0

    def plan(self, question, ctx):
        self.calls += 1
        if self.error:
            raise self.error
        return self.result


def count_plan(**scope):
    return QueryPlan(route="data", question=QUESTION, confidence=70,
                     data=DataPlan(operation="count", count_of="profiles", scope=Scope(**scope)))


class LlmInterfaceTest(unittest.TestCase):
    def test_valid_llm_plan_is_used(self):
        llm = FakeLlm(count_plan(float_id="1900121"))
        plan = plan_question(QUESTION, CTX, llm)
        self.assertEqual((llm.calls, plan.confidence, plan.data.scope.float_id), (1, 70, "1900121"))

    def test_llm_plan_may_be_a_dict(self):
        llm = FakeLlm(count_plan().model_dump())
        self.assertEqual(plan_question(QUESTION, CTX, llm).confidence, 70)

    def test_invalid_output_falls_back_to_the_rules(self):
        for bad in ({"route": "data", "question": QUESTION, "data": {"operation": "median"}},
                    {"route": "guess"}, "not a plan", 42, None):
            plan = plan_question(QUESTION, CTX, FakeLlm(bad))
            self.assertEqual(plan.data.count_of, "floats", bad)   # the rule planner's answer

    def test_a_failing_llm_falls_back(self):
        plan = plan_question(QUESTION, CTX, FakeLlm(error=TimeoutError("down")))
        self.assertEqual(plan.data.count_of, "floats")

    def test_llm_plans_are_checked_against_the_data(self):
        plan = plan_question(QUESTION, CTX, FakeLlm(count_plan(float_id="1234567")))
        self.assertEqual((plan.route, plan.decline.code), ("decline", "unknown_float"))
        plan = plan_question(QUESTION, CTX, FakeLlm(count_plan(float_id="1900121", cycle=9999)))
        self.assertEqual(plan.decline.code, "unknown_cycle")
        plan = plan_question(QUESTION, CTX, FakeLlm(count_plan(year=1995)))
        self.assertEqual(plan.decline.code, "outside_coverage")

    def test_without_an_llm_the_rules_run(self):
        self.assertEqual(plan_question(QUESTION, CTX).data.count_of, "floats")


if __name__ == "__main__":
    unittest.main()
