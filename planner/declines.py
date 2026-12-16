"""Decline rules. Each returns a Decline (code + reason) or None.

  unsupported_variable   oxygen, chlorophyll, ... : only pressure, temperature, salinity exist
  unknown_region         a place that is not one of the boxes in db/regions.py
  outside_coverage       a year before the first or after the last good profile date
  unknown_float          a float ID that is not in the data
  unknown_cycle          a cycle the float does not have
  ambiguous              the question does not say enough (see planner/rules.py)
  unsupported_operation  forecasts, causes, anything outside the seven operations

check_text works on the wording; check_plan works on a typed plan, so a plan
from any planner (rules or LLM) is held to the same facts.
"""
import re

from db.regions import REGIONS, region_for_text
from planner.plan import Decline, QueryPlan

UNSUPPORTED_VARIABLES = (
    "oxygen", "chlorophyll", "nitrate", "phosphate", "silicate", "ph value", "alkalinity",
    "turbidity", "backscatter", "irradiance", "carbon", "current speed", "wind", "wave",
    "rainfall", "density", "sound speed", "fluorescence", "bbp",
)
UNSUPPORTED_OPERATIONS = ("predict", "forecast", "will be", "why ", "because", "cause", "correlat",
                          "trend", "regression", "forecasting")
# named places that are not boxes; "indian ocean" is too broad to be one region
UNKNOWN_PLACES = ("pacific", "atlantic", "arctic", "antarctic", "southern ocean", "mediterranean",
                  "red sea", "north sea", "baltic", "caribbean", "gulf of mexico", "black sea",
                  "indian ocean", "persian gulf", "andaman", "mozambique", "australia", "africa")
GEO_WORD = re.compile(r"\b([a-z]+) (sea|ocean|strait|channel)\b"
                      r"(?! (?:surface|level|water|waters|temperature|salinity|pressure|depth|conditions"
                      r"|profiles?|floats?|data))|\b(bay|gulf) of [a-z]+")
NOT_PLACES = {"the", "in", "of", "a", "an", "this", "that", "which", "deep", "upper", "open",
              "whole", "entire", "global", "world", "average", "mean", "sea", "ocean"}


def check_text(q, ctx):
    """q is lower-cased question text."""
    for word in UNSUPPORTED_VARIABLES:
        if re.search(rf"\b{re.escape(word)}", q):
            return Decline(code="unsupported_variable",
                           reason=f"'{word.strip()}' is not in the data; only pressure (dbar), "
                                  "temperature (°C) and salinity (PSU) are.")

    for match in re.finditer(r"\bfloat\s+(\d+)", q):
        if match.group(1) not in ctx.float_ids:
            return Decline(code="unknown_float",
                           reason=f"Float {match.group(1)} is not in the dataset.")

    named = region_for_text(q)
    for place in UNKNOWN_PLACES:
        if place in q and not (place == "indian ocean" and named):
            return Decline(code="unknown_region",
                           reason=f"'{place}' is not a region I can query. Regions: "
                                  + ", ".join(b.label for b in REGIONS.values()) + ".")
    for match in GEO_WORD.finditer(q):
        phrase = match.group(0)
        if not any(alias in phrase for key in named for alias in REGIONS[key].aliases):
            if match.group(1) not in NOT_PLACES:
                return Decline(code="unknown_region",
                               reason=f"'{phrase}' is not a region I can query. Regions: "
                                      + ", ".join(b.label for b in REGIONS.values()) + ".")

    for year in re.findall(r"\b((?:19|20)\d{2})\b", q):
        if int(year) < ctx.date_min.year or int(year) > ctx.date_max.year:
            return Decline(code="outside_coverage",
                           reason=f"The data covers {ctx.date_min} to {ctx.date_max}; "
                                  f"{year} is outside it.")

    for word in UNSUPPORTED_OPERATIONS:
        if word in q + " ":
            return Decline(code="unsupported_operation",
                           reason="I can compute mean, min, max, count, comparisons, depth "
                                  "profiles and anomalies; I do not forecast or explain causes.")
    return None


def check_plan(plan, ctx):
    """Facts a typed plan must satisfy: the float and cycle exist, the year is covered."""
    if plan.route not in ("data", "both") or plan.data is None:
        return None
    scope = plan.data.scope
    if scope.float_id is not None and scope.float_id not in ctx.float_ids:
        return Decline(code="unknown_float", reason=f"Float {scope.float_id} is not in the dataset.")
    cycles = [scope.cycle] if scope.cycle is not None else []
    if plan.data.compare and plan.data.compare.kind == "cycles":
        cycles += plan.data.compare.cycles
    for cycle in cycles:
        if cycle not in ctx.cycles.get(scope.float_id, ()):
            return Decline(code="unknown_cycle",
                           reason=f"Float {scope.float_id} has no cycle {cycle}.")
    if scope.year is not None and not ctx.date_min.year <= scope.year <= ctx.date_max.year:
        return Decline(code="outside_coverage",
                       reason=f"The data covers {ctx.date_min} to {ctx.date_max}; "
                              f"{scope.year} is outside it.")
    return None


def declined(question, decline):
    return QueryPlan(route="decline", question=question, confidence=95, decline=decline)
