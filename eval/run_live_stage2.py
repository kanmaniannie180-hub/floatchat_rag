"""Driver for the stage 2 live run.

APPROVED SCOPE: the 20 fresh planner questions (eval/planner_fresh.jsonl) and the 24
fresh router questions (eval/router_fresh.jsonl) only. NO HELD-OUT question and no
other set may be sent. Anything else needs a new approval. Do not use
`eval.run_phase4 --live` for this scope: it also sends the held-out set.

    python -m eval.run_live_stage2 dry <out_dir>    mock client, nothing leaves the machine
    python -m eval.run_live_stage2 live <out_dir>   real Gemini calls; never overwrites a run

At most one retry per failed call. It was run once, on 2026-12-16, at the code of
commit cd88d4d (before stage 2b); the later sections of that run's report were added
from its saved records. Changed since then only: this header, the repository path,
and how the answer text is taken from a two-part answer.
"""
import datetime
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
MODE, OUT = sys.argv[1], Path(sys.argv[2]).resolve()
os.chdir(ROOT)

from db.connection import connect, load_env  # noqa: E402

load_env()
KEY = os.environ.get("GEMINI_API_KEY", "").strip().strip("\"'")
os.environ["GEMINI_API_KEY"] = KEY
if MODE == "dry":
    import tests  # noqa: E402,F401  network and Gemini guard

from eval import run_phase4 as h  # noqa: E402
from eval import run_router  # noqa: E402
from answering.generate import Answer, generate, sql_block  # noqa: E402
from answering.pipeline import Pipeline  # noqa: E402
from planner import answer  # noqa: E402
from planner.context import PlannerContext  # noqa: E402
from rag import llm_client  # noqa: E402

assert MODE in ("dry", "live")
if MODE == "live" and not llm_client.is_configured():
    sys.exit("no key")
LABEL = "live" if MODE == "live" else "mock"
NAMES = {k: OUT / f"live_stage2_{k}" for k in ("planner.jsonl", "answers.jsonl", "calls.jsonl", "report.md")}
if MODE == "live" and any(p.exists() for p in NAMES.values()):
    sys.exit("a previous live run exists; not re-running")
OUT.mkdir(parents=True, exist_ok=True)

CALLS, NOW = [], {"id": None, "stage": None}


def redact(text):
    return text.replace(KEY, "<redacted>") if KEY else text


class Client:
    """At most one retry per failed call. Every attempt is written down at once."""

    def is_configured(self):
        return True

    def generate(self, prompt):
        inner = h.MockLlm() if MODE == "dry" else llm_client
        for attempt in (1, 2):
            if MODE == "live":
                time.sleep(5)
            rec = {"llm": LABEL, "id": NOW["id"], "stage": NOW["stage"], "attempt": attempt}
            try:
                reply = inner.generate(prompt)
                rec.update(ok=True, reply=redact(reply or ""))
                return reply
            except Exception as error:
                rec.update(ok=False, error=type(error).__name__, code=getattr(error, "code", None),
                           message=redact(str(error))[:500])
                if attempt == 2:
                    raise
                if MODE == "live":
                    time.sleep(20)
            finally:
                CALLS.append(rec)
                with open(NAMES["calls.jsonl"], "a", encoding="utf8", newline="\n") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")


client = Client()
if MODE == "dry":
    NAMES["calls.jsonl"].unlink(missing_ok=True)
fresh_planner = [dict(q, set="fresh") for q in h.jsonl(ROOT / "eval" / "planner_fresh.jsonl")]
fresh_router = [q for q in run_router.sets() if q["set"] == "fresh"]
assert len(fresh_planner) == 20 and len(fresh_router) == 24
h.planner_questions = lambda: fresh_planner
ids = {q["question"]: q["id"] for q in fresh_planner}

conn = connect()
try:
    ctx = PlannerContext.from_db(conn)

    def plan_and_run(question, planner):
        NOW.update(id=ids[question], stage="planner")
        return answer(conn, question, ctx, planner)

    planner_records = h.run_planner_arms(plan_and_run, client, LABEL)
    h.write_jsonl(NAMES["planner.jsonl"], planner_records)

    pipeline = Pipeline.from_db(conn)
    answers = []
    for q in fresh_router:
        NOW.update(id=q["id"], stage="answer")
        bundle = pipeline.gather(q["question"])
        ans = generate(bundle, client) if bundle.route != "command" else Answer("declined", "app command")
        text = " ".join(t for t, _ in ans.sentences) if ans.sentences else ans.message
        cited = [c for _, cites in ans.sentences for c in cites]
        evidence = [c.text for c in bundle.chunks] + [sql_block(bundle) or ""]
        answers.append(dict(
            h.score(q, "new", ans.status, text, evidence, cited), llm=LABEL, id=q["id"],
            category=q["category"], problems=ans.problems, cited=cited, labelled=q["chunks"],
            router=run_router.judge(q, bundle),
            model_called=any(c["id"] == q["id"] and c["stage"] == "answer" for c in CALLS)))
    h.write_jsonl(NAMES["answers.jsonl"], answers)
finally:
    conn.close()

# ------------------------------------------------------------ report
verdicts = h.run_planner_fresh
by_arm = {}
for r in planner_records:
    q = next(q for q in fresh_planner if q["id"] == r["id"])
    from planner.plan import Outcome
    r4 = verdicts.judge(q, Outcome.model_validate(r["outcome"]))
    by_arm.setdefault(r["arm"], {})[r["id"]] = r4
title = f"LIVE run: model {llm_client.GEMINI_MODEL}, {datetime.date.today().isoformat()}"
if MODE == "dry":
    title = "MOCK dry run of the live driver (not a measurement)"
out = [f"# {title}", "", "Fresh questions only. Provisional.", "", "## Planner (20 fresh questions)", "",
       "| verdict | rules only | rules+LLM |", "|---|---|---|"]
for v in verdicts.VERDICTS:
    out.append(f"| {v} | " + " | ".join(str(sum(x == v for x in by_arm[a].values()))
                                        for a in ("rules", "rules+llm")) + " |")
status = {r["id"]: r["llm_planner"] for r in planner_records if r["arm"] == "rules+llm"}
out += ["", "| id | rules only | rules+LLM | LLM planner |", "|---|---|---|---|"]
out += [f"| {q['id']} | {by_arm['rules'][q['id']]} | {by_arm['rules+llm'][q['id']]} | {status[q['id']]} |"
        for q in fresh_planner]
NAMES["report.md"].write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")

# ------------------------------------------------------------ console summary
print("\n".join(out))
print("\nANSWERS")
for a in answers:
    print(a["id"], a["status"], "called" if a["model_called"] else "no-call",
          "routed", a["router"]["routed"], "data", a["router"]["data"], "concept", a["router"]["concept"],
          a["problems"])
recorded = {r["id"]: r for r in h.jsonl(ROOT / "eval" / "results" / "router_outcomes.jsonl") if r["set"] == "fresh"}
keys = ("routed", "route_ok", "data", "concept")
print("router differs from the 1a record:",
      [a["id"] for a in answers if any(a["router"][k] != recorded[a["id"]][k] for k in keys)])
print("\nAPI attempts:", len(CALLS), "ok:", sum(c["ok"] for c in CALLS))
for c in CALLS:
    if not c["ok"]:
        print("  failed", c["id"], c["stage"], "attempt", c["attempt"], c["error"], c["code"], c["message"][:200])
print("key value in any output file:",
      "yes" if KEY and any(KEY in p.read_text(encoding="utf8") for p in NAMES.values() if p.exists()) else "no")
print("model:", llm_client.GEMINI_MODEL)
