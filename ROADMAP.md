# Architecture-first delivery roadmap

[Home](README.md) · [Compatibility gate](docs/traceability.md)

These are engineering acceptance gates, not claims of implementation, scheduled work or market authorization.

| Milestone | Deliverable | Acceptance criterion | State |
|---|---|---|---|
| M0 | Private repository, visual architecture, runtime sequences, source traceability | Exact remote file verification; documented conflicts | Documentation foundation |
| M1 | Reconcile matching LN V1.2 specifications and controller | Approved matching LN-01/02/03/04 P2/05 P2; optional LN-06 explicitly scoped | Blocked by source versions |
| M2 | Offline run controller and configuration | Deny-by-default authorization tests; deterministic state transitions | Planned |
| M3 | Evidence register and session engine | Exact source identity, normalized times, DST, missing/conflict fixtures | Planned |
| M4 | Authorized retrieval interfaces | Read-only capabilities, explicit mode guards, manifest coverage, bounded fallback tested without real account writes | Planned |
| M5 | Analytical roles, math and risk governance | Exact arithmetic, source dependence, two freshness barriers, gate/veto and same-version tests | Planned |
| M6 | Typed frozen handoff and report renderer | Compatible schema, canonical hash, P2 seven-page synthetic fixtures, numerical and visual QA | Planned |
| M7 | Integration, security and acceptance | All required synthetic production scenarios and actual reviewed results; no unverified release | Planned |

## Recommended implementation order after M1

Configuration and authorization must precede adapters. Evidence qualification and the session clock precede specialist assessments. Pure deterministic mathematical functions and gate evaluators precede orchestration. Frozen packet validation precedes the renderer. Start with local synthetic fixtures; no market retrieval or trading activation is required to develop these components.

## Release boundary

No Python runtime, market-data connection, test suite, CI workflow, financial decision or PDF generator is included in the initial architecture foundation. No version tag or stable release is warranted. User-authorized repository creation does not authorize the future research workflow.
