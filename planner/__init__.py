"""Query planner: question -> typed plan -> SQL -> result. See docs/planner.md."""


def answer(conn, question, ctx=None, llm=None):
    """Plan a question and run it. `conn` is a read-only database connection."""
    from planner.context import PlannerContext
    from planner.execute import execute
    from planner.interface import plan_question

    import tracing
    ctx = ctx or PlannerContext.from_db(conn)
    with tracing.span("planning", inputs={"question": question}) as s:
        plan = plan_question(question, ctx, llm)
        s.record(**plan_summary(plan))
    if plan.data is None:
        return execute(conn, plan)
    with tracing.span("sql_execution", operation=plan.data.operation) as s:
        outcome = execute(conn, plan)
        result = outcome.result
        if result is not None:
            s.record(outputs={"value": result.value, "unit": result.unit}, status=result.status,
                     n_profiles=result.n_profiles)
    return outcome


def plan_summary(plan):
    """What a trace records about a plan."""
    data = plan.data
    return {"plan_route": plan.route, "confidence": plan.confidence,
            "decline_code": plan.decline.code if plan.decline else None,
            "operation": data.operation if data else None,
            "variable": data.variable if data else None}
