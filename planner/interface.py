"""Optional planner interface. An LLM planner can be plugged in later (or mocked in
tests) without changing anything else:

    class MyPlanner:
        def plan(self, question, ctx):          # -> QueryPlan, a dict, or None
            ...

Whatever it returns is validated against the same typed models and checked
against the same facts (floats, cycles, date coverage) as a rule-based plan.
If it returns None, raises, or returns something invalid, the rule-based planner
answers instead. Nothing here calls a model.
"""
from typing import Protocol

from pydantic import ValidationError

from planner.declines import check_plan, declined
from planner.plan import QueryPlan
from planner.rules import RulePlanner


class Planner(Protocol):
    def plan(self, question: str, ctx) -> "QueryPlan | dict | None": ...


def plan_question(question, ctx, llm=None, rules=None):
    """Plan with `llm` first if given, otherwise (or on any failure) with the rules."""
    rules = rules or RulePlanner(ctx)
    if llm is not None:
        try:
            proposed = llm.plan(question, ctx)
            if proposed is not None:
                plan = QueryPlan.model_validate(
                    proposed.model_dump() if isinstance(proposed, QueryPlan) else proposed)
                decline = check_plan(plan, ctx)
                return declined(question, decline) if decline else plan
        except (ValidationError, ValueError, TypeError, KeyError, AttributeError):
            pass  # invalid LLM output: use the rules
        except Exception:  # a failing model must never take the planner down
            pass
    return rules.plan(question)
