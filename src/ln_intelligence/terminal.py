"""Observe the real controller executing its offline example, one action at a time."""

import argparse
from datetime import datetime, timezone
import time

from .demo import demo

STEPS = {
    "RECORD 01A": ("Register evidence", "One manual sample enters the register. Its original price and source stay attached."),
    "WEBSITE": ("Open website scope", "Mode W allows public evidence only. The offline adapter makes no requests."),
    "STANDBY": ("Return to standby", "Website scope closes. The existing evidence remains available."),
    "FINAL": ("Authorize review", "The fixture exercises the final permission check. No external service is enabled."),
    "Q1": ("Lock the first input", "The controller stops accepting evidence until the second review window."),
    "REVIEW": ("Review version 1", "The controller records the reviewed version. No analyst votes are supplied."),
    "Q2": ("Reopen evidence", "The earlier review is cleared. Even unchanged evidence needs another review."),
    "REVIEW Q2": ("Recheck the version", "The reviewed and current versions must match before the controller can freeze."),
    "FROZEN": ("Freeze the preview", "The event history closes. The demo now builds its synthetic report packet."),
}


def capture():
    """Return immutable event fields along with the unmodified demo envelope."""
    events = []

    def record(event, phase, version, reviewed):
        title, detail = STEPS[event]
        events.append(dict(event=event, phase=phase, version=version,
                           reviewed=reviewed, title=title, detail=detail))

    result = demo(on_event=record)
    return {"events": events, "result": result}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--step", action="store_true", help="press Enter between actions")
    parser.add_argument("--delay", type=float, default=1, help="seconds between actions (0 to 60)")
    args = parser.parse_args(argv)
    if not 0 <= args.delay <= 60:
        parser.error("--delay must be between 0 and 60")
    print("XAU/USD   /   LONDON - NEW YORK   /   SYNTHETIC CONTROLLER   /   NO NETWORK")
    count = 0

    def show(event, phase, version, reviewed):
        nonlocal count
        count += 1
        clock = datetime.now(timezone.utc).strftime("%H:%M:%S")
        title, detail = STEPS[event]
        print(f"\n{clock} UTC   [{count:02}/{len(STEPS)}] {event}   {title}")
        print(f"  {phase} | evidence v{version} | reviewed {reviewed or '-'}")
        print(f"  {detail}", flush=True)
        if event != "FROZEN":
            if args.step:
                input("  Enter to continue > ")
            else:
                time.sleep(args.delay)

    result = demo(on_event=show)
    packet = result["packet"]
    print(f"\n{packet['run_id']}   /   {packet['production_status']}")
    print(f"Preview SHA-256: {result['sha256']}")
    print("No market verdict. No production PDF. No orders.")


if __name__ == "__main__":
    main()
