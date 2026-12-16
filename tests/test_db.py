"""Database tests. They need `docker compose up -d --wait` and `python -m db.ingest`,
and are skipped when the database cannot be reached."""
import datetime
import json
import unittest
import uuid
from pathlib import Path

import netCDF4
import numpy as np

from db import queries
from db.connection import OWNER_URL, READ_ONLY_URL, connect
from db.ingest import RAW_DIR, ingest_file

QUESTIONS = Path(__file__).resolve().parents[1] / "eval" / "questions.jsonl"
VALUE_FIELDS = ["PRES", "PRES_ADJUSTED", "TEMP", "TEMP_ADJUSTED", "PSAL", "PSAL_ADJUSTED"]


def try_connect(variable):
    try:
        return connect(variable)
    except Exception as error:  # no .env, container down, wrong password
        raise unittest.SkipTest(f"database not reachable: {error}")


def file_counts():
    """Profiles and levels per file, counted straight from the NetCDF files.
    A level is a slot with any value or any non-blank QC flag."""
    counts = {}
    for path in sorted(RAW_DIR.glob("*_prof.nc")):
        with netCDF4.Dataset(path) as ds:
            used = None
            for name in VALUE_FIELDS:
                for var, test in ((ds[name], lambda a: ~np.ma.getmaskarray(a)),
                                  (ds[name + "_QC"], lambda a: np.ma.filled(a, b" ") != b" ")):
                    here = test(var[:])
                    used = here if used is None else used | here
            counts[path.name] = (ds.dimensions["N_PROF"].size, int(used.sum()))
    return counts


class LoadTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conn = try_connect(OWNER_URL)

    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def fetch(self, sql, params=()):
        cur = self.conn.cursor()
        cur.execute(sql, params)
        return cur.fetchall()

    def test_all_profiles_loaded(self):
        self.assertEqual(self.fetch("SELECT count(*) FROM profiles")[0][0], 1956)

    def test_counts_match_files(self):
        loaded = {name: (n, lv) for name, n, lv in self.fetch(
            "SELECT p.source_file, count(DISTINCT p.profile_id), count(l.level_idx)"
            " FROM profiles p LEFT JOIN levels l USING (profile_id) GROUP BY 1")}
        self.assertEqual(loaded, file_counts())

    def test_flags_are_consistent(self):
        self.assertEqual(self.fetch("SELECT count(*) FROM profiles"
                                    " WHERE is_short <> (n_levels < 10)")[0][0], 0)
        self.assertEqual(self.fetch(
            "SELECT count(*) FROM v_profiles p WHERE p.has_no_good_pressure <>"
            " NOT EXISTS (SELECT 1 FROM v_levels l WHERE l.profile_id = p.profile_id)")[0][0], 0)

    def test_unique_profiles(self):
        self.assertEqual(self.fetch(
            "SELECT count(*) - count(DISTINCT (float_id, cycle)) FROM profiles")[0][0], 0)

    def test_rerun_is_idempotent(self):
        def snapshot():
            return (self.fetch("SELECT count(*) FROM profiles")[0][0],
                    self.fetch("SELECT count(*) FROM levels")[0][0],
                    self.fetch("SELECT md5(string_agg(concat_ws('|', float_id, cycle, data_mode,"
                               " juld, latitude, longitude, n_levels, is_short,"
                               " has_no_good_pressure), ',' ORDER BY float_id, cycle))"
                               " FROM profiles")[0][0],
                    self.fetch("SELECT md5(string_agg(concat_ws('|', p.float_id, p.cycle,"
                               " l.level_idx, l.pres_raw, l.pres_adj, l.temp_adj, l.psal_adj,"
                               " l.temp_raw_qc), ',' ORDER BY p.float_id, p.cycle, l.level_idx))"
                               " FROM levels l JOIN profiles p USING (profile_id)")[0][0])

        before = snapshot()
        smallest = min(RAW_DIR.glob("*_prof.nc"), key=lambda p: p.stat().st_size)
        self.assertEqual(ingest_file(self.conn, smallest, str(uuid.uuid4()))[0], "unchanged")
        # Force a reload of one file: same content, no duplicates.
        cur = self.conn.cursor()
        cur.execute("DELETE FROM ingest_runs WHERE source_file = %s", (smallest.name,))
        self.conn.commit()
        self.assertEqual(ingest_file(self.conn, smallest, str(uuid.uuid4()))[0], "loaded")
        self.assertEqual(snapshot(), before)

    def test_ingest_runs_record_checksums(self):
        rows = self.fetch("SELECT count(DISTINCT source_file) FROM ingest_runs"
                          " WHERE status <> 'failed' AND length(sha256) = 64")
        self.assertEqual(rows[0][0], 25)


class ReadOnlyTest(unittest.TestCase):
    def test_read_only_user_cannot_write(self):
        conn = try_connect(READ_ONLY_URL)
        try:
            cur = conn.cursor()
            cur.execute("SELECT count(*) FROM v_levels")
            self.assertGreater(cur.fetchone()[0], 0)
            for sql in ("DELETE FROM profiles", "INSERT INTO ingest_runs (run_id, source_file,"
                        " sha256, status, profiles_loaded, levels_loaded, rows_rejected)"
                        " VALUES (gen_random_uuid(), 'x', 'x', 'loaded', 0, 0, 0)",
                        "CREATE TABLE should_fail (x int)"):
                with self.assertRaises(Exception, msg=sql):
                    cur.execute(sql)
                conn.rollback()
        finally:
            conn.close()


class NumericQuestionsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conn = try_connect(READ_ONLY_URL)
        lines = QUESTIONS.read_text(encoding="utf-8").splitlines()
        cls.refs = {q["id"]: q["reference"] for q in map(json.loads, lines)
                    if q["category"] == "numeric"}

    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def same(self, got, want):
        if isinstance(want, dict):
            self.assertEqual(set(got), set(want))
            for key in want:
                self.same(got[key], want[key])
        elif isinstance(want, float):
            self.assertAlmostEqual(float(got), want, delta=0.001)
        else:  # counts, dates, IDs: exact
            self.assertEqual(got, want)

    def test_25_numeric_questions(self):
        self.assertEqual(sorted(self.refs), sorted(queries.NUMERIC))
        self.assertEqual(len(self.refs), 25)
        for qid, want in self.refs.items():
            with self.subTest(qid):
                self.same(queries.answer(self.conn, qid), want)

    def test_dates_are_iso_strings(self):
        self.assertIsInstance(queries.answer(self.conn, "q16"), str)
        datetime.date.fromisoformat(queries.answer(self.conn, "q16"))

    def test_column_names_are_whitelisted(self):
        with self.assertRaises(KeyError):
            queries.surface_value(self.conn, "1900121", 1, "temperature; DROP TABLE profiles")


if __name__ == "__main__":
    unittest.main()
