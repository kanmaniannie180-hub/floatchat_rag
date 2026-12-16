"""Stage 2 evaluation. Runs with a MOCK LLM unless --live is given.

    python -m eval.run_phase4          # mock: proves the plumbing, measures nothing
    python -m eval.run_phase4 --live   # needs GEMINI_API_KEY; makes real, billed calls

  planner  rules against rules+LLM, on the 20 fresh and the 100 held-out questions
  answers  the new pipeline against v1's recorded prompts, on the 150 and the 24
           fresh router questions; plus a blinded grading sheet

Needs the database, the built index and eval/results/v1_150.jsonl.
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

from answering import checks
from answering.generate import Answer, generate, sql_block
from config import GEMINI_MODEL
from eval import run_planner, run_planner_fresh, run_router
from planner.llm import LlmPlanner
from rag import llm_client

HERE = Path(__file__).resolve().parent
NO_KEY = ("--live needs the GEMINI_API_KEY environment variable, which is not set. "
          "Nothing was run. Without --live the harness uses a mock LLM.")
BANNER = ("# MOCK LLM: NOT A MEASUREMENT\n\nEvery LLM reply in this run was made up by a mock. "
          "These numbers show that the harness runs. They say nothing about quality.")
SEED = 20261216


class MockLlm:
    """Stands in for rag.llm_client. The planner prompt gets a decline; an answer prompt
    gets one sentence that cites the first piece of evidence."""

    def is_configured(self):
        return True

    def generate(self, prompt):
        if "query plan" in prompt:
            return json.dumps({"decline": "mock"})
        if "<evidence>" not in prompt:
            return "MOCK v1 answer."
        evidence = prompt.split("<evidence>\n", 1)[1]
        cite = evidence[1:evidence.index("]")]
        return json.dumps({"insufficient": False,
                           "sentences": [{"text": "MOCK answer.", "cites": [cite]}]})


def jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf8").splitlines() if l.strip()]


def write_jsonl(path, records):
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in records),
                    encoding="utf8", newline="\n")


# ------------------------------------------------------------------ planner
def planner_questions():
    held = {l.split("\t")[0] for l in (HERE / "heldout_ids.txt").read_text(encoding="utf8").splitlines()}
    return ([dict(q, set="held-out") for q in jsonl(HERE / "questions_v2.jsonl") if q["id"] in held]
            + [dict(q, set="fresh") for q in jsonl(HERE / "planner_fresh.jsonl")])


def planner_verdict(q, outcome):
    """correct | silent wrong | declined, for both question sets."""
    result = outcome.result
    has_value = result is not None and result.status == "ok" and result.value is not None
    if q["set"] == "fresh":
        verdict = run_planner_fresh.judge(q, outcome)
        return "declined" if verdict.endswith(("declined", "by design")) else verdict
    if q["category"] == "concept":
        return "silent wrong" if has_value else "correct"
    miss = run_planner.judge(q, outcome)
    return "correct" if miss is None else "silent wrong" if miss in run_planner.SILENT else "declined"


def run_planner_arms(answer, llm, label):
    """answer(question, llm_planner_or_None) -> Outcome."""
    records = []
    for q in planner_questions():
        for arm in ("rules", "rules+llm"):
            planner = LlmPlanner(llm) if arm == "rules+llm" else None
            outcome = answer(q["question"], planner)
            records.append({"llm": label, "arm": arm, "set": q["set"], "id": q["id"],
                            "verdict": planner_verdict(q, outcome),
                            "llm_planner": planner.status if planner else None,
                            "outcome": outcome.model_dump(mode="json", exclude_none=True)})
    return records


# ------------------------------------------------------------------ answers
def reference_found(want, text):
    """Does the reference value appear anywhere in the answer? Generous to long answers."""
    said = checks.numbers(text)

    def has(value):
        if isinstance(value, str):
            return value in text
        return any(abs(v - value) < 1e-9 or (d >= 1 and abs(v - round(value, d)) < 1e-9) for v, d, _ in said)

    if isinstance(want, dict):
        if "float_ids" in want:
            return all(f in text for f in want["float_ids"]) and has(want["count"])
        want = want.get("value", want)
    if isinstance(want, dict):
        return all(has(v) for v in want.values())
    return has(want)


def score(q, arm, status, text, evidence, cited):
    answered = status in ("answered", "partial")       # partial: one part of a mixed question
    ref = q["data"]
    supplied = [n for block in evidence for n in checks.numbers(block)]
    return {"status": status, "text": text,
            "reference_value_found": reference_found(ref, text) if answered and ref is not None else None,
            "unsupported_numbers": [raw for v, d, raw in checks.numbers(text)
                                    if not any(abs(v - s) < 1e-9 or abs(v - round(s, d)) < 1e-9
                                               for s, _, _ in supplied)] if answered else [],
            "cited_labelled_chunk": (bool(set(cited) & set(q["chunks"])) if answered and arm == "new"
                                     and q["chunks"] else None)}


def run_answer_arms(pipeline, v1, llm, label):
    records = []
    for q in run_router.sets():
        bundle = pipeline.gather(q["question"])
        new = generate(bundle, llm) if bundle.route != "command" else Answer("declined", "app command")
        text = " ".join(t for t, _ in new.sentences) if new.sentences else new.message
        evidence = [c.text for c in bundle.chunks] + [sql_block(bundle) or ""]
        cited = [c for _, cites in new.sentences for c in cites]
        arms = {"new": dict(score(q, "new", new.status, text, evidence, cited), problems=new.problems)}

        prompt = v1[q["id"]]["prompt"]
        status, reply = "declined", "No matching documents."
        if prompt is not None:
            try:
                status, reply = "answered", llm.generate(prompt)
            except Exception as error:
                status, reply = "error", type(error).__name__
        arms["v1"] = score(q, "v1", status, reply or "", [prompt or ""], [])
        for arm, rec in arms.items():
            records.append({"llm": label, "arm": arm, "set": q["set"], "category": q["category"],
                            "id": q["id"], **rec})
    return records


# ------------------------------------------------------------------ reports
def report(planner_records, answer_records, label):
    out = [BANNER if label == "mock" else f"# Phase 4 evaluation (live, {GEMINI_MODEL})", "",
           "Held-out planner results were used for planner fixes, and the router's author saw held-out "
           "questions: neither is clean. Fresh sets are clean until the first live run is looked at. "
           "Chunk labels are AI-checked, not human-reviewed.", "",
           "## Planner", "", "| set | arm | n | correct | silent wrong | declined |", "|---|---|---|---|---|---|"]
    for s in ("fresh", "held-out"):
        for arm in ("rules", "rules+llm"):
            c = Counter(r["verdict"] for r in planner_records if (r["set"], r["arm"]) == (s, arm))
            out.append(f"| {s} | {arm} | {sum(c.values())} | {c['correct']} | {c['silent wrong']} "
                       f"| {c['declined']} |")
    out += ["", "## Answers", "",
            "'Value found' means the reference number appears somewhere in the answer, which favours long "
            "answers; it does not show the answer is right. v1 cites no chunks and has no decline status. "
            "Meaning is judged by hand from the grading sheet.", "",
            "| set | arm | n | answered or partial | declined | rejected by checks | value found / answered with a "
            "reference | answers with unsupported numbers | unanswerable declined | cited a labelled chunk |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for s in ("development", "held-out", "fresh"):
        for arm in ("new", "v1"):
            sub = [r for r in answer_records if (r["set"], r["arm"]) == (s, arm)]
            if not sub:
                continue
            found = [r["reference_value_found"] for r in sub if r["reference_value_found"] is not None]
            cited = [r["cited_labelled_chunk"] for r in sub if r["cited_labelled_chunk"] is not None]
            none = [r for r in sub if r["category"] == "unanswerable"]
            out.append(
                f"| {s} | {arm} | {len(sub)} | {sum(r['status'] in ('answered', 'partial') for r in sub)} "
                f"| {sum(r['status'] == 'declined' for r in sub)} "
                f"| {sum(r['status'] == 'rejected' for r in sub)} | {sum(found)} / {len(found)} "
                f"| {sum(bool(r['unsupported_numbers']) for r in sub)} "
                f"| {f'{sum(r['status'] == 'declined' for r in none)} / {len(none)}' if none else '–'} "
                f"| {f'{sum(cited)} / {len(cited)}' if cited else '–'} |")
    return "\n".join(out) + "\n"


def grading(answer_records, label):
    """(sheet, key). The arms are shown as A and B in a seeded random order."""
    rng = random.Random(SEED)
    questions = {q["id"]: q["question"] for q in run_router.sets()}
    by_id = {}
    for r in answer_records:
        by_id.setdefault(r["id"], {})[r["arm"]] = r["text"]
    sheet = [BANNER if label == "mock" else "# Blinded grading sheet", "",
             "For each answer mark: correct / partly / wrong / declined rightly / declined wrongly. "
             "The answer style can still give an arm away.", ""]
    key = []
    for qid, arms in by_id.items():
        order = ["new", "v1"]
        rng.shuffle(order)
        sheet += [f"## {qid}: {questions[qid]}", ""]
        for letter, arm in zip("AB", order):
            sheet += [f"**{letter}:** {' '.join(arms[arm].split())}", "", "grade:", ""]
        key.append({"llm": label, "id": qid, "A": order[0], "B": order[1]})
    return "\n".join(sheet) + "\n", key


def write(out_dir, planner_records, answer_records, label):
    suffix = "_mock" if label == "mock" else ""
    results = out_dir / "results"
    results.mkdir(parents=True, exist_ok=True)
    sheet, key = grading(answer_records, label)
    write_jsonl(results / f"phase4_planner{suffix}.jsonl", planner_records)
    write_jsonl(results / f"phase4_answers{suffix}.jsonl", answer_records)
    write_jsonl(results / f"phase4_grading_key{suffix}.jsonl", key)
    for name, text in ((f"phase4_report{suffix}.md", report(planner_records, answer_records, label)),
                       (f"phase4_grading{suffix}.md", sheet)):
        (out_dir / name).write_text(text, encoding="utf8", newline="\n")


def main(argv):
    if argv not in ([], ["--live"]):
        print(__doc__)
        return 2
    live = bool(argv)
    if live and not llm_client.is_configured():
        print(NO_KEY)
        return 2
    llm, label = (llm_client, "live") if live else (MockLlm(), "mock")
    v1 = {r["id"]: r for r in jsonl(HERE / "results" / "v1_150.jsonl")}

    from answering.pipeline import Pipeline
    from db.connection import connect
    from planner import answer
    from planner.context import PlannerContext
    conn = connect()
    try:
        ctx = PlannerContext.from_db(conn)
        planner_records = run_planner_arms(lambda q, p: answer(conn, q, ctx, p), llm, label)
        answer_records = run_answer_arms(Pipeline.from_db(conn), v1, llm, label)
    finally:
        conn.close()
    write(HERE, planner_records, answer_records, label)
    print(report(planner_records, answer_records, label))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
