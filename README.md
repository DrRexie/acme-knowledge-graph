# Acme Inc. Knowledge Graph

A fictional company vault for Acme Inc. (B2B SaaS plus industrial IoT hardware, about 400 staff, offices in Austin, London and Singapore), written as 102 linked markdown notes, plus an interactive knowledge graph page built on top of it.

## Contents

| Path | What it is |
|---|---|
| `Acme Inc/` | 102 Obsidian-style notes with YAML frontmatter and `[[wikilinks]]` |
| `artifact/index.html` | Self-contained knowledge graph page (d3 force graph, notes, insights, Ask the graph chat) |
| `scripts/` | Generator: `data.py` (content), `gen.py` (builds notes and validates links), `template.html` (page template) |

## Vault structure

| Folder | Files |
|---|---|
| 00_Home | 5 |
| 01_Departments | 8 |
| 02_People | 26 |
| 03_Projects | 15 |
| 04_Processes | 15 |
| 05_Meetings | 12 |
| 06_Clients | 8 (5 clients, 3 vendors) |
| 07_Products | 5 |
| 08_Decisions | 8 (ADR-001 to ADR-008) |

Validation: 1,926 wikilinks across 785 linked pairs, 0 broken links, 0 orphan files, every link has a link back.

Open `Acme Inc/00_Home/Acme HQ.md` first.

## Storylines

- Project Phoenix, the flagship re-platform, is six weeks behind and at risk.
- Aisha Bello, a staff engineer, is allocated to five projects.
- A Silvercrest chip delay pushes the G3 gateway and puts $3.1M of Q1 2027 revenue at risk.
- Kairos Logistics, a key APAC client ($2.4M ARR), is a Red churn risk.
- The FY2027 budget is $6.4M over target and a hiring freeze is proposed.

## Regenerating

```bash
cd scripts
python3 gen.py   # writes the notes and vault.json, prints link and orphan checks
```

The "Ask the graph" tab uses Claude's artifact `sample` capability, so it works only when the page is opened as a Claude artifact. The graph, notes and insights work in any browser.
