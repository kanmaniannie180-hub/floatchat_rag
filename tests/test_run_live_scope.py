"""The live driver may send the 12 v2 questions and nothing held out."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from eval import run_live_stage2 as driver


class ScopeTest(unittest.TestCase):
    def test_v2_scope_is_12_ids_and_never_held_out(self):
        ids = [q["id"] for q in driver.scope_questions()]
        self.assertEqual(ids, [f"n2c{n:02d}" for n in range(1, 13)])
        held = {l.split("\t")[0] for l in driver.HELDOUT.read_text(encoding="utf8").splitlines()}
        self.assertTrue(held)
        self.assertFalse(set(ids) & held)

        # an id that is on the held-out list is dropped from the scope
        with tempfile.TemporaryDirectory() as tmp:
            listed = Path(tmp) / "heldout_ids.txt"
            listed.write_text("n2c01\tx\n", encoding="utf8")
            with mock.patch.object(driver, "HELDOUT", listed):
                self.assertEqual([q["id"] for q in driver.scope_questions()], ids[1:])
