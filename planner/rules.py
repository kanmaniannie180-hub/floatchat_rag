"""Deterministic rule-based planner. No LLM, no network.

Order of work for one question:
  1. decline what cannot be answered (planner/declines.py)
  2. app commands ("show float 1900122") go through core.query_engine.parse_query
  3. descriptive questions ("find profiles with low salinity ...") go to the text route
  4. numeric questions become a typed DataPlan; if the wording does not pin
     one down, the question is declined as ambiguous and says what is missing
"""
import re

from core.query_engine import parse_query
from core.utils import normalize_text
from db.queries import DEPTH_BINS
from db.regions import REGIONS, region_for_text
from planner.coverage import (DEEPER, LIMITS, RANGE, SHALLOWER, TOP, data_clause, leftover)
from planner.declines import check_plan, check_text, declined
from planner.plan import (Compare, DataPlan, Decline, Level, QueryPlan, Scope, Threshold,
                          UiCommand)

# ----------------------------------------------------------------- patterns
COMMAND_SHAPES = (
    r"(show|display|plot) (all )?(float )?trajectories",
    r"(show|display) all floats",
    r"((show|display) )?float \d+",
    r"(show|display) latest (temperature |salinity )?profile( for float \d+)?",
    r"compare cycles? \d+ (and|vs) \d+",
    r"(show|display) (temperature|salinity) (of|for) float \d+",
    r"(show|display) (temperature|salinity) for cycle \d+",
)
TEXT_START = re.compile(r"^(find|show|list|which|where|search|give me|display|profiles?)\b")
DATA_START = re.compile(r"^(what|how|on what|at what|when|which float)\b")
STRONG = re.compile(
    r"how many|number of|average|\bmean\b|maxim|minim|highest|lowest|warmest|coldest|saltiest|"
    r"freshest|largest|smallest|deepest pressure|how much|differ|change|compare|anomal|unusual|"
    r"outlier|at what (pressure|depth)|first drop|most profiles|latest cycle|last cycle|"
    r"cycle number|what date|on what date|when did|earliest")
EXPLAIN = re.compile(r"explain|describe|summari[sz]e|tell me about|interpret|what does (this|that)")
VAGUE = re.compile(r"\b(warm|hot|cold|cool|high|low|big|large|small|nearby|recently|soon|fresh|salty)\b")
GLOBAL = re.compile(r"\b(dataset|anywhere|overall|any float|all floats|all profiles|everywhere|"
                    r"globally|in total|across all)\b")
WHERE = re.compile(r"in which profile|which profile|and where|and in which")
NUMBER = r"(-?\d+(?:\.\d+)?)"
ABOVE = re.compile(rf"\b(?:above|over|greater than|more than|higher than|exceeds?|exceeding|"
                   rf"warmer than|saltier than)\s+{NUMBER}")
BELOW = re.compile(rf"\b(?:below|under|less than|lower than|colder than|fresher than)\s+{NUMBER}")
METRES = re.compile(r"\b\d+(?:\.\d+)?\s*(?:m|meters?|metres?)\b")
MONTHS = ("january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december")


class _Ambiguous(Exception):
    def __init__(self, reason, code="ambiguous"):
        self.decline = Decline(code=code, reason=reason)


def _variable(q):
    q = re.sub(r"at what (pressure|depth)", " ", q)  # the thing asked for, not a variable
    found = set()
    if re.search(r"\btemp(erature)?\b|warmer|warmest|colder|coldest|°c", q):
        found.add("temperature")
    if re.search(r"how (warm|cold|hot)\b", q):
        found.add("temperature")
    if re.search(r"salinity|\bpsal\b|saltier|saltiest|fresher|freshest|\bpsu\b|how (salty|fresh)\b", q):
        found.add("salinity")
    if re.search(r"pressure|(maximum|max|deepest|greatest) depth|depth reached|how deep\b",
                 _without_limits(q)):
        found.add("pressure")
    if len(found) > 1:
        raise _Ambiguous("Name one variable (temperature, salinity or pressure); "
                         f"the question mentions {', '.join(sorted(found))}.")
    return found.pop() if found else None


def _without_limits(q):
    for pattern in LIMITS:
        q = pattern.sub(" ", q)
    return q


def _level(q, variable):
    if METRES.search(q):
        raise _Ambiguous("Depths are pressures in dbar here, not metres. Give the range in dbar.")
    for pattern, kind in ((TOP, "top"), (RANGE, "range"), (DEEPER, "deeper"), (SHALLOWER, "shallower")):
        match = pattern.search(q)
        if not match:
            continue
        try:
            if kind == "top":
                return Level(kind="range", low=0, high=float(match.group(1)))
            if kind == "range":
                return Level(kind="range", low=float(match.group(1)), high=float(match.group(2)))
            key = "low" if kind == "deeper" else "high"
            return Level(kind=kind, **{key: float(match.group(1))})
        except ValueError:
            raise _Ambiguous("That pressure range is outside 0 to 2500 dbar.", "unsupported_operation")
    if variable != "pressure":
        if "surface" in q:
            return Level(kind="surface")
        if re.search(r"deepest|\bbottom\b", q):
            return Level(kind="deepest")
    return Level()


def _scope(q, ctx, regions):
    floats = re.findall(r"\bfloat\s+(\d+)", q) or [f for f in sorted(ctx.float_ids)
                                                    if re.search(rf"\b{f}\b", q)]
    q_nocyc = re.sub(r"\bfloat\s+\d+", " ", _without_limits(q))
    single = re.search(r"\bcycle\s+(\d+)", q_nocyc)
    cycle = int(single.group(1)) if single else None
    end = re.search(r"\b(first|last) cycle\b", q)
    if cycle is None and end and floats and floats[0] in ctx.cycles:
        cycle = (min if end.group(1) == "first" else max)(ctx.cycles[floats[0]])
    year = re.search(r"\b((?:19|20)\d{2})\b", q_nocyc)
    month = next((i + 1 for i, name in enumerate(MONTHS) if re.search(rf"\b{name}\b", q_nocyc)), None)
    return Scope(float_id=floats[0] if floats else None,
                 cycle=cycle,
                 region=regions[0] if len(regions) == 1 else None,
                 year=int(year.group(1)) if year else None, month=month)


def _cycle_pair(q):
    q = re.sub(r"\bfloat\s+\d+", " ", q)
    match = re.search(r"cycles?\s+(\d+)\s*(?:to|and|vs\.?|versus|through|-)\s*(?:cycle\s+)?(\d+)", q)
    return [int(match.group(1)), int(match.group(2))] if match else None


def _depth_bin(q, level):
    if level.kind == "range" and (level.low, level.high) in DEPTH_BINS:
        return (level.low, level.high)
    if level.kind == "surface":
        return DEPTH_BINS[0]
    raise _Ambiguous("Anomalies are scored per depth bin. Say 'at the surface' or 'between X and Y "
                     "dbar' with one of: " + ", ".join(f"{a:g}-{b:g}" for a, b in DEPTH_BINS) + ".")


def _threshold(q, variable):
    above, below = ABOVE.search(q), BELOW.search(q)
    if above and below:
        raise _Ambiguous("Give one threshold (above or below), not both.")
    match = above or below
    if not match:
        return None
    if variable not in ("temperature", "salinity"):
        raise _Ambiguous("A threshold needs a variable: temperature (°C) or salinity (PSU).")
    return Threshold(variable=variable, op=">" if above else "<", value=float(match.group(1)))


def _data_plan(q, ctx):
    """Build a DataPlan or raise _Ambiguous."""
    regions = region_for_text(q)
    variable = _variable(q)
    if variable is None and re.search(r"warmer|colder", q):
        variable = "temperature"
    level = _level(q, variable)
    pair = _cycle_pair(q)
    scope = _scope(q, ctx, regions)
    wants_where = bool(WHERE.search(q))
    threshold = _threshold(_without_limits(q), variable)
    vague = VAGUE.search(re.sub(r"\bhow (much )?(warm|hot|cold|cool|salty|fresh)(er)?\b", "", q))
    if vague and threshold is None:
        raise _Ambiguous(f"'{vague.group(1)}' is not a number I can test. Give a threshold, "
                         "for example 'above 29 °C'.")

    # ---- anomaly
    if re.search(r"anomal|unusual|outlier|abnormal", q):
        if variable not in ("temperature", "salinity") or not scope.single_profile:
            raise _Ambiguous("An anomaly is scored for one profile: give the variable, a float and a cycle.")
        return DataPlan(operation="anomaly", variable=variable, scope=scope,
                        depth_bin=_depth_bin(q, level))

    # ---- compare
    if len(regions) >= 2:
        if len(regions) > 2 or not re.search(r"compar|differ|versus|\bvs\b|than|between|and", q):
            raise _Ambiguous("Name exactly two regions to compare.")
        if variable not in ("temperature", "salinity"):
            raise _Ambiguous("Say which variable to compare: temperature or salinity.")
        return DataPlan(operation="compare", variable=variable, level=level,
                        scope=Scope(year=scope.year, month=scope.month),
                        compare=Compare(kind="regions", regions=regions))
    if pair and scope.float_id:
        if variable not in ("temperature", "salinity"):
            raise _Ambiguous("Say which variable to compare: temperature or salinity.")
        return DataPlan(operation="compare", variable=variable, level=level,
                        scope=Scope(float_id=scope.float_id),
                        compare=Compare(kind="cycles", cycles=pair))
    if "surface" in q and re.search(r"deepest|\bbottom\b", q) and \
            re.search(r"warmer|colder|saltier|fresher|differ|minus|than|how much|compar", q):
        if variable not in ("temperature", "salinity") or not scope.single_profile:
            raise _Ambiguous("Surface vs deepest needs a variable, a float and a cycle.")
        return DataPlan(operation="compare", variable=variable, scope=scope,
                        compare=Compare(kind="surface_deepest"))

    # ---- first level below / above a value
    if threshold and re.search(r"at what (pressure|depth)|\bfirst\b", q):
        if not scope.single_profile:
            raise _Ambiguous("A first-crossing question needs a float and a cycle.")
        return DataPlan(operation="depth_profile", variable=variable, scope=scope, threshold=threshold)

    # ---- profile fields: latest cycle, first / last date
    if re.search(r"(latest|last|highest|maximum|max) cycle|cycle number", q):
        return DataPlan(operation="max", field="cycle", scope=scope)
    if re.search(r"what date|on what date|\bwhen\b", q):
        if re.search(r"first|earliest|begin", q):
            return DataPlan(operation="min", field="date", scope=scope)
        if re.search(r"last|latest|most recent", q):
            return DataPlan(operation="max", field="date", scope=scope)

    # ---- depth profile
    if re.search(r"depth profile|vertical profile|profile of|by depth|each depth|per depth|depth bin|"
                 r"with depth|versus depth", q):
        if variable not in ("temperature", "salinity"):
            raise _Ambiguous("Say which variable to profile: temperature or salinity.")
        if scope.is_global:
            raise _Ambiguous("Say which float, cycle or region to profile.")
        return DataPlan(operation="depth_profile", variable=variable, scope=scope)

    # ---- count
    fewest = bool(re.search(r"\b(fewest|least|smallest number|lowest number)\b", q))
    per_float = re.search(r"which float|what float", q) and \
        re.search(r"\b(most|fewest|least|greatest number|smallest number) (of )?(profiles|cycles)\b|"
                  r"\bnumber of profiles\b", q)
    if per_float:
        if fewest and not scope.is_global:
            raise _Ambiguous("'Fewest' is only answered for the whole dataset: inside a region or "
                             "year, floats with no profiles there would be left out.",
                             "unsupported_operation")
        return DataPlan(operation="count", count_of="profiles", group_by="float",
                        pick="fewest" if fewest else "most", scope=scope)
    if re.search(r"how many|number of|\bcount\b", q):
        of = "floats" if re.search(r"\bfloats\b", q) and not re.search(r"\bprofiles\b", q) else "profiles"
        deeper = DEEPER.search(q)
        if deeper and not threshold:
            return DataPlan(operation="count", count_of=of, scope=scope,
                            threshold=Threshold(variable="pressure", op=">", value=float(deeper.group(1))))
        if threshold:
            if "surface" not in q:
                raise _Ambiguous("Say which level the threshold applies to, e.g. 'surface temperature "
                                 "above 29 °C'.")
            return DataPlan(operation="count", count_of=of, level=Level(kind="surface"),
                            scope=scope, threshold=threshold)
        return DataPlan(operation="count", count_of=of, scope=scope)
    # ---- mean, min, max
    op = None
    if re.search(r"average|\bmean\b", q):
        op = "mean"
    elif re.search(r"maxim|\bmax\b|highest|largest|greatest|warmest|saltiest", q):
        op = "max"
    elif re.search(r"minim|\bmin\b|lowest|smallest|coldest|freshest|shallowest", q):
        op = "min"
    elif variable == "pressure" and re.search(r"deepest|how deep", q):
        op = "max"
    if op is None:
        if variable in ("temperature", "salinity") and level.kind in ("surface", "deepest") \
                and scope.single_profile:
            op = "mean"  # one profile: the surface or deepest value
        else:
            raise _Ambiguous("I could not tell what to compute. Ask for a mean, minimum, maximum, "
                             "count, comparison, depth profile or anomaly.", "unsupported_operation")
    if variable is None:
        raise _Ambiguous("Say which variable: temperature, salinity or pressure.")
    if variable == "pressure":
        level = Level()
    if scope.is_global and not GLOBAL.search(q):
        raise _Ambiguous("Say where: a float, a region or a year, or 'in the dataset' for everything.")
    return DataPlan(operation=op, variable=variable, level=level, scope=scope,
                    return_where=wants_where and op in ("min", "max"))


class RulePlanner:
    """Planner interface: plan(question) -> QueryPlan."""

    def __init__(self, ctx):
        self.ctx = ctx
        self._frame = ctx.profiles_frame()

    def plan(self, question):
        q = normalize_text(question).rstrip("?.! ")
        if not q:
            return declined(question, Decline(code="ambiguous", reason="The question is empty."))

        q, set_aside = data_clause(q)
        decline = check_text(q, self.ctx)
        if decline:
            return declined(question, decline)

        if any(re.fullmatch(shape, q) for shape in COMMAND_SHAPES):
            parsed = parse_query(question, sorted(self.ctx.float_ids), self._frame, None)
            if parsed["intent"] != "unknown":
                command = UiCommand(intent=parsed["intent"], float_id=parsed["float_id"],
                                    parameter=parsed["parameter"], cycle=parsed["cycle"],
                                    compare_cycles=parsed["compare_cycles"])
                return QueryPlan(route="data", question=question, confidence=parsed["confidence"],
                                 command=command)

        strong = bool(STRONG.search(q))
        # "give me the surface temperature of float X" asks for a number
        one_float_value = re.search(r"\bfloat\s+\d", q) and re.search(
            r"\b(temperature|salinity|pressure)\b", q)
        if TEXT_START.match(q) and not strong and not one_float_value:
            return QueryPlan(route="text", question=question, confidence=80, text_query=question)
        if not (strong or DATA_START.match(q) or one_float_value):
            vague = VAGUE.search(q)
            if vague:
                return declined(question, Decline(
                    code="ambiguous", reason=f"'{vague.group(1)}' is not a number I can test. Ask for a "
                                             "statistic and give a threshold, for example 'how many "
                                             "profiles have a surface temperature above 29 °C'."))
            return declined(question, Decline(
                code="ambiguous", reason="I could not tell whether this asks for a number or for "
                                         "descriptive profiles. Rephrase with a statistic "
                                         "(average, maximum, how many ...) or a 'find profiles ...' request."))
        try:
            data = _data_plan(q, self.ctx)
        except _Ambiguous as error:
            return declined(question, error.decline)
        explain = bool(EXPLAIN.search(q))
        ignored = leftover(q, data, explain)
        if ignored:
            return declined(question, Decline(
                code="unsupported_operation",
                reason="I cannot apply this part of the question: "
                       + ", ".join(f"'{w}'" for w in dict.fromkeys(ignored))
                       + ". I only give a number when every condition in the question is applied."))
        route = "both" if explain or set_aside else "data"
        plan = QueryPlan(route=route, question=question, confidence=90, data=data,
                         text_query=question if route == "both" else None)
        decline = check_plan(plan, self.ctx)
        return declined(question, decline) if decline else plan
