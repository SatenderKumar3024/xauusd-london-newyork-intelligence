# Architecture and component contracts

[Home](../README.md) · [Evidence](evidence.md) · [Governance](governance.md) · [Reporting](reporting.md)

**Status: proposed architecture.** The source documents specify role-based research in a conversation, not a deployed multi-agent service. Logical repositories A and B refer to evidence within accessible run context, not actual external databases.

## 1. Layered system

~~~mermaid
flowchart TB
    U["User - explicit authorization"] --> C["Control plane: run, scope, date, permissions"]
    C --> I["Input plane: manual / public / read-only connected routes"]
    I --> E["Evidence plane: E01-E20, lineage, manifest, exclusions"]
    E --> A["Analytical plane: T0-T10, nine specialists, ten domains"]
    A --> G["Governance plane: managers, freshness, risk gates"]
    G --> H["Immutable analytical packet"]
    H --> R["Presentation plane: canonical render and delivery audit"]
    G -.->|Affected-task revalidation only| A
    classDef ctrl fill:#fef3c7,stroke:#d97706,color:#451a03
    classDef data fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef process fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef logic fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef output fill:#dcfce7,stroke:#16a34a,color:#14532d
    class C,G ctrl
    class U,I data
    class E process
    class A logic
    class H,R output
~~~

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

~~~mermaid
flowchart TD
    T0["T0 recover run and freeze manifest"] --> T1["T1 acquire authorized data"]
    T1 --> T2["T2 qualify and checkpoint 1"]
    T2 --> T3["T3 sessions, macro and intermarket"]
    T2 --> T4["T4 technical, liquidity and quantitative evidence"]
    T3 --> T5["T5 nine specialists"]
    T4 --> T5
    T5 --> T6["T6 adversarial review"]
    T6 --> T7["T7 agreement and domain dashboard"]
    T7 --> T8["T8 independently qualified scenarios"]
    T8 --> T9["T9 managers, Q2, CRM"]
    T9 --> T10["T10 audit and freeze"]
    T9 -.->|Material change| T3
    T9 -.->|Affected evidence| T4
~~~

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

No deployment exists yet. A future local CLI could expose deterministic configuration and offline validation first; integration and report production remain blocked by the [version reconciliation gate](traceability.md).
