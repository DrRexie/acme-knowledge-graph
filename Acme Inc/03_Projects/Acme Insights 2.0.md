---
title: Acme Insights 2.0
type: project
department: Product
owner: Rachel Kim
status: on-track
date: "2026-11-14"
tags: [project, product, on-track]
---

# Acme Insights 2.0

> Next major release of the analytics add-on: streaming dashboards on the Phoenix event bus, anomaly alerts and an energy-use module.

| Field | Value |
|---|---|
| Owner | [[Rachel Kim]] |
| Department | [[Product Department]] |
| Status | On Track |
| Budget | $1.1M (48% spent) |
| Start | 2026-04-06 |
| Target | 2027-02-01 |
| Products | [[Acme Insights]] |
| Clients | [[Meridian Foods]], [[Northwind Manufacturing]] |
| Vendors | None |

## Team
| Person | Role | Department | Load |
|---|---|---|---|
| [[Rachel Kim]] | Project lead | [[Product Department]] | 1 project |
| [[Mei Lin Tan]] | Data engineering | [[Engineering Department]] | 3 projects |
| [[Arjun Mehta]] | Launch marketing | [[Marketing Department]] | 3 projects |

## Milestones
| Milestone | Due | Status |
|---|---|---|
| Streaming dashboards beta | 2026-09-30 | Done |
| Anomaly alerts | 2026-12-01 | On track |
| Energy module | 2027-01-15 | On track |
| Launch | 2027-02-01 | On track |

## Blockers
- Streaming features need Phoenix Kafka topics in every region.

## Decisions
- [[ADR-002 Kafka Event Streaming]] (accepted)

## Meetings
- [[2026-11-13 Pipeline and Forecast Review]]

## Next steps
- [ ] Beta feedback session with Meridian ([[Rachel Kim]], due 2026-11-19)
- [ ] Launch messaging draft ([[Arjun Mehta]], due 2026-12-05)

## Linked from
- [[Company OKRs FY2026]]
