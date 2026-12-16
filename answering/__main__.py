"""python -m answering [--live] [--llm-planner] "your question"   (needs the database and the index)

By default a MOCK stands in for the language model: nothing is sent anywhere.
--live         call Gemini. Needs GEMINI_API_KEY (environment or .env). Billed.
--llm-planner  ask the model (mock or live) to plan questions the rules decline.
"""
import sys

from answering.generate import generate
from answering.mock_llm import BANNER, MockLlm
from answering.pipeline import Pipeline

NO_KEY = "--live needs GEMINI_API_KEY, which is not set. Nothing was run."


def show(bundle, answer=None):
    print(f"route: {bundle.route}")
    if answer is not None:
        print(f"answer ({answer.status}): {answer.message}")
        for problem in answer.problems:
            print(f"  check: {problem}")
    result = bundle.outcome.result if bundle.outcome else None
    if result is not None:
        print(f"data: {result.status} {result.value!r} {result.unit or ''} ({result.n_profiles} profiles)")
    command = bundle.outcome.plan.command if bundle.outcome else None
    if command:
        print(f"app command: {command.intent}")
    for c in bundle.chunks:
        print(f"  [{c.chunk_id}] score {c.score:.2f}: {' '.join(c.text.split())[:100]}")
    for reason in bundle.declines:
        print(f"declined: {reason}")


def main(argv):
    flags = {a for a in argv if a in ("--live", "--llm-planner")}
    argv = [a for a in argv if a not in flags]
    if not argv:
        print(__doc__)
        return 2
    sys.stdout.reconfigure(errors="replace")
    from db.connection import connect, load_env
    if "--live" in flags:
        from rag import llm_client as client
        load_env()
        if not client.is_configured():
            print(NO_KEY)
            return 2
    else:
        client = MockLlm()
        print(BANNER)
    planner = None
    if "--llm-planner" in flags:
        from planner.llm import LlmPlanner
        planner = LlmPlanner(client)
    conn = connect()
    try:
        bundle = Pipeline.from_db(conn, planner).gather(" ".join(argv))
        show(bundle, None if bundle.route == "command" else generate(bundle, client))
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
