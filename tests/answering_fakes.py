"""Fakes for the answering package: no database, no models, no LLM."""
from collections import namedtuple

from answering.pipeline import Pipeline
from planner.plan import DataPlan, DataResult, Decline, Outcome, QueryPlan, Scope

Hit = namedtuple("Hit", "chunk_id score")
TEXTS = {"um:p1:s1:00:aaaaaaaa": "QC flag 4 means bad data.",
         "qc:p2:s2:00:bbbbbbbb": "The Global range test accepts -2.5 to 40.0 degrees.",
         "profile:1900121_1": "Float 1900121 cycle 1 surface temperature 29.5."}


class FakeRetriever:
    def __init__(self, hits):
        self.hits, self.queries = hits, []

    def retrieve(self, query, k):
        self.queries.append(query)
        return self.hits[:k]


def ok_outcome(value=348, unit="profiles", text="q"):
    plan = QueryPlan(route="data", question=text, data=DataPlan(
        operation="count", count_of="profiles", scope=Scope(float_id="1900121")))
    return Outcome(plan=plan, result=DataResult(status="ok", operation="count", value=value, unit=unit,
                                                n_profiles=value))


def declined_outcome(reason="not in the data", text="q"):
    return Outcome(plan=QueryPlan(route="decline", question=text,
                                  decline=Decline(code="ambiguous", reason=reason)))


def pipeline(run_data=None, score=5.0, threshold=-5.0):
    manual = FakeRetriever([Hit("um:p1:s1:00:aaaaaaaa", score), Hit("qc:p2:s2:00:bbbbbbbb", score - 1)])
    profiles = FakeRetriever([Hit("profile:1900121_1", 1.0)])
    return Pipeline(run_data or (lambda text: ok_outcome(text=text)), manual, profiles, TEXTS, threshold)
