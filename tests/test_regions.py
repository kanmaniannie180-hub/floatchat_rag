import ast
import unittest
from pathlib import Path

from db import regions

REFERENCE = Path(__file__).resolve().parents[1] / "eval" / "reference.py"


class RegionBoxesTest(unittest.TestCase):
    def test_boxes_match_the_benchmark_reference(self):
        # Read the dict as data; eval/reference.py is not imported.
        tree = ast.parse(REFERENCE.read_text(encoding="utf-8"))
        node = next(n for n in tree.body if isinstance(n, ast.Assign)
                    and n.targets[0].id == "REGIONS")
        reference = ast.literal_eval(node.value)
        ours = {k: b.bounds for k, b in regions.REGIONS.items()}
        self.assertEqual(sorted(ours.values()), sorted(reference.values()))

    def test_every_box_is_documented(self):
        for box in regions.REGIONS.values():
            self.assertTrue(box.note and box.label and box.aliases, box.key)

    def test_bounds_are_inclusive(self):
        box = regions.REGIONS["arabian_sea"]
        self.assertTrue(box.contains(5, 60) and box.contains(25, 75))
        self.assertFalse(box.contains(4.99, 60) or box.contains(5, 75.01) or box.contains(None, 60))

    def test_overlaps_are_known(self):
        self.assertTrue(regions.overlap("sri_lanka", "bay_of_bengal"))
        self.assertTrue(regions.overlap("maldives", "arabian_sea"))
        self.assertFalse(regions.overlap("arabian_sea", "bay_of_bengal"))
        self.assertEqual(regions.regions_containing(7, 73), ["arabian_sea", "maldives"])

    def test_names_in_text(self):
        self.assertEqual(regions.region_for_text("bengal versus the arabian sea"),
                         ["bay_of_bengal", "arabian_sea"])
        self.assertEqual(regions.region_for_text("near srilanka"), ["sri_lanka"])


if __name__ == "__main__":
    unittest.main()
