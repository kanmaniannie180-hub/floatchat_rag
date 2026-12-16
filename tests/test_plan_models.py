import unittest

from pydantic import ValidationError

from planner.plan import (Compare, DataPlan, Decline, Level, QueryPlan, Scope, Threshold)


class PlanModelTest(unittest.TestCase):
    def test_valid_plans(self):
        DataPlan(operation="mean", variable="temperature", level=Level(kind="surface"),
                 scope=Scope(region="bay_of_bengal"))
        DataPlan(operation="anomaly", variable="salinity", scope=Scope(float_id="1900121", cycle=3),
                 depth_bin=(50, 100))

    def test_values_outside_the_fixed_lists_are_rejected(self):
        with self.assertRaises(ValidationError):
            DataPlan(operation="median", variable="temperature")
        with self.assertRaises(ValidationError):
            DataPlan(operation="mean", variable="oxygen")
        with self.assertRaises(ValidationError):
            Scope(region="north_pacific")
        with self.assertRaises(ValidationError):
            Scope(float_id="1; DROP TABLE profiles")
        with self.assertRaises(ValidationError):
            DataPlan(operation="mean", variable="temperature", sql="SELECT 1")  # unknown field

    def test_operation_rules(self):
        with self.assertRaises(ValidationError):   # pressure has no mean
            DataPlan(operation="mean", variable="pressure")
        with self.assertRaises(ValidationError):   # anomaly needs one profile and a listed bin
            DataPlan(operation="anomaly", variable="temperature", scope=Scope(float_id="1900121", cycle=1),
                     depth_bin=(0, 7))
        with self.assertRaises(ValidationError):
            DataPlan(operation="anomaly", variable="temperature", scope=Scope(region="maldives"),
                     depth_bin=(0, 10))
        with self.assertRaises(ValidationError):   # a count threshold is a surface threshold
            DataPlan(operation="count", count_of="profiles",
                     threshold=Threshold(variable="temperature", op=">", value=29))
        with self.assertRaises(ValidationError):   # comparing a region with itself
            Compare(kind="regions", regions=["maldives", "maldives"])
        with self.assertRaises(ValidationError):
            Level(kind="range", low=50, high=10)
        with self.assertRaises(ValidationError):   # a cycle needs its float
            Scope(cycle=3)

    def test_route_must_match_the_fields(self):
        data = DataPlan(operation="count", count_of="floats")
        QueryPlan(route="data", question="q", data=data)
        QueryPlan(route="both", question="q", data=data, text_query="q")
        QueryPlan(route="text", question="q", text_query="q")
        QueryPlan(route="decline", question="q", decline=Decline(code="ambiguous", reason="r"))
        for kwargs in (dict(route="data"), dict(route="text", data=data),
                       dict(route="decline", data=data), dict(route="both", data=data),
                       dict(route="data", data=data, text_query="q")):
            with self.assertRaises(ValidationError, msg=str(kwargs)):
                QueryPlan(question="q", **kwargs)
        with self.assertRaises(ValidationError):
            QueryPlan(route="guess", question="q")


if __name__ == "__main__":
    unittest.main()
