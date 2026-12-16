"""Router and evidence evaluation. No LLM.

    python -m eval.run_router calibrate   # development questions only: scores for the threshold
    python -m eval.run_router run         # development, held-out and fresh (needs the database)

Held-out results are NOT clean: the router's author saw held-out mixed questions while
planning. The 24 fresh questions were written by a separate subagent and committed
before the router existed; they are the clean check.
"""
import json
import sys
from pathlib import Path

from answering.pipeline import CONCEPT_THRESHOLD, Pipeline
from answering.router import route

HERE = Path(__file__).resolve().parent
REPORT = HERE / "router_report.md"
OUTCOMES = HERE / "results" / "router_outcomes.jsonl"
EXPECT = {"concept": "concept", "numeric": "data", "mixed": "mixed", "unanswerable": "data"}
TOLERANCE = 0.001


def jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf8").splitlines() if l.strip()]


def sets():
    held = {l.split("\t")[0] for l in (HERE / "heldout_ids.txt").read_text(encoding="utf8").splitlines()}
    labels = json.loads((HERE / "results" / "labels_snapshot.json").read_text(encoding="utf8"))["labels"]
    rows = []
    for q in jsonl(HERE / "questions_v2.jsonl"):
        ref = q.get("reference")
        data = ref.get("data") if q["category"] == "mixed" else ref if q["category"] == "numeric" else None
        rows.append(dict(q, set="held-out" if q["id"] in held else "development",
                         chunks=labels.get(q["id"], []), data=data))
    for q in jsonl(HERE / "router_fresh.jsonl"):
        rows.append(dict(q, set="fresh", chunks=q["reference"]["chunks"], data=q["reference"].get("data")))
    return rows


def calibrate():
    from answering.retrieval import load
    retriever = load()[0]
    for q in sets():
        if q["set"] != "development":
            continue
        query = route(q["question"]).concept_query
        if query is None and q["category"] in ("concept", "mixed"):
            print(q["id"], q["category"], "no concept query (routed to data)")
            continue
        hits = retriever.retrieve(query or q["question"], 5)
        print(q["id"], q["category"], f"{hits[0].score:.2f}")


def value_matches(result, want):
    if isinstance(want, dict):
        if "float_ids" in want:
            return result.detail.get("float_ids") == want["float_ids"] and result.value == want["count"]
        if "value" not in want:
            return False
        want = want["value"]
    if isinstance(want, (int, float)):
        return isinstance(result.value, (int, float)) and abs(result.value - want) <= TOLERANCE
    return result.value == want


def judge(q, bundle):
    routed = route(q["question"]).kind
    rec = {"id": q["id"], "set": q["set"], "category": q["category"], "routed": routed,
           "route_ok": routed == EXPECT[q["category"]], "final": bundle.route,
           "chunks": [c.chunk_id for c in bundle.chunks], "declines": bundle.declines,
           "data": None, "concept": None}
    if q["category"] in ("concept", "mixed"):
        rec["concept"] = ("hit" if set(rec["chunks"]) & set(q["chunks"]) else
                          "miss" if rec["chunks"] else "declined")
    if q["category"] != "concept":
        answerable = q["category"] != "unanswerable" and q["data"] is not None
        if not bundle.has_data:
            rec["data"] = "declined" if answerable else "correct"
        else:
            ok = answerable and value_matches(bundle.outcome.result, q["data"])
            rec["data"] = "correct" if ok else "silent wrong"
    return rec


def summary(records):
    out = ["| set | category | n | routed as expected | concept: labelled chunk in top 5 / other chunks / declined "
           "| data: correct / silent wrong / declined |", "|---|---|---|---|---|---|"]
    for s in ("development", "held-out", "fresh"):
        for cat in ("concept", "numeric", "mixed", "unanswerable"):
            sub = [r for r in records if r["set"] == s and r["category"] == cat]
            if not sub:
                continue
            def count(key, values):
                if all(r[key] is None for r in sub):
                    return "–"
                return " / ".join(str(sum(r[key] == v for r in sub)) for v in values)
            out.append(f"| {s} | {cat} | {len(sub)} | {sum(r['route_ok'] for r in sub)} "
                       f"| {count('concept', ('hit', 'miss', 'declined'))} "
                       f"| {count('data', ('correct', 'silent wrong', 'declined'))} |")
    return out


def run():
    from db.connection import connect
    conn = connect()
    try:
        pipeline = Pipeline.from_db(conn)
        rows = sets()
        records = [judge(q, pipeline.gather(q["question"])) for q in rows]
    finally:
        conn.close()
    OUTCOMES.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in records),
                        encoding="utf8", newline="\n")
    text = {q["id"]: q["question"] for q in rows}
    out = ["# Router and evidence (no LLM)", "", "Generated by `python -m eval.run_router run`. "
           f"Concept threshold {CONCEPT_THRESHOLD}, fixed on development questions only.", "",
           "- **fresh: clean.** Written by a separate subagent, committed before the router existed, run once.",
           "- **held-out: not clean.** The router's author saw held-out mixed questions while planning.",
           "- **development: the router was written against these.**",
           "- Chunk labels are AI-checked, not human-reviewed. For fresh questions they were chosen by keyword "
           "search and may be incomplete. A hit means a labelled chunk was retrieved, not that the answer is right.",
           ""] + summary(records)
    out += ["", "## Fresh questions, one by one", "", "| id | routed | concept | data | question |", "|---|---|---|---|---|"]
    out += [f"| {r['id']} | {r['routed']} | {r['concept'] or '–'} | {r['data'] or '–'} | {text[r['id']]} |"
            for r in records if r["set"] == "fresh"]
    REPORT.write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")
    print("\n".join(summary(records)))


if __name__ == "__main__":
    command = {"calibrate": calibrate, "run": run}.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if command is None:
        sys.exit(__doc__)
    command()
