"""Typed query plans. Every choice is a fixed list; anything else fails validation.

A plan is built by a planner (rules, or an optional LLM) and run by
planner/execute.py. Values reach SQL only as query parameters.
"""
from typing import Any, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from db.queries import DEPTH_BINS
from db.regions import REGIONS

# ------------------------------------------------------------- constants
MIN_PROFILES = 5            # fewer matching profiles than this: not enough data
ANOMALY_MIN_SAMPLE = 30     # baseline profiles needed for an anomaly score
ANOMALY_THRESHOLD = 3.5     # |robust z| above this flags an anomaly
MAD_SCALE = 1.4826          # makes MAD comparable to a standard deviation
MAX_PRESSURE = 2500.0       # dbar, upper limit for a depth range

UNITS = {"pressure": "dbar", "temperature": "°C", "salinity": "PSU"}

Variable = Literal["pressure", "temperature", "salinity"]
Operation = Literal["mean", "min", "max", "count", "compare", "depth_profile", "anomaly"]
Route = Literal["data", "text", "both", "decline"]
DeclineCode = Literal["unsupported_variable", "unknown_region", "outside_coverage",
                      "unknown_float", "unknown_cycle", "ambiguous", "unsupported_operation"]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Level(Strict):
    # range is inclusive; deeper (pressure > low) and shallower (pressure < high) are strict
    kind: Literal["all", "surface", "deepest", "range", "deeper", "shallower"] = "all"
    low: Optional[float] = None
    high: Optional[float] = None

    @model_validator(mode="after")
    def _range(self):
        if self.kind == "range":
            if self.low is None or self.high is None or not 0 <= self.low < self.high <= MAX_PRESSURE:
                raise ValueError(f"a range needs 0 <= low < high <= {MAX_PRESSURE} dbar")
        elif self.kind == "deeper":
            if self.low is None or self.high is not None or not 0 <= self.low < MAX_PRESSURE:
                raise ValueError(f"deeper needs only low, 0 <= low < {MAX_PRESSURE} dbar")
        elif self.kind == "shallower":
            if self.high is None or self.low is not None or not 0 < self.high <= MAX_PRESSURE:
                raise ValueError(f"shallower needs only high, 0 < high <= {MAX_PRESSURE} dbar")
        elif self.low is not None or self.high is not None:
            raise ValueError("low and high are only for pressure limits")
        return self


class Scope(Strict):
    float_id: Optional[str] = Field(default=None, pattern=r"^\d{4,10}$")
    cycle: Optional[int] = Field(default=None, ge=0, le=10000)
    region: Optional[str] = None
    year: Optional[int] = Field(default=None, ge=1990, le=2100)
    month: Optional[int] = Field(default=None, ge=1, le=12)

    @field_validator("region")
    @classmethod
    def _region(cls, value):
        if value is not None and value not in REGIONS:
            raise ValueError(f"region must be one of {sorted(REGIONS)}")
        return value

    @model_validator(mode="after")
    def _cycle_needs_float(self):
        if self.cycle is not None and self.float_id is None:
            raise ValueError("a cycle needs a float_id")
        return self

    @property
    def single_profile(self):
        return self.float_id is not None and self.cycle is not None

    @property
    def is_global(self):
        return not any([self.float_id, self.region, self.year, self.month])


class Threshold(Strict):
    variable: Literal["temperature", "salinity", "pressure"]  # pressure: counts only, ">"
    op: Literal["<", ">"]
    value: float


class Compare(Strict):
    kind: Literal["regions", "cycles", "surface_deepest"]
    regions: list[str] = []      # kind regions: [a, b]; value = a - b
    cycles: list[int] = []       # kind cycles: [from, to]; value = to - from

    @model_validator(mode="after")
    def _shape(self):
        if self.kind == "regions":
            if len(self.regions) != 2 or self.regions[0] == self.regions[1] or self.cycles:
                raise ValueError("comparing regions needs two different regions")
            for region in self.regions:
                if region not in REGIONS:
                    raise ValueError(f"unknown region {region!r}")
        elif self.kind == "cycles":
            if len(self.cycles) != 2 or self.cycles[0] == self.cycles[1] or self.regions:
                raise ValueError("comparing cycles needs two different cycles")
        elif self.regions or self.cycles:
            raise ValueError("surface_deepest takes no regions or cycles")
        return self


class DataPlan(Strict):
    operation: Operation
    variable: Optional[Variable] = None
    field: Optional[Literal["date", "cycle"]] = None   # min / max of a profile field
    level: Level = Level()
    scope: Scope = Scope()
    count_of: Optional[Literal["profiles", "floats"]] = None
    group_by: Optional[Literal["float"]] = None        # count per float, return the top one
    pick: Literal["most", "fewest"] = "most"           # which end of the per-float counts
    threshold: Optional[Threshold] = None
    compare: Optional[Compare] = None
    depth_bin: Optional[tuple[float, float]] = None    # anomaly: one of DEPTH_BINS
    return_where: bool = False                         # min / max: also give the profile ID

    @model_validator(mode="after")
    def _per_operation(self):
        op = self.operation
        if op in ("mean", "min", "max"):
            if self.field is not None:
                if op == "mean" or self.variable is not None:
                    raise ValueError("a field is only for min / max, without a variable")
            elif self.variable is None:
                raise ValueError(f"{op} needs a variable or a field")
            elif self.variable == "pressure" and (op == "mean" or self.level.kind != "all"):
                raise ValueError("pressure is only for min / max over all levels")
        elif op == "count":
            if self.count_of is None:
                raise ValueError("count needs count_of")
            if self.threshold and self.threshold.variable == "pressure":
                if self.threshold.op != ">" or self.level.kind != "all":
                    raise ValueError("a pressure count is 'reached deeper than' only")
            elif self.threshold and self.level.kind != "surface":
                raise ValueError("a count threshold applies to the surface value")
            if self.group_by and (self.count_of != "profiles" or self.threshold):
                raise ValueError("group_by counts profiles per float, without a threshold")
        elif op == "compare":
            if self.compare is None or self.variable in (None, "pressure"):
                raise ValueError("compare needs a compare block and temperature or salinity")
            if self.compare.kind == "cycles" and (self.scope.float_id is None or self.scope.cycle is not None):
                raise ValueError("comparing cycles needs a float_id and no single cycle")
            if self.compare.kind == "surface_deepest" and not self.scope.single_profile:
                raise ValueError("surface vs deepest needs a float_id and a cycle")
            if self.compare.kind == "regions" and self.scope.region:
                raise ValueError("comparing regions sets them in compare, not in scope")
        elif op == "depth_profile":
            if self.variable in (None, "pressure"):
                raise ValueError("depth_profile needs temperature or salinity")
            if self.threshold and (not self.scope.single_profile or self.threshold.variable != self.variable):
                raise ValueError("a crossing threshold needs one profile and the same variable")
        elif op == "anomaly":
            if self.variable in (None, "pressure") or not self.scope.single_profile:
                raise ValueError("anomaly needs temperature or salinity and a float_id and cycle")
            if self.depth_bin is None or tuple(self.depth_bin) not in DEPTH_BINS:
                raise ValueError(f"depth_bin must be one of {list(DEPTH_BINS)}")
        if self.threshold and self.threshold.variable == "pressure" and op != "count":
            raise ValueError("a pressure threshold is only for counts")
        if self.pick != "most" and self.group_by is None:
            raise ValueError("pick is only for counts per float")
        return self


class UiCommand(Strict):
    """An app command such as 'show float 1900122'. The app shows it; no data is queried."""
    intent: str
    float_id: Optional[str] = None
    parameter: Optional[str] = None
    cycle: Optional[int] = None
    compare_cycles: list[int] = []


class Decline(Strict):
    code: DeclineCode
    reason: str


class QueryPlan(Strict):
    route: Route
    question: str
    confidence: int = Field(default=0, ge=0, le=100)
    data: Optional[DataPlan] = None
    command: Optional[UiCommand] = None
    text_query: Optional[str] = None     # for the retrieval step; not run in Phase 2
    decline: Optional[Decline] = None

    @model_validator(mode="after")
    def _route(self):
        has = {"data": self.data is not None, "command": self.command is not None,
               "text": bool(self.text_query), "decline": self.decline is not None}
        need = {"data": {"data": True, "command": False, "text": False, "decline": False},
                "text": {"data": False, "command": False, "text": True, "decline": False},
                "both": {"data": True, "command": False, "text": True, "decline": False},
                "decline": {"data": False, "command": False, "text": False, "decline": True}}[self.route]
        if self.route == "data" and self.command is not None:
            need = {"data": False, "command": True, "text": False, "decline": False}
        if has != need:
            raise ValueError(f"route {self.route!r} does not match the fields set: {has}")
        return self


class DataResult(Strict):
    status: Literal["ok", "not_enough_data", "no_match"]
    operation: Operation
    value: Any = None
    unit: Optional[str] = None            # dbar, °C, PSU, profiles, floats, cycle, z-score
    date_range: Optional[list[str]] = None  # [earliest, latest] good profile date
    n_profiles: int = 0
    message: Optional[str] = None
    rule: Optional[str] = None            # anomaly: the threshold that flags an anomaly
    detail: dict = {}


class Outcome(Strict):
    plan: QueryPlan
    result: Optional[DataResult] = None
