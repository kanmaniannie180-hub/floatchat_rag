"""The one set of region boxes used by the planner and by SQL.

Bounds are inclusive (a profile on an edge is inside) and use only profiles
whose position QC is 1 or 2 (v_profiles.lat / lon are NULL otherwise).
These are the boxes the benchmark references use (eval/reference.py), so
planner answers can be checked against them.

The boxes overlap, so one profile can lie in several regions; any comparison
of two regions reports how many profiles are in both (see planner/execute.py).

Known mismatch (KI-15): the app's core/region_classifier.py puts the Arabian
Sea at 50-75 E and adds regions that are not listed here. It is left as it is
until the UI moves to the API (Phase 5).
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Box:
    key: str
    label: str
    lat_min: float
    lat_max: float
    lon_min: float
    lon_max: float
    aliases: tuple
    note: str

    @property
    def bounds(self):
        return (self.lat_min, self.lat_max, self.lon_min, self.lon_max)

    def contains(self, lat, lon):
        return (lat is not None and lon is not None
                and self.lat_min <= lat <= self.lat_max
                and self.lon_min <= lon <= self.lon_max)


_BOXES = (
    Box("arabian_sea", "Arabian Sea", 5, 25, 60, 75, ("arabian sea",),
        "Western basin. Starts at 60 E; the app's classifier uses 50 E (KI-15)."),
    Box("bay_of_bengal", "Bay of Bengal", 5, 25, 80, 100, ("bay of bengal", "bengal"),
        "Eastern basin, strongly influenced by river discharge."),
    Box("sri_lanka", "Sri Lanka", 5, 15, 75, 85, ("sri lanka", "srilanka"),
        "Waters around Sri Lanka. Overlaps the Bay of Bengal box at 80-85 E."),
    Box("maldives", "Maldives", -1, 8, 72, 74, ("maldives",),
        "A narrow band across the Maldives. Overlaps the Arabian Sea box at 5-8 N, 72-74 E."),
)

REGIONS = {box.key: box for box in _BOXES}


def region_for_text(text):
    """Region keys named in lower-case text, in the order they appear."""
    found = []
    for box in _BOXES:
        positions = [text.find(alias) for alias in box.aliases if alias in text]
        if positions:
            found.append((min(positions), box.key))
    return [key for _, key in sorted(found)]


def regions_containing(lat, lon):
    return [box.key for box in _BOXES if box.contains(lat, lon)]


def overlap(a, b):
    """True if the boxes share any area."""
    x, y = REGIONS[a], REGIONS[b]
    return (x.lat_min <= y.lat_max and y.lat_min <= x.lat_max
            and x.lon_min <= y.lon_max and y.lon_min <= x.lon_max)
