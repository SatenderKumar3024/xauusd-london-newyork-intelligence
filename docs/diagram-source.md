# Diagram source archive

[Home](../README.md)

Original Mermaid definitions retained for maintenance. These are deliberately plain-text fenced blocks, not GitHub Mermaid render blocks. The linked SVG graphics in the documents require no Mermaid parser. All diagrams describe proposed architecture, not live data or deployed services.

## System overview

Asset: [system-overview.svg](assets/system-overview.svg) · Original: [README.md](../README.md)

~~~text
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

## 01 · Authorization and evidence intake

Asset: [sequence-01-intake.svg](assets/sequence-01-intake.svg) · Original: [README.md](../README.md)

~~~text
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

## 02 · Final retrieval and assessment

Asset: [sequence-02-research.svg](assets/sequence-02-research.svg) · Original: [README.md](../README.md)

~~~text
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

## 03 · Managers, freshness and risk

Asset: [sequence-03-governance.svg](assets/sequence-03-governance.svg) · Original: [README.md](../README.md)

~~~text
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

## 04 · Frozen handoff and report

Asset: [sequence-04-report.svg](assets/sequence-04-report.svg) · Original: [README.md](../README.md)

~~~text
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

## Layered system architecture

Asset: [layered-architecture.svg](assets/layered-architecture.svg) · Original: [docs/architecture.md](architecture.md)

~~~text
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

## T0–T10 task dependencies

Asset: [task-dependencies.svg](assets/task-dependencies.svg) · Original: [docs/architecture.md](architecture.md)

~~~text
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

## Authorization state machine

Asset: [authorization-states.svg](assets/authorization-states.svg) · Original: [docs/evidence.md](evidence.md)

~~~text
stateDiagram-v2
    [*] --> Standby: initialize run
    Standby --> Ingestion: manual evidence
    Ingestion --> Standby: record batch and acknowledge
    Standby --> PublicWeb: explicit website-only authorization
    PublicWeb --> Standby: preserve A and stop
    Standby --> FinalResearch: explicit final authorization
    FinalResearch --> Frozen: Q1 / Q2 and final audit
    FinalResearch --> Blocked: unsafe or incomplete critical contract
    Frozen --> Rendering: compatible report contract and authorization
    Frozen --> Blocked: incompatible report contract
    Rendering --> Delivered: actual final-file audit
    Rendering --> Blocked: unresolved material defect
    Delivered --> [*]
    Blocked --> [*]
~~~

## Evidence lineage and qualification

Asset: [evidence-lineage.svg](assets/evidence-lineage.svg) · Original: [docs/evidence.md](evidence.md)

~~~text
flowchart LR
    A["01A user evidence"] --> RA["Repository A"]
    W["01B public website evidence"] --> RA
    B["02 authorized read-only MCP"] --> RB["Repository B"]
    RA --> E["Qualification and reconciliation"]
    RB --> E
    E --> Q["Qualified current / historical"]
    E --> P["Pending / quarantined / excluded"]
    Q --> H["Q1 then versioned Q2"]
    P --> G["Gap and conflict queue"]
    G -.->|Bounded authorized fallback| E
~~~

## Decision governance

Asset: [decision-governance.svg](assets/decision-governance.svg) · Original: [docs/governance.md](governance.md)

~~~text
flowchart TD
    E["Qualified Q1 evidence"] --> S["S01-S09 and D01-D10"]
    S --> P["Competing independently qualified plans"]
    P --> M["CEMM strategic review"]
    P --> Q["CQMDM independent mathematical review"]
    M --> F["Freshness checkpoint 2"]
    Q --> F
    F --> X{"Material changes?"}
    X -->|Yes| D["Version Q2 and revalidate affected tasks and votes"]
    X -->|No| R["CRM independent final risk review"]
    D --> R
    R --> V{"Mandatory current gates and same-version votes"}
    V -->|Pass| L["Directional research classification if all conditions met"]
    V -->|Resolvable pending| W["WAIT FOR CONFIRMATION"]
    V -->|Hard failure or veto| N["NO TRADE for affected candidate"]
    L --> H["Frozen analytical decision"]
    W --> H
    N --> H
    classDef control fill:#fef3c7,stroke:#d97706,color:#451a03
    classDef result fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef err fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    class F,X,R,V control
    class L,H result
    class N err
~~~

## Seven-page report architecture

Asset: [report-pages.svg](assets/report-pages.svg) · Original: [docs/reporting.md](reporting.md)

~~~text
flowchart TB
    F["Compatible frozen LN-H/1.1"] --> C["LN04-CANON/1 read-only canonical input"]
    C --> P1["P1 Navy and Gold - title"]
    C --> P2["P2 Night Desk - analyst review"]
    C --> P3["P3 Night Desk - bias and timeframes"]
    C --> P4["P4 Institutional Light - macro, calendar, session OHLC table"]
    C --> P5["P5 Clean Analytic White - liquidity and evidence"]
    C --> P6["P6 Institutional Light - price map and order flow"]
    C --> P7["P7 Clean Analytic White - M5 execution and final verdict"]
    P1 --> Q["Seven A4 pages - final-file QA"]
    P2 --> Q
    P3 --> Q
    P4 --> Q
    P5 --> Q
    P6 --> Q
    P7 --> Q
    Q --> D["Separate Q40 delivery record and PDF byte hash"]
    classDef navy fill:#0b1426,stroke:#d4a72c,color:#fff
    classDef night fill:#172033,stroke:#64748b,color:#fff
    classDef light fill:#e2e8f0,stroke:#64748b,color:#172554
    classDef clean fill:#fff,stroke:#c9a227,color:#111827
    class P1 navy
    class P2,P3 night
    class P4,P6 light
    class P5,P7 clean
~~~
