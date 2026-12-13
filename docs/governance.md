# Financial analytical engine and decision governance

[Home](../README.md) · [Architecture](architecture.md) · [Evidence](evidence.md) · [Report](reporting.md)

**Design reference:** earlier Master Prompt 03 V1.0. These are its source-specific contracts, not an approved mapping to the missing LN-03 V1.2. No current prices, analyst opinions, votes or plan values are produced here.

## 1. Nine specialists and ten domains

| Specialist | Analytical responsibility | Main domain relationship |
|---|---|---|
| S01 | Regional news and economic intelligence | D01 |
| S02 | Macro, intermarket, fundamentals and derivatives | D02 |
| S03 | Higher-timeframe market structure | D03 |
| S04 | Intraday price action and execution | D04 |
| S05 | ICT/SMC structure | D05 |
| S06 | Liquidity and stop-hunt intelligence | D06 |
| S07 | London–New York session behaviour | D07 |
| S08 | Order flow, DOM and microstructure | D08 |
| S09 | Quantitative execution, profile and technical analysis | D09 volume profile/VWAP and D10 quantitative/technical |

Each role returns evidence IDs, supporting and opposing findings, directional classification, confidence, conditions and limitations. Timeframes: MN/W/D/H4/H1 and M30/M15/M10/M5/M3/M1. Record actual bars and completion, not inferred higher/lower data. Roles and domains remain separate; shared source clusters are not independent votes.

## 2. Mathematical alignment and coverage

Let v be a role or domain directional value: LONG=+1, SHORT=-1, NEUTRAL=0, CONTRADICTORY=0 with separate label. UNAVAILABLE is excluded. For assessed set A and valid nonnegative weights w:

~~~text
Alignment = 100 * sum(w_i * v_i for i in A) / sum(w_i for i in A)
Specialist coverage (%) = 100 * count(assessed specialists) / 9
Domain coverage (%) = 100 * count(assessed domains) / 10
Effective weight coverage (%) = 100 * assessed weight / configured weight
Attempt coverage (%) = 100 * attempted applicable required rows / applicable required rows
Usable coverage (%) = 100 * qualified applicable required rows / applicable required rows
~~~

A zero assessed weight or zero applicable denominator is unassessable/not counted, not an assumed zero result. Default equal weights are provisional in the earlier specification; valid user weights must be fixed before assessment. Report counts, unavailable and contradictory states, supporting/opposing evidence and dependence sensitivity. Alignment is signed in [-100,+100], not a probability, confidence or approval score.

## 3. Conditional plan geometry

Use exact decimal strings for entry-zone lower L, preferred E, upper U, structural stop S and exactly TP1/TP2, in USD per troy ounce.

~~~text
0 <= U - L <= 5.00;  L <= E <= U
LONG:  S < L <= E <= U < TP1 < TP2
SHORT: TP2 < TP1 < L <= E <= U < S

For x in [L, E, U]:
  LONG  risk = x - S; reward_j = TP_j - x
  SHORT risk = S - x; reward_j = x - TP_j
  reward/risk_j = reward_j / risk

Conservative entry: LONG uses U; SHORT uses L.
~~~

All prices must be finite, positive and precision-supported. Compute unrounded and display justified precision. All risk/reward quantities positive; unknown costs imply gross only, with current USER CHECK when material. Apply spread, slippage and fees once under documented executable-price conventions. No arbitrary R:R minimum, no personal lot size.

Numeric plan grades A/B only with valid evidence and geometry; C/D and unsupported levels remain qualitative. An entry trigger must be ordered, observable, reference-feed-specific and valid in the permitted window. Retest/no-chase, expiry, cancellation and reached-before-entry rules prevent retrospective entry permission. Alternatives independently qualify; they are not automatic reversal orders.

Statistical validation requires a real defined completed sample: win rate=wins/N, average win=sum positive outcomes/wins, average loss=abs(sum negative outcomes)/losses, net EV=mean net outcomes or gross mean minus average costs once. Zero denominator or missing sample means unavailable. No fabricated backtest or statistical edge.

## 4. Manager architecture

~~~mermaid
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

CEMM considers strategic evidence and competing hypotheses; CQMDM independently recomputes geometry and supported statistics; CRM audits risk after Q2 and revised manager decisions. No majority or positive alignment overrides risk. A separately qualified alternative can be evaluated on its own merits.

## 5. G01–G16 dual gates

Every actual candidate has distinct PLAN and CURRENT statuses with reasons and evidence IDs. Planned status enum: PASS, PENDING, FAIL, UNAVAILABLE, USER_CHECK, NOT_APPLICABLE (justified).

| Gate | Conditional planning and current verification |
|---|---|
| G01 | Instrument/feed/contract and broker suitability |
| G02 | Data integrity, freshness and completed observations |
| G03 | Date-specific eligible time/session and venue status |
| G04 | Valid structure and no invalidation |
| G05 | Defined objective trigger vs actually observed valid sequence |
| G06 | Exact entry zone, width, precision and current location |
| G07 | Structural stop and broker constraints |
| G08 | Exactly two valid ordered targets, not reached before entry |
| G09 | Full-zone mathematical recomputation and costs |
| G10 | Cost treatment and actual broker execution conditions |
| G11 | Verified events/geopolitics and current risk |
| G12 | Evidence sufficiency and material conflicts |
| G13 | Grade, expiry, cancellation, invalidation and no-chase |
| G14 | CEMM same-version plan/current recommendation |
| G15 | CQMDM same-version mathematical recommendation |
| G16 | CRM independent plan/current disposition; after G01-G15 |

## 6. Single final verdict

| Classification | Governing condition from earlier module |
|---|---|
| LONG | Valid A/B plan, both final managers LONG for the same version, actual trigger/time eligibility, all applicable CURRENT gates PASS, CRM current APPROVED |
| SHORT | Symmetric SHORT conditions |
| WAIT FOR CONFIRMATION | Defensible opportunity or meaningful assessment with resolvable pending conditions, no hard veto |
| NO TRADE | Hard risk veto, relevant final manager NO TRADE, invalid/expired candidate without qualified replacement, or no sufficiently defensible scenario |

Separate strategic bias, plan disposition, current verdict and qualitative four-outcome confidence. A frozen classification is not a live instruction or a forecast probability. Preserve disagreements and initial/revised votes.

## 7. Audit and implementation gates

Q01–Q40 are defined in Master 03; Q40 is an actual final-file audit, not a planning claim. Preserve exact gate/evidence references and failed checks. Planned unit tests must cover both directions, whole-zone edge cases, invalid targets, 5.00 width boundary, unavailable/neutral distinction, zero denominators, independent same-version manager agreement, hard veto, pending triggers and changed evidence. No tested implementation exists yet.
