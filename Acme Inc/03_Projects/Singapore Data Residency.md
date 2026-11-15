---
title: Singapore Data Residency
type: project
department: Engineering
owner: Oliver Grant
status: in-progress
date: "2026-11-14"
tags: [project, engineering, in-progress]
---

# Singapore Data Residency

> Stand up a Singapore region so APAC tenant data stays in-region, a hard requirement for Kairos and a strong preference for Tasman.

| Field | Value |
|---|---|
| Owner | [[Oliver Grant]] |
| Department | [[Engineering Department]] |
| Status | In Progress |
| Budget | $0.9M |
| Start | 2026-10-20 |
| Target | 2027-01-10 |
| Products | [[Acme Cloud Platform]] |
| Clients | [[Kairos Logistics]], [[Tasman Ports]] |
| Vendors | [[Nimbus Cloud Services]] |

## Team
| Person | Role | Department | Load |
|---|---|---|---|
| [[Oliver Grant]] | Project lead | [[Engineering Department]] | 3 projects |
| [[Aisha Bello]] | Tenant isolation design | [[Engineering Department]] | 5 projects |
| [[Ben Harper]] | Security and compliance | [[Operations Department]] | 3 projects |
| [[Wei Jie Ng]] | Customer liaison | [[Sales Department]] | 3 projects |

## Milestones
| Milestone | Due | Status |
|---|---|---|
| Residency design approved | 2026-11-05 | Done |
| Nimbus Singapore capacity reserved | 2026-11-20 | In progress |
| Cluster and Kafka in Singapore | 2026-12-15 | At risk |
| First APAC tenant migrated | 2027-01-10 | At risk |

## Blockers
- Tenant isolation design waits on [[Aisha Bello]].
- Capacity pricing tied to [[ADR-008 Nimbus Three-Year Commit]].

## Decisions
- [[ADR-001 Kubernetes for Cloud Platform]] (accepted)
- [[ADR-006 APAC Data Residency in Singapore]] (accepted)

## Meetings
- [[2026-11-02 Phoenix Risk Review]]
- [[2026-11-04 APAC Account Escalation]]
- [[2026-11-06 Engineering Capacity Planning]]

## Next steps
- [ ] Reserve Nimbus capacity ([[Oliver Grant]], due 2026-11-20)
- [ ] Update data processing addendum ([[Ben Harper]], due 2026-11-27)

## Linked from
- [[Project Phoenix]]
