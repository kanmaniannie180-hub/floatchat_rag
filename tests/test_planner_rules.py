"""The rule-based planner. No database and no LLM: a fake context stands in for the data."""
import ast
import sys
import unittest
from pathlib import Path
from unittest import mock

from planner.rules import RulePlanner
from tests.planner_fixtures import benchmark, fake_context

CTX = fake_context()
PLANNER = RulePlanner(CTX)


def plan(text):
    return PLANNER.plan(text)


class RoutesTest(unittest.TestCase):
    def test_parser_commands_become_commands(self):
        for q in benchmark("parser"):
            with self.subTest(q["id"]):
                p = plan(q["question"])
                self.assertEqual(p.route, "data")
                self.assertIsNotNone(p.command)
                command = p.command.model_dump()
                for key, want in q["reference"].items():
                    self.assertEqual(command[key], want, key)

    def test_unanswerable_questions_are_declined_with_a_reason(self):
        codes = {"q46": "unsupported_variable", "q47": "unsupported_variable", "q48": "unknown_region",
                 "q49": "outside_coverage", "q50": "unknown_float"}
        for q in benchmark("unanswerable"):
            with self.subTest(q["id"]):
                p = plan(q["question"])
                self.assertEqual(p.route, "decline")
                self.assertEqual(p.decline.code, codes[q["id"]])
                self.assertGreater(len(p.decline.reason), 20)

    def test_descriptive_questions_take_the_text_route(self):
        for q in benchmark("retrieval"):
            with self.subTest(q["id"]):
                p = plan(q["question"])
                self.assertEqual(p.route, "text", p.decline)
                self.assertEqual(p.text_query, q["question"])
                self.assertIsNone(p.data)

    def test_numeric_questions_take_the_data_route(self):
        for q in benchmark("numeric"):
            with self.subTest(q["id"]):
                p = plan(q["question"])
                self.assertEqual(p.route, "data", p.decline)
                self.assertIsNotNone(p.data)

    def test_data_plus_explanation_is_both(self):
        p = plan("What is the average surface temperature in the Maldives, and explain what it means?")
        self.assertEqual(p.route, "both")
        self.assertEqual(p.data.operation, "mean")
        self.assertTrue(p.text_query)


class DeclineTest(unittest.TestCase):
    def assertDeclined(self, text, code):
        p = plan(text)
        self.assertEqual((p.route, p.decline.code if p.decline else None), ("decline", code), text)

    def test_ambiguous(self):
        self.assertDeclined("What is the average temperature?", "ambiguous")        # no scope
        self.assertDeclined("Is the water warm near Sri Lanka?", "ambiguous")        # vague word
        self.assertDeclined("How many profiles are warm in the Arabian Sea?", "ambiguous")
        self.assertDeclined("What is the average temperature in the Arabian Sea and salinity?", "ambiguous")
        self.assertDeclined("What is the mean temperature at 100 m in the Arabian Sea?", "ambiguous")  # metres
        self.assertDeclined("Is float 1900121 cycle 3 an anomaly?", "ambiguous")     # no variable
        self.assertDeclined("", "ambiguous")

    def test_other_codes(self):
        self.assertDeclined("What is the average nitrate in the Arabian Sea?", "unsupported_variable")
        self.assertDeclined("Average temperature in the South Atlantic Ocean", "unknown_region")
        self.assertDeclined("Average surface temperature in the Gulf of Aden", "unknown_region")
        self.assertDeclined("How many profiles were recorded in 2031?", "outside_coverage")
        self.assertDeclined("What was the surface temperature for float 1900121, cycle 9999?", "unknown_cycle")
        self.assertDeclined("Predict the surface temperature in the Arabian Sea next year", "unsupported_operation")

    def test_unknown_float_is_never_replaced(self):                      # KI-20
        for text in ("show float 999", "What is the maximum pressure for float 1234567, cycle 1?"):
            self.assertDeclined(text, "unknown_float")

    def test_maldives_is_a_normal_region(self):                          # KI-12 on the planner path
        p = plan("What is the average surface temperature in the Maldives?")
        self.assertEqual((p.route, p.data.scope.region), ("data", "maldives"))
        self.assertEqual(plan("Find profiles near the Maldives.").route, "text")


class PlanShapeTest(unittest.TestCase):
    def test_compare_two_regions(self):
        p = plan("Compare the surface temperature of the Arabian Sea and the Maldives").data
        self.assertEqual((p.operation, p.compare.kind, p.compare.regions, p.level.kind),
                         ("compare", "regions", ["arabian_sea", "maldives"], "surface"))

    def test_compare_cycles_and_depths(self):
        p = plan("How did surface salinity change from cycle 2 to cycle 7 of float 1900121?").data
        self.assertEqual((p.compare.kind, p.compare.cycles, p.variable), ("cycles", [2, 7], "salinity"))
        p = plan("How much warmer was the surface than the deepest level for float 1900121, cycle 3?").data
        self.assertEqual(p.compare.kind, "surface_deepest")

    def test_depth_profile_and_anomaly(self):
        p = plan("What is the temperature depth profile for the Arabian Sea?").data
        self.assertEqual((p.operation, p.scope.region), ("depth_profile", "arabian_sea"))
        p = plan("Is the salinity of float 1900121 cycle 5 between 50 and 100 dbar unusual?").data
        self.assertEqual((p.operation, p.depth_bin), ("anomaly", (50.0, 100.0)))
        p = plan("Is the salinity of float 1900121 cycle 5 between 60 and 90 dbar unusual?")
        self.assertEqual(p.decline.code, "ambiguous")   # not one of the fixed depth bins

    def test_planning_is_deterministic(self):
        text = "What is the highest temperature recorded anywhere in the dataset, and in which profile?"
        self.assertEqual(plan(text), plan(text))
        self.assertTrue(plan(text).data.return_where)


class NoLlmTest(unittest.TestCase):
    def test_planner_modules_never_import_an_llm_or_the_rag_package(self):
        banned = ("google", "genai", "rag", "openai", "anthropic")
        for path in (Path(__file__).resolve().parents[1] / "planner").glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                names = ([a.name for a in node.names] if isinstance(node, ast.Import)
                         else [node.module or ""] if isinstance(node, ast.ImportFrom) else [])
                for name in names:
                    self.assertNotIn(name.split(".")[0], banned, f"{path.name} imports {name}")

    def test_planning_works_with_the_gemini_sdk_blocked(self):
        with mock.patch.dict(sys.modules, {"google.genai": None, "google": None}):
            self.assertEqual(plan("How many floats are in the dataset?").data.count_of, "floats")


if __name__ == "__main__":
    unittest.main()
