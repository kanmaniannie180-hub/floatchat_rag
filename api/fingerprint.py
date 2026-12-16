"""A short hash of what the database holds, so cached answers die when the data changes.

Covers, for the tables: row count and the newest row version (xmin, which changes on any
insert or update, including manual ones); the latest ingest time; for the views: row
count and definition. Deletes change the counts. About 0.1 s on the full data set.
"""
import hashlib

QUERIES = (
    "SELECT count(*), max(xmin::text::bigint) FROM profiles",
    "SELECT count(*), max(xmin::text::bigint) FROM levels",
    "SELECT count(*), max(started_at), max(xmin::text::bigint) FROM ingest_runs",
    "SELECT count(*) FROM v_profiles",
    "SELECT count(*) FROM v_levels",
    "SELECT count(*) FROM v_surface",
    "SELECT pg_get_viewdef('v_profiles'), pg_get_viewdef('v_levels'), pg_get_viewdef('v_surface')",
)


def fingerprint(conn):
    cur = conn.cursor()
    rows = []
    for query in QUERIES:
        cur.execute(query)
        rows.append([str(value) for value in cur.fetchone()])
    conn.rollback()                 # leave no transaction open on a stale snapshot
    return hashlib.sha256(repr(rows).encode("utf8")).hexdigest()
