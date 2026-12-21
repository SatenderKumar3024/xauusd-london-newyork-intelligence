# Architecture and component contracts

[Home](../README.md) · [Evidence](evidence.md) · [Governance](governance.md) · [Reporting](reporting.md)

**Status: production architecture proposed.** An isolated executable subset is described in the [offline preview guide](offline-preview.md). The source documents specify role-based research in a conversation, not a deployed multi-agent service. Logical repositories A and B refer to evidence within accessible run context, not actual external databases.

## 1. Layered system

[![Layered component architecture](assets/layered-architecture.svg)](assets/layered-architecture.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](diagram-source.md).</sub>

## 2. Component responsibility matrix

Proposed module boundaries below are responsibilities, not existing source-code paths.

| Component | Input | Output | Failure policy |
|---|---|---|---|
| Run controller | Explicit user request, target date, module versions | Run identity, active mode, scoped permissions | Missing authorization: no retrieval or analysis |
| Evidence intake | Supplied files and text | Stable batch/source/evidence IDs, pending URL queue | Record inaccessible files; no invented extraction |
| Public retrieval | Mode W permission, applicable field manifest | Repository A / 01B observations and dispositions | Bounded fallback; no connected or paid route in W |
| Connected retrieval | Mode C permission, actual entitlements, required fields | Repository B / 02 observations | Unsupported, denied and not attempted remain distinct |
| Evidence qualification | A+B, actual timestamps and source lineage | Qualified Q1, conflicts, exclusions, gaps | Quarantine conflicting current-purpose fields |
| Session engine | Dated IANA timezone windows | Reference intervals, UTC overlaps, observed/prospective state | Unknown date or actual venue status restricts claims |
| Analytical tasks | Qualified evidence and documented methodology | S01–S09, D01–D10, competing hypotheses | Missing cannot become neutral or a fabricated vote |
| Candidate planner | Evidence-supported structure and objective rules | Zero to two independently qualified scenarios | Invalid geometry or C/D grades remain qualitative |
| CEMM / CQMDM | Same-version candidate and evidence | Separate strategic and mathematical recommendations | Disagreement retained; bounded reanalysis |
| Q2 revalidation | Fresh actual observations and dependencies | Revised evidence, changed tasks and votes | Cannot remain fresh: restrict current eligibility |
| CRM | Revised decisions, gates and actual conditions | Independent plan/current risk disposition | Hard veto takes precedence |
| Snapshot and audit | Final decisions and traceable evidence | Frozen H01–H16 and audit states | Block or restrict failed assertions |
| Renderer | Compatible validated frozen packet | Seven-page A4 report and delivery record | No changed decisions or market refresh; block invalid packet |

## 3. T0–T10 dependency graph

[![T0–T10 dependency graph](assets/task-dependencies.svg)](assets/task-dependencies.svg)

<sub>Click the diagram for its full-size view. [Editable diagram definitions](diagram-source.md).</sub>

T3 and T4 may run in parallel only when actual tools support it. Otherwise execute sequentially. Q1 is the evidence barrier before votes. At Q2, version changed evidence and recompute downstream dependencies only. Do not claim background execution, actual parallelism or independent human specialists without evidence.

## 4. Five engineering review perspectives

| Perspective | Primary design test |
|---|---|
| Systems architecture | Explicit state transitions and trust boundaries |
| Data engineering | Provenance, timestamps, units, missing values and deduplication |
| Quantitative research | Reproducible calculations, scope-appropriate evidence, no false probability |
| Risk and security | Deny by default, read-only permissions, hard veto and no orders |
| Presentation and QA | Frozen values, compatible schema and verified rendered pages |

These are design review lenses, not actual agents.

## 5. Operational boundary and failure scenarios

- No direct broker write, account access, position sizing, watchlist edits, alerts, scheduled polling or live execution.
- Initial or manual-only mode never starts public or connected retrieval based on attachment content.
- Public route fails: record precise blocker, bounded lawful fallback, and preserve manual evidence.
- Final route returns different instrument or stale data: restrict comparison and current-purpose use.
- Q2 changes trigger or price: revalidate affected scenarios, votes and gates; do not keep polling.
- Final packet is incompatible: do not transform legacy fields into a typed release silently. Stop unsafe presentation.
- Renderer finds a layout error: correct layout; analytical inconsistency requires authorized revalidation and a new snapshot.

No production deployment exists. The [offline CLI preview](offline-preview.md) exposes local deterministic primitives; integration and production report generation remain blocked by the [version reconciliation gate](traceability.md).

## Terminal data flow

[Browser walkthrough](demo/terminal.html) · [Live CLI](../src/ln_intelligence/terminal.py) · [Fixture checks](../tests/test_terminal.py)

The offline demo calls an optional observer after each successful controller action. It receives only the event name, phase, evidence version and reviewed version. The CLI prints each transition as it occurs. Playback delay and UTC display time are separate from the fixed fixture timestamps. The observer never writes into the packet.

The browser replays a checked-in capture of that sequence. Only the city clocks use the visitor’s clock. The map describes intended responsibilities. The gate examples independently exercise the Python classifier on supplied synthetic assertions. No browser action grants permissions, requests data or calls a broker.

The production sequence remains conditional. A changed input at Q2 requires revalidation of affected analysis before risk review. The controller demonstrates the version barrier, but does not perform market retrieval, analyst assessments or production rendering.

The opening tour follows one hypothetical candle. A comparison in integer cents tests only whether the closing price exceeds 2,400.00. Neither the example nor its controls write into the controller, votes, risk checks or frozen packet. The replay and gate tabs remain separate.
