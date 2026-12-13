"""Synthetic reference, access-control and regression tests."""

import unittest
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal

from ln_intelligence.controller import Channel, Controller, Phase
from ln_intelligence.demo import demo
from ln_intelligence.evidence import Evidence, Register, Status, coverage, decimal_string
from ln_intelligence.governance import GATES, Gate, RiskReview, Vote, alignment, classify, geometry
from ln_intelligence.report import render_html
from ln_intelligence.sessions import earlier_session, overlap
from ln_intelligence.snapshot import canonical, freeze, production_render, strict_load, verify

NOW = datetime(2026, 1, 15, 13, tzinfo=UTC)


def evidence(**kwargs):
    row = Evidence("E1", "W01", Channel.MANUAL, "fixture", "XAUUSD", "USD/oz",
                   NOW, NOW, NOW, "100.00", Status.DIRECT, "origin", "MID")
    return replace(row, **kwargs)


class ControllerTests(unittest.TestCase):
    def test_initial_permissions(self):
        c = Controller("fixture")
        self.assertEqual(c.phase, Phase.STANDBY)
        for channel in (Channel.PUBLIC, Channel.CONNECTED):
            with self.assertRaises(PermissionError):
                c.record_channel(channel)
        c.record_channel(Channel.MANUAL)

    def test_web_separate(self):
        c = Controller("fixture")
        c.authorize_website()
        c.record_channel(Channel.PUBLIC)
        with self.assertRaises(PermissionError):
            c.record_channel(Channel.CONNECTED)
        with self.assertRaises(PermissionError):
            c.authorize_final()
        c.end_website()
        self.assertEqual(c.phase, Phase.STANDBY)

    def test_two_checkpoints(self):
        c = Controller("fixture")
        c.authorize_final()
        c.freeze_q1()
        with self.assertRaises(PermissionError):
            c.record_channel(Channel.PUBLIC)
        c.initial_review()
        c.begin_q2()
        with self.assertRaises(PermissionError):
            c.freeze()
        c.final_review()
        c.record_channel(Channel.CONNECTED)
        with self.assertRaises(PermissionError):
            c.freeze()
        c.final_review()
        c.freeze()
        self.assertEqual(c.phase, Phase.FROZEN)
        with self.assertRaises(PermissionError):
            c.record_channel(Channel.MANUAL)

    def test_no_external_permission(self):
        c = Controller("fixture")
        c.authorize_final()
        with self.assertRaises(PermissionError):
            c.permit_external_request()


class EvidenceTests(unittest.TestCase):
    def test_decimal_format(self):
        self.assertEqual(decimal_string("100.00"), Decimal("100.00"))
        for bad in ("nan", "Infinity", "1e3", " 1", "1.2.3", 1.5):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                decimal_string(bad)

    def test_duplicate_and_conflict(self):
        r = Register(Controller("fixture"))
        r.add(evidence())
        with self.assertRaises(ValueError):
            r.add(evidence())
        r.add(evidence(id="E2", value="101"))
        self.assertEqual(r.qualified(NOW), ())

    def test_future_and_stale(self):
        r = Register(Controller("fixture"))
        r.add(evidence())
        self.assertEqual(r.qualified(NOW-timedelta(seconds=1)), ())
        self.assertEqual(r.qualified(NOW+timedelta(seconds=31),30), ())
        self.assertEqual(len(r.qualified(NOW+timedelta(seconds=30),30)),1)

    def test_proxy_excluded(self):
        r = Register(Controller("fixture"))
        r.add(evidence(status=Status.PROXY, limitation="proxy only"))
        self.assertEqual(r.qualified(NOW), ())

    def test_derived_dependencies(self):
        r = Register(Controller("fixture"))
        d = evidence(id="E2", field="W04", status=Status.DERIVED, dependencies=("E1",), method="identity")
        with self.assertRaises(ValueError):
            r.add(d)
        r.add(evidence())
        r.add(d)
        self.assertEqual(len(r.qualified(NOW)), 2)

    def test_invalid_time(self):
        with self.assertRaises(ValueError):
            evidence(available=NOW-timedelta(seconds=1))
        with self.assertRaises(ValueError):
            evidence(observed=NOW.replace(tzinfo=None))

    def test_coverage(self):
        self.assertEqual(coverage(("W01","W02"),{"W01"},{"W01"})["usable_percent"],"50")
        self.assertIsNone(coverage((),set(),set())["attempt_percent"])
        with self.assertRaises(ValueError):
            coverage(("W20",),set(),set())


class SessionTests(unittest.TestCase):
    def test_winter(self):
        result=earlier_session(date(2026,1,15))
        self.assertEqual(result["overlap"]["Asia/Kolkata"],
                         ["2026-01-15T18:30:00+05:30","2026-01-15T22:30:00+05:30"])
        self.assertEqual(result["venue_availability"],"UNKNOWN")

    def test_summer(self):
        self.assertEqual(earlier_session(date(2026,7,15))["overlap"]["Asia/Kolkata"],
                         ["2026-07-15T17:30:00+05:30","2026-07-15T21:30:00+05:30"])

    def test_staggered_dst(self):
        result=earlier_session(date(2026,3,16))["overlap"]["UTC"]
        self.assertEqual(result,["2026-03-16T12:00:00+00:00","2026-03-16T17:00:00+00:00"])

    def test_empty_intersection(self):
        self.assertIsNone(overlap((NOW,NOW+timedelta(hours=1)),
                                  (NOW+timedelta(hours=1),NOW+timedelta(hours=2))))


class MathTests(unittest.TestCase):
    def test_long_geometry(self):
        result=geometry("LONG","100","101","102","98","104","106")
        self.assertEqual(result["conservative"],"U")
        self.assertEqual(result["rows"]["U"]["risk"],"4")
        self.assertEqual(result["rows"]["U"]["gross_rr"],["0.5","1"])

    def test_short_geometry(self):
        result=geometry("SHORT","100","101","102","104","98","96")
        self.assertEqual(result["conservative"],"L")
        self.assertEqual(result["rows"]["L"]["gross_rr"],["0.5","1"])

    def test_width_boundary(self):
        self.assertEqual(geometry("LONG","100","103","105","98","106","110")["width"],"5")
        with self.assertRaises(ValueError):
            geometry("LONG","100","103","105.01","98","106","110")

    def test_bad_targets(self):
        with self.assertRaises(ValueError):
            geometry("LONG","100","101","102","98","104","104")
        with self.assertRaises(ValueError):
            geometry("SHORT","100","101","102","101","98","96")

    def test_missing_vs_neutral(self):
        ids=("S01","S02","S03")
        result=alignment({"S01":("LONG","1"),"S02":("NEUTRAL","1"),
                          "S03":("UNAVAILABLE","2")},ids)
        self.assertEqual(result["alignment"],"50")
        self.assertEqual(result["weight_coverage"],"50")
        self.assertIsNone(alignment({"S01":("UNAVAILABLE","1")},("S01",))["alignment"])

    def test_zero_and_negative_weights(self):
        self.assertIsNone(alignment({"S01":("LONG","0")},("S01",))["alignment"])
        with self.assertRaises(ValueError):
            alignment({"S01":("LONG","-1")},("S01",))


def candidate(**overrides):
    args=dict(candidate="C1",version="v1",evidence_version="Q2",
              direction="LONG",grade="A",gates={g:Gate("PASS","PASS","synthetic fixture") for g in GATES},
              votes=tuple(Vote(r,"C1","v1","Q2","LONG","LONG") for r in ("CEMM","CQMDM")),
              risk=RiskReview("C1","v1","Q2",True,False,"fixture"),trigger=True,time_eligible=True,
              defensible=True,resolvable=True,expired=False)
    args.update(overrides)
    return classify(**args)


class GovernanceTests(unittest.TestCase):
    def test_direction_fixture(self):
        self.assertEqual(candidate(),"LONG")

    def test_veto(self):
        self.assertEqual(candidate(risk=RiskReview("C1","v1","Q2",False,True,"fixture veto")),"NO TRADE")

    def test_expiry(self):
        self.assertEqual(candidate(expired=True),"NO TRADE")

    def test_trigger_pending(self):
        self.assertEqual(candidate(trigger=False),"WAIT FOR CONFIRMATION")

    def test_stale_votes(self):
        votes=tuple(Vote(r,"C1","v1","Q1","LONG","LONG") for r in ("CEMM","CQMDM"))
        self.assertEqual(candidate(votes=votes),"WAIT FOR CONFIRMATION")

    def test_g16_cannot_override(self):
        gates={g:Gate("PASS","PASS","fixture") for g in GATES}
        gates["G05"]=Gate("PASS","PENDING","trigger pending")
        with self.assertRaises(ValueError):
            candidate(gates=gates)
        gates["G16"]=Gate("PASS","PENDING","await trigger")
        self.assertEqual(candidate(gates=gates),"WAIT FOR CONFIRMATION")

    def test_stale_crm(self):
        self.assertEqual(candidate(risk=RiskReview("C1","v1","Q1",True,False,"stale")),
                         "WAIT FOR CONFIRMATION")

    def test_failed_gate(self):
        gates={g:Gate("PASS","PASS","fixture") for g in GATES}
        gates["G04"]=Gate("FAIL","FAIL","invalidated")
        gates["G16"]=Gate("FAIL","FAIL","risk failure")
        self.assertEqual(candidate(gates=gates),"NO TRADE")

    def test_mandatory_na(self):
        with self.assertRaises(ValueError):
            Gate("NOT_APPLICABLE","PASS","fixture")


class SnapshotTests(unittest.TestCase):
    def test_canonical(self):
        self.assertEqual(canonical({"b":"1.00","a":1}),b'{"a":1,"b":"1.00"}')
        for bad in ('{"x":1,"x":2}','{"x":1.2}','{"x":NaN}'):
            with self.assertRaises(ValueError):
                strict_load(bad)

    def test_tamper_and_production_barrier(self):
        result=demo()
        self.assertTrue(verify(result))
        self.assertEqual(result, demo())
        result["packet"]["run_id"]="changed"
        self.assertFalse(verify(result))
        with self.assertRaises(ValueError):
            freeze({"schema_version":"LN-H/1.1"})
        with self.assertRaises(PermissionError):
            production_render(result)

    def test_report(self):
        result=demo()
        html=render_html(result)
        self.assertIn(result["sha256"],html)
        self.assertIn("SYNTHETIC ONLY",html)
        self.assertIn("PENDING_RENDER",html)
        self.assertNotIn("<script",html)
        result["packet"]["run_id"]="tampered"
        with self.assertRaises(ValueError):
            render_html(result)

    def test_demo_has_no_market_claim(self):
        packet=demo()["packet"]
        self.assertEqual(packet["actual_requests"],[])
        self.assertIsNone(packet["market_verdict"])
        self.assertEqual(packet["Q40"],"PENDING_RENDER")


if __name__ == "__main__":
    unittest.main()
