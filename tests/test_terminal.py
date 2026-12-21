"""Keep the standalone walkthrough synchronized with the actual Python examples."""

import json
from pathlib import Path
import re
import unittest

from ln_intelligence.demo import demo
from ln_intelligence.governance import GATES, Gate, RiskReview, Vote, classify
from ln_intelligence.terminal import capture

HTML = Path(__file__).resolve().parents[1] / "docs/demo/terminal.html"
DATA = re.compile(r'(<script id="data" type="application/json">)(.*?)(</script>)', re.S)


def scenario(name, reason, blocked=None, direction="LONG"):
    identity = ("fixture", "1", "Q2")
    expired, veto = blocked == "G13", blocked == "G16"
    state = "FAIL" if expired or veto else "PENDING"
    gates = {}
    for key in GATES:
        current = state if blocked and key in {blocked, "G16"} else "PASS"
        gates[key] = Gate("PASS", current, "Synthetic assertion")
    votes = tuple(Vote(role, *identity, direction, direction)
                  for role in ("CEMM", "CQMDM"))
    risk = RiskReview(*identity, blocked is None, veto, reason)
    verdict = classify(candidate=identity[0], version="1", evidence_version="Q2",
                       direction=direction, grade="B", gates=gates, votes=votes,
                       risk=risk, trigger=blocked != "G05", time_eligible=not expired,
                       defensible=True, resolvable=blocked == "G05", expired=expired)
    return dict(name=name, reason=reason, verdict=verdict,
                rows=[[key, gate.plan, gate.current] for key, gate in gates.items()])


def payload():
    return dict(**capture(), cases=[
        scenario("Pending trigger", "G05 is pending. A wick alone cannot satisfy this fixture’s close rule. CRM approval stays pending.", "G05"),
        scenario("Expired", "G13 fails because the candidate expired. No replacement is tested.", "G13"),
        scenario("Risk veto", "Even matching manager votes cannot override the independent G16 veto.", "G16"),
        scenario("Long example", "This fixture supplies matching long votes and all required approvals."),
        scenario("Short example", "A separate short fixture supplies matching short votes and all required approvals.", direction="SHORT"),
    ])


class TerminalTests(unittest.TestCase):
    def test_trace(self):
        trace = capture()
        self.assertEqual(trace["result"], demo())
        events = trace["events"]
        self.assertEqual([e["event"] for e in events], demo()["packet"]["events"])
        self.assertEqual([e["reviewed"] for e in events[-4:]], [1, None, 1, 1])

    def test_browser_fixture(self):
        html = HTML.read_text(encoding="utf-8")
        data = json.loads(DATA.search(html)[2])
        self.assertEqual(data, payload())
        self.assertEqual([item["verdict"] for item in data["cases"]],
                         ["WAIT FOR CONFIRMATION", "NO TRADE", "NO TRADE", "LONG", "SHORT"])
        self.assertNotRegex(html, r'https?://|\bfetch\(|XMLHttpRequest|WebSocket')


if __name__ == "__main__":
    # Explicit maintainer command. Test discovery never writes to the repository.
    source = HTML.read_text(encoding="utf-8")
    encoded = json.dumps(payload(), ensure_ascii=False, indent=2).replace("<", "\\u003c")
    HTML.write_text(DATA.sub(lambda m: m[1] + encoded + m[3], source), encoding="utf-8")
