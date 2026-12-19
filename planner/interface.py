"""Optional planner hook. The rules always run first and are the default.

    class MyPlanner:
        def plan(self, question, ctx):          # -> QueryPlan, a dict, or None
            ...

A second planner (planner/llm.py, or a mock) is asked only when the rules decline
as ambiguous or unsupported_operation. It cannot change an answer the rules give,
and cannot override a fact (unknown float, cycle, region, variable, year). Its
output is validated against the same types and facts. If it returns anything but
a usable data plan, or raises, the rules' decline stands.
"""
from typing import Protocol

import tracing
from planner.declines import check_plan
from planner.plan import QueryPlan
from planner.rules import RulePlanner

RETRY_CODES = ("ambiguous", "unsupported_operation")


class Planner(Protocol):
    def plan(self, question: str, ctx) -> "QueryPlan | dict | None": ...


def plan_question(question, ctx, llm=None, rules=None):
    """Plan with the rules; if they decline for want of understanding, ask `llm`."""
    from planner import plan_summary
    with tracing.span("rule_planner") as s:
        plan = (rules or RulePlanner(ctx)).plan(question)
        s.record(**plan_summary(plan))
    if llm is None or plan.route != "decline" or plan.decline.code not in RETRY_CODES:
        return plan
    with tracing.span("llm_planner", "llm") as s:
        chosen = _ask_llm(question, ctx, llm, plan)
        s.record(used=chosen is not plan, status=getattr(llm, "status", None), **plan_summary(chosen))
    return chosen


def _ask_llm(question, ctx, llm, plan):
    """The LLM's plan if it is usable, else the rules' `plan`."""
    try:
        proposed = llm.plan(question, ctx)
        if proposed is None:
            return plan
        proposed = QueryPlan.model_validate(
            proposed.model_dump() if isinstance(proposed, QueryPlan) else proposed)
    except Exception:  # invalid output or a failing model: keep the rules' decline
        return plan
    if proposed.route != "data" or proposed.data is None or check_plan(proposed, ctx):
        return plan
    return proposed.model_copy(update={"question": question})
