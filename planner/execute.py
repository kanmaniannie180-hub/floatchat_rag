"""Run a typed plan against the database (read-only connection).

Only data plans touch SQL. Command, text and decline plans are returned as they
are: the app shows commands, and the retrieval step for text and both routes is
not run in Phase 2.
"""
from db import queries
from db.regions import REGIONS, overlap, regions_containing
from planner.plan import (ANOMALY_MIN_SAMPLE, ANOMALY_THRESHOLD, MAD_SCALE, MIN_PROFILES, UNITS,
                          DataResult, Outcome)

ANOMALY_RULE = f"|z| > {ANOMALY_THRESHOLD} flags an anomaly (robust z-score, median and MAD)"


def to_db_scope(scope, box=None):
    region_box = REGIONS[scope.region].bounds if scope.region else box
    return queries.Scope(scope.float_id, scope.cycle, region_box, scope.year, scope.month)


def _range(raw):
    return [raw["date_min"], raw["date_max"]] if raw.get("date_min") else None


def _result(plan, raw, unit, *, aggregate, value=None, detail=None, message=None, rule=None):
    """Apply the minimum-profile rule and build the result."""
    n = raw["n_profiles"]
    value = raw["value"] if value is None else value
    base = dict(operation=plan.operation, unit=unit, date_range=_range(raw), n_profiles=n,
                detail=detail or {}, rule=rule)
    if value is None and n == 0:
        return DataResult(status="no_match", message=message or "No profiles match.", **base)
    if aggregate and n < MIN_PROFILES:
        return DataResult(status="not_enough_data",
                          message=f"Only {n} matching profile(s); at least {MIN_PROFILES} are needed.",
                          **base)
    if value is None:
        return DataResult(status="no_match", message=message or "No value for these parameters.", **base)
    return DataResult(status="ok", value=value, message=message, **base)


def _aggregate(plan):
    """Region, float and dataset aggregates need MIN_PROFILES; one named profile needs 1."""
    return not plan.scope.single_profile


def _mean_min_max(conn, plan):
    scope = to_db_scope(plan.scope)
    if plan.field:
        raw = queries.field_stat(conn, plan.operation, plan.field, scope)
        unit = "cycle" if plan.field == "cycle" else None
        return _result(plan, raw, unit, aggregate=_aggregate(plan))
    level = plan.level
    raw = queries.level_stat(conn, plan.operation, plan.variable, scope, level.kind,
                             level.low, level.high, want_location=plan.return_where)
    detail = {"profile": raw["profile"]} if "profile" in raw else {}
    return _result(plan, raw, UNITS[plan.variable], aggregate=_aggregate(plan), detail=detail)


def _count(conn, plan):
    scope = to_db_scope(plan.scope)
    threshold = None
    if plan.threshold:
        t = plan.threshold
        threshold = (t.variable, t.op, t.value)
    raw = queries.count_stat(conn, plan.count_of, scope, threshold, plan.group_by == "float",
                             plan.pick == "fewest")
    detail = {"float_ids": raw["float_ids"]} if "float_ids" in raw else {}
    unit = "floats" if plan.count_of == "floats" else "profiles"
    result = DataResult(status="ok", operation="count", value=raw["value"], unit=unit,
                        date_range=_range(raw), n_profiles=raw["n_profiles"], detail=detail)
    return result  # a count of zero is an answer, so no minimum applies


def _depth_profile(conn, plan):
    scope = to_db_scope(plan.scope)
    if plan.threshold:
        t = plan.threshold
        raw = queries.first_crossing(conn, plan.variable, t.op, t.value, plan.scope.float_id,
                                     plan.scope.cycle)
        word = "below" if t.op == "<" else "above"
        return _result(plan, raw, "dbar", aggregate=False,
                       message=f"No good level {word} {t.value} {UNITS[plan.variable]}."
                       if raw["value"] is None else None)
    total = queries.level_stat(conn, "mean", plan.variable, scope)
    minimum = 1 if plan.scope.single_profile else MIN_PROFILES
    bins = queries.depth_bins(conn, plan.variable, scope)
    for b in bins:
        if b["n_profiles"] < minimum:
            b["mean"] = None  # too few profiles in this bin to report
    return _result(plan, total, UNITS[plan.variable], aggregate=_aggregate(plan),
                   value=bins, detail={"bins": "mean per bin, low <= pressure < high (dbar)"})


def _anomaly(conn, plan):
    scope, low_high = plan.scope, tuple(plan.depth_bin)
    empty = {"value": None, "n_profiles": 0, "date_min": None, "date_max": None}
    info = queries.profile_info(conn, scope.float_id, scope.cycle)
    if info is None or info["date"] is None:
        return _result(plan, empty, "z-score", aggregate=False, rule=ANOMALY_RULE,
                       message="The profile does not exist or has no good date.")
    inside = regions_containing(info["lat"], info["lon"])
    region = scope.region or (inside[0] if len(inside) == 1 else None)
    if region is None or region not in inside:
        why = ("lies in several region boxes: name one" if len(inside) > 1 else
               "is not inside the requested region" if scope.region else
               "is not inside any region box")
        return _result(plan, empty, "z-score", aggregate=False, rule=ANOMALY_RULE,
                       message=f"The profile {why}.")
    base = queries.anomaly_baseline(conn, plan.variable, scope.float_id, scope.cycle,
                                    REGIONS[region].bounds, *low_high)
    if base is None:
        return _result(plan, empty, "z-score", aggregate=False, rule=ANOMALY_RULE,
                       message="The profile has no good levels in that depth bin.")
    raw = {"value": None, "n_profiles": base["n"], "date_min": base["date_min"],
           "date_max": base["date_max"]}
    detail = {"region": region, "month": base["month"], "depth_bin": list(low_high),
              "profile_mean": base["value"], "baseline_median": base["median"],
              "baseline_mad": base["mad"], "threshold": ANOMALY_THRESHOLD,
              "min_sample": ANOMALY_MIN_SAMPLE}
    if base["n"] < ANOMALY_MIN_SAMPLE:
        return DataResult(status="not_enough_data", operation="anomaly", unit="z-score",
                          date_range=_range(raw), n_profiles=base["n"], detail=detail,
                          rule=ANOMALY_RULE,
                          message=f"Only {base['n']} baseline profiles; at least "
                                  f"{ANOMALY_MIN_SAMPLE} are needed.")
    if not base["mad"]:
        return DataResult(status="not_enough_data", operation="anomaly", unit="z-score",
                          date_range=_range(raw), n_profiles=base["n"], detail=detail,
                          rule=ANOMALY_RULE, message="The baseline has no spread (MAD is 0).")
    z = (base["value"] - base["median"]) / (MAD_SCALE * base["mad"])
    detail["is_anomaly"] = abs(z) > ANOMALY_THRESHOLD
    return DataResult(status="ok", operation="anomaly", value=z, unit="z-score",
                      date_range=_range(raw), n_profiles=base["n"], detail=detail, rule=ANOMALY_RULE)


def _compare(conn, plan):
    cmp, level, variable = plan.compare, plan.level, plan.variable
    unit = UNITS[variable]
    if cmp.kind == "regions":
        sides = []
        for key in cmp.regions:
            scope = queries.Scope(box=REGIONS[key].bounds, year=plan.scope.year, month=plan.scope.month)
            sides.append(queries.level_stat(conn, "mean", variable, scope, level.kind,
                                            level.low, level.high, want_ids=True))
        a, b = sides
        shared = a["ids"] & b["ids"]
        union = a["ids"] | b["ids"]
        dates = [d for s in sides for d in (s["date_min"], s["date_max"]) if d]
        raw = {"value": None, "n_profiles": len(union),
               "date_min": min(dates) if dates else None, "date_max": max(dates) if dates else None}
        detail = {"a": {"region": cmp.regions[0], "mean": a["value"], "n_profiles": a["n_profiles"]},
                  "b": {"region": cmp.regions[1], "mean": b["value"], "n_profiles": b["n_profiles"]},
                  "boxes_overlap": overlap(*cmp.regions), "shared_profiles": len(shared)}
        note = None
        if shared:
            note = (f"{len(shared)} profile(s) lie in both regions: they count in each mean, "
                    "and once in n_profiles.")
        if min(a["n_profiles"], b["n_profiles"]) < MIN_PROFILES:
            return DataResult(status="not_enough_data", operation="compare", unit=unit,
                              date_range=_range(raw), n_profiles=raw["n_profiles"], detail=detail,
                              message=f"Each region needs at least {MIN_PROFILES} profiles.")
        return DataResult(status="ok", operation="compare", value=a["value"] - b["value"], unit=unit,
                          date_range=_range(raw), n_profiles=raw["n_profiles"], detail=detail,
                          message=note)
    if cmp.kind == "cycles":
        first, last = cmp.cycles
        sides = [queries.level_stat(conn, "mean", variable,
                                    queries.Scope(plan.scope.float_id, c), level.kind, level.low, level.high)
                 for c in (first, last)]
        detail = {"from_cycle": first, "to_cycle": last,
                  "from_value": sides[0]["value"], "to_value": sides[1]["value"]}
    else:  # surface_deepest
        scope = to_db_scope(plan.scope)
        sides = [queries.level_stat(conn, "mean", variable, scope, kind) for kind in ("surface", "deepest")]
        detail = {"surface": sides[0]["value"], "deepest": sides[1]["value"]}
    dates = [d for s in sides for d in (s["date_min"], s["date_max"]) if d]
    raw = {"value": None, "n_profiles": min(s["n_profiles"] for s in sides),
           "date_min": min(dates) if dates else None, "date_max": max(dates) if dates else None}
    if any(s["value"] is None for s in sides):
        return _result(plan, raw, unit, aggregate=False, detail=detail,
                       message="One side has no good value for these parameters.")
    value = (sides[1]["value"] - sides[0]["value"]) if cmp.kind == "cycles" \
        else (sides[0]["value"] - sides[1]["value"])
    raw["n_profiles"] = 1 if cmp.kind == "surface_deepest" else 2
    return _result(plan, raw, unit, aggregate=False, value=value, detail=detail)


RUNNERS = {"mean": _mean_min_max, "min": _mean_min_max, "max": _mean_min_max, "count": _count,
           "depth_profile": _depth_profile, "anomaly": _anomaly, "compare": _compare}


def describe_search(plan):
    """What a data plan looked for, in words: 'mean surface temperature in the Arabian Sea ...'."""
    level = plan.level
    where = {"all": "", "surface": "surface (10 dbar or shallower) ", "deepest": "deepest ",
             "range": f"{level.low:g}-{level.high:g} dbar " if level.kind == "range" else "",
             "deeper": f"deeper than {level.low:g} dbar " if level.kind == "deeper" else "",
             "shallower": f"shallower than {level.high:g} dbar " if level.kind == "shallower" else ""}[level.kind]
    what = plan.field or (f"{where}{plan.variable}" if plan.variable else "profiles")
    if plan.operation == "count":
        what = f"{plan.count_of} counted"
    elif plan.operation == "compare":
        what = f"{where}{plan.variable} compared ({plan.compare.kind.replace('_', ' vs ')})"
    elif plan.operation == "anomaly":
        what = f"{plan.variable} in {plan.depth_bin[0]:g}-{plan.depth_bin[1]:g} dbar"
    scope, parts = plan.scope, []
    if scope.region:
        b = REGIONS[scope.region]
        parts.append(f"in the {b.label} box ({b.lat_min:g} to {b.lat_max:g} N, "
                     f"{b.lon_min:g} to {b.lon_max:g} E)")
    if scope.float_id:
        parts.append(f"for float {scope.float_id}" + (f" cycle {scope.cycle}" if scope.cycle is not None else ""))
    if scope.year:
        parts.append(f"in {scope.year}")
    if scope.month:
        parts.append(f"in month {scope.month}")
    return " ".join([f"{plan.operation} {what}".strip()] + parts) + ", using good-QC values only"


def _explain_no_match(conn, plan, result):
    """Say what was searched; for a region and year, add the profiles per year in that region."""
    searched = f"Searched: {describe_search(plan)}. {result.n_profiles} matching profile(s)."
    note = result.message if result.message and not result.message.startswith("No ") else None
    text = " ".join(x for x in (searched, note) if x)
    detail = dict(result.detail)
    scope = plan.scope
    if scope.region and scope.year:
        per_year = queries.profiles_per_year(conn, REGIONS[scope.region].bounds)
        detail["profiles_per_year"] = per_year
        listed = ", ".join(f"{y}: {n}" for y, n in per_year.items()) or "none in any year"
        text += (f" Profiles per year in the {REGIONS[scope.region].label} box: {listed}."
                 + ("" if scope.year in per_year else f" None in {scope.year}."))
    return result.model_copy(update={"message": text, "detail": detail})


def execute(conn, plan):
    """Run a plan and return an Outcome. Only data and both routes query the database."""
    if plan.data is None:
        return Outcome(plan=plan)
    result = RUNNERS[plan.data.operation](conn, plan.data)
    if result.status == "no_match":
        result = _explain_no_match(conn, plan.data, result)
    return Outcome(plan=plan, result=result)
