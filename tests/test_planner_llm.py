"""The LLM planner and its guard, with a mocked client."""
import json
import unittest
from pathlib import Path
from unittest import mock

from planner.guard import guard
from planner.interface import plan_question
from planner.llm import PROMPT, LlmPlanner, build_prompt
from planner.plan import Compare, DataPlan, Level, Scope, Threshold
from tests.planner_fixtures import fake_context

CTX = fake_context()
ROOT = Path(__file__).resolve().parents[1]


def client(reply=None, configured=True, error=None):
    c = mock.Mock()
    c.is_configured.return_value = configured
    c.generate.return_value, c.generate.side_effect = reply, error
    return c


def count(**kw):
    scope = {k: kw.pop(k) for k in ("float_id", "cycle", "region", "year", "month") if k in kw}
    return DataPlan(operation="count", count_of="profiles", scope=Scope(**scope), **kw)


class GuardTest(unittest.TestCase):
    def rejected(self, question, plan):
        return guard(question, plan, CTX) is not None

    def test_faithful_plans_pass(self):
        mean = DataPlan(operation="mean", variable="salinity", level=Level(kind="range", low=0, high=100),
                        scope=Scope(float_id="1900121", cycle=5))
        self.assertIsNone(guard("average salinity over the top 100 dbar, float 1900121, 5th cycle", mean, CTX))
        self.assertIsNone(guard("How many profiles in the Arabian Sea (5-25°N, 60-75°E) in March 2004",
                                count(region="arabian_sea", year=2004, month=3), CTX))
        compare = DataPlan(operation="compare", variable="temperature",
                           compare=Compare(kind="regions", regions=["arabian_sea", "bay_of_bengal"]))
        self.assertIsNone(guard("Arabian Sea vs Bay of Bengal temperature", compare, CTX))

    def test_dropped_or_invented_conditions_are_rejected(self):
        cases = [
            ("profiles in 2004", count()),
            ("profiles in March", count()),
            ("profiles in the Arabian Sea", count()),
            ("profiles of float 1900121", count()),
            ("profiles deeper than 1500 dbar", count()),
            ("profiles of float 1900121 on cycle 7", count(float_id="1900121")),
            ("profiles in 2004 and 2005", count(year=2004)),
            ("how many profiles", count(year=2004)),
            ("how many profiles", count(region="maldives")),
            ("how many profiles", count(float_id="1900121")),
        ]
        for question, plan in cases:
            self.assertTrue(self.rejected(question, plan), question)

    def test_inexpressible_conditions_are_rejected(self):
        for question in ("delayed-mode profiles", "profiles not in real time", "profiles except these",
                         "profiles north of 15", "profiles since 2004", "profiles per year",
                         "profiles reaching at least 1500 dbar", "median salinity",
                         "values with a bad flag"):
            plan = count(threshold=Threshold(variable="pressure", op=">", value=1500))
            self.assertTrue(self.rejected(question, plan), question)


class OperationAndVariableTest(unittest.TestCase):
    QUESTION = "What is the average temperature for float 1900121?"

    def plan(self, operation="mean", variable="temperature"):
        return DataPlan(operation=operation, variable=variable, scope=Scope(float_id="1900121"))

    def test_a_correct_plan_passes(self):
        self.assertIsNone(guard(self.QUESTION, self.plan(), CTX))

    def test_max_for_a_mean_question_is_rejected(self):
        self.assertIn("operation differs", guard(self.QUESTION, self.plan(operation="max"), CTX))

    def test_the_wrong_variable_is_rejected(self):
        self.assertIn("variable differs", guard(self.QUESTION, self.plan(variable="salinity"), CTX))

    def test_an_undetectable_operation_is_rejected(self):
        self.assertIn("cannot tell", guard("Temperature stuff for float 1900121", self.plan(), CTX))

    def test_the_llm_planner_applies_the_check(self):
        reply = {"data": self.plan(operation="max").model_dump(mode="json")}
        llm = LlmPlanner(client(json.dumps(reply)))
        # "ever" makes the rules decline, so the model is asked
        question = "What is the average temperature ever for float 1900121?"
        self.assertEqual(plan_question(question, CTX, llm).route, "decline")
        self.assertIn("operation differs", llm.status)


class LlmPlannerTest(unittest.TestCase):
    # the rules understand this but decline it because of the word "ever"
    QUESTION = "How many floats are in the dataset ever"
    GOOD = json.dumps({"data": {"operation": "count", "count_of": "floats"}})

    def test_off_by_default(self):
        self.assertEqual(plan_question(self.QUESTION, CTX).route, "decline")

    def test_a_good_reply_is_used(self):
        llm = LlmPlanner(client(self.GOOD))
        plan = plan_question(self.QUESTION, CTX, llm)
        self.assertEqual((plan.route, plan.data.count_of, llm.status), ("data", "floats", "used"))

    def test_bad_replies_keep_the_rules_decline(self):
        dropped = json.dumps({"data": {"operation": "count", "count_of": "floats"}})
        for question, llm_client, status in (
                (self.QUESTION, client("not json"), "rejected"),
                (self.QUESTION, client(json.dumps({"data": {"operation": "median"}})), "rejected"),
                (self.QUESTION, client(json.dumps({"decline": "no"})), "declined"),
                (self.QUESTION, client(error=TimeoutError()), "rejected"),
                (self.QUESTION + " since 2004", client(dropped), "rejected by guard")):
            llm = LlmPlanner(llm_client)
            self.assertEqual(plan_question(question, CTX, llm).route, "decline", question)
            self.assertTrue(llm.status.startswith(status), llm.status)

    def test_missing_key_makes_no_call(self):
        c = client(configured=False)
        llm = LlmPlanner(c)
        self.assertEqual((plan_question(self.QUESTION, CTX, llm).route, llm.status),
                         ("decline", "not configured"))
        c.generate.assert_not_called()

    def test_the_prompt_holds_no_benchmark_question(self):
        files = ("questions_v2.jsonl", "planner_fresh.jsonl", "router_fresh.jsonl")
        prompt = build_prompt("x", CTX).lower()
        for name in files:
            for line in (ROOT / "eval" / name).read_text(encoding="utf8").splitlines():
                self.assertNotIn(json.loads(line)["question"].lower(), prompt)
        self.assertIn("never add one", PROMPT)


if __name__ == "__main__":
    unittest.main()
