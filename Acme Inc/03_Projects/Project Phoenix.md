---
title: Project Phoenix
type: project
department: Engineering
owner: Tomasz Kowalczyk
status: at-risk
date: "2026-11-14"
tags: [project, engineering, at-risk]
---

# Project Phoenix

> The flagship FY2026 re-platform of the Acme Cloud Platform from a VM monolith to Kubernetes services on a Kafka event bus. Six weeks behind, migration tooling unfinished, and the critical path runs through one overloaded engineer.

| Field | Value |
|---|---|
| Owner | [[Tomasz Kowalczyk]] |
| Department | [[Engineering Department]] |
| Status | At Risk |
| Budget | $4.8M (81% spent) |
| Start | 2026-01-12 |
| Target | 2026-12-15 (proposed Q2 2027) |
| Products | [[Acme Cloud Platform]] |
| Clients | [[Kairos Logistics]], [[Northwind Manufacturing]], [[Meridian Foods]] |
| Vendors | None |

## Team
| Person | Role | Department | Load |
|---|---|---|---|
| [[Tomasz Kowalczyk]] | Project lead | [[Engineering Department]] | 1 project |
| [[Aisha Bello]] | Tech lead, tenant migration | [[Engineering Department]] | 5 projects |
| [[Oliver Grant]] | Infrastructure and SRE | [[Engineering Department]] | 3 projects |
| [[Mei Lin Tan]] | Data pipelines | [[Engineering Department]] | 3 projects |
| [[Daniel Okafor]] | Product manager | [[Product Department]] | 3 projects |
| [[Priya Raman]] | Executive sponsor | [[Engineering Department]] | 1 project |

## Milestones
| Milestone | Due | Status |
|---|---|---|
| Architecture sign-off | 2026-02-15 | Done |
| Kubernetes clusters live (us-east, eu-west) | 2026-05-30 | Done |
| Kafka event bus in production | 2026-07-31 | Done, 2 weeks late |
| Tenant migration tooling | 2026-09-30 | Late, now 2026-11-30 |
| Pilot cutover, 10 tenants | 2026-10-31 | Missed |
| Singapore region cluster | 2026-11-30 | At risk |
| General availability | 2026-12-15 | At risk, Q2 2027 proposed |

## Blockers
- Tenant migration tooling depends on [[Aisha Bello]], who is split across five projects.
- Singapore cluster waits on the [[Singapore Data Residency]] design.
- Load tests show p95 ingestion latency 38% above target.
- Two senior backend hires are on hold under [[ADR-007 FY2027 Hiring Freeze]].

## Decisions
- [[ADR-001 Kubernetes for Cloud Platform]] (accepted)
- [[ADR-002 Kafka Event Streaming]] (accepted)
- [[ADR-004 Pause Connect API v3]] (accepted)
- [[ADR-005 Phased Phoenix Cutover]] (proposed)

## Meetings
- [[2026-10-06 Exec Staff Weekly]]
- [[2026-10-09 Phoenix Steering Committee]]
- [[2026-11-02 Phoenix Risk Review]]
- [[2026-11-06 Engineering Capacity Planning]]
- [[2026-11-10 Board Prep Session]]

## Next steps
- [ ] Decide on phased cutover in [[ADR-005 Phased Phoenix Cutover]] ([[Dana Whitfield]], due 2026-11-20)
- [ ] Hand migration tooling to a second engineer ([[Tomasz Kowalczyk]], due 2026-11-18)
- [ ] Rerun load tests after partition rebalancing ([[Oliver Grant]], due 2026-11-21)
- [ ] Confirm Kairos pilot slot in Singapore ([[Wei Jie Ng]], due 2026-11-25)

## Linked from
- [[Acme Glossary]]
- [[Acme HQ]]
- [[Change Management Policy]]
- [[Code Review Standards]]
- [[Company OKRs FY2026]]
- [[Connect API v3]]
