"""Rule-based routing. No LLM, no network. Runs BEFORE the planner's wording declines.

A question is cut into clauses, and each clause is either about the data (it goes to
the unchanged planner) or about the documentation (it goes to retrieval):

  data     only data clauses: the planner gets the whole question, exactly as before
  concept  only concept clauses: retrieval gets the whole question
  mixed    both: each side gets its own clauses

Written against the 50 development questions only.
"""
import re
from dataclasses import dataclass
from typing import Optional

from core.utils import normalize_text
from db.regions import region_for_text

# clause boundaries: a joiner followed by the start of another question
BOUNDARY = re.compile(
    r"(?:\s*[?;]\s+(?:and\s+)?(?:also\s*,?\s+)?|\.\s+(?:and\s+)?(?:also\s*,?\s+)?|,?\s+and\s+(?:also\s+)?|,\s+)"
    r"(?=(?:what|how|on what|in what|at what|when|which|who|where|why|is|are|can|could|does|do|did|"
    r"tell me|explain)\b)", re.IGNORECASE)

# the clause names something that only the data can answer
ANCHOR = re.compile(
    r"\bfloat\s+\d|\bcycle\s+\d|\b\d{7}\b|\bdata ?set\b|\bin the data\b(?! files?)|"
    r"\bany float\b|\ball (floats|profiles)\b|\bhow many (profiles|floats)\b|\bwhich float\b|"
    r"\b(19|20)\d\d\b|\b(forecast|predict)")
# a request to search profiles
SEARCH = re.compile(r"^(find|show|list|search|display)\b.*\b(profiles?|floats?|trajector)")
# wording about the documentation
DOCUMENT = re.compile(
    r"\bflags?\b|\btests?\b|\bchecks?\b|\bdata_mode\b|\bmodes?\b|\bmanual\b|\bfiles?\b|\btable\b|"
    r"\bdefined\b|\bdenote|\bmeans?\b(?! (sea |surface )?(temperature|salinity|pressure))|"
    r"\bjuld\b|\bpsal\b|\bsensor\b|\bcalibrat|\bquality\b|\baccept|\bdac\b|\bparameters?\b|\bargo\b|"
    r"\bwhat (is|are) (a|an|it)\b|\bexpert\b")
# wording that asks for a statistic or a measured value
STATISTIC = re.compile(
    r"average|\bmean (sea |surface )?(temperature|salinity|pressure)|maximum|minimum|highest|lowest|"
    r"warmest|coldest|saltiest|freshest|how many|number of|anomal|\bcompare\b|"
    r"(temperature|salinity|pressure) (in|of|for|near|at)\b")


@dataclass(frozen=True)
class Route:
    kind: str                            # "data" | "concept" | "mixed"
    data_query: Optional[str] = None
    concept_query: Optional[str] = None


def clause_kind(clause):
    """'data' or 'concept' for one clause; None if it has no sign of either."""
    q = normalize_text(clause)
    if ANCHOR.search(q):
        return "data"
    if DOCUMENT.search(q):
        return "concept"
    if region_for_text(q) or SEARCH.match(q) or STATISTIC.search(q):
        return "data"
    return None


def route(question):
    text = question.strip()
    clauses = [c.strip(" ,;.?") for c in BOUNDARY.split(text)]
    clauses = [c for c in clauses if c]
    kinds = [clause_kind(c) for c in clauses]
    data = [c for c, k in zip(clauses, kinds) if k == "data"]
    concept = [c for c, k in zip(clauses, kinds) if k == "concept"]
    if data and concept:
        # a clause with no sign of either stays with the clause before it
        sides, last = {"data": [], "concept": []}, next(k for k in kinds if k)
        for clause, kind in zip(clauses, kinds):
            last = kind or last
            sides[last].append(clause)
        concept_query = ", and ".join(sides["concept"]) + "?"
        if re.search(r"\b(that|those|such)\b", concept_query.lower()):
            concept_query = text          # "what does that mode mean": keep the referent
        return Route("mixed", ", and ".join(sides["data"]) + "?", concept_query)
    if data:
        return Route("data", data_query=text)
    if concept or clause_kind(text) != "data":
        return Route("concept", concept_query=text)
    return Route("data", data_query=text)
