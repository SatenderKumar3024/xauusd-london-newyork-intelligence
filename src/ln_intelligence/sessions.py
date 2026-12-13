"""Earlier Master reference windows only, not broker hours or LN V1.2."""

from datetime import UTC, date, datetime, time
from zoneinfo import ZoneInfo


def reference_window(day: date, zone: str, start: time = time(8), end: time = time(17)):
    if type(day) is not date or start >= end or start.tzinfo or end.tzinfo:
        raise ValueError("expected local date and same-day naive times")
    tz = ZoneInfo(zone)
    return (datetime.combine(day, start, tz).astimezone(UTC),
            datetime.combine(day, end, tz).astimezone(UTC))


def overlap(a, b):
    for start, end in (a, b):
        if start.utcoffset() is None or end.utcoffset() is None or start >= end:
            raise ValueError("invalid aware interval")
    start, end = max(a[0], b[0]), min(a[1], b[1])
    return (start, end) if start < end else None


def earlier_session(day: date):
    london = reference_window(day, "Europe/London")
    ny = reference_window(day, "America/New_York")
    research = reference_window(day, "America/New_York", time(7, 30), time(8))
    shared = overlap(london, ny)
    def encode(interval):
        if interval is None:
            return None
        return {zone: [v.astimezone(ZoneInfo(zone)).isoformat() for v in interval]
                for zone in ("UTC", "Asia/Kolkata", "America/New_York")}
    return {"convention": "EARLIER-MASTER-REFERENCE", "target_date": day.isoformat(),
            "research": encode(research), "overlap": encode(shared),
            "venue_availability": "UNKNOWN", "is_trading_authorization": False}
