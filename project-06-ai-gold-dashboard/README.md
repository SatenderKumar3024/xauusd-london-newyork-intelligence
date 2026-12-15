# Project 06 — How to Trade Easily with AI
## Gold AI Desk | XAU/USD research dashboard

**Status:** Offline educational MVP. The actual application is a browser-based dashboard, not a live trading terminal. Sample data and default trade scenarios are fictional. No broker connection, autonomous signals, AI API, financial advice or execution.

![Gold AI Desk — deterministic fictional dashboard preview](assets/dashboard-preview.svg)

### Start here
- [Interactive dashboard source](index.html): open the local HTML page with its adjacent JS and CSS files, or serve this directory using any static web server. GitHub displays source files, not a hosted application; Pages is not configured.
- [Architecture and connector integration plan](ARCHITECTURE.md)
- [Data, evidence and risk rules](DATA_AND_RISK.md)
- [Core calculations](core.js) and [executable tests](test-core.js)
- [Development roadmap](ROADMAP.md)

### Visual workflow
```mermaid
flowchart TD
  D[Sample or user CSV] --> V{Valid UTC OHLC?}
  V -->|Invalid| X[Reject input]
  V -->|Valid| C[Chart and SMA RSI ATR]
  C --> R[Hypothetical risk calculator]
  R --> E[Manual evidence checklist]
  E --> B[Generate AI review brief]
  B --> H[Human review and no-trade option]
  H -.->|Recheck assumptions| E
  classDef input fill:#dbeafe,stroke:#2563eb,color:#172554
  classDef proc fill:#ccfbf1,stroke:#0d9488,color:#134e4a
  classDef control fill:#fef3c7,stroke:#d97706,color:#451a03
  classDef out fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef error fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class D input
  class C,R proc
  class V,E control
  class B,H out
  class X error
```
### Project documentation
- [Project index and file responsibilities](PROJECT_INDEX.md)
- [Development record](DEVELOPMENT_LOG.md)
- [Security and responsible use](SECURITY.md)

### Dashboard modules
| Section | Working capability |
|---|---|
| Market data | Deterministic fictional OHLC, strict CSV import |
| Chart | Candlesticks, SMA20, hypothetical entry/stop/target |
| Technical context | Wilder RSI14 and ATR14, recent range |
| Risk | Direction-aware stop/target, modeled cost, rounded troy-ounce size |
| Evidence | Manual broker quote, economic event, contract and independent review checks |
| AI | Copyable research prompt, not an automated model integration |

### Tests
Run `node test-core.js`. No npm dependencies. The deterministic core was executed during initial publication: 17 assertions passed. Browser UI rendering and GitHub-hosted deployment have not been verified. No financial backtest was run.

### Scope
Public portfolio edition of Project 06. Published on a dedicated branch of the public XAU/USD intelligence repository because the connector does not offer standalone repository creation. The host repository's main branch is unchanged. No connector identifiers, credentials, account data or private backtesting files are included. Source audit date: 15 December 2026 (IST); the supplied audit is design input, not a fresh entitlement verification.
