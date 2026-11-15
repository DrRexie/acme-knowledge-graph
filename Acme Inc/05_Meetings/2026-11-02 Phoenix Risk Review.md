---
title: "2026-11-02 Phoenix Risk Review"
type: meeting
department: Engineering
owner: Tomasz Kowalczyk
status: held
date: "2026-11-02"
tags: [meeting, engineering]
---

# 2026-11-02 Phoenix Risk Review

| Field | Value |
|---|---|
| Date | 2026-11-02 |
| Organizer | [[Tomasz Kowalczyk]] |
| Department | [[Engineering Department]] |
| Attendees | 6 |

## Attendees
| Person | Role | Department |
|---|---|---|
| [[Tomasz Kowalczyk]] | VP Platform Engineering | [[Engineering Department]] |
| [[Priya Raman]] | Chief Technology Officer | [[Engineering Department]] |
| [[Aisha Bello]] | Staff Software Engineer | [[Engineering Department]] |
| [[Oliver Grant]] | SRE Lead | [[Engineering Department]] |
| [[Mei Lin Tan]] | Senior Data Engineer | [[Engineering Department]] |
| [[Daniel Okafor]] | Senior Product Manager, Platform | [[Product Department]] |

## Related
- Projects: [[Project Phoenix]], [[Singapore Data Residency]]
- Decisions: [[ADR-005 Phased Phoenix Cutover]], [[ADR-002 Kafka Event Streaming]]
- Accounts: [[Kairos Logistics]]

## Notes
- Pilot cutover missed the 2026-10-31 date.
- Load tests: p95 ingestion latency 38% above target, traced to Kafka partition skew.
- Phoenix is now six weeks behind.
- Proposed a four-wave cutover from January to May 2027.

## Action items
| Owner | Action | Due | Status |
|---|---|---|---|
| [[Tomasz Kowalczyk]] | Write ADR-005 | 2026-11-03 | Done |
| [[Oliver Grant]] | Partition rebalancing and retest | 2026-11-21 | Open |
| [[Mei Lin Tan]] | Consumer lag dashboards | 2026-11-09 | Done |
