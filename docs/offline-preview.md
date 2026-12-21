# Executable offline preview

[Home](../README.md) · [Roadmap](../ROADMAP.md) · [Source compatibility](traceability.md)

## Scope

OFFLINE-PREVIEW/1 is a deliberately separate engineering fixture contract. It implements a subset of the earlier Master 01–03 requirements without asserting that they are compatible with LN V1.2. It has no external adapters and cannot execute a financial research run.

| File | Input | Result |
|---|---|---|
| [Controller](../src/ln_intelligence/controller.py) | Trusted host actions and locally supplied channel | Explicit state and evidence versions |
| [Session timing](../src/ln_intelligence/sessions.py) | New York cycle date | Earlier reference intervals and overlap in UTC, IST and New York |
| [Evidence register](../src/ln_intelligence/evidence.py) | Typed local numeric observations and provenance | Qualified observations, same-key conflict exclusion and family coverage |
| [Governance](../src/ln_intelligence/governance.py) | Supplied fixture votes, decimal prices, gate assertions and risk review | Recomputed arithmetic and fixture classifications |
| [Snapshot](../src/ln_intelligence/snapshot.py) | Preview JSON packet | Strict serialization, digest, tamper verification |
| [Report](../src/ln_intelligence/report.py) | Verified synthetic preview packet | Offline HTML with actual fixture output |

## Usage

~~~bash
python -m pip install -e .
python -m unittest discover -s tests -v
python -m ln_intelligence.demo --output output/demo.json --html output/demo.html
~~~

The example freezes a deterministic local event sequence and calculates a winter reference overlap for 2026-01-15. The prices 98–106 are invented to make arithmetic inspectable. Specialist votes are unavailable, not neutral or fabricated; market_verdict is null. Q40 remains PENDING_RENDER. The HTML is generated from the same integrity-checked packet and does not run scripts or contact a service.

## Explicit preview choices and limits

- Authorization methods model a trusted host's explicit action; they are not a parser for activation phrases or an actual user-authentication boundary. All external requests are refused.
- Evidence coverage counts unique W01–W19 families, not the production per-field manifest. Comparable conflicts use identical field/instrument/unit/quote kind/observation timestamp. Numeric evidence labels and upstream identity are caller assertions; source truth, source independence, contract mappings and material conflicts need separate validation. Derived inputs must be present and eligible.
- Decimal input is restricted to finite strings with magnitude at most 10^12 and at most 12 fractional digits, a local engineering limit. Risk/reward is gross-only; recurring ratios have finite decimal precision. No personal position sizing.
- Gate and manager records are supplied test assertions, not financial findings. The prototype refuses inconsistent G16 passage, mismatched final review identities and unresolved conditions; any explicit failed gate is conservatively non-directional. The full production rule engine must implement the authoritative matching contracts.
- The reference session convention is the older Master family, not broker hours or an assumption about LN V1.2. No venue status is inferred.
- The snapshot hash is OFFLINE-PREVIEW-CANON/1 over the entire preview object. It is neither LN04-CANON/1 nor a PDF byte hash. The production-render entry point always refuses.
- The static HTML report is not the seven-page P2 report and does not satisfy Q40. The animation remains a conceptual workflow demo.

## Verification

The [unit tests](../tests/) cover authorization, state changes, summer/winter and staggered DST, evidence chronology, conflicts and freshness, weighted math, long/short geometry, gates, same-version manager and risk records, snapshot integrity and report generation. Documentation tests parse SVG XML and verify relative link targets. [CI runs and artifacts](https://github.com/SatenderKumar3024/xauusd-london-newyork-intelligence/actions/workflows/ci.yml) provide actual execution evidence. Preview tests do not validate production requirements.

## Using the terminal

After installation, run `python -m ln_intelligence.terminal --step` for manual pacing, or use `--delay 0.5` to print each local event half a second apart. No market requests are issued. The recorded [HTML walkthrough](demo/terminal.html) can be downloaded and opened offline. Browser steps are controller events, distinct from T0–T10 in the design tab.

After intentionally changing a fixture, run `python tests/test_terminal.py` from the installed checkout to rebuild the embedded examples, review the diff, then run `python -m unittest discover -s tests -v`. Unit test discovery never regenerates the examples.

The browser opens a five-step example at nine seconds per step. Pause, select a step or switch tabs to stop automatic progress. With reduced motion, start manually. The README illustration loops in supported viewers. Select Technical replay for the recorded events, or Test the rules for the classifier examples.
