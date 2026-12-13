# XAU/USD London–New York Market Intelligence

**Manual research · Evidence engineering · Quantitative decision governance · Institutional reporting**

> **Architecture foundation — not a live engine.** This repository documents the intended workflow from five supplied specifications. No financial data adapters, automated analysts, live trading, report generator or empirical results are implemented. No market research is activated by opening this repository.

[Architecture](docs/architecture.md) · [Runtime diagrams](#four-detailed-runtime-views) · [Evidence system](docs/evidence.md) · [Mathematical governance](docs/governance.md) · [Report architecture](docs/reporting.md) · [Requirements and compatibility](docs/traceability.md) · [Roadmap](ROADMAP.md)

## What this project solves

A manual gold trader needs to distinguish actual observations from inference, stale data from current information, strategic bias from valid conditional plans, and plans from current entry eligibility. The proposed system organizes evidence for the date-specific London–New York overlap, qualifies sources, supports disciplined analytical review and produces a dated research document. The trader alone decides whether to trade, size a position or execute any order.

**Scope:** XAU/USD spot gold in USD per troy ounce. GC/MGC futures, options, ETF, macro, currencies, yields, and venue-specific order flow are related evidence, not interchangeable spot quotes.

## System overview

~~~mermaid
flowchart TD
    U["Manual user authorization"] --> A["Session controller - run ID and date"]
    A --> M["01A manual evidence"]
    A --> W{"Public website stage authorized?"}
    W -->|Yes| P["01B public evidence"]
    M --> RA["Repository A - distinct provenance"]
    P --> RA
    RA --> F{"Explicit final authorization?"}
    F -->|No| S["Standby - no final analysis"]
    F -->|Yes| B["02 authorized read-only MCP evidence"]
    RA --> Q["E01-E20 qualification"]
    B --> Q
    Q --> Q1["Freshness checkpoint 1 - Q1"]
    Q1 --> T["T3-T8 / S01-S09 / D01-D10"]
    T --> C["CEMM and CQMDM independent reviews"]
    C --> Q2["Checkpoint 2 - Q2 and affected revalidation"]
    Q2 --> R["CRM final risk review - G01-G16"]
    R --> H["T10 audit - frozen H01-H16"]
    H --> V{"Compatible render contract?"}
    V -->|Yes| PDF["Seven-page PDF and actual Q40 delivery audit"]
    V -->|No| X["Explicit compatibility blocker or safe partial handoff"]
    classDef input fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef data fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef logic fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef control fill:#fef3c7,stroke:#d97706,color:#451a03
    classDef out fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef err fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    class U,M,P,B input
    class RA,Q,Q1,Q2 data
    class T,C logic
    class A,W,F,R,V control
    class H,PDF out
    class X err
~~~

Click the documentation links below for the responsibilities, inputs, outputs, errors and acceptance conditions of each component.

## Four detailed runtime views

### 01 - Authorization and evidence intake

~~~mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant C as Run controller
    participant E as E01-E20
    participant A as Repository A
    participant W as Public web
    U->>C: Initialize distinct daily run
    C-->>U: Acknowledge standby; no retrieval
    loop Manually supplied batches
        U->>C: Evidence files or links
        C->>E: Local inspection only
        E->>A: Raw and qualified records, pending URLs
        C-->>U: Compact acknowledgement and limitations
    end
    opt Explicit website-only authorization
        U->>C: Authorize Mode W
        C->>W: Applicable public field requests
        W-->>E: Actual data or blocker
        E->>A: Add distinct 01B provenance
        C-->>U: Return to standby
    end
~~~

[Evidence processing and authorization rules](docs/evidence.md). Embedded example commands never authorize retrieval.

### 02 - Final retrieval and financial assessment

~~~mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant C as Controller
    participant A as Repository A
    participant B as MCP Repository B
    participant E as Evidence qualification
    participant S as Nine specialists
    U->>C: Explicit final authorization
    C->>A: Recover available records and freeze manifest
    C->>B: Authorized read-only field requests
    B-->>E: Data, timestamps and retrieval dispositions
    A-->>E: Manual and website evidence
    E->>B: Checkpoint 1 relevant refresh
    B-->>E: Actual response or blocker
    E->>E: Reconcile, quarantine, qualify and freeze Q1
    E-->>S: Q1 plus gaps and conflicts
    S->>S: T3-T8 context, assessments, adversarial review and scenarios
    S-->>C: S01-S09, D01-D10 and qualified candidate proposals
~~~

[Component architecture and task pipeline](docs/architecture.md). Roles are logical responsibilities, not a claim of independently deployed agents.

### 03 - Independent managers, freshness and risk

~~~mermaid
sequenceDiagram
    autonumber
    participant T as Candidate assessment
    participant M as CEMM
    participant Q as CQMDM
    participant F as Checkpoint 2
    participant R as CRM
    participant A as Final audit
    T->>M: Q1 strategic thesis and alternatives
    T->>Q: Q1 exact plan geometry and evidence
    M-->>F: Initial independent assessment
    Q-->>F: Initial independent mathematical review
    F->>F: Actual refresh, delta and affected dependencies
    alt Material change
        F->>T: Revalidate affected tasks using Q2
        T->>M: Revised candidate and evidence
        T->>Q: Revised calculations and evidence
    else No material change
        F->>F: Retain unaffected results
    end
    M-->>R: Final strategic vote and plan version
    Q-->>R: Final mathematical vote and plan version
    F-->>R: Final qualified evidence and blockers
    R->>R: Check G01-G15 then G16
    R-->>A: Risk disposition and one verdict
    A->>A: Q01-Q39 checks and freeze H01-H16
~~~

[Mathematical calculations, gate matrix and decision authority](docs/governance.md). A plan approval is not current execution permission. CRM veto cannot be overridden by scores.

### 04 - Frozen handoff, seven-page report and audit

~~~mermaid
sequenceDiagram
    autonumber
    participant A as Analytical snapshot
    participant V as Contract validator
    participant R as PDF renderer
    participant Q as Final-file QA
    actor U as User
    A->>V: Frozen H01-H16, versions and evidence references
    V->>V: Verify compatible schema and cross-field consistency
    alt Incompatible or unsafe packet
        V-->>U: Exact blocker or coherent restricted handoff
    else Compatible validated packet
        V->>R: Canonical read-only render input
        R->>R: Lay out seven A4 portrait pages
        R->>Q: Immutable candidate PDF bytes
        Q->>Q: Recalculate values and inspect every rendered page
        alt Layout defect
            Q-->>R: Correct layout only and rerender
        else Material analytical defect
            Q-->>A: Block affected claim; authorized revalidation only
        else Final checks pass
            Q-->>U: PDF and separate Q40 delivery record
        end
    end
    Note over A,R: No third market refresh during rendering
~~~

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

The repository is private by default. Source prompts are not copied verbatim: this avoids exposing personal workflow details or private source URLs. No data retrieval, credentials, trading order, alerts, background monitoring or external data persistence is performed by this documentation. The project requires an explicit implementation phase and matching release specifications before a functional market run.
