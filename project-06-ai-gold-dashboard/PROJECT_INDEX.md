# Project 06 | Project files

[Dashboard preview](assets/dashboard-preview.svg) · [Five-step workflow](assets/research-workflow.svg) · [README](README.md) · [Application](index.html)

| Layer | File | Responsibility |
|---|---|---|
| Portfolio | README.md | Overview, navigation and visual workflow |
| Portfolio | assets/dashboard-preview.svg | Deterministic static sample-data visualization; not a browser screenshot |
| Portfolio | assets/research-workflow.svg | Static, accessible overview of the five-step research process |
| UI | index.html, style.css | Dashboard markup and responsive layout |
| UI controller | app.js | Chart, input state, CSV and AI review brief |
| Analysis | core.js | Data checks, indicators, scenario risk math |
| QA | test-core.js | Deterministic assertions and invalid-input checks |
| Design | ARCHITECTURE.md | Current and proposed components and sequence |
| Risk | DATA_AND_RISK.md | Data rules, sizing assumptions, operational boundaries |
| Governance | SECURITY.md | Privacy and execution controls |
| Management | ROADMAP.md, DEVELOPMENT_LOG.md | Milestone status and publication evidence |

The app is offline and does not call the financial or AI connectors. All public demo data is generated locally.