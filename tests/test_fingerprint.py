"""The database fingerprint changes with the data. A fake connection, no database."""
import unittest

from api.fingerprint import QUERIES, fingerprint


class Connection:
    def __init__(self, rows):
        self.rows = rows

    def cursor(self):
        return self

    def execute(self, query):
        self.query = query

    def fetchone(self):
        return self.rows[QUERIES.index(self.query)]

    def rollback(self):
        pass


class FingerprintTest(unittest.TestCase):
    def test_any_changed_value_changes_the_fingerprint(self):
        rows = [[1956, 9], [138801, 9], [49, "2026-12-16", 9], [1956], [137821], [1956], ["a", "b", "c"]]
        base = fingerprint(Connection(rows))
        self.assertEqual(base, fingerprint(Connection([list(r) for r in rows])))
        for i, row in enumerate(rows):
            for j in range(len(row)):
                changed = [list(r) for r in rows]
                changed[i][j] = "changed"
                self.assertNotEqual(base, fingerprint(Connection(changed)), (i, j))
