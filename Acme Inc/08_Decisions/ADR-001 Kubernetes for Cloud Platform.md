---
title: ADR-001 Kubernetes for Cloud Platform
type: decision
department: Engineering
owner: Priya Raman
status: accepted
date: "2026-02-10"
tags: [adr, accepted, engineering]
---

# ADR-001 Kubernetes for Cloud Platform

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-02-10 |
| Owner | [[Priya Raman]] |
| Department | [[Engineering Department]] |
| Deciders | [[Priya Raman]], [[Tomasz Kowalczyk]], [[Oliver Grant]] |

## Context
The VM-based monolith cannot scale tenants independently, deploys take four hours and regional expansion needs a full stack copy.

## Decision
Run the Cloud Platform as containerized services on managed Kubernetes in each region, with infrastructure as code.

## Consequences
- Enables per-region clusters, including Singapore
- Requires new SOC 2 controls for cluster access
- Dual running of old and new stacks raises Nimbus cost until cutover

## Alternatives considered
- Lift and shift to larger VMs
- Serverless rewrite

## Impact
| Affected | Type |
|---|---|
| [[Project Phoenix]] | Project |
| [[Singapore Data Residency]] | Project |
| [[Acme Cloud Platform]] | Product |

## Discussed in
- None

## Linked from
- [[ADR-002 Kafka Event Streaming]]
- [[ADR-005 Phased Phoenix Cutover]]
- [[ADR-006 APAC Data Residency in Singapore]]
- [[Acme Glossary]]
- [[Acme HQ]]
