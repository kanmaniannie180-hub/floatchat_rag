"""What the planner may check a question against: the floats, cycles and dates
that actually exist in the database."""
from dataclasses import dataclass
from datetime import date

import pandas as pd


@dataclass(frozen=True)
class PlannerContext:
    float_ids: frozenset
    cycles: dict          # float_id -> frozenset of cycle numbers
    date_min: date        # first and last good profile date
    date_max: date

    @classmethod
    def from_db(cls, conn):
        cur = conn.cursor()
        cur.execute("SELECT float_id, cycle FROM profiles")
        cycles = {}
        for float_id, cycle in cur.fetchall():
            cycles.setdefault(float_id, set()).add(cycle)
        cur.execute("SELECT min(date)::date, max(date)::date FROM v_profiles")
        first, last = cur.fetchone()
        return cls(frozenset(cycles), {k: frozenset(v) for k, v in cycles.items()}, first, last)

    def profiles_frame(self):
        """The two columns core.query_engine.parse_query reads."""
        rows = [(f, c) for f, cs in self.cycles.items() for c in cs]
        return pd.DataFrame(rows, columns=["float_id", "cycle_number"])
