"""Earlier-Master mathematical reference functions, not a trading service."""

from dataclasses import dataclass
from decimal import Decimal, localcontext
from .evidence import decimal_string


def alignment(votes: dict[str, tuple[str, str]], ids: tuple[str, ...]):
    if not ids or len(ids) != len(set(ids)) or set(votes) != set(ids):
        raise ValueError("exact role inventory required")
    values = {"LONG": 1, "SHORT": -1, "NEUTRAL": 0, "CONTRADICTORY": 0}
    total = assessed = signed = Decimal(0)
    count = 0
    for direction, weight in votes.values():
        w = decimal_string(weight)
        if w < 0 or direction not in (*values, "UNAVAILABLE"):
            raise ValueError("invalid vote or weight")
        total += w
        if direction != "UNAVAILABLE":
            assessed += w
            signed += w * values[direction]
            count += 1
    return {"alignment": str(100*signed/assessed) if assessed else None,
            "count": count, "configured_count": len(ids),
            "count_coverage": str(Decimal(100)*count/len(ids)),
            "weight_coverage": str(100*assessed/total) if total else None}


def geometry(direction: str, L: str, E: str, U: str, S: str, TP1: str, TP2: str):
    l,e,u,s,t1,t2 = (decimal_string(v) for v in (L,E,U,S,TP1,TP2))
    if min(l,e,u,s,t1,t2) <= 0 or not l <= e <= u or u-l > Decimal("5.00"):
        raise ValueError("invalid entry zone or price")
    if direction == "LONG":
        valid, sign, conservative = s < l and u < t1 < t2, 1, "U"
    elif direction == "SHORT":
        valid, sign, conservative = t2 < t1 < l and u < s, -1, "L"
    else:
        raise ValueError("invalid direction")
    if not valid:
        raise ValueError("invalid stop or targets")
    rows = {}
    with localcontext() as ctx:
        ctx.prec = 50
        for label, x in (("L",l),("E",e),("U",u)):
            risk = sign*(x-s)
            rewards = [sign*(target-x) for target in (t1,t2)]
            rows[label] = {"risk": str(risk), "rewards": [str(r) for r in rewards],
                           "gross_rr": [str(r/risk) for r in rewards]}
    return {"width": str(u-l), "conservative": conservative, "rows": rows,
            "cost_status": "GROSS_ONLY", "execution_authorized": False}


GATES = tuple(f"G{i:02d}" for i in range(1,17))
STATES = {"PASS","PENDING","FAIL","UNAVAILABLE","USER_CHECK","NOT_APPLICABLE"}


@dataclass(frozen=True)
class Gate:
    plan: str
    current: str
    reason: str
    optional: bool = False

    def __post_init__(self):
        if self.plan not in STATES or self.current not in STATES or not self.reason.strip():
            raise ValueError("invalid gate")
        if "NOT_APPLICABLE" in (self.plan,self.current) and not self.optional:
            raise ValueError("mandatory gate cannot be N/A")


@dataclass(frozen=True)
class Vote:
    role: str
    candidate: str
    version: str
    evidence_version: str
    current: str
    plan: str

    def __post_init__(self):
        if not all((self.candidate,self.version,self.evidence_version)):
            raise ValueError("missing vote identity")
        if self.current not in {"LONG","SHORT","WAIT FOR CONFIRMATION","NO TRADE"}:
            raise ValueError("invalid current vote")
        if self.plan not in {"LONG","SHORT","WAIT","NO TRADE"}:
            raise ValueError("invalid plan vote")


@dataclass(frozen=True)
class RiskReview:
    candidate: str
    version: str
    evidence_version: str
    approved: bool
    veto: bool
    reason: str

    def __post_init__(self):
        if not all((self.candidate,self.version,self.evidence_version,self.reason.strip())):
            raise ValueError("missing risk-review identity or reason")
        if type(self.approved) is not bool or type(self.veto) is not bool:
            raise ValueError("risk flags must be boolean")
        if self.approved and self.veto:
            raise ValueError("approval and veto conflict")


def classify(*, candidate: str, version: str, evidence_version: str, direction: str,
             grade: str, gates: dict[str, Gate], votes: tuple[Vote, Vote],
             risk: RiskReview, trigger: bool, time_eligible: bool,
             defensible: bool, resolvable: bool, expired: bool):
    """Evaluate supplied fixture assertions; never establish actual market facts."""
    if direction not in {"LONG","SHORT"} or set(gates) != set(GATES):
        raise ValueError("direction and full G01-G16 inventory required")
    if len(votes) != 2 or {v.role for v in votes} != {"CEMM","CQMDM"}:
        raise ValueError("independent manager records required")
    if any(type(v) is not bool for v in (trigger,time_eligible,defensible,resolvable,expired)):
        raise ValueError("decision flags must be boolean")
    if any(gates[k].optional for k in GATES[-3:]):
        raise ValueError("manager and CRM gates are mandatory")
    matching = (risk.candidate,risk.version,risk.evidence_version) == (candidate,version,evidence_version) and all((v.candidate,v.version,v.evidence_version) ==
                   (candidate,version,evidence_version) for v in votes)
    def passed(g, kind):
        value = getattr(g,kind)
        return value == "PASS" or (g.optional and value == "NOT_APPLICABLE")
    earlier_pass = all(passed(gates[k],"current") for k in GATES[:-1])
    if gates["G16"].current == "PASS" and not earlier_pass:
        raise ValueError("G16 cannot pass before mandatory checks")
    if risk.veto or expired or not defensible or any(g.plan=="FAIL" or g.current=="FAIL" for g in gates.values()) or any(v.current=="NO TRADE" or v.plan=="NO TRADE" for v in votes):
        return "NO TRADE"
    approved = (grade in {"A","B"} and matching and risk.approved and trigger and time_eligible
                and all(passed(g,"plan") and passed(g,"current") for g in gates.values())
                and all(v.current==direction and v.plan==direction for v in votes))
    if approved:
        return direction
    return "WAIT FOR CONFIRMATION" if resolvable else "NO TRADE"
