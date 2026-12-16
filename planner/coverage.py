"""Nothing in a question may be silently ignored.

After the rules build a data plan, every word of the data clause must be accounted
for: by a part of that plan, or by a short list of words that cannot change the
answer. Anything left over is a condition the plan does not apply, so the planner
declines and names it. This is an allow list on purpose: an unknown qualifier
causes a decline, never a wrong number.

A second, definitional clause ("What is PSAL, and ...") is set aside first. It is a
question for the documentation, not a condition on the data.
"""
import re

from db.regions import REGIONS, region_for_text

MONTHS = ("january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december")

# ---------------------------------------------------------------- pressure limits
NUM = r"(\d+(?:\.\d+)?)"
TOP = re.compile(rf"\b(?:in |over |within )?(?:the )?(?:top|upper|uppermost|first) {NUM}\s*dbar\b")
DEEPER = re.compile(rf"\b(?:deeper than|below|beneath|beyond) {NUM}\s*dbar\b")
SHALLOWER = re.compile(rf"\bshallower than {NUM}\s*dbar\b")
RANGE = re.compile(rf"(?:\b(?:between|from) )?\b{NUM}\s*(?:and|to|-)\s*{NUM}\s*dbar\b")
LIMITS = (TOP, DEEPER, SHALLOWER, RANGE)

# ---------------------------------------------------------------- clauses
JOIN = re.compile(r",? and (?=(?:what|how|on what|when|which|at what|who)\b)")
DEFINITIONAL = re.compile(r"(what (is|does|makes|range|temperature range|depth|latitude)|who |"
                          r"which (quality|parameters)|how (soon|do)|when might)")
DOCUMENT_WORD = re.compile(r"\bdata_mode\b|\bmeans?\b|\b(test|checks?|quality|mode|flags?|argo|files?|table|"
                           r"expert|trip|cycle|psal|juld|parameters?|sensor|responsible|position|"
                           r"surfaces)\b")
ANCHOR = re.compile(r"float\s+\d|\bcycle\s+\d|\bdataset\b|\bhow many (profiles|floats)\b|"
                    r"\b(19|20)\d\d\b")


def data_clause(q):
    """(the clause to compute, True if a definition clause was set aside)."""
    joins = list(JOIN.finditer(q))
    if joins:
        first, second = q[:joins[-1].start()], q[joins[-1].end():]
        anchored = lambda text: bool(ANCHOR.search(text) or region_for_text(text))
        if (DEFINITIONAL.match(first) and DOCUMENT_WORD.search(first)
                and not anchored(first) and anchored(second)):
            return second, True
    return q, False


# ---------------------------------------------------------------- coverage
EXPLAIN_CLAUSE = re.compile(r",? and (explain|describe|summari[sz]e|tell me about|interpret)\b.*$")

# words that cannot change which number is asked for
FILLER = frozenset("""
a an the of for from in on at to by with and or as is are was were be been did do does done has
have had it its there their this that these those any all me give show tell please can you i
what what's whats which how where float floats float's profile profiles record recorded records
report reported measure measured measurement measurements take taken took collect collected
sample sampled reach reached reaches go went get got value values reading readings level levels
data dataset whole entire overall anywhere total altogether number water ocean argo so far
much many their its own one during along within point lie lies located
""".split())

VARIABLE_WORDS = {
    "temperature": r"\b(temperatures?|temp|warm|cold)\b|°c",
    "salinity": r"\b(salinity|salinities|psal|salty|fresh|psu)\b",
    "pressure": r"\b(pressures?|depth|deep)\b|\bdbar\b",
}
OPERATION_WORDS = {
    "mean": r"\b(average|mean)\b|\bhow (salty|fresh|warm|cold|hot)\b",
    "max": r"\b(maximum|max|highest|largest|greatest|warmest|saltiest|deepest)\b|\bhow deep\b",
    "min": r"\b(minimum|min|lowest|smallest|coldest|freshest|shallowest)\b",
}


def _number(text):
    return float(text.replace("°", ""))


def _strip_box(q, key):
    """Remove '(5-25°n, 60-75°e)' only if it states the box this region really has."""
    b = REGIONS[key]
    pattern = (r"\(?\s*(\d+)°?\s*([ns])?\s*(?:-|to)\s*(\d+)°?\s*([ns])\s*,\s*"
               r"(\d+)°?\s*(?:-|to)\s*(\d+)°?\s*e\s*\)?")

    def check(m):
        low = -int(m[1]) if (m[2] or m[4]) == "s" else int(m[1])
        high = -int(m[3]) if m[4] == "s" else int(m[3])
        same = (low, high, int(m[5]), int(m[6])) == (b.lat_min, b.lat_max, b.lon_min, b.lon_max)
        return " " if same else m[0]

    return re.sub(pattern, check, q)


def leftover(q, plan, explain=False):
    """Words of the data clause that the plan does not apply."""
    def drop(pattern, text, count=0):
        return re.sub(pattern, " ", text, count=count)

    if explain:
        q = drop(EXPLAIN_CLAUSE, q)
        q = drop(r"\b(explain|describe|summari[sz]e|interpret)\b", q)
    scope, level, op = plan.scope, plan.level, plan.operation

    regions = [scope.region] if scope.region else list(plan.compare.regions if plan.compare else [])
    for key in regions:
        q = _strip_box(q, key)
        for alias in REGIONS[key].aliases:
            q = drop(rf"\b(near )?(the )?{alias}( box| region)?\b", q)

    if scope.float_id:
        q = drop(rf"\b(float )?{scope.float_id}('s)?\b", q)
    cycles = plan.compare.cycles if plan.compare and plan.compare.kind == "cycles" else []
    if cycles:
        a, b = cycles
        q = drop(rf"cycles? {a}\s*(to|and|vs\.?|versus|through|-)\s*(cycle )?{b}\b", q, 1)
    if scope.cycle is not None:
        q = drop(rf"\b(cycle {scope.cycle}|(the )?(first|last) cycle)\b", q, 1)
    if scope.year:
        q = drop(rf"\b{scope.year}\b", q, 1)
    if scope.month:
        q = drop(rf"\b{MONTHS[scope.month - 1]}\b", q, 1)

    # ---- pressure limits and levels, only where the operation uses them
    uses_level = (op in ("mean", "min", "max") and plan.variable not in (None, "pressure")) or \
        (op == "compare" and plan.compare.kind != "surface_deepest") or op == "anomaly"
    if uses_level and level.kind in ("range", "deeper", "shallower"):
        pattern = {"range": RANGE, "deeper": DEEPER, "shallower": SHALLOWER}[level.kind]
        q = drop(TOP if level.kind == "range" and TOP.search(q) else pattern, q, 1)
    elif uses_level and level.kind == "surface":
        q = drop(r"\b(sea )?surface\b", q)
    elif uses_level and level.kind == "deepest":
        q = drop(r"\b(deepest|bottom)\b", q)
    if op == "anomaly":
        q = drop(RANGE, q)
        q = drop(r"\b(sea )?surface\b", q)

    t = plan.threshold
    if t and t.variable == "pressure":
        q = drop(DEEPER, q, 1)
    elif t:
        q = drop(rf"\b(above|over|greater than|more than|higher than|exceeds?|exceeding|warmer than|"
                 rf"saltier than|below|under|less than|lower than|colder than|fresher than)\s+"
                 rf"{t.value:g}(\.0+)?\s*(°c|degrees( celsius| c)?|psu)?(?![\w.])", q, 1)
        q = drop(r"\b(sea )?surface\b", q)
        q = drop(VARIABLE_WORDS[t.variable], q)

    if plan.variable:
        q = drop(VARIABLE_WORDS[plan.variable], q)

    # ---- the operation
    if plan.field == "date":
        q = drop(r"\b(on )?what date\b|\bwhen\b|\bdate\b", q)
        q = drop(r"\b(first|earliest|begin|began)\b" if op == "min" else r"\b(most recent|last|latest)\b", q)
    elif plan.field == "cycle":
        q = drop(r"\b(latest|last|highest|maximum|max) cycle( number)?\b|\bcycle number\b", q)
    elif op in OPERATION_WORDS:
        q = drop(OPERATION_WORDS[op], q)
    elif op == "count":
        q = drop(r"\bhow many\b|\bnumber of\b|\bcount\b", q)
        if plan.group_by:
            q = drop(r"\bthat number\b", q)
            q = drop(r"\b(which|what) float\b", q)
            q = drop(r"\b(most|greatest|largest|highest)\b" if plan.pick == "most"
                     else r"\b(fewest|least|smallest|lowest)\b", q)
            q = drop(r"\bcycles\b", q)
    elif op == "compare":
        q = drop(r"\b(compare[ds]?|comparison|difference|differ(s|ed)?|change[ds]?|how much|warmer|colder|"
                 r"saltier|fresher|than|versus|vs|between|minus)\b", q)
        if plan.compare.kind == "surface_deepest":
            q = drop(r"\b(sea )?surface\b|\b(deepest|bottom)\b", q)
    elif op == "depth_profile":
        q = drop(r"\bat what (pressure|depth)\b|\b(first|drops?|falls?)\b" if t else
                 r"\b(depth|vertical) profile\b|\bprofile of\b|\b(by|with|versus|each|per) depth\b|"
                 r"\bdepth bin\b", q)
    elif op == "anomaly":
        q = drop(r"\b(anomal\w*|unusual|outlier|abnormal)\b", q)
    if plan.return_where:
        q = drop(r"\b(and )?in which profile\b|\bwhich profile\b|\b(and )?where\b", q)

    # "which float" and "which profile" ask for a name the plan would not return
    asked = [m[0] for m in re.finditer(r"\b(which|what) (float|profile)\b|\bwhere\b", q)]
    asked += [m[0] for m in re.finditer(r"\bby (float|profile)s?\b", q)]  # a grouping
    if op == "count":  # only profiles and floats can be counted
        asked += [m[0] for m in re.finditer(r"\b(measurements?|readings?|values?|levels?|points?)\b", q)]
    words = re.findall(r"[a-z0-9_°'.%-]+", q)
    return asked + [w for w in (x.strip(".'-") for x in words) if w and w not in FILLER]
