"""A qualifier the planner cannot apply must cause a decline, never a number."""
import unittest

from planner.rules import RulePlanner
from tests.planner_fixtures import fake_context

PLANNER = RulePlanner(fake_context())


class Declines(unittest.TestCase):
    def test_conditions_that_cannot_be_applied(self):
        for text in (
            "How many profiles in the dataset are in DATA_MODE 'D'?",
            "What is the average surface temperature in the Arabian Sea since 2020?",
            "What is the average surface temperature outside the Arabian Sea in 2005?",
            "What is the maximum temperature in the dataset excluding float 1900121?",
            "What is the mean temperature at 500 dbar for float 1900121, cycle 3?",
            "How many levels does float 1900121 cycle 3 have?",
            "How many measurements are in the dataset?",
            "What is the average temperature by float in the dataset?",
            "In which year were the most profiles recorded, and how many?",
            "What is the northernmost latitude of any profile in the dataset?",
            "When was the highest temperature in the dataset recorded?",
            "Which float recorded the highest temperature in the dataset?",
            "What is the maximum pressure between 0 and 100 dbar in the dataset?",
            "What is the mean salinity in the Arabian Sea (0-30°N, 40-80°E)?",
        ):
            with self.subTest(text):
                self.assertEqual(PLANNER.plan(text).route, "decline")


class AppliedExactly(unittest.TestCase):
    def data(self, text):
        p = PLANNER.plan(text)
        self.assertIsNotNone(p.data, p.decline)
        return p.data

    def test_pressure_limits(self):
        d = self.data("Mean salinity of the top 100 dbar for float 1900121, cycle 2.")
        self.assertEqual((d.level.kind, d.level.low, d.level.high), ("range", 0, 100))
        d = self.data("What is the average temperature deeper than 1500 dbar in the Arabian Sea?")
        self.assertEqual((d.level.kind, d.level.low), ("deeper", 1500))
        d = self.data("How many profiles reached deeper than 1500 dbar?")
        self.assertEqual((d.threshold.variable, d.threshold.op, d.threshold.value), ("pressure", ">", 1500))

    def test_fewest_is_not_most(self):
        self.assertEqual(self.data("Which float has the fewest profiles, and how many?").pick, "fewest")
        self.assertEqual(self.data("Which float has the most profiles, and how many?").pick, "most")

    def test_wording(self):
        d = self.data("Give me the sea surface temperature for the first cycle of float 1900121.")
        self.assertEqual((d.scope.cycle, d.level.kind), (1, "surface"))
        d = self.data("How deep did float 1900121 go on cycle 5?")
        self.assertEqual((d.operation, d.variable), ("max", "pressure"))
        d = self.data("On what date was the first profile of float 1900121?")
        self.assertEqual((d.operation, d.field), ("min", "date"))

    def test_a_definition_clause_is_set_aside(self):
        p = PLANNER.plan("What is PSAL, and what is the average salinity of float 1900121, cycle 1?")
        self.assertEqual((p.route, p.data.operation), ("both", "mean"))


if __name__ == "__main__":
    unittest.main()
