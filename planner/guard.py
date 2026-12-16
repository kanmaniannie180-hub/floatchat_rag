"""Extra guard for plans proposed by an LLM.

The rule planner accounts for every word of a question (planner/coverage.py). That
check cannot be applied to an LLM plan without declining everything the rules
declined, so this is a narrower one: rejects a plan that drops (or invents) a
number, year, month, region or float, or a question with a condition the plan
types cannot express. It also rejects a plan whose operation or variable differs
from what the rules would use, using the rules' own detection. If the rules cannot
tell which operation is meant, the plan is rejected.

It does NOT check the level, what is counted (profiles or floats), most or fewest,
or the order of a comparison.
"""
import re

from core.utils import normalize_text
from db.regions import region_for_text
from planner.coverage import MONTHS, _strip_box, data_clause
from planner.rules import _data_plan

INEXPRESSIBLE = (
    ("a data mode", r"delayed[- ]?mode|real[- ]?time|data[_ ]mode|\badjusted\b|\bmode [rad]\b"),
    ("an exclusion", r"\b(not|except|excluding|exclude|ignoring|ignore|without|omitting|leaving out|"
                     r"other than|apart from)\b|n't\b"),
    ("a latitude or longitude limit", r"\b(north|south|east|west)(ern)? of\b|\blatitude|\blongitude|\bequator"),
    ("a date range or season", r"\b(since|before|after|until|onwards?|through|season|summer|winter|spring|"
                               r"autumn|monsoon|decade)\b"),
    ("a grouping", r"\b(per|each|by) (year|month|float|region|mode|cycle)\b|\bfor each\b"),
    ("an inclusive count limit", r"\bat (least|most)\b|\bor (more|less|deeper|shallower)\b"),
    ("a statistic that is not offered", r"\bmedian\b|\bstandard deviation\b|\bpercentile\b|\brange of\b"),
    ("a quality flag", r"\bflag"),
)


def _months(q):
    found = {i + 1 for i, name in enumerate(MONTHS) if name != "may" and re.search(rf"\b{name}\b", q)}
    if re.search(r"\b(in|of|during) may\b|\bmay (19|20)\d\d\b", q):
        found.add(5)
    return found


def _same_request(question, data, ctx):
    """Compare with the plan the rules would build (their wording check left aside)."""
    q, _ = data_clause(normalize_text(question).rstrip("?.! "))
    try:
        mine = _data_plan(q, ctx)       # runs the rules' variable and operation detection
    except Exception:
        return "the rules cannot tell which operation and variable are asked for"
    if data.operation != mine.operation:
        return f"operation differs: rules {mine.operation}, plan {data.operation}"

    def asked(plan):
        return plan.variable, plan.field, plan.threshold.variable if plan.threshold else None

    if asked(data) != asked(mine):
        return "the variable differs from the one in the question"
    return None


def guard(question, data, ctx):
    """A reason to reject the DataPlan `data` for `question`, or None."""
    q = question.lower()
    for name, pattern in INEXPRESSIBLE:
        if re.search(pattern, q):
            return f"the question has {name}, which a plan cannot express"

    scope, compare = data.scope, data.compare
    regions = set([scope.region] if scope.region else []) | set(compare.regions if compare else [])
    named = set(region_for_text(q))
    if named != regions:
        return f"regions differ: question {sorted(named)}, plan {sorted(regions)}"
    for key in regions:
        q = _strip_box(q, key)              # "(5-25°N, 60-75°E)" restates the box

    months = _months(q)
    if months != ({scope.month} if scope.month else set()):
        return "the month in the plan is not the month in the question"

    floats = set(re.findall(r"\b\d{7}\b", q))
    if floats != ({scope.float_id} if scope.float_id else set()):
        return "the floats differ between question and plan"
    q = re.sub(r"\b\d{7}\b", " ", q)

    cycles = set(compare.cycles if compare else []) | ({scope.cycle} if scope.cycle is not None else set())
    asked = {int(a or b) for a, b in
             re.findall(r"\bcycles?\s+(?:number\s+)?(\d+)|\b(\d+)(?:st|nd|rd|th) cycle", q)}
    if asked - cycles or (cycles and not asked and not re.search(r"\b(first|last|latest)\b|\bcycles\b", q)):
        return "the cycles differ between question and plan"

    years = {int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b(?!\s*dbar)", q)}
    if years != ({scope.year} if scope.year else set()):
        return "the year in the plan is not the year in the question"

    used = {float(c) for c in cycles} | {float(y) for y in years}
    used |= {v for v in (data.level.low, data.level.high) if v is not None}
    used |= set(data.depth_bin or ())
    if data.threshold:
        used.add(data.threshold.value)
    dropped = [n for n in re.findall(r"(?<![a-z_\d.])\d+(?:\.\d+)?", q) if float(n) not in used]
    if dropped:
        return f"the plan does not use: {', '.join(dropped)}"
    return _same_request(question, data, ctx)
