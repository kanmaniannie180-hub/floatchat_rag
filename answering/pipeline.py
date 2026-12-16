"""Route a question and collect its evidence. No LLM here.

    pipeline = Pipeline.from_db(conn)
    bundle = pipeline.gather("What does QC flag 4 mean?")

Concept clauses: hybrid retrieval plus reranker over the whole corpus, as evaluated.
Data clauses: the planner and SQL, unchanged. Profile searches ("find profiles ..."):
the same retriever over the profile summaries only.
"""
from dataclasses import dataclass, field
from typing import Optional

from answering.router import route
from planner.plan import Outcome

TOP_K = 5
# Cross-encoder score of the best chunk below this: the manuals do not answer it.
# Fixed from the 50 development questions (python -m eval.run_router calibrate).
# Rule: lowest top score of an answerable development question (-3.97), rounded down, minus 1.
# Weak by construction: answerable and unrelated scores overlap, so it only stops far misses.
CONCEPT_THRESHOLD = -5.0


@dataclass(frozen=True)
class Evidence:
    chunk_id: str
    text: str
    score: float
    kind: str                    # "manual" or "profile"
    part: str = "concept"        # which side of the question retrieved it


@dataclass
class Bundle:
    question: str
    route: str                   # data | concept | mixed | search | command | decline
    outcome: Optional[Outcome] = None
    chunks: list = field(default_factory=list)
    declines: list = field(default_factory=list)      # reasons, one per refused part
    data_query: Optional[str] = None                  # the clause(s) sent to the planner
    concept_query: Optional[str] = None               # the clause(s) sent to retrieval
    data_declines: list = field(default_factory=list)  # the reasons that are about the data part

    @property
    def has_data(self):
        result = self.outcome.result if self.outcome else None
        return result is not None and result.status == "ok" and result.value is not None

    @property
    def has_evidence(self):
        return self.has_data or bool(self.chunks)


class Pipeline:
    def __init__(self, run_data, retriever, profile_retriever, texts, threshold=CONCEPT_THRESHOLD):
        """run_data(text) -> Outcome; retrievers have retrieve(query, k) -> [(chunk_id, score)]."""
        self.run_data, self.retriever, self.profile_retriever = run_data, retriever, profile_retriever
        self.texts, self.threshold = texts, threshold

    @classmethod
    def from_db(cls, conn, llm=None):
        from answering.retrieval import load
        from planner import answer
        from planner.context import PlannerContext
        ctx = PlannerContext.from_db(conn)
        return cls(lambda text: answer(conn, text, ctx, llm), *load())

    def _evidence(self, hits, part):
        return [Evidence(h.chunk_id, self.texts[h.chunk_id], float(h.score),
                         "profile" if h.chunk_id.startswith("profile:") else "manual", part) for h in hits]

    def gather(self, question):
        routed = route(question)
        bundle = Bundle(question, routed.kind, data_query=routed.data_query,
                        concept_query=routed.concept_query)
        if routed.data_query:
            outcome = bundle.outcome = self.run_data(routed.data_query)
            plan, result = outcome.plan, outcome.result
            if plan.route == "decline":
                bundle.declines.append(plan.decline.reason)
            elif plan.route == "text":
                bundle.route = "search" if routed.kind == "data" else routed.kind
                bundle.chunks += self._evidence(
                    self.profile_retriever.retrieve(routed.data_query, TOP_K), "data")
            elif plan.command:
                bundle.route = "command" if routed.kind == "data" else routed.kind
            elif result is not None and result.status != "ok":
                bundle.declines.append(result.message or "The data has no value for this.")
        bundle.data_declines = list(bundle.declines)
        if routed.concept_query:
            hits = self.retriever.retrieve(routed.concept_query, TOP_K)
            if hits and (self.threshold is None or hits[0].score >= self.threshold):
                bundle.chunks += self._evidence(hits, "concept")
            else:
                bundle.declines.append("Nothing in the Argo manuals answers this well enough.")
        if bundle.route != "command" and not bundle.has_evidence:
            bundle.route = "decline"
            if not bundle.declines:
                bundle.declines.append("No evidence was found.")
        return bundle
