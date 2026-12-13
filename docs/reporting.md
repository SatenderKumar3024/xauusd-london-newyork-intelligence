# Session timing, frozen handoff and seven-page report

[Home](../README.md) · [Architecture](architecture.md) · [Compatibility](traceability.md)

## 1. Earlier manual session convention

The earlier initialization specifies 08:00–17:00 local reference sessions for Sydney, Tokyo, London and New York. Research target 07:30–08:00 New York time. Calculate actual local calendar dates with IANA zones Australia/Sydney, Asia/Tokyo, Europe/London, America/New_York; display Asia/Kolkata and New York as required. These are reference intervals, not venue hours.

~~~text
Overlap start = max(London start UTC, New York start UTC)
Overlap end   = min(London end UTC, New York end UTC)
Overlap exists iff end > start (half-open intervals)
~~~

Typical winter research: 18:00–18:30 IST; overlap 18:30–22:30 IST. Typical summer research: 17:00–17:30 IST; overlap 17:30–21:30 IST. Staggered US/UK DST can extend the reference overlap. Date-specific conversion and actual product availability must be checked; never infer current tradability from these examples. Newer LN-01 convention is not supplied; do not silently carry this configuration into LN V1.2.

## 2. H01–H16 handoff (logical mapping)

| Field | Intended record |
|---|---|
| H01 | Run identity, target date, timestamps, scope and validity |
| H02 | Source inventory, manifests, coverage and blockers |
| H03 | Reference sessions, actual availability and qualified OHLC |
| H04 | Macro, intermarket, events, derivatives and positioning |
| H05 | Eleven timeframe rows and level register |
| H06 | SMC, liquidity, true flow/profile and observed/inferred labels |
| H07 | Nine role assessments and votes |
| H08 | Agreement, ten-domain dashboard, weights and dependence |
| H09 | Opposing scenarios and statistical/strategy limitations |
| H10 | Qualified candidate geometry, triggers, full-zone math and expiry |
| H11 | CEMM and CQMDM decisions and recomputation |
| H12 | Q1/Q2 observations, changes and revalidation |
| H13 | CRM and full G01–G16 dual gate records |
| H14 | Single verdict, strategic bias, confidence and validity |
| H15 | Audit, source lineage, exclusions and gaps |
| H16 | Qualified chart references and presentation metadata |

This logical map is not a valid LN-H/1.1 packet. The LN-04 V1.2 P2 source requires schema_version, packet_id, run_id, evidence_version, configuration_version, all H objects, evidence_register and validation plus exact nested contracts. The authoritative matching LN-03 is missing. Do not create a substitute typed schema or infer absent required fields.

## 3. Seven-page P2 visual architecture

~~~mermaid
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

| Page | P2 presentation | Major source fields |
|---|---|---|
| 1 | Title and identity | H01, H02 |
| 2 | Nine role cards, voting matrix, managers | H07, H08, H11, H12, H13 |
| 3 | Market bias, eleven timeframes, D01–D10 | H05, H08, H09, H14 |
| 4 | Macro/calendar, observed session OHLC tabular comparison | H03, H04 |
| 5 | Liquidity/swing register and structured evidence box; no notes | H03, H05, H06, H09, H10 |
| 6 | Price map, qualified candles if available, actual order flow and positioning | H04–H06, H16 |
| 7 | One dominant conventional M5 time-price chart; separate LONG/SHORT cards, five display conditions per side, failure/risk strip and five blank writing lines | H09–H14, H16 |

P2 places IST first where dual; P4 visible times IST only, original local/UTC retained in companion. Full 16 dual gates per actual candidate are retained in frozen packet and keyed companion, not a P7 on-page grid. No new five-rule strategy, forced R:R, fake candle or hidden liquidity. All page facts come from compatible frozen data. Older controller's page-5 notes, gate grid and other older layout instructions are incompatible with P2; see traceability.

## 4. Optional diagnostic scores (P2 only, before freeze)

PE01–PE10 criterion rubric: SUPPORTED 10, LIMITED 5, NOT SUPPORTED 0, UNASSESSABLE 0 (different label). Total sum out of 100 when an actual qualifying candidate and reliable assessment exist. Missing dimensions are not removed; absent plan has no numeric score. This is not probability, grade, threshold or approval. Liquidity importance uses five frozen flags; unknowns remain unrated/partial, never invented stars. No renderer reassessment.

## 5. Immutable analytical packet and external QA

LN04-CANON/1 removes only H16.presentation_metadata from a deep copy of a valid immutable LN-H/1.1 packet, preserves exact decimal strings and array order, uses sorted keys and compact UTF-8 JSON with nonfinite values prohibited, then SHA-256. No claim of RFC 8785 compliance. Reject duplicate keys and incompatible versions; no invented hash. Final PDF byte hash is separate.

Q40 stays PENDING_RENDER in the analytical packet and PDF. After actual final-file inspection, append separate delivery record referencing packet ID, PDF revision/hash, byte size and actual disposition. Do not mutate PDF to insert its final hash or Q40 PASS.

Acceptance: exactly seven A4 portrait pages, actual render of every page at minimum 110 dpi, inspect legibility, geometry, fonts, exact values, charts, page numbers, notes only on P7, no P7 gate grid, full companion records, and final-byte linkage. Rendering must not fetch market data or change the analytical decision. P2 production fixtures are NOT_RUN. No PDF is generated by this documentation project.
