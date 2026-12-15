"""The planner against the real database: needs `docker compose up -d --wait` and
`python -m db.ingest`; skipped when the database cannot be reached."""
import unittest

from db.connection import READ_ONLY_URL, connect
from planner import answer
from planner.context import PlannerContext
from planner.execute import execute
from planner.plan import (ANOMALY_THRESHOLD, MIN_PROFILES, Compare, DataPlan, Level, QueryPlan,
                          Scope)
from tests.planner_fixtures import benchmark


def data_plan(**kwargs):
    return QueryPlan(route="data", question="test", confidence=90, data=DataPlan(**kwargs))


class PlannerDatabaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            cls.conn = connect(READ_ONLY_URL)
            cls.ctx = PlannerContext.from_db(cls.conn)
        except Exception as error:
            raise unittest.SkipTest(f"database not reachable: {error}")

    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def ask(self, question):
        return answer(self.conn, question, self.ctx)

    def run_plan(self, **kwargs):
        return execute(self.conn, data_plan(**kwargs)).result

    # ------------------------------------------------------------ benchmark
    def same(self, got, want):
        if isinstance(want, dict):
            self.assertEqual(set(got), set(want))
            for key in want:
                self.same(got[key], want[key])
        elif isinstance(want, float):
            self.assertAlmostEqual(float(got), want, delta=0.001)
        else:
            self.assertEqual(got, want)

    def as_reference(self, result, want):
        """Shape a result like the reference answer it is compared with."""
        if isinstance(want, dict) and "float_ids" in want:
            return {"float_ids": result.detail["float_ids"], "count": result.value}
        if isinstance(want, dict):
            return {"value": result.value, "profile": result.detail["profile"]}
        return result.value

    def test_25_numeric_references_through_the_planner(self):
        questions = benchmark("numeric")
        self.assertEqual(len(questions), 25)
        for q in questions:
            with self.subTest(q["id"]):
                outcome = self.ask(q["question"])
                self.assertEqual(outcome.plan.route, "data", outcome.plan.decline)
                result = outcome.result
                self.assertEqual(result.status, "ok", result.message)   # never not_enough_data
                self.same(self.as_reference(result, q["reference"]), q["reference"])

    def test_every_data_result_has_value_unit_dates_and_count(self):
        for q in benchmark("numeric"):
            with self.subTest(q["id"]):
                result = self.ask(q["question"]).result
                self.assertIsNotNone(result.value)
                self.assertGreaterEqual(result.n_profiles, 1)
                if q["id"] == "q16":   # a date has no unit
                    self.assertIsNone(result.unit)
                else:
                    self.assertIn(result.unit, ("dbar", "°C", "PSU", "profiles", "floats", "cycle"))
                self.assertIsNotNone(result.date_range, q["id"])

    def test_units(self):
        self.assertEqual(self.ask("What is the highest salinity in the dataset?").result.unit, "PSU")
        self.assertEqual(self.ask("What is the highest temperature in the dataset?").result.unit, "°C")
        self.assertEqual(self.ask("What is the deepest pressure reached by any float?").result.unit, "dbar")

    def test_commands_and_declines_run_no_sql(self):
        self.assertIsNone(self.ask("show float 1900122").result)
        self.assertIsNone(self.ask("What is the oxygen in the Arabian Sea?").result)
        self.assertIsNone(self.ask("Find profiles near the Maldives.").result)

    # --------------------------------------------------------- minimum data
    def test_too_few_profiles_is_not_enough_data(self):
        result = self.run_plan(operation="mean", variable="temperature", level=Level(kind="surface"),
                               scope=Scope(region="maldives", year=2005))   # 3 profiles
        self.assertEqual((result.status, result.value), ("not_enough_data", None))
        self.assertLess(result.n_profiles, MIN_PROFILES)
        self.assertIn(str(MIN_PROFILES), result.message)

    def test_no_profiles_is_no_match(self):
        result = self.run_plan(operation="mean", variable="temperature", level=Level(kind="surface"),
                               scope=Scope(region="maldives", year=2010))
        self.assertEqual((result.status, result.n_profiles), ("no_match", 0))
        self.assertIn("Searched: mean surface (10 dbar or shallower) temperature", result.message)
        self.assertIn("Maldives box", result.message)
        self.assertIn("in 2010", result.message)
        self.assertIn("None in 2010", result.message)
        self.assertIn(2005, result.detail["profiles_per_year"])

    def test_no_match_in_the_arabian_sea_in_2010_lists_profiles_per_year(self):
        result = self.ask("What is the mean surface temperature in the Arabian Sea in 2010?").result
        self.assertEqual(result.status, "no_match")
        self.assertIn("2003: 42, 2004: 12, 2023: 25, 2024: 109, 2025: 110, 2026: 45", result.message)
        self.assertEqual(result.detail["profiles_per_year"][2004], 12)

    def test_depth_profile_hides_bins_with_too_few_profiles(self):
        result = self.run_plan(operation="depth_profile", variable="temperature",
                               scope=Scope(region="arabian_sea"))
        self.assertEqual(result.status, "ok")
        self.assertEqual(len(result.value), 7)
        self.assertTrue(all(b["mean"] is not None for b in result.value[:4]))

    # -------------------------------------------------------- comparisons
    def test_compare_regions_reports_shared_profiles(self):
        result = self.ask("Compare surface salinity between Sri Lanka and Bay of Bengal").result
        self.assertEqual(result.status, "ok")
        detail = result.detail
        self.assertTrue(detail["boxes_overlap"])
        self.assertGreater(detail["shared_profiles"], 0)
        self.assertIn("lie in both regions", result.message)
        # n_profiles counts each shared profile once
        self.assertEqual(result.n_profiles,
                         detail["a"]["n_profiles"] + detail["b"]["n_profiles"] - detail["shared_profiles"])
        self.assertAlmostEqual(result.value, detail["a"]["mean"] - detail["b"]["mean"], places=9)

    def test_compare_disjoint_regions_has_no_shared_profiles(self):
        result = self.ask("Compare the surface temperature of the Arabian Sea and the Bay of Bengal").result
        self.assertEqual((result.detail["boxes_overlap"], result.detail["shared_profiles"]), (False, 0))
        self.assertEqual(result.n_profiles, result.detail["a"]["n_profiles"] + result.detail["b"]["n_profiles"])

    def test_compare_with_a_small_region_is_not_enough_data(self):
        result = self.run_plan(operation="compare", variable="temperature", level=Level(kind="surface"),
                               scope=Scope(year=2005),
                               compare=Compare(kind="regions", regions=["maldives", "arabian_sea"]))
        self.assertEqual(result.status, "not_enough_data")

    # ------------------------------------------------------------- anomaly
    def test_anomaly_flags_and_names_the_threshold(self):
        result = self.ask("Is the salinity of float 1902671 cycle 46 between 50 and 100 dbar unusual?").result
        self.assertEqual((result.status, result.unit), ("ok", "z-score"))
        self.assertLess(result.value, -ANOMALY_THRESHOLD)
        self.assertTrue(result.detail["is_anomaly"])
        self.assertEqual(result.detail["threshold"], ANOMALY_THRESHOLD)
        self.assertIn("|z| > 3.5", result.rule)
        self.assertGreaterEqual(result.n_profiles, 30)

    def test_anomaly_that_is_normal(self):
        result = self.ask("Is the surface temperature of float 1902671 cycle 10 an anomaly?").result
        self.assertEqual(result.status, "ok")
        self.assertLessEqual(abs(result.value), ANOMALY_THRESHOLD)
        self.assertFalse(result.detail["is_anomaly"])
        self.assertEqual(result.detail["region"], "arabian_sea")

    def test_anomaly_with_a_small_baseline_is_not_enough_data(self):
        # Arabian Sea in April has fewer than 30 other profiles.
        result = self.ask("Is the surface temperature of float 1902671 cycle 19 an anomaly?").result
        self.assertEqual(result.status, "not_enough_data")
        self.assertLess(result.n_profiles, 30)
        self.assertIsNone(result.value)

    def test_anomaly_outside_every_region(self):
        result = self.ask("Is the surface temperature of float 1900121 cycle 10 an anomaly?").result
        self.assertEqual(result.status, "no_match")
        self.assertIn("not inside any region", result.message)

    # --------------------------------------------------------------- safety
    def test_planner_uses_a_read_only_connection(self):
        cur = self.conn.cursor()
        with self.assertRaises(Exception):
            cur.execute("DELETE FROM profiles")
        self.conn.rollback()


if __name__ == "__main__":
    unittest.main()
