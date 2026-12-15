# Project 06 — Gold AI Desk

**How to Trade Easily with AI · XAU/USD research and risk education**

A guided, browser-based workspace that turns sample or user-supplied gold candles into a chart, a hypothetical risk scenario, an evidence checklist and a structured prompt for independent AI review.

> **Offline educational prototype.** All bundled prices are fictional. No live data feed, automated AI signal, broker execution or guaranteed returns. The application does not tell a visitor when to buy or sell.

[Dashboard preview](#dashboard-preview) · [How it works](#how-it-works) · [Open dashboard source](index.html) · [Project files](PROJECT_INDEX.md) · [Architecture](ARCHITECTURE.md)

## Dashboard preview

[![Gold AI Desk: chart, indicators and hypothetical risk calculator using fictional data](assets/dashboard-preview.svg)](assets/dashboard-preview.svg)

*Click for full-size view. This is a calculated static portfolio preview, not a browser screenshot or current market report.*

## How it works

[![Five-step workflow: load data, read context, model risk, check evidence, AI review and human decision](assets/research-workflow.svg)](assets/research-workflow.svg)

| Step | What the visitor does | What the dashboard provides |
|---|---|---|
| 01 · Data | Start with the fictional example or import a local CSV | UTC and OHLC validation; dataset warning |
| 02 · Context | Inspect completed-bar observations | Candlestick chart, SMA20, Wilder RSI14 and ATR14; recent range |
| 03 · Scenario | Change hypothetical entry, stop, target and costs | Cost-adjusted reward/risk, modeled quantity and loss |
| 04 · Evidence | Independently check quote, calendar, broker terms and assumptions | Manual checklist; not authenticated evidence or permission to trade |
| 05 · AI review | Copy a structured brief into an AI assistant | Questions about uncertainty, contrary evidence, invalidation and no-trade cases |

## Open the application

- **[View the dashboard source](index.html)** — HTML, CSS and JavaScript, with no third-party runtime libraries.
- To run the interactive application, serve this folder using a local static HTTP server or open the HTML with its adjacent CSS and JS files. The GitHub file viewer is a source viewer, not a running web app. No hosted URL has been verified.
- [Data format and risk assumptions](DATA_AND_RISK.md) explain CSV input and limitations. The example needs no account or API key.

## What is working today?

| Implemented in the offline app | Planned or unverified |
|---|---|
| Local dataset validation and deterministic demo | TradingView timestamped quote and feed entitlement |
| Chart, SMA20, RSI14, ATR14 | Multi-timeframe/session intelligence |
| Hypothetical cost-adjusted risk calculator | Official news and calendar adapters |
| Evidence checklist and copyable AI brief | Automated independent AI reviews |
| Calculation tests and visual documentation | Hosted website, browser UI acceptance, live integration |

## Engineering documentation

[Architecture and integrations](ARCHITECTURE.md) · [File index](PROJECT_INDEX.md) · [Data and risk](DATA_AND_RISK.md) · [Security](SECURITY.md) · [Roadmap](ROADMAP.md) · [Development log](DEVELOPMENT_LOG.md)

Run the existing dependency-free core test suite with `node test-core.js` from this folder. The initial core run recorded 17 passing assertions; this does not establish browser acceptance, live entitlement or trading performance.

## Relationship to the other portfolio project

Gold AI Desk (Project 06) is an independent educational UI within this public repository. The [London–New York market intelligence system](../README.md) is a different research architecture with separate production specifications, tests and acceptance gates. Neither project's release status implies the other's readiness. No private backtesting source or credentials are included.
