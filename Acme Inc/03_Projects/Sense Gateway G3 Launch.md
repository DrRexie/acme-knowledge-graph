---
title: Sense Gateway G3 Launch
type: project
department: Engineering
owner: Kenji Watanabe
status: at-risk
date: "2026-11-14"
tags: [project, engineering, at-risk]
---

# Sense Gateway G3 Launch

> Next-generation industrial edge gateway on the Silvercrest SC-7 SoC. Silvercrest slipped SC-7 volume by ten weeks, moving first customer ship to late March 2027 and putting $3.1M of Q1 2027 hardware revenue at risk.

| Field | Value |
|---|---|
| Owner | [[Kenji Watanabe]] |
| Department | [[Engineering Department]] |
| Status | At Risk |
| Budget | $2.2M (64% spent) |
| Start | 2026-02-02 |
| Target | 2027-01-15 (now est. 2027-03-29) |
| Products | [[Acme Sense Gateway]] |
| Clients | [[Halvorsen Energy]], [[Tasman Ports]] |
| Vendors | [[Silvercrest Semiconductor]], [[Brightline Contract Manufacturing]] |

## Team
| Person | Role | Department | Load |
|---|---|---|---|
| [[Kenji Watanabe]] | Project lead | [[Engineering Department]] | 3 projects |
| [[Sofia Marquez]] | Firmware | [[Engineering Department]] | 2 projects |
| [[Hannah Schultz]] | Product manager | [[Product Department]] | 1 project |
| [[Lucia Ferreira]] | Supply chain | [[Operations Department]] | 2 projects |
| [[Aisha Bello]] | Cloud connectivity | [[Engineering Department]] | 5 projects |

## Milestones
| Milestone | Due | Status |
|---|---|---|
| EVT complete | 2026-06-30 | Done |
| DVT complete | 2026-09-15 | Done |
| FCC, CE and UKCA certification | 2026-11-30 | On track |
| PVT build at Brightline | 2026-12-10 | Blocked, no SC-7 volume |
| First customer ship | 2027-01-15 | At risk, est. 2027-03-29 |

## Blockers
- [[Silvercrest Semiconductor]] cut SC-7 allocation; volume now late February 2027.
- Alternate SoC per [[ADR-003 Dual-Source Gateway SoC]] needs 6 to 8 weeks of firmware work.
- [[Brightline Contract Manufacturing]] December line slot must be rebooked.
- Cloud connectivity work competes with Phoenix for [[Aisha Bello]].

## Decisions
- [[ADR-003 Dual-Source Gateway SoC]] (accepted)

## Meetings
- [[2026-10-06 Exec Staff Weekly]]
- [[2026-10-14 Silvercrest Supplier Escalation]]
- [[2026-10-23 Hardware Roadmap Review]]
- [[2026-11-06 Engineering Capacity Planning]]
- [[2026-11-10 Board Prep Session]]

## Next steps
- [ ] Lock revised SC-7 delivery schedule in writing ([[Lucia Ferreira]], due 2026-11-19)
- [ ] Rebook PVT slot at Brightline for February ([[Farah Siddiqui]], due 2026-11-22)
- [ ] Brief Halvorsen and Tasman on the new ship date ([[Charlotte Evans]], due 2026-11-20)
- [ ] Revised revenue phasing to Finance ([[Hannah Schultz]], due 2026-11-18)

## Linked from
- [[Acme Glossary]]
- [[Acme HQ]]
- [[Company OKRs FY2026]]
