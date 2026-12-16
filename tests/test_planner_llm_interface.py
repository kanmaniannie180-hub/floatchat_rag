"""The rules run first; a mocked LLM planner is asked only where they decline."""
import unittest

from planner.interface import plan_question
from planner.plan import DataPlan, QueryPlan, Scope
from tests.planner_fixtures import fake_context

CTX = fake_context()
ANSWERED = "How many floats are in the dataset?"
DECLINED = "Tally up the floats for me"       # the rules do not understand this


class FakeLlm:
    def __init__(self, result=None, error=None):
        self.result, self.error, self.calls = result, error, 0

    def plan(self, question, ctx):
        self.calls += 1
        if self.error:
            raise self.error
        return self.result


def count_plan(**scope):
    return QueryPlan(route="data", question="other", confidence=70,
                     data=DataPlan(operation="count", count_of="profiles", scope=Scope(**scope)))


class LlmInterfaceTest(unittest.TestCase):
    def test_the_rules_answer_without_asking_the_llm(self):
        llm = FakeLlm(count_plan(float_id="1900121"))
        self.assertEqual(plan_question(ANSWERED, CTX, llm).data.count_of, "floats")
        self.assertEqual(llm.calls, 0)

    def test_a_declined_question_goes_to_the_llm(self):
        for result in (count_plan(), count_plan().model_dump()):
            plan = plan_question(DECLINED, CTX, FakeLlm(result))
            self.assertEqual((plan.route, plan.confidence, plan.question), ("data", 70, DECLINED))

    def test_facts_are_not_retried(self):
        llm = FakeLlm(count_plan())
        plan = plan_question("What was the oxygen for float 1900121?", CTX, llm)
        self.assertEqual((plan.decline.code, llm.calls), ("unsupported_variable", 0))

    def test_bad_output_and_failures_keep_the_rules_decline(self):
        rules = plan_question(DECLINED, CTX)
        self.assertEqual(rules.route, "decline")
        for bad in ({"route": "data", "question": "q", "data": {"operation": "median"}},
                    {"route": "guess"}, "not a plan", 42, None,
                    QueryPlan(route="text", question="q", text_query="q"),
                    count_plan(float_id="1234567"), count_plan(year=1995)):
            self.assertEqual(plan_question(DECLINED, CTX, FakeLlm(bad)), rules, bad)
        self.assertEqual(plan_question(DECLINED, CTX, FakeLlm(error=TimeoutError())), rules)


if __name__ == "__main__":
    unittest.main()
