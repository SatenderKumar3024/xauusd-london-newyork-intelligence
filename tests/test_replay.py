"""Verify the standalone replay's embedded data against real Python fixtures."""

import json
import re
import unittest
from datetime import date
from pathlib import Path

from ln_intelligence.demo import demo
from ln_intelligence.sessions import earlier_session

ROOT = Path(__file__).resolve().parents[1]


class ReplayTests(unittest.TestCase):
    def test_embedded_data_matches_fixture(self):
        html = (ROOT / "docs/demo/runtime-replay.html").read_text(encoding="utf-8")
        raw = re.search(r'<script type="application/json" id="fixture">(.*?)</script>', html, re.S)
        self.assertIsNotNone(raw)
        data = json.loads(raw.group(1))
        packet = demo()["packet"]
        self.assertEqual(data["events"], ["STANDBY", *packet["events"]])
        self.assertEqual(data["coverage"], {k: packet["coverage"][k] for k in ("required", "attempted", "usable")})
        self.assertEqual(data["specialists"], {k: packet["alignment"][k] for k in ("count", "configured_count")})
        self.assertEqual(data["requests"], len(packet["actual_requests"]))
        self.assertEqual(data["geometry"], {k: {m: v[m] for m in ("risk", "rewards")} for k, v in packet["geometry_example"]["rows"].items()})
        for row in data["sessions"]:
            self.assertEqual({k: v for k, v in row.items() if k != "date"}, earlier_session(date.fromisoformat(row["date"]))["overlap"])

    def test_offline_boundary(self):
        html = (ROOT / "docs/demo/runtime-replay.html").read_text(encoding="utf-8")
        self.assertNotRegex(html, r"(?i)(?:fetch\s*\(|XMLHttpRequest|WebSocket\s*\(|<script[^>]*src=|<iframe)")
        self.assertIn("SYNTHETIC ONLY", html)
        self.assertIn("production contract remains blocked", html)

class AccuracyRegressionTests(unittest.TestCase):
    def test_malformed_snapshot_rejected(self):
        from ln_intelligence.snapshot import verify
        for value in (None, [], {}, {"serialization": "OFFLINE-PREVIEW-CANON/1"},
                      {"serialization": "OFFLINE-PREVIEW-CANON/1", "packet": []}):
            self.assertFalse(verify(value))

    def test_explicit_conflict_quarantines_comparable_record(self):
        from dataclasses import replace
        from datetime import UTC, datetime
        from ln_intelligence.controller import Channel, Controller
        from ln_intelligence.evidence import Evidence, Register, Status
        now = datetime(2026, 1, 15, tzinfo=UTC)
        row = Evidence("one", "W01", Channel.MANUAL, "synthetic", "XAUUSD", "USD/oz",
                       now, now, now, "100", Status.DIRECT, "fixture", "MID")
        register = Register(Controller("test"))
        register.add(row)
        self.assertEqual(len(register.qualified(now)), 1)
        register.add(replace(row, id="conflict", status=Status.CONFLICT, limitation="explicit conflict"))
        self.assertEqual(register.qualified(now), ())

    def test_dependency_retrieval_cannot_be_from_future(self):
        from dataclasses import replace
        from datetime import UTC, datetime, timedelta
        from ln_intelligence.controller import Channel, Controller
        from ln_intelligence.evidence import Evidence, Register, Status
        now = datetime(2026, 1, 15, tzinfo=UTC)
        row = Evidence("one", "W01", Channel.MANUAL, "synthetic", "XAUUSD", "USD/oz",
                       now, now, now + timedelta(seconds=10), "100", Status.DIRECT, "fixture", "MID")
        register = Register(Controller("test"))
        register.add(row)
        with self.assertRaises(ValueError):
            register.add(replace(row, id="derived", retrieved=now, status=Status.DERIVED,
                                 dependencies=("one",), method="fixture"))
