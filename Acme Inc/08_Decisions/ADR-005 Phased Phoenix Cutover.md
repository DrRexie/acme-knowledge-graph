---
title: ADR-005 Phased Phoenix Cutover
type: decision
department: Engineering
owner: Tomasz Kowalczyk
status: proposed
date: "2026-11-03"
tags: [adr, proposed, engineering]
---

# ADR-005 Phased Phoenix Cutover

| Field | Value |
|---|---|
| Status | Proposed |
| Date | 2026-11-03 |
| Owner | [[Tomasz Kowalczyk]] |
| Department | [[Engineering Department]] |
| Deciders | [[Dana Whitfield]], [[Priya Raman]], [[Tomasz Kowalczyk]], [[James Calloway]] |

## Context
The 10-tenant pilot missed its October date and load tests fail latency targets. A big-bang GA on 2026-12-15 is unlikely to be safe.

## Decision
Migrate tenants in four waves from January to May 2027, starting with low-risk North American tenants and putting Kairos in a dedicated Singapore wave.

## Consequences
- GA moves to Q2 2027
- Dual running adds about $0.3M Nimbus cost
- Kairos pilot slips to late January
- Lower outage risk

## Alternatives considered
- Hold the December date
- Pause Phoenix and stabilize legacy

## Impact
| Affected | Type |
|---|---|
| [[Cloud Cost Optimization]] | Project |
| [[Kairos Retention Plan]] | Project |
| [[Project Phoenix]] | Project |
| [[Acme Cloud Platform]] | Product |

## Discussed in
- [[2026-11-02 Phoenix Risk Review]]
- [[2026-11-10 Board Prep Session]]

## Related decisions
- [[ADR-001 Kubernetes for Cloud Platform]]
- [[ADR-002 Kafka Event Streaming]]

## Linked from
- [[Acme HQ]]
- [[Change Management Policy]]
