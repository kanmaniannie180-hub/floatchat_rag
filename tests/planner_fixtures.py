"""Shared test helpers: a fake planner context, so rule tests need no database."""
import datetime
import json
from pathlib import Path

from planner.context import PlannerContext

QUESTIONS = Path(__file__).resolve().parents[1] / "eval" / "questions.jsonl"
FLOATS = ["1900121", "1900122", "1902669", "1902670", "1902671", "1902672", "2900226", "2900228",
          "2900256", "1902785"]


def fake_context():
    return PlannerContext(float_ids=frozenset(FLOATS),
                          cycles={f: frozenset(range(1, 500)) for f in FLOATS},
                          date_min=datetime.date(2002, 10, 24), date_max=datetime.date(2026, 4, 3))


def benchmark(category):
    lines = QUESTIONS.read_text(encoding="utf-8").splitlines()
    return [q for q in map(json.loads, lines) if q["category"] == category]
