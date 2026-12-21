"""Typed local evidence and field coverage, without retrieval or inferred data."""

from dataclasses import dataclass
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation
from enum import Enum
from .controller import Channel, Controller


class Status(str, Enum):
    DIRECT = "DIRECT"
    DERIVED = "DERIVED"
    LIMITED = "LIMITED"
    PROXY = "PROXY"
    CONFLICT = "CONFLICT"
    UNAVAILABLE = "UNAVAILABLE"


def decimal_string(value: str) -> Decimal:
    if not isinstance(value, str) or not value or value != value.strip():
        raise ValueError("exact decimal string required")
    if len(value) > 80 or any(c not in "0123456789.-" for c in value):
        raise ValueError("unsupported decimal format")
    try:
        result = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("invalid decimal") from exc
    if not result.is_finite() or abs(result) > Decimal("1e12") or result.as_tuple().exponent < -12:
        raise ValueError("nonfinite or unsupported magnitude")
    return result


def aware(value: datetime):
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError("aware timestamp required")
    return value.astimezone(UTC)


@dataclass(frozen=True)
class Evidence:
    id: str
    field: str
    channel: Channel
    source: str
    instrument: str
    unit: str
    observed: datetime
    available: datetime
    retrieved: datetime
    value: str | None
    status: Status
    upstream: str
    quote_kind: str
    dependencies: tuple[str, ...] = ()
    method: str = ""
    limitation: str = ""

    def __post_init__(self):
        if not all(isinstance(x, str) and x.strip() for x in
                   (self.id, self.field, self.source, self.instrument, self.unit, self.upstream, self.quote_kind)):
            raise ValueError("evidence identity required")
        if self.field not in {f"W{i:02d}" for i in range(1, 20)}:
            raise ValueError("invalid field; W20 is a gap queue")
        if not isinstance(self.channel, Channel) or not isinstance(self.status, Status):
            raise ValueError("invalid channel/status")
        if not isinstance(self.dependencies, tuple):
            raise ValueError("dependencies must be immutable")
        if not aware(self.observed) <= aware(self.available) <= aware(self.retrieved):
            raise ValueError("invalid timestamp chronology")
        if self.status in (Status.DIRECT, Status.DERIVED):
            decimal_string(self.value)
        elif not self.limitation.strip():
            raise ValueError("limited evidence requires reason")
        if self.status is Status.DERIVED and (not self.dependencies or not self.method):
            raise ValueError("derived evidence requires method and dependencies")
        if self.status is Status.DIRECT and self.dependencies:
            raise ValueError("direct evidence must not claim derivation")


class Register:
    def __init__(self, controller: Controller):
        self.controller = controller
        self._rows = {}

    @property
    def rows(self):
        return tuple(self._rows.values())

    def add(self, row: Evidence):
        if row.id in self._rows:
            raise ValueError("duplicate evidence ID")
        if any(key not in self._rows for key in row.dependencies):
            raise ValueError("unknown derivation input")
        if any(aware(self._rows[key].available) > aware(row.available)
               or aware(self._rows[key].retrieved) > aware(row.retrieved) for key in row.dependencies):
            raise ValueError("future derivation input")
        self.controller.record_channel(row.channel)
        self._rows[row.id] = row

    def qualified(self, cutoff: datetime, max_age_seconds: int | None = None):
        """Explicit direct/derived labels are necessary, not proof of truth.

        Only comparable same-observation conflicts are mechanically detected.
        Other material conflicts require a separate human review.
        """
        cutoff = aware(cutoff)
        if max_age_seconds is not None and max_age_seconds < 0:
            raise ValueError("negative maximum age")
        in_scope = [r for r in self.rows if aware(r.available) <= cutoff and aware(r.retrieved) <= cutoff
                    and (max_age_seconds is None or
                         0 <= (cutoff-aware(r.observed)).total_seconds() <= max_age_seconds)]
        def key_for(r):
            return (r.field, r.instrument, r.unit, r.quote_kind, aware(r.observed))
        blocked = {key_for(r) for r in in_scope if r.status is Status.CONFLICT}
        eligible = [r for r in in_scope if r.status in (Status.DIRECT, Status.DERIVED)]
        groups = {}
        for r in eligible:
            key = key_for(r)
            groups.setdefault(key, set()).add(decimal_string(r.value))
        accepted = {}
        for r in eligible:
            key = key_for(r)
            if key not in blocked and len(groups[key]) == 1 and all(dep in accepted for dep in r.dependencies):
                accepted[r.id] = r
        return tuple(accepted.values())


def coverage(required: tuple[str, ...], attempted: set[str], usable: set[str]):
    valid = {f"W{i:02d}" for i in range(1, 20)}
    if len(required) != len(set(required)) or not set(required) <= valid:
        raise ValueError("manifest must contain unique W01-W19 field families")
    scope = set(required)
    if not usable <= scope or not attempted <= scope:
        raise ValueError("field outside manifest")
    def rate(count):
        return str(Decimal(100)*count/len(scope)) if scope else None
    return {"required": len(scope), "attempted": len(attempted), "usable": len(usable),
            "attempt_percent": rate(len(attempted)), "usable_percent": rate(len(usable))}
