"""Query planner: question -> typed plan -> SQL -> result. See docs/planner.md."""


def answer(conn, question, ctx=None, llm=None):
    """Plan a question and run it. `conn` is a read-only database connection."""
    from planner.context import PlannerContext
    from planner.execute import execute
    from planner.interface import plan_question

    ctx = ctx or PlannerContext.from_db(conn)
    return execute(conn, plan_question(question, ctx, llm))
