"""python -m answering [--llm-planner] "your question"   (needs the database and the built index)

--llm-planner: ask the LLM to plan questions the rules decline. Off by default.
"""
import sys

from answering.generate import generate
from answering.pipeline import Pipeline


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
    llm = None
    if "--llm-planner" in argv:
        from planner.llm import LlmPlanner
        from rag import llm_client
        llm, argv = LlmPlanner(llm_client), [a for a in argv if a != "--llm-planner"]
    if not argv:
        print(__doc__)
        return 2
    sys.stdout.reconfigure(errors="replace")
    from db.connection import connect
    conn = connect()
    try:
        bundle = Pipeline.from_db(conn, llm).gather(" ".join(argv))
        show(bundle, None if bundle.route == "command" else generate(bundle))
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
