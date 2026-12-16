"""Driver for the stage 2c v2 live run.

SCOPE: the 12 v2 mixed questions (eval/router_fresh_mixed_2c_v2.jsonl; 9 answerable,
3 unanswerable by design) ONLY. NO HELD-OUT question and no other set may be sent. The
live run needs its own approval. Do not use `eval.run_phase4 --live` for this scope: it
also sends the held-out set.

    python -m eval.run_live_stage2 dry <out_dir>    mock client, nothing leaves the machine
    python -m eval.run_live_stage2 live <out_dir>   real Gemini calls; never overwrites a run

At most one retry per failed call. The planner LLM is not used in this scope. The earlier
stage 2 run (20 fresh planner and 24 fresh router questions, 2026-12-16, code of commit
cd88d4d) used the version of this file at commit 4256009.
"""
import datetime
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCOPE = ROOT / "eval" / "router_fresh_mixed_2c_v2.jsonl"
HELDOUT = ROOT / "eval" / "heldout_ids.txt"


def jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf8").splitlines() if l.strip()]


def scope_questions():
    """The questions that may be sent. A held-out id is never returned."""
    held = {l.split("\t")[0] for l in HELDOUT.read_text(encoding="utf8").splitlines()}
    return [q for q in jsonl(SCOPE) if q["id"] not in held]


def as_row(q):
    """The shape the harness scores. There are no chunk labels for this set."""
    return dict(q, set="fresh", chunks=[], data=q["reference"] if q["answerable"] else None)


def scrub(value, secrets):
    """Replace question text (or a clause of it) anywhere in a record."""
    if isinstance(value, str):
        for text in secrets:
            value = value.replace(text, "<question>")
        return value
    if isinstance(value, dict):
        return {k: scrub(v, secrets) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [scrub(v, secrets) for v in value]
    return value


def part_status(status, calls):
    """'insufficient' is a decline that the model itself made."""
    return "insufficient" if status == "declined" and any(c.get("insufficient") for c in calls) else status


def main(argv):
    if len(argv) != 2 or argv[0] not in ("dry", "live"):
        print(__doc__)
        return 2
    mode, out_dir = argv[0], Path(argv[1]).resolve()
    sys.path.insert(0, str(ROOT))
    os.chdir(ROOT)

    from db.connection import connect, load_env
    load_env()
    key = os.environ.get("GEMINI_API_KEY", "").strip().strip("\"'")
    os.environ["GEMINI_API_KEY"] = key
    if mode == "dry":
        import tests  # noqa: F401  network and Gemini guard

    from answering.generate import CONCEPT_ONLY, Answer, generate, parse, sql_block
    from answering.pipeline import Pipeline
    from eval import run_phase4 as h
    from eval import run_router
    from rag import llm_client

    if mode == "live" and not llm_client.is_configured():
        print("no key")
        return 2
    label = "live" if mode == "live" else "mock"
    names = {k: out_dir / f"live_stage2c_v2_{k}" for k in ("answers.jsonl", "calls.jsonl", "report.md")}
    if mode == "live" and any(p.exists() for p in names.values()):
        print("a previous live run exists; not re-running")
        return 2

    rows = [as_row(q) for q in scope_questions()]
    assert len(rows) == 12 and sum(r["answerable"] for r in rows) == 9
    out_dir.mkdir(parents=True, exist_ok=True)
    if mode == "dry":
        names["calls.jsonl"].unlink(missing_ok=True)

    calls, now = [], {"id": None, "mixed": False, "secrets": []}
    stamp = {"model": llm_client.GEMINI_MODEL, "date": datetime.date.today().isoformat()}

    def redact(text):
        return text.replace(key, "<redacted>") if key else text

    class Client:
        """At most one retry per failed call. Every attempt is written down at once."""

        def is_configured(self):
            return True

        def generate(self, prompt):
            inner = h.MockLlm() if mode == "dry" else llm_client
            for attempt in (1, 2):
                if mode == "live":
                    time.sleep(5)
                part = ("concept" if CONCEPT_ONLY in prompt else "data") if now["mixed"] else "whole"
                rec = {"llm": label, **stamp, "id": now["id"], "part": part, "attempt": attempt}
                try:
                    reply = inner.generate(prompt)
                    rec.update(ok=True, reply=redact(reply or ""))
                    try:
                        insufficient, sentences = parse(reply or "")
                        rec.update(insufficient=insufficient, cited=[c for _, cs in sentences for c in cs])
                    except ValueError:
                        rec.update(insufficient=False, cited=[])
                    return reply
                except Exception as error:
                    rec.update(ok=False, error=type(error).__name__, code=getattr(error, "code", None),
                               message=redact(str(error))[:500])
                    if attempt == 2:
                        raise
                    if mode == "live":
                        time.sleep(20)
                finally:
                    rec = scrub(rec, now["secrets"])
                    calls.append(rec)
                    with open(names["calls.jsonl"], "a", encoding="utf8", newline="\n") as f:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    client = Client()
    answers = []
    conn = connect()
    try:
        pipeline = Pipeline.from_db(conn)
        for q in rows:
            now["id"] = q["id"]
            bundle = pipeline.gather(q["question"])
            now["mixed"] = bool(bundle.concept_query and bundle.data_query)
            now["secrets"] = sorted({t for t in (q["question"], q["concept_clause"], q["data_clause"],
                                                 bundle.concept_query, bundle.data_query) if t},
                                    key=len, reverse=True)
            ans = generate(bundle, client) if bundle.route != "command" else Answer("declined", "app command")
            text = " ".join(t for t, _ in ans.sentences) if ans.sentences else ans.message
            cited = [c for _, cites in ans.sentences for c in cites]
            evidence = [c.text for c in bundle.chunks] + [sql_block(bundle) or ""]
            mine = [c for c in calls if c["id"] == q["id"]]
            parts = {name: {"status": part_status(a.status, [c for c in mine if c["part"] == name]),
                            "message": a.message, "problems": a.problems,
                            "model_calls": sum(c["part"] == name for c in mine)}
                     for name, a in ans.parts.items()}
            result = bundle.outcome.result if bundle.outcome else None
            record = dict(
                h.score(q, "new", ans.status, text, evidence, cited), llm=label, **stamp, id=q["id"],
                category=q["category"], answerable=q["answerable"], problems=ans.problems, cited=cited,
                router=run_router.judge(q, bundle), model_calls=len(mine), parts=parts,
                message=ans.message, route=bundle.route,
                retrieved=[{"chunk_id": c.chunk_id, "part": c.part} for c in bundle.chunks],
                sql_supplied=sql_block(bundle) is not None,
                sql_status=result.status if result else None,
                sql_value=result.value if result else None,
                declines=bundle.declines, data_declines=bundle.data_declines)
            record["status"] = part_status(ans.status, mine)
            answers.append(scrub(record, now["secrets"]))
    finally:
        conn.close()
    h.write_jsonl(names["answers.jsonl"], answers)

    title = f"LIVE run: model {llm_client.GEMINI_MODEL}, {datetime.date.today().isoformat()}"
    if mode == "dry":
        title = "MOCK dry run of the live driver (not a measurement)"
    out = [f"# {title}", "", "12 v2 mixed questions. Provisional until graded by hand.", "",
           "| id | answerable | status | calls | routed | data |", "|---|---|---|---|---|---|"]
    out += [f"| {a['id']} | {a['answerable']} | {a['status']} | {a['model_calls']} | {a['router']['routed']} "
            f"| {a['router']['data']} |" for a in answers]
    names["report.md"].write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")

    # No question text on the console. A dry run also keeps routing and verdicts off it,
    # so that nothing about the system's behaviour on this set is seen before the live run.
    print("questions:", len(rows))
    print("unanswerable:", " ".join(r["id"] for r in rows if not r["answerable"]))
    answerable = [r for r in rows if r["answerable"]]
    print("answerable with a reference:", sum(r.get("reference") is not None for r in answerable),
          "of", len(answerable))
    if mode == "live":
        print("\n".join(out))
    failed = [c for c in calls if not c["ok"]]
    print("API attempts:" if mode == "live" else "mock model calls:", len(calls), "failed:", len(failed))
    for c in failed:
        print("  failed", c["id"], "attempt", c["attempt"], c["error"], c["code"], c["message"][:200])
    print("key value in any output file:",
          "yes" if key and any(key in p.read_text(encoding="utf8") for p in names.values() if p.exists()) else "no")
    print("model:", llm_client.GEMINI_MODEL)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
