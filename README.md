# XAU/USD · London–New York research terminal

**Would you count a price touch as a breakout?** Watch this five-step example. It plays here automatically in browsers that support animation. All prices are fictional.

![Gold reached 2,402 but closed at 2,399.50. The example requires a close above 2,400, so the decision is WAIT.](docs/assets/terminal-guide.svg)

**Why wait?** The thin line shows how high gold traded. The green body shows where it closed. The example requires a close above 2,400.00. It closed $0.50 short. Even if every analyst favored a rise, the price check would still be pending.

### Try it here

The rule requires a completed 15-minute candle to close **above 2,400.00**. Keep the same high of 2,402.00. Select a closing price to reveal the result.

<details>
<summary><b>Close at 2,399.50</b> · Does the wick count?</summary>

**Wait.** The candle traded above the line but finished $0.50 below it. The high alone cannot confirm this setup.

</details>

<details>
<summary><b>Close at 2,400.00</b> · Is touching the line enough?</summary>

**Wait.** Equal to the threshold is different from strictly above it. This setup still needs a higher close.

</details>

<details>
<summary><b>Close at 2,400.50</b> · Is the entry approved?</summary>

**Only the close test passes.** The price finished $0.50 above the line. A required retest, timing, costs and risk approval still need checking.

</details>

### Explore the browser terminal

**[Get the interactive walkthrough](https://github.com/SatenderKumar3024/xauusd-london-newyork-intelligence/raw/refs/heads/main/docs/demo/terminal.html)** · [Read the architecture](docs/architecture.md) · [See the code](docs/demo/terminal.html)

Save the linked HTML file and open it in your browser. The five-step tour starts automatically unless you prefer reduced motion. Choose **Try a different close** to test 2,399.50, 2,400.00 and 2,400.50. Only the last passes this particular price rule. Other checks still apply.

## How the research works

| Stage | What happens |
|---|---|
| 1 · Collect | Keep the source, timestamp and price with each observation. Public research requires permission. |
| 2 · Check | Compare the evidence and set aside stale or conflicting records. |
| 3 · Analyze | Nine specialist roles examine the setup and competing explanations. |
| 4 · Recheck | Review the evidence again. Revisit affected conclusions before the risk decision. |
| 5 · Report | Preserve one dated result. The local preview produces a synthetic JSON packet and an HTML report. |

The walkthrough explains the design. The **Technical replay** tab shows what the Python preview actually did. Its synthetic run has no analyst votes or market verdict. **Test the rules** uses separate examples for the 16 checks. The city clocks show current time. No quotes, orders or market monitoring are active.

[Evidence](docs/evidence.md) · [Decision rules](docs/governance.md) · [Report design](docs/reporting.md) · [Compatibility limits](docs/traceability.md) · [Roadmap](ROADMAP.md)

## Run the technical replay

For **live local controller events**, run the following from a checkout after the [offline setup](#run-the-offline-research-preview). Press Enter to advance or omit `--step` for automatic pacing. The terminal prints actual transition times in UTC. It does not stream market data.

~~~bash
python -m ln_intelligence.terminal --step
~~~

## Featured portfolio project — Project 06

[![Gold AI Desk: offline gold research dashboard](project-06-ai-gold-dashboard/assets/dashboard-preview.svg)](project-06-ai-gold-dashboard/README.md)

**[Project 06 — Gold AI Desk | How to Trade Easily with AI](project-06-ai-gold-dashboard/README.md)**

A separate educational dashboard for exploring XAU/USD candles, hypothetical risk calculations, manual evidence checks and AI review prompts. Uses fictional examples or local CSV data; no live feed or broker execution. [Five-step visual workflow](project-06-ai-gold-dashboard/assets/research-workflow.svg) · [Project files](project-06-ai-gold-dashboard/PROJECT_INDEX.md).

The London–New York system described below remains a separate research architecture and offline Python preview. Project 06 is not a replacement for its production contract.

## Run the offline research preview

![Offline preview CI](https://github.com/SatenderKumar3024/xauusd-london-newyork-intelligence/actions/workflows/ci.yml/badge.svg)

The Python package implements an isolated preview contract, **OFFLINE-PREVIEW/1**, rather than inventing the missing LN-H/1.1 schema. It requires Python 3.11 or later and has no third-party runtime dependencies.

~~~bash
python -m venv .venv
# Activate the environment for your shell
python -m pip install -e .
python -m unittest discover -s tests -v
python -m ln_intelligence.demo --output output/demo.json --html output/demo.html
~~~

Open the generated HTML locally. JSON contains the deterministic event history, earlier-Master reference overlap, illustrative evidence coverage and geometry, and snapshot hash. No live quotes, directional market verdict or production PDF is generated. [Implementation guide](docs/offline-preview.md) · [Test and artifact runs](https://github.com/SatenderKumar3024/xauusd-london-newyork-intelligence/actions/workflows/ci.yml)

| Executable component | Source |
|---|---|
| Authorization and two-stage review barrier | [controller.py](src/ln_intelligence/controller.py) |
| Reference timezone/session calculations | [sessions.py](src/ln_intelligence/sessions.py) |
| Local evidence register and coverage | [evidence.py](src/ln_intelligence/evidence.py) |
| Decimal geometry, alignment and supplied risk-review checks | [governance.py](src/ln_intelligence/governance.py) |
| Preview hash and incompatible-schema rejection | [snapshot.py](src/ln_intelligence/snapshot.py) |
| Reproducible synthetic run and report | [demo.py](src/ln_intelligence/demo.py), [report.py](src/ln_intelligence/report.py) |
| Core and visual regression tests | [tests/](tests/) |

## Visual evidence-flow demonstration

[![Illustrative evidence packet moving through the proposed workflow](docs/assets/evidence-motion.svg)](docs/demo/evidence-flow.html)

[Open the interactive demo source](docs/demo/evidence-flow.html) · [Original diagram definitions](docs/diagram-source.md)

**Demo only.** Download `docs/demo/evidence-flow.html` using GitHub's download control and open it in a local browser for Play, Pause, Next and Reset controls. No network requests or market data are used. The interactive demonstration stops at the current module-compatibility blocker; report rendering is shown only as a conditional future stage. The SVG loop is conceptual; animation depends on the image viewer. All eleven architecture views below and in the documentation are standalone clickable SVGs, avoiding reliance on GitHub's Mermaid renderer.

## What this project solves

A manual gold trader needs to distinguish actual observations from inference, stale data from current information, strategic bias from valid conditional plans, and plans from current entry eligibility. The proposed system organizes evidence for the date-specific London–New York overlap, qualifies sources, supports disciplined analytical review and produces a dated research document. The trader alone decides whether to trade, size a position or execute any order.

**Scope:** XAU/USD spot gold in USD per troy ounce. GC/MGC futures, options, ETF, macro, currencies, yields, and venue-specific order flow are related evidence, not interchangeable spot quotes.

## System overview

[![Proposed end-to-end research architecture](docs/assets/system-overview.svg)](docs/assets/system-overview.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](docs/diagram-source.md).</sub>

Click the documentation links below for the responsibilities, inputs, outputs, errors and acceptance conditions of each component.

## Four detailed runtime views

### 01 - Authorization and evidence intake

[![Authorization and evidence intake sequence](docs/assets/sequence-01-intake.svg)](docs/assets/sequence-01-intake.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](docs/diagram-source.md).</sub>

[Evidence processing and authorization rules](docs/evidence.md). Embedded example commands never authorize retrieval.

### 02 - Final retrieval and financial assessment

[![Final retrieval and specialist assessment sequence](docs/assets/sequence-02-research.svg)](docs/assets/sequence-02-research.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](docs/diagram-source.md).</sub>

[Component architecture and task pipeline](docs/architecture.md). Roles are logical responsibilities, not a claim of independently deployed agents.

### 03 - Independent managers, freshness and risk

[![Managers and Q2 risk review sequence](docs/assets/sequence-03-governance.svg)](docs/assets/sequence-03-governance.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](docs/diagram-source.md).</sub>

[Mathematical calculations, gate matrix and decision authority](docs/governance.md). A plan approval is not current execution permission. CRM veto cannot be overridden by scores.

### 04 - Frozen handoff, seven-page report and audit

[![Frozen handoff and report audit sequence](docs/assets/sequence-04-report.svg)](docs/assets/sequence-04-report.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](docs/diagram-source.md).</sub>

[Report page map, immutable handoff and version conflict](docs/reporting.md). No fake PDF or fabricated chart data.

## Mathematical foundations

These formulas are design contracts from the earlier analytical module, not calculated market signals. See [governance](docs/governance.md) for applicability and the release compatibility gate.

- Reference session overlap: intersect timezone-aware UTC intervals; if the end is not after the start, no overlap.
- Evidence coverage: qualified applicable required fields divided by all applicable required fields. W20 is a gap queue, not a retrieval field.
- Specialist alignment and domain alignment: separate signed weighted sums over assessed records; unavailable is excluded, not neutral. Zero assessed weight means UNASSESSABLE.
- Plan geometry: maximum entry zone width USD 5.00/oz; lower, preferred and upper entries checked; exactly two targets; risk and reward computed using exact decimal arithmetic.
- Current eligibility: all applicable current gates pass, final same-version manager agreement, actual trigger/time eligibility and independent CRM approval. A positive score cannot substitute for any gate.

## Repository navigation

| Area | Document | Status |
|---|---|---|
| System architecture and component boundaries | [architecture.md](docs/architecture.md) | Design |
| Authorization, evidence lineage, source manifest | [evidence.md](docs/evidence.md) | Design |
| Analyst roles, math and decision governance | [governance.md](docs/governance.md) | Design |
| Session timing, PDF handoff and output | [reporting.md](docs/reporting.md) | Design |
| Source versions and acceptance traceability | [traceability.md](docs/traceability.md) | Design / compatibility blocked |
| Security, no-trade-automation rules | [AGENTS.md](AGENTS.md) | Repository policy |
| Implementation milestones | [ROADMAP.md](ROADMAP.md) | Planned |

## Development status and critical compatibility issue

The supplied initialization module is Master Prompt 01 V3.1; website and analytical modules are earlier Master Prompts 02 and 03 V1.0; the supplied controller references Prompt 04 V2.0. The supplied renderer is instead LN-04 V1.2 P2, requiring matching LN-01/02/03 and LN-05 P2, with LN-06 optional. The earlier logical H01-H16 handoff is not evidence of compatibility with the later typed LN-H/1.1 interface. No silent schema alias, new decision rule, or claim of release readiness is allowed.

Source prompts are not copied verbatim: this avoids exposing personal workflow details or private source URLs. No external data retrieval, credentials, trading order, alerts or background monitoring is performed by the preview. The missing matching specifications, actual adapter implementations and production validation are still required before a functional market run. See [ROADMAP.md](ROADMAP.md) and [CHANGELOG.md](CHANGELOG.md).
