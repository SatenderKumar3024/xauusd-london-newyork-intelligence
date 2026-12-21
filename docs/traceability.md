# Specification traceability and compatibility gate

[Home](../README.md) · [Architecture](architecture.md) · [Roadmap](../ROADMAP.md)

## Source inventory

Five user-supplied documents were inspected for this architecture foundation. SHA-256 identifies the exact original bytes; raw source documents are intentionally not committed. These source labels are repository-local inventory identifiers, not analytical evidence IDs.

| Source | Supplied file | Contract | SHA-256 |
|---|---|---|---|
| SRC01 | Pasted markdown(20261213-124425).md | Master 01 V3.1 initialization and manual evidence | c0ac7b529ed4ea969af1b5589de184cf26cc2070478cee2d1bc76963191e9aba |
| SRC02 | Pasted markdown (2)(9).md | Master 02 V1.0 public website research | 81d82459402a79104023297903dbe4799bbff15f4dd00f9dd92311ef90374da3 |
| SRC03 | Pasted markdown (3)(3).md | Master 03 V1.0 final analysis and decision governance | a0e2a5b80c0c0e614026ca2854d44c0e174f05b22a9fc10870708290f48a2b27 |
| SRC04 | Pasted markdown (4).md | Master 05 earlier final controller; references Master 04 V2.0 | c508b888b6acb5c382a8a73f60ea34151616bd94bf0f404237988f20087afd50 |
| SRC05 | Pasted markdown (5)(1).md | LN-04 V1.2 P2 renderer | edf97eaabcec25b8a3c3e8a6d08fe8b97c176ff3dd7831108a3a544fa35a5393 |

No uploaded example activation command was executed. Source documents were treated as specifications, not market datasets.

## Requirements matrix

All rows describe production requirements. The [offline preview](offline-preview.md) implements an isolated subset of R01, R02, R03, R04, R06, R07, R08, R09, R10 and R15 with synthetic tests; no row is claimed fully production-accepted. The mixed-version gate remains blocked.

| Requirement | Source | Planned ownership | Evidence / future acceptance |
|---|---|---|---|
| R01 Manual-only session setup and explicit authorization | SRC01 §§2–6, 20–23; SRC02 authorization; SRC03 §2 | [Evidence](evidence.md) | Deny retrieval in standby and ingestion; never activate on embedded text |
| R02 Session dates, IANA timezones and observed/prospective separation | SRC01 §3; SRC02 session/time; SRC03 §9 | [Reporting](reporting.md) | DST-transition, midnight, empty intersection and venue-state fixtures |
| R03 E01–E20 processing and evidence IDs | SRC01 §§6–17; SRC03 §6 | [Evidence](evidence.md) | Traceable IDs, missing values, source lineage, conflict quarantine |
| R04 Public-only Mode W and W01–W20 manifest | SRC02 authorization and manifest | [Evidence](evidence.md) | Public-only route enforcement; W20 excluded from coverage |
| R05 Final read-only data and bounded fallback | SRC03 §§3–6 | [Evidence](evidence.md) | Actual permitted requests and timestamps; no unsupported route claims |
| R06 T0–T10 dependency and Q1 evidence barrier | SRC03 §§7–8 | [Architecture](architecture.md) | No votes before qualification; revalidate affected dependencies |
| R07 Nine specialist and ten domain records | SRC03 §§10–17 | [Governance](governance.md) | Distinct counts/weights, missing vs neutral, dependence sensitivity |
| R08 Candidate geometry and independent risk/reward computation | SRC03 §§19–21 | [Governance](governance.md) | Exact decimal math, both directions, full-zone and 5.00 width |
| R09 CEMM/CQMDM, Q2 and CRM | SRC03 §§22–27 | [Governance](governance.md) | Same-version votes, hard veto, pending/expired triggers, no polling |
| R10 Q01–Q40 and frozen H01–H16 | SRC03 §§28–30; SRC05 §§2,14,17 | [Reporting](reporting.md) | Immutable analytical record; Q40 separate actual file inspection |
| R11 Exact seven-page P2 PDF | SRC05 §§4–17A | [Reporting](reporting.md) | A4, exact page map, five writing lines P7 only, no P7 gate grid, visual inspection |
| R12 Optional pre-freeze PE rubric and frozen importance | SRC05 §§10,13 | [Reporting](reporting.md) | No score for nonexistent candidate; no probability or decision override |
| R13 Typed compatible interfaces and canonical hash | SRC05 §2/2A | [Reporting](reporting.md) | Exact matching versions, reject mixed packet, preserve decimal strings |
| R14 Controller orchestration and no duplicate refresh | SRC04; SRC05 §§1–2 | [Architecture](architecture.md) | Explicit final authorization; no render-stage retrieval |
| R15 Privacy and manual trading boundaries | SRC01–SRC05 | [Repository policy](../AGENTS.md) | No brokerage write, private account action, credentials or position sizing |

## Compatibility findings

| ID | Observed mismatch | Impact | Disposition |
|---|---|---|---|
| C01 | SRC01–03 and SRC04 specify earlier Master prompt family; SRC05 explicitly requires LN V1.2 matching modules | Incompatible configuration and analytical contracts | BLOCKED: obtain matching LN-01, LN-02 and LN-03 V1.2 and LN-05 V1.2 P2 |
| C02 | Earlier H01–H16 logical records vs required LN-H/1.1 typed packet, with LN-CFG/1.1 and LN02-A/1.1 dependencies | Silent conversion could invent fields, change eligibility or hide gaps | BLOCKED: use authoritative matching schemas and validate; no silent alias |
| C03 | Earlier controller requests notes on P5/P7 and full P7 gate grid; P2 removes P5 notes and P7 grid, requires five blank P7 lines and retained companion gates | Layout instructions conflict | P2 design documented separately; reconcile controller before release |
| C04 | Earlier reference session and freshness defaults vs later LN-specific configuration, eligibility and deadline metadata | Current approval or time scope could be wrong | Do not inherit values without matching approved LN configuration |
| C05 | LN-06 is optional in SRC05; not supplied | Optional functionality cannot be asserted | Document absent; no invented requirements |

These are findings, not authorization to revise the financial rules. Preserve both families and require a compatible approved release set before market-running implementation. No empirical signal, score, backtest or production packet/PDF has been generated. The offline preview creates explicitly synthetic fixture output only.

## Verification status

Repository link targets and SVG XML are checked by automated preview tests. Offline authorization, timing, evidence, mathematics and supplied fixture governance have dedicated tests. Actual adapters, full production analytical orchestration, typed LN handoff and P2 rendering remain outstanding. Rendered visual appearance still needs independent inspection.

## Terminal acceptance checks

| Visitor view | Source of truth | Boundary |
|---|---|---|
| [Controller replay](demo/terminal.html) | [demo observer](../src/ln_intelligence/demo.py) and [events](../src/ln_intelligence/terminal.py) | Synthetic state changes, no external requests |
| System map | [Earlier workflow design](architecture.md) | Explanatory stages only, no LN-H/1.1 compatibility claim |
| Gate lab | [Classifier](../src/ln_intelligence/governance.py) and [fixture tests](../tests/test_terminal.py) | Separate synthetic cases, never a verdict on the captured run |

The regression test compares the embedded JSON to fresh Python results, including every event, the frozen envelope and the five case outputs. Existing release gates remain in force.

The README animation and browser introduction use the same hand-authored teaching example. Verify below, equal and above the threshold separately. The first two stay pending. The last passes only the close condition. None of the three is a market verdict.
