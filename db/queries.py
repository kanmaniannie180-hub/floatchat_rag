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
