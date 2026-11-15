---
title: ADR-003 Dual-Source Gateway SoC
type: decision
department: Engineering
owner: Kenji Watanabe
status: accepted
date: "2026-10-16"
tags: [adr, accepted, engineering]
---

# ADR-003 Dual-Source Gateway SoC

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-10-16 |
| Owner | [[Kenji Watanabe]] |
| Department | [[Engineering Department]] |
| Deciders | [[Kenji Watanabe]], [[Lucia Ferreira]], [[Victor Novak]], [[Priya Raman]] |

## Context
Silvercrest moved SC-7 volume ten weeks. The G3 has no qualified alternate, putting $3.1M of Q1 2027 revenue at risk.

## Decision
Qualify a pin-compatible alternate SoC and design G3 rev B to accept either part.

## Consequences
- 6 to 8 weeks of firmware porting by Sofia Marquez
- $0.4M qualification cost
- Lower long-term supply risk
- Does not recover the Q1 date on its own

## Alternatives considered
- Wait for Silvercrest
- Broker-market SC-7 parts at a 3x premium

## Impact
| Affected | Type |
|---|---|
| [[Sense Gateway G3 Launch]] | Project |
| [[Supplier Diversification]] | Project |
| [[Acme Sense Gateway]] | Product |

## Discussed in
- [[2026-10-14 Silvercrest Supplier Escalation]]
- [[2026-10-23 Hardware Roadmap Review]]

## Linked from
- [[Acme HQ]]
- [[Brightline Contract Manufacturing]]
- [[Halvorsen Energy]]
- [[Silvercrest Semiconductor]]
- [[Supplier Onboarding SOP]]
- [[Tasman Ports]]
