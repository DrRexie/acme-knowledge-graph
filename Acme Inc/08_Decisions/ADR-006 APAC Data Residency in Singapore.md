---
title: ADR-006 APAC Data Residency in Singapore
type: decision
department: Engineering
owner: Oliver Grant
status: accepted
date: "2026-11-05"
tags: [adr, accepted, engineering]
---

# ADR-006 APAC Data Residency in Singapore

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-11-05 |
| Owner | [[Oliver Grant]] |
| Department | [[Engineering Department]] |
| Deciders | [[Priya Raman]], [[Oliver Grant]], [[Ben Harper]], [[James Calloway]] |

## Context
Kairos requires in-country hosting for renewal; Tasman prefers APAC hosting. All APAC data currently sits in us-east.

## Decision
Host APAC tenant data in a Singapore region on the Phoenix stack, with tenant-level residency flags.

## Consequences
- Unblocks the Kairos commitment letter
- Adds $0.9M build and about $0.4M yearly run cost
- New data processing addendum needed

## Alternatives considered
- Sydney region
- Partner-hosted private cloud for Kairos only

## Impact
| Affected | Type |
|---|---|
| [[Kairos Retention Plan]] | Project |
| [[Singapore Data Residency]] | Project |
| [[Acme Cloud Platform]] | Product |

## Discussed in
- [[2026-10-21 Kairos QBR]]
- [[2026-11-04 APAC Account Escalation]]

## Related decisions
- [[ADR-001 Kubernetes for Cloud Platform]]

## Linked from
- [[Acme Glossary]]
- [[Acme HQ]]
- [[Information Security Policy]]
- [[Kairos Logistics]]
- [[Nimbus Cloud Services]]
- [[Tasman Ports]]
