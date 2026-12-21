"""Deterministic synthetic workflow; no network, recommendation or PDF."""

import argparse
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
import json
from . import CONTRACT
from .controller import Channel, Controller
from .sessions import earlier_session
from .evidence import Evidence, Register, Status, coverage
from .governance import alignment, geometry
from .snapshot import freeze, verify
from .report import render_html


def demo(*, on_event=None):
    """Notify an optional observer after each successful synthetic event."""
    now = datetime(2026,1,15,13,0,tzinfo=UTC)
    control = Controller("SYNTHETIC-001")
    register = Register(control)
    register.add(Evidence("E-demo-1","W01",Channel.MANUAL,"synthetic fixture","XAUUSD",
                          "USD/oz",now,now,now,"100",Status.DIRECT,"fixture-1","MID"))
    def notify():
        if on_event is not None:
            on_event(control.events[-1], control.phase.value,
                     control.evidence_version, control.reviewed_version)

    notify()
    for action in (control.authorize_website, control.end_website,
                   control.authorize_final, control.freeze_q1,
                   control.initial_review, control.begin_q2,
                   control.final_review, control.freeze):
        action()
        notify()
    ids = tuple(f"S{i:02d}" for i in range(1,10))
    packet = {"schema_version": CONTRACT, "data_kind":"SYNTHETIC", "run_id":control.run_id,
              "phase":control.phase.value,"events":control.events,
              "session":earlier_session(date(2026,1,15)),
              "coverage":coverage(("W01","W02"),set(),{r.field for r in register.qualified(now+timedelta(seconds=1))}),
              "alignment":alignment({i:("UNAVAILABLE","1") for i in ids},ids),
              "geometry_example":geometry("LONG","100","101","102","98","104","106"),
              "evidence_ids":[r.id for r in register.rows],
              "actual_requests":[], "market_verdict":None,"Q40":"PENDING_RENDER",
              "production_status":"BLOCKED_INCOMPATIBLE_SPECIFICATIONS"}
    envelope=freeze(packet)
    assert verify(envelope)
    return envelope


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--html",type=Path)
    args=parser.parse_args(argv)
    envelope=demo()
    result=json.dumps(envelope,indent=2,ensure_ascii=False)+"\n"
    if args.html:
        args.html.parent.mkdir(parents=True,exist_ok=True)
        args.html.write_text(render_html(envelope),encoding="utf-8")
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(result,encoding="utf-8")
    else:
        print(result,end="")
    return 0


if __name__=="__main__":
    raise SystemExit(main())
