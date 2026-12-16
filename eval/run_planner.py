"""Run the rule-based planner (no LLM) on all 150 questions and list the misses.

    python -m eval.run_planner --tag 3b   # needs the database: docker compose up -d --wait

Writes eval/planner_misses_<tag>.md and eval/results/planner_outcomes_<tag>.jsonl.
The untagged files are the Stage 5 "before" record and are not overwritten. It only
reads the database and changes nothing in the planner.

How each category is judged:
  numeric       the planner returns a data result equal to the reference
  mixed         the same, for the data part only (the planner has no document route)
  unanswerable  the planner gives no value: it declines, or reports no or too little data
  concept       the planner gives no data value. It has no document route, so none of
                these can be answered; what matters is how it fails
"""
import json
import sys
from collections import Counter
from pathlib import Path

from db.connection import connect
from planner import answer
from planner.context import PlannerContext

HERE = Path(__file__).resolve().parent
TOLERANCE = 0.001

KINDS = {
    "wrong_value": "answered with a wrong value (misread)",
    "answered_unanswerable": "gave a value to a question that has no answer",
    "wrong_decline": "declined a question it should answer",
    "sent_to_text_search": "sent to profile text search instead of computing",
    "app_command": "treated as an app command",
    "no_value": "computed nothing although a value exists (no match or not enough data)",
    "concept_as_number": "answered a concept question with a number (misread)",
    "concept_declined": "declined: no document route",
    "concept_text_search": "sent to profile text search, which holds no manual text",
    "concept_command": "treated a concept question as an app command",
}
SILENT = ("wrong_value", "answered_unanswerable", "concept_as_number")  # the user is given a wrong number


def matches(result, want):
    """Does the data result equal the reference value?"""
    if isinstance(want, dict):
        if "float_ids" in want:
            return result.detail.get("float_ids") == want["float_ids"] and result.value == want["count"]
        if "year" in want:
            return False  # no operation groups by year, so no result can carry the year
        ok = matches_value(result.value, want["value"])
        return ok and result.detail.get("profile", want["profile"]) == want["profile"]
    return matches_value(result.value, want)


def matches_value(got, want):
    if isinstance(want, float):
        return isinstance(got, (int, float)) and abs(got - want) <= TOLERANCE
    return got == want


def judge(q, outcome):
    """None if handled correctly, else the kind of miss."""
    plan, result = outcome.plan, outcome.result
    has_value = result is not None and result.status == "ok" and result.value is not None
    if q["category"] == "concept":
        if result is not None and has_value:
            return "concept_as_number"
        return {"text": "concept_text_search", "decline": "concept_declined"}.get(
            plan.route, "concept_command" if plan.command else "concept_declined")
    if q["category"] == "unanswerable":
        return "answered_unanswerable" if has_value else None
    want = q["reference"]["data"] if q["category"] == "mixed" else q["reference"]
    if q["category"] == "mixed" and isinstance(want, dict) and "profile" in want:
        want = want["value"]  # the mixed wording does not ask which profile
    if plan.route == "decline":
        return "wrong_decline"
    if plan.route == "text":
        return "sent_to_text_search"
    if plan.command:
        return "app_command"
    if not has_value:
        return "no_value"
    return None if matches(result, want) else "wrong_value"


def describe(outcome):
    plan, result = outcome.plan, outcome.result
    if plan.route == "decline":
        return f"declined ({plan.decline.code}): {plan.decline.reason}"
    if plan.route == "text":
        return "text route (profile search)"
    if plan.command:
        return f"app command `{plan.command.intent}`"
    data = plan.data.model_dump(exclude_defaults=True, exclude_none=True)
    got = "no result" if result is None else (
        f"{result.value!r} {result.unit or ''}".strip() + f" from {result.n_profiles} profile(s)"
        if result.status == "ok" else result.status)
    return f"{got}; plan `{json.dumps(data, ensure_ascii=False)}`"


def expected(q):
    if q["category"] == "concept":
        return "an answer from the manuals, no number from the data"
    if q["category"] == "unanswerable":
        return "no value: " + q["reference"]["reason"]
    want = q["reference"]["data"] if q["category"] == "mixed" else q["reference"]
    part = "data part: " if q["category"] == "mixed" else ""
    return part + json.dumps(want, ensure_ascii=False)


def main(argv):
    if len(argv) != 2 or argv[0] != "--tag":
        print(__doc__)
        return 2
    out_path = HERE / f"planner_misses_{argv[1]}.md"
    outcomes_path = HERE / "results" / f"planner_outcomes_{argv[1]}.jsonl"
    rows = [json.loads(l) for l in (HERE / "questions_v2.jsonl").read_text(encoding="utf8").splitlines()]
    held = {l.split("\t")[0] for l in (HERE / "heldout_ids.txt").read_text(encoding="utf8").splitlines()}
    conn = connect()
    try:
        ctx = PlannerContext.from_db(conn)
        records = []
        for q in rows:
            outcome = answer(conn, q["question"], ctx)
            records.append((q, outcome, judge(q, outcome)))
    finally:
        conn.close()

    outcomes_path.write_text("".join(json.dumps(
        {"id": q["id"], "miss": kind, "outcome": o.model_dump(mode="json", exclude_none=True)},
        ensure_ascii=False, sort_keys=True) + "\n" for q, o, kind in records), encoding="utf8", newline="\n")

    def group(q):
        source = "legacy (the planner was built against these)" if q.get("source") == "legacy" else "new"
        return {"numeric": f"numeric, {source}", "unanswerable": f"unanswerable, {source}",
                "mixed": "mixed, data part", "concept": "concept (no document route exists)"}[q["category"]]

    order = list(dict.fromkeys(group(q) for q, _, _ in records))
    out = ["# Planner misses (rule-based planner, no LLM)", "",
           "Generated by `python -m eval.run_planner`. "
           f"A number is correct within {TOLERANCE}.", "", "## Summary", "",
           "| group | questions | handled correctly | missed | of which a wrong number was given |",
           "|---|---|---|---|---|"]
    for name in order:
        sub = [k for q, _, k in records if group(q) == name]
        out.append(f"| {name} | {len(sub)} | {sum(k is None for k in sub)} | {sum(k is not None for k in sub)} "
                   f"| {sum(k in SILENT for k in sub)} |")
    counts = Counter(k for _, _, k in records if k)
    out += ["", "| kind of error | count |", "|---|---|"]
    out += [f"| {KINDS[k]} | {n} |" for k, n in counts.most_common()]
    for category, title in (("numeric", "Numeric"), ("mixed", "Mixed (data part)"),
                            ("unanswerable", "Unanswerable"), ("concept", "Concept")):
        missed = [(q, o, k) for q, o, k in records if k and q["category"] == category]
        out += ["", f"## {title}: {len(missed)} misses", ""]
        for q, o, k in missed:
            split = "held-out" if q["id"] in held else "development"
            out += [f"### {q['id']} ({split}): {KINDS[k]}", "", f"- **Question:** {q['question']}",
                    f"- **Expected:** {expected(q)}", f"- **Actual:** {describe(o)}", ""]
    out_path.write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")
    start = out.index("## Summary")
    end = next(i for i, line in enumerate(out) if line.startswith("## Numeric:"))
    print("\n".join(out[start:end]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
