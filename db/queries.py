"""Parameterized SQL for the 25 numeric benchmark questions.

All values go in as query parameters. Column names cannot be parameters, so
they come from the fixed lists below and anything else raises KeyError.
The query planner (free-text question to SQL) is a later phase.
Run these with the read-only connection (db.connection.connect()).
"""
import datetime

LEVEL_COLUMN = {"pressure": "pressure", "temperature": "temperature", "salinity": "salinity"}
SURFACE_COLUMN = {"temperature": "surface_temperature", "salinity": "surface_salinity"}
EXTREME = {"max": "DESC", "min": "ASC"}


def _fetch(conn, sql, params=()):
    cur = conn.cursor()
    cur.execute(sql, params)
    return cur.fetchall()


def _scalar(conn, sql, params=()):
    rows = _fetch(conn, sql, params)
    if not rows or rows[0][0] is None:
        raise LookupError("no value for these parameters")
    return rows[0][0]


# ----------------------------------------------------------- one profile
def surface_value(conn, float_id, cycle, variable):
    col = SURFACE_COLUMN[variable]
    return _scalar(conn, f"SELECT {col} FROM v_surface WHERE float_id = %s AND cycle = %s",
                   (float_id, cycle))


def deepest_value(conn, float_id, cycle, variable):
    col = LEVEL_COLUMN[variable]
    return _scalar(conn, f"SELECT {col} FROM v_levels WHERE float_id = %s AND cycle = %s"
                         f" AND {col} IS NOT NULL ORDER BY pressure DESC, level_idx DESC LIMIT 1",
                   (float_id, cycle))


def profile_extreme(conn, float_id, cycle, variable, which):
    col = LEVEL_COLUMN[variable]
    fn = "max" if which == "max" else "min"
    return _scalar(conn, f"SELECT {fn}({col}) FROM v_levels WHERE float_id = %s AND cycle = %s",
                   (float_id, cycle))


def band_mean(conn, float_id, cycle, variable, low, high):
    col = LEVEL_COLUMN[variable]
    return _scalar(conn, f"SELECT avg({col}) FROM v_levels WHERE float_id = %s AND cycle = %s"
                         " AND pressure BETWEEN %s AND %s",
                   (float_id, cycle, low, high))


def surface_minus_deepest(conn, float_id, cycle, variable):
    return (surface_value(conn, float_id, cycle, variable)
            - deepest_value(conn, float_id, cycle, variable))


def surface_change(conn, float_id, from_cycle, to_cycle, variable):
    return (surface_value(conn, float_id, to_cycle, variable)
            - surface_value(conn, float_id, from_cycle, variable))


def first_pressure_below(conn, float_id, cycle, temperature):
    return _scalar(conn, "SELECT pressure FROM v_levels WHERE float_id = %s AND cycle = %s"
                         " AND temperature < %s ORDER BY pressure, level_idx LIMIT 1",
                   (float_id, cycle, temperature))


# ------------------------------------------------------- floats and counts
def count_floats(conn):
    return _scalar(conn, "SELECT count(DISTINCT float_id) FROM profiles")


def count_profiles(conn):
    return _scalar(conn, "SELECT count(*) FROM profiles")


def count_profiles_of_float(conn, float_id):
    return _scalar(conn, "SELECT count(*) FROM profiles WHERE float_id = %s", (float_id,))


def latest_cycle(conn, float_id):
    return _scalar(conn, "SELECT max(cycle) FROM profiles WHERE float_id = %s", (float_id,))


def first_profile_date(conn, float_id):
    return _scalar(conn, "SELECT min(date)::date FROM v_profiles WHERE float_id = %s",
                   (float_id,))


def floats_with_most_profiles(conn):
    rows = _fetch(conn, "SELECT float_id, count(*) AS n FROM profiles GROUP BY float_id"
                        " HAVING count(*) = (SELECT max(n) FROM (SELECT count(*) AS n"
                        " FROM profiles GROUP BY float_id) c) ORDER BY float_id")
    return {"float_ids": [r[0] for r in rows], "count": rows[0][1]}


def dataset_extreme(conn, variable, which):
    """Highest or lowest good value anywhere, with its profile. Ties go to the
    first profile in float, cycle, pressure order."""
    col, direction = LEVEL_COLUMN[variable], EXTREME[which]
    row = _fetch(conn, f"SELECT {col}, float_id, cycle FROM v_levels WHERE {col} IS NOT NULL"
                       f" ORDER BY {col} {direction}, float_id, cycle, pressure, level_idx LIMIT 1")[0]
    return {"value": row[0], "profile": f"{row[1]}_{row[2]}"}


# --------------------------------------------------- profile-level filters
def count_surface_temperature_above(conn, threshold):
    return _scalar(conn, "SELECT count(*) FROM v_surface WHERE surface_temperature > %s",
                   (threshold,))


def count_profiles_in_year(conn, year):
    return _scalar(conn, "SELECT count(*) FROM v_profiles"
                         " WHERE date >= make_date(%s, 1, 1) AND date < make_date(%s, 1, 1)",
                   (year, year + 1))


def count_profiles_in_box(conn, lat_min, lat_max, lon_min, lon_max, year):
    return _scalar(conn, "SELECT count(*) FROM v_profiles"
                         " WHERE lat BETWEEN %s AND %s AND lon BETWEEN %s AND %s"
                         " AND date >= make_date(%s, 1, 1) AND date < make_date(%s, 1, 1)",
                   (lat_min, lat_max, lon_min, lon_max, year, year + 1))


def mean_surface_temperature_in_box(conn, lat_min, lat_max, lon_min, lon_max):
    return _scalar(conn, "SELECT avg(s.surface_temperature) FROM v_surface s"
                         " JOIN v_profiles p USING (profile_id)"
                         " WHERE p.lat BETWEEN %s AND %s AND p.lon BETWEEN %s AND %s",
                   (lat_min, lat_max, lon_min, lon_max))


# --------------------------------------------- the 25 numeric benchmark questions
ARABIAN = (5, 25, 60, 75)
BENGAL = (5, 25, 80, 100)

NUMERIC = {
    "q01": lambda c: surface_value(c, "1900121", 1, "temperature"),
    "q02": lambda c: surface_value(c, "1902669", 5, "salinity"),
    "q03": lambda c: profile_extreme(c, "2900226", 10, "pressure", "max"),
    "q04": lambda c: deepest_value(c, "1902669", 3, "temperature"),
    "q05": lambda c: profile_extreme(c, "1902670", 2, "temperature", "max"),
    "q06": lambda c: profile_extreme(c, "1900121", 10, "salinity", "min"),
    "q07": lambda c: band_mean(c, "1900121", 5, "temperature", 0, 50),
    "q08": lambda c: band_mean(c, "2900226", 1, "salinity", 200, 1000),
    "q09": lambda c: surface_minus_deepest(c, "2900256", 5, "temperature"),
    "q10": lambda c: surface_change(c, "1900121", 1, 5, "temperature"),
    "q11": lambda c: first_pressure_below(c, "1900121", 1, 20),
    "q12": count_floats,
    "q13": count_profiles,
    "q14": lambda c: count_profiles_of_float(c, "1900121"),
    "q15": lambda c: latest_cycle(c, "2900226"),
    "q16": lambda c: first_profile_date(c, "1900121"),
    "q17": floats_with_most_profiles,
    "q18": lambda c: dataset_extreme(c, "salinity", "max"),
    "q19": lambda c: dataset_extreme(c, "temperature", "max"),
    "q20": lambda c: dataset_extreme(c, "temperature", "min"),
    "q21": lambda c: dataset_extreme(c, "pressure", "max"),
    "q22": lambda c: count_surface_temperature_above(c, 29),
    "q23": lambda c: count_profiles_in_year(c, 2005),
    "q24": lambda c: count_profiles_in_box(c, *ARABIAN, 2004),
    "q25": lambda c: mean_surface_temperature_in_box(c, *BENGAL),
}


def answer(conn, question_id):
    """Run the SQL for one numeric question; dates come back as ISO strings."""
    value = NUMERIC[question_id](conn)
    return value.isoformat() if isinstance(value, datetime.date) else value


# =====================================================================
# Phase 2: generic queries used by the planner (planner/execute.py).
# QC, data mode and the 10 dbar surface rule live only in the views
# (v_profiles, v_levels, v_surface); these queries just read them.
# Column names and operators come from the fixed tables below.
# =====================================================================
from dataclasses import dataclass

STATS = {"mean": "avg", "min": "min", "max": "max"}
FIELDS = {"date": "p.date::date", "cycle": "p.cycle"}
COMPARATORS = {"<": "<", ">": ">"}
DEPTH_BINS = ((0, 10), (10, 50), (50, 100), (100, 200), (200, 500), (500, 1000), (1000, 2000))
# a bin holds levels with low <= pressure < high


@dataclass(frozen=True)
class Scope:
    """Which profiles a query covers. Empty means all profiles."""
    float_id: str = None
    cycle: int = None
    box: tuple = None      # (lat_min, lat_max, lon_min, lon_max)
    year: int = None
    month: int = None

    def sql(self, alias="p"):
        """A WHERE fragment on v_profiles aliased `alias`, and its parameters."""
        parts, params = [], []
        if self.float_id is not None:
            parts.append(f"{alias}.float_id = %s")
            params.append(self.float_id)
        if self.cycle is not None:
            parts.append(f"{alias}.cycle = %s")
            params.append(self.cycle)
        if self.box is not None:
            parts.append(f"{alias}.lat BETWEEN %s AND %s AND {alias}.lon BETWEEN %s AND %s")
            params.extend(self.box)
        if self.year is not None:
            parts.append(f"{alias}.date >= make_date(%s, 1, 1) AND {alias}.date < make_date(%s, 1, 1)")
            params.extend([self.year, self.year + 1])
        if self.month is not None:
            parts.append(f"EXTRACT(month FROM {alias}.date) = %s")
            params.append(self.month)
        return (" AND ".join(parts) or "TRUE"), params

    @property
    def single_profile(self):
        return self.float_id is not None and self.cycle is not None


def _iso(value):
    return value.isoformat() if value is not None else None


def _picked(variable, scope, level, low=None, high=None):
    """SQL for one row per (profile, level) or per profile that feeds a statistic."""
    where, params = scope.sql("p")
    col = LEVEL_COLUMN[variable]
    if level == "surface":
        if variable == "pressure":
            raise ValueError("pressure has no surface value")
        s = SURFACE_COLUMN[variable]
        return (f"SELECT s.profile_id, s.float_id, s.cycle, NULL::double precision AS pressure,"
                f" 0 AS level_idx, s.{s} AS v, p.date FROM v_surface s"
                f" JOIN v_profiles p USING (profile_id) WHERE s.{s} IS NOT NULL AND {where}", params)
    base = (f"SELECT l.profile_id, l.float_id, l.cycle, l.pressure, l.level_idx, l.{col} AS v, p.date"
            f" FROM v_levels l JOIN v_profiles p USING (profile_id) WHERE l.{col} IS NOT NULL AND {where}")
    if level == "deepest":
        return (base.replace("SELECT l.profile_id", "SELECT DISTINCT ON (l.profile_id) l.profile_id", 1)
                + " ORDER BY l.profile_id, l.pressure DESC, l.level_idx DESC", params)
    if level == "range":
        return base + " AND l.pressure BETWEEN %s AND %s", params + [low, high]
    if level == "deeper":
        return base + " AND l.pressure > %s", params + [low]
    if level == "shallower":
        return base + " AND l.pressure < %s", params + [high]
    if level == "all":
        return base, params
    raise KeyError(level)


def level_stat(conn, stat, variable, scope, level="all", low=None, high=None,
               want_location=False, want_ids=False):
    """mean / min / max of one variable. Returns value, n_profiles (profiles that
    contribute a good value) and the date range of those profiles."""
    agg = STATS[stat]
    picked, params = _picked(variable, scope, level, low, high)
    extra = ", array_agg(DISTINCT profile_id)" if want_ids else ""
    row = _fetch(conn, f"WITH picked AS ({picked}) SELECT {agg}(v), count(DISTINCT profile_id),"
                       f" min(date), max(date){extra} FROM picked", params)[0]
    out = {"value": row[0], "n_profiles": row[1], "date_min": _iso(row[2]), "date_max": _iso(row[3])}
    if want_ids:
        out["ids"] = set(row[4] or [])
    if want_location and row[0] is not None:
        direction = "DESC" if stat == "max" else "ASC"
        where = _fetch(conn, f"WITH picked AS ({picked}) SELECT float_id, cycle FROM picked"
                             f" ORDER BY v {direction}, float_id, cycle, pressure NULLS LAST,"
                             f" level_idx LIMIT 1", params)[0]
        out["profile"] = f"{where[0]}_{where[1]}"
    return out


def field_stat(conn, stat, field, scope):
    """min / max of a profile field (date or cycle) over a set of profiles."""
    fn = "max" if stat == "max" else "min"
    where, params = scope.sql("p")
    row = _fetch(conn, f"SELECT {fn}({FIELDS[field]}), count(*), min(p.date), max(p.date)"
                       f" FROM v_profiles p WHERE {where}", params)[0]
    value = _iso(row[0]) if field == "date" else row[0]
    return {"value": value, "n_profiles": row[1], "date_min": _iso(row[2]), "date_max": _iso(row[3])}


def count_stat(conn, of, scope, threshold=None, group_by_float=False, fewest=False):
    """Count profiles or floats. threshold = (variable, '<' or '>', value) applies
    to the surface value; ("pressure", ">", value) means "has a good level deeper
    than value". group_by_float returns the float(s) with the most (or fewest)
    matching profiles."""
    where, params = scope.sql("p")
    if group_by_float:
        rows = _fetch(conn, f"SELECT p.float_id, count(*) FROM v_profiles p WHERE {where}"
                            f" GROUP BY p.float_id ORDER BY 2 {'ASC' if fewest else 'DESC'}, 1", params)
        if not rows:
            return {"value": 0, "n_profiles": 0, "date_min": None, "date_max": None, "float_ids": []}
        top = [r[0] for r in rows if r[1] == rows[0][1]]
        dates = _fetch(conn, f"SELECT min(p.date), max(p.date) FROM v_profiles p WHERE {where}", params)[0]
        return {"value": rows[0][1], "n_profiles": sum(r[1] for r in rows),
                "date_min": _iso(dates[0]), "date_max": _iso(dates[1]), "float_ids": top}
    joins, extra = "", ""
    if threshold is not None and threshold[0] == "pressure":
        extra = (" AND EXISTS (SELECT 1 FROM v_levels d WHERE d.profile_id = p.profile_id"
                 f" AND d.pressure {COMPARATORS[threshold[1]]} %s)")
        params = params + [threshold[2]]
    elif threshold is not None:
        variable, op, value = threshold
        joins = " JOIN v_surface s USING (profile_id)"
        extra = f" AND s.{SURFACE_COLUMN[variable]} {COMPARATORS[op]} %s"
        params = params + [value]
    what = "count(DISTINCT p.float_id)" if of == "floats" else "count(*)"
    row = _fetch(conn, f"SELECT {what}, count(*), min(p.date), max(p.date)"
                       f" FROM v_profiles p{joins} WHERE {where}{extra}", params)[0]
    return {"value": row[0], "n_profiles": row[1], "date_min": _iso(row[2]), "date_max": _iso(row[3])}


def depth_bins(conn, variable, scope, bins=DEPTH_BINS):
    """Mean of one variable per depth bin: [{low, high, mean, n_profiles}]."""
    where, params = scope.sql("p")
    col = LEVEL_COLUMN[variable]
    out = []
    for low, high in bins:
        row = _fetch(conn, f"SELECT avg(l.{col}), count(DISTINCT l.profile_id) FROM v_levels l"
                           f" JOIN v_profiles p USING (profile_id) WHERE l.{col} IS NOT NULL"
                           f" AND {where} AND l.pressure >= %s AND l.pressure < %s",
                     params + [low, high])[0]
        out.append({"low": low, "high": high, "mean": row[0], "n_profiles": row[1]})
    return out


def first_crossing(conn, variable, op, value, float_id, cycle):
    """Shallowest good level whose value is below / above `value` (one profile)."""
    col = LEVEL_COLUMN[variable]
    rows = _fetch(conn, f"SELECT l.pressure, p.date FROM v_levels l JOIN v_profiles p USING (profile_id)"
                        f" WHERE l.float_id = %s AND l.cycle = %s AND l.{col} {COMPARATORS[op]} %s"
                        f" ORDER BY l.pressure, l.level_idx LIMIT 1", (float_id, cycle, value))
    n = _fetch(conn, "SELECT count(*) FROM v_profiles WHERE float_id = %s AND cycle = %s",
               (float_id, cycle))[0][0]
    if not rows:
        return {"value": None, "n_profiles": n, "date_min": None, "date_max": None}
    return {"value": rows[0][0], "n_profiles": n,
            "date_min": _iso(rows[0][1]), "date_max": _iso(rows[0][1])}


def profiles_per_year(conn, box=None):
    """{year: profiles with a good date}, in a box or everywhere. Used to explain an empty answer."""
    scope = Scope(box=box)
    where, params = scope.sql("p")
    rows = _fetch(conn, f"SELECT EXTRACT(year FROM p.date)::int, count(*) FROM v_profiles p"
                        f" WHERE p.date IS NOT NULL AND {where} GROUP BY 1 ORDER BY 1", params)
    return {r[0]: r[1] for r in rows}


def profile_info(conn, float_id, cycle):
    """Good date and position of one profile, or None if it does not exist."""
    rows = _fetch(conn, "SELECT date, lat, lon FROM v_profiles WHERE float_id = %s AND cycle = %s",
                  (float_id, cycle))
    return {"date": rows[0][0], "lat": rows[0][1], "lon": rows[0][2]} if rows else None


def anomaly_baseline(conn, variable, float_id, cycle, box, low, high):
    """The profile's mean in a depth bin and the robust baseline from the *other*
    profiles in the same box, same calendar month (all years) and same bin.
    Returns value, median, mad (unscaled), n, date range, month."""
    col = LEVEL_COLUMN[variable]
    sql = f"""
    WITH bm AS (
        SELECT l.profile_id, avg(l.{col}) AS v FROM v_levels l
        WHERE l.{col} IS NOT NULL AND l.pressure >= %s AND l.pressure < %s GROUP BY l.profile_id),
    target AS (
        SELECT p.profile_id, p.date, bm.v FROM v_profiles p JOIN bm USING (profile_id)
        WHERE p.float_id = %s AND p.cycle = %s AND p.date IS NOT NULL),
    base AS (
        SELECT bm.v, p.date FROM bm JOIN v_profiles p USING (profile_id), target t
        WHERE p.profile_id <> t.profile_id
          AND p.lat BETWEEN %s AND %s AND p.lon BETWEEN %s AND %s
          AND EXTRACT(month FROM p.date) = EXTRACT(month FROM t.date)),
    med AS (
        SELECT percentile_cont(0.5) WITHIN GROUP (ORDER BY v) AS m, count(*) AS n,
               min(date) AS d0, max(date) AS d1 FROM base),
    mad AS (
        SELECT percentile_cont(0.5) WITHIN GROUP (ORDER BY abs(base.v - med.m)) AS d
        FROM base, med)
    SELECT t.v, med.m, mad.d, med.n, med.d0, med.d1, EXTRACT(month FROM t.date)::int
    FROM target t, med, mad"""
    rows = _fetch(conn, sql, [low, high, float_id, cycle, *box])
    if not rows:
        return None
    v, m, d, n, d0, d1, month = rows[0]
    return {"value": v, "median": m, "mad": d, "n": n,
            "date_min": _iso(d0), "date_max": _iso(d1), "month": month}
