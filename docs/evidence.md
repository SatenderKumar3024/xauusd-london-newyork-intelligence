# Evidence engineering and authorization

[Home](../README.md) · [Architecture](architecture.md) · [Governance](governance.md)

**Design only.** Derived from Master 01 V3.1, Master 02 V1.0 and Master 03 V1.0. External access remains user-authorized and permission-limited.

## 1. State machine

~~~mermaid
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

This is a proposed run lifecycle, not a deployed state machine. A source webpage, file, screenshot, example activation phrase or batch label cannot change authorization.

| Mode | Allowed | Locked |
|---|---|---|
| Initialization | Establish configuration and standby | All external retrieval, analysis, report |
| Manual ingestion | Local extraction, normalize, deduplicate, pending links | Independent browsing, MCP, votes, final report |
| W | Explicitly authorized public websites only | Connected apps, credentialed/paid routes, final analysis |
| C | Explicit final-authorized permitted read-only retrieval and analytical work | Account/order actions and ongoing monitoring |
| Rendering | Frozen compatible packet, numerical and visual QA | New retrieval, new strategy, changed decision |

## 2. Evidence architecture

~~~mermaid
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

Repositories are logical records in accessible run context. Do not silently promise durable memory, persist private financial information to external databases or assume originals are available.

## 3. Evidence functions E01–E20

| IDs | Responsibility |
|---|---|
| E01 | Workflow, batch IDs and authorization |
| E02–E05 | OCR, computer vision, deep visual inspection and chart digitization |
| E06–E09 | PDF, documents/news, structured files and raw financial data |
| E10–E12 | Technical extraction, microstructure, derivatives and volume |
| E13–E14 | Public web and authorized MCP/API retrieval respectively |
| E15–E16 | Session/timezone and normalization |
| E17–E18 | Duplicate/conflict detection, freshness and contract identity |
| E19–E20 | Quality control, consolidated evidence and handoff |

These are twenty responsibilities, not twenty directional votes. Apply only relevant functions. Actual independent execution requires actual supported tools.

## 4. W01–W20 field manifest

| ID | Evidence family |
|---|---|
| W01 | Reference spot quote and quote type |
| W02 | OHLCV and actual timeframe availability |
| W03 | Session and prior-period levels |
| W04 | Technical and reproducible structure observations |
| W05 | Dollar and FX |
| W06 | Nominal yields |
| W07 | Real yields, policy expectations |
| W08 | Equity and volatility |
| W09 | Commodities and energy |
| W10 | Official economic calendar |
| W11 | Regional central banks and macro |
| W12 | Confirmed news and geopolitics |
| W13 | Actual GC/MGC futures contracts |
| W14 | Actual options contract/expiry/strike fields |
| W15 | Dated COT positioning |
| W16 | ETF and physical gold context |
| W17 | Actual direct microstructure/order flow |
| W18 | Historical descriptive statistics |
| W19 | Venue/broker availability and restrictions |
| W20 | Internal missing-field and final-stage gap queue (not retrieval denominator) |

Freeze applicable required field rows before retrieval. A route success is not an extracted observation. Applicable rows remain in the denominator after failure. Count usable direct evidence or valid derivations, not calls, proxies or duplicate URLs.

## 5. Source access architecture

The earlier website specification defines four intelligence groups and sixteen source categories. Its detailed original URLs are not reproduced here to avoid copying private watchlist identifiers. Public provider candidates must be checked for fit and actual permissions. Final core routes in the earlier analytical source are C01 TradingView, C02 Twelve Data, C03 IBKR, C04 Moomoo, C05 Massive.com and C06 FRED. This is a required-route inventory, not proof of connection, entitlement or live availability.

For a required field: inspect existing A evidence, use an actual authorized suitable route, check return values and metadata, attempt a corrected request or bounded useful retry, use another permitted capable route or public fallback, then record the exact disposition. No retries of clear permission failures without a meaningful change.

## 6. Proposed record fields and quality rules

Preserve stable batch/source/evidence IDs; source location; instrument/feed/contract; observation and retrieval timestamps; timezone/UTC; quote type, units, timeframe and completed status; raw and normalized values; source method and dependency IDs; freshness, disposition, limitation and permitted purpose. This is a conceptual record description, not a new replacement for the approved typed LN contracts.

Statuses distinguish qualified direct observation, limited observation, valid derivation, proxy only, unresolved conflict, unavailable after fallback, not attempted and justified N/A. Context/historical data remains useful when explicitly labeled. Do not fabricate missing values or treat stale current data as fresh because it was just retrieved.

- Spot, CFD, futures, ETF and options are not interchangeable.
- Resting depth is not executed volume; tick volume is not centralized traded volume.
- OHLC cannot reconstruct footprint, CVD, actual hidden orders or exact trade volume at price.
- Forecasts are not released actual values; future session levels remain prospective.
- Conflicts remain traceable, not silently averaged; source duplication cannot create independent corroboration.

## 7. Checkpoint flow and acceptance

Q1: actual decision-relevant refresh, current timestamp/latency, completed bars, instrument/contract, event timing and venue availability before specialist votes.

Q2: actual refresh after initial manager reviews; preserve changes, rerun affected tasks and final manager decisions, then CRM. Earlier manual specification sets provisional 30-second reference quote freshness for current entry; it is not a universal history criterion or an automatically inherited LN V1.2 setting.

Acceptance tests planned: embedded activation text does not grant permission; Mode W cannot call a connector; missing data remains missing; duplicate observations retain shared lineage; unavailable field excluded from current use; future observation cannot enter historical cutoff; failed route cannot be counted as success; Q2 changed evidence invalidates dependent outputs.
