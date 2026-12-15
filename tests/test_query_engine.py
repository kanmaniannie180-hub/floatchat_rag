"""The app's regex parser: KI-18, KI-19 and KI-20, and the five benchmark commands."""
import unittest

import pandas as pd

from core.query_engine import parse_query
from tests.planner_fixtures import FLOATS, benchmark

FRAME = pd.DataFrame([(f, c) for f in FLOATS for c in range(1, 20)],
                     columns=["float_id", "cycle_number"])


def parse(text, selected="1900121"):
    return parse_query(text, FLOATS, FRAME, selected)


class ParserFixesTest(unittest.TestCase):
    def test_float_id_is_not_a_cycle(self):                       # KI-18
        parsed = parse("show temperature of float 1900121")
        self.assertEqual((parsed["float_id"], parsed["cycle"]), ("1900121", None))
        self.assertEqual(parse("temperature of float 1900122 for cycle 4")["cycle"], 4)

    def test_latest_temperature_profile(self):                    # KI-19
        parsed = parse("Show latest temperature profile")
        self.assertEqual((parsed["intent"], parsed["parameter"]), ("latest_profile", "temperature"))

    def test_unknown_float_is_not_replaced(self):                 # KI-20
        parsed = parse("show float 999", selected="1900121")
        self.assertEqual(parsed["intent"], "unknown_float")
        self.assertIsNone(parsed["float_id"])
        self.assertEqual(parsed["unknown_float"], "999")

    def test_benchmark_parser_commands(self):
        for q in benchmark("parser"):
            with self.subTest(q["id"]):
                parsed = parse(q["question"])
                for key, want in q["reference"].items():
                    self.assertEqual(parsed[key], want, key)


if __name__ == "__main__":
    unittest.main()
