---
title: ADR-002 Kafka Event Streaming
type: decision
department: Engineering
owner: Tomasz Kowalczyk
status: accepted
date: "2026-03-04"
tags: [adr, accepted, engineering]
---

# ADR-002 Kafka Event Streaming

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-03-04 |
| Owner | [[Tomasz Kowalczyk]] |
| Department | [[Engineering Department]] |
| Deciders | [[Tomasz Kowalczyk]], [[Aisha Bello]], [[Mei Lin Tan]] |

## Context
Device data flows through a shared database that is the main source of Q3 outages and blocks streaming analytics.

## Decision
Adopt Kafka as the event backbone between ingestion, rules and analytics services.

## Consequences
- Streaming dashboards for Insights 2.0
- Partition tuning now on the Phoenix critical path
- Team needs Kafka operations skills

## Alternatives considered
- Managed queue service
- Keep shared database with read replicas

## Impact
| Affected | Type |
|---|---|
| [[Acme Insights 2.0]] | Project |
| [[Project Phoenix]] | Project |
| [[Acme Cloud Platform]] | Product |
| [[Acme Insights]] | Product |

## Discussed in
- [[2026-11-02 Phoenix Risk Review]]

## Related decisions
- [[ADR-001 Kubernetes for Cloud Platform]]

## Linked from
- [[ADR-005 Phased Phoenix Cutover]]
- [[Acme HQ]]
