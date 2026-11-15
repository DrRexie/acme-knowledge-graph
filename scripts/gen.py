import os, re, json, sys, collections, shutil
sys.path.insert(0, os.path.dirname(__file__))
from data import *

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Acme Inc")
L = lambda t: f"[[{t}]]"
D = lambda d: f"{d} Department"
FILES = collections.OrderedDict()
PEOPLE_BY = {p[0]: dict(name=p[0], role=p[1], dept=p[2], mgr=p[3], loc=p[4], start=p[5], bio=p[6]) for p in PEOPLE}
STAT = {"at-risk": "At Risk", "on-track": "On Track", "paused": "Paused", "in-progress": "In Progress"}
TODAY = "2026-11-14"

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def add(folder, title, fm, body, summary):
    assert title not in FILES, title
    fm = dict(title=title, **fm)
    FILES[title] = dict(folder=folder, fm=fm, body=body.strip() + "\n", summary=summary)

def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] * len(head)) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

def bullets(items): return "\n".join(f"- {i}" for i in items) if items else "- None"
def money(v): return f"${v:,.0f}"

# ---------- derived relations ----------
proj_team = collections.defaultdict(list)   # person -> [(proj, role)]
for pt, p in PROJECTS.items():
    for person, role in p["team"]:
        proj_team[person].append((pt, role))
meet_by_person = collections.defaultdict(list)
meet_by_proj = collections.defaultdict(list)
meet_by_adr = collections.defaultdict(list)
meet_by_client = collections.defaultdict(list)
for mt, m in MEETINGS.items():
    for a in m["attendees"]: meet_by_person[a].append(mt)
    for p in m["projects"]: meet_by_proj[p].append(mt)
    for a in m["adrs"]: meet_by_adr[a].append(mt)
    for c in m["clients"]: meet_by_client[c].append(mt)
proj_by_client = collections.defaultdict(list)
proj_by_product = collections.defaultdict(list)
proj_by_adr = collections.defaultdict(list)
for pt, p in PROJECTS.items():
    for c in p["clients"]: proj_by_client[c].append(pt)
    for pr in p["products"]: proj_by_product[pr].append(pt)
    for a in p["adrs"]: proj_by_adr[a].append(pt)
adr_by_person = collections.defaultdict(list)
adr_by_product = collections.defaultdict(list)
for at, a in ADRS.items():
    for d in a["deciders"]: adr_by_person[d].append(at)
    for pr in a["products"]: adr_by_product[pr].append(at)
reports = collections.defaultdict(list)
for n, p in PEOPLE_BY.items():
    if p["mgr"]: reports[p["mgr"]].append(n)
clients_by_product = collections.defaultdict(list)
for ct, c in CLIENTS.items():
    for pr in c["products"]: clients_by_product[pr].append(ct)

def person_projects(n): return [x for x in proj_team.get(n, [])]

# ---------- People ----------
for n, p in PEOPLE_BY.items():
    projs = person_projects(n)
    owned = [pt for pt, pj in PROJECTS.items() if pj["owner"] == n]
    status = "overloaded" if len(projs) >= 5 else "active"
    rows = [("Role", p["role"]), ("Department", L(D(p["dept"]))), ("Manager", L(p["mgr"]) if p["mgr"] else "Board of Directors"),
            ("Location", f"{p['loc']} ({L('Office Locations')})"), ("Start date", p["start"]), ("Active projects", len(projs))]
    body = f"# {n}\n\n> {p['role']}, {L(D(p['dept']))}, {p['loc']}\n\n" + table(["Field", "Value"], rows)
    body += f"\n\n## About\n{p['bio']}\n"
    if reports[n]:
        body += "\n## Direct reports\n" + bullets([f"{L(r)}, {PEOPLE_BY[r]['role']}" for r in reports[n]]) + "\n"
    body += "\n## Projects\n" + (table(["Project", "Role", "Status", "Owner"], [(L(pt), role, STAT[PROJECTS[pt]["status"]], L(PROJECTS[pt]["owner"])) for pt, role in projs]) if projs else "- No active project assignments") + "\n"
    if len(projs) >= 5:
        body += f"\n> [!warning] Overallocated\n> {n} is on {len(projs)} projects at once. See [[2026-11-06 Engineering Capacity Planning]].\n"
    accts = [ct for ct, c in CLIENTS.items() if c["owner"] == n]
    procs = [pt for pt, pr in PROCESSES.items() if pr["owner"] == n]
    prods = [pt for pt, pr in PRODUCTS.items() if pr["owner"] == n]
    if accts: body += "\n## Accounts owned\n" + bullets([f"{L(a)} ({CLIENTS[a]['health']})" for a in accts]) + "\n"
    if prods: body += "\n## Products owned\n" + bullets([L(x) for x in prods]) + "\n"
    if procs: body += "\n## Processes owned\n" + bullets([L(x) for x in procs]) + "\n"
    if adr_by_person[n]: body += "\n## Decisions\n" + bullets([f"{L(a)} ({ADRS[a]['status']})" for a in adr_by_person[n]]) + "\n"
    body += "\n## Meetings\n" + bullets([L(m) for m in meet_by_person[n]]) + "\n"
    if n in PERSON_NOTES: body += "\n## Notes\n" + bullets(PERSON_NOTES[n]) + "\n"
    add("02_People", n, dict(type="person", department=p["dept"], owner=p["mgr"] or n, status=status, date=TODAY,
        tags=["person", slug(p["dept"]), slug(p["loc"])] + (["overloaded"] if status == "overloaded" else [])),
        body, f"{p['role']} in {p['dept']}, {p['loc']}. {len(projs)} projects." + (" Overloaded." if status == "overloaded" else ""))

# ---------- Projects ----------
for pt, p in PROJECTS.items():
    clients = [c for c in p["clients"] if CLIENTS[c]["kind"] == "client"]
    vendors = [c for c in p["clients"] if CLIENTS[c]["kind"] == "vendor"]
    rows = [("Owner", L(p["owner"])), ("Department", L(D(p["dept"]))), ("Status", STAT[p["status"]]), ("Budget", p["budget"]),
            ("Start", p["start"]), ("Target", p["target"]),
            ("Products", ", ".join(L(x) for x in p["products"]) or "Internal"),
            ("Clients", ", ".join(L(x) for x in clients) or "None"), ("Vendors", ", ".join(L(x) for x in vendors) or "None")]
    body = f"# {pt}\n\n> {p['summary']}\n\n" + table(["Field", "Value"], rows)
    body += "\n\n## Team\n" + table(["Person", "Role", "Department", "Load"], [(L(n), r, L(D(PEOPLE_BY[n]["dept"])), f"{len(proj_team[n])} project" + ("s" if len(proj_team[n]) != 1 else "")) for n, r in p["team"]])
    body += "\n\n## Milestones\n" + table(["Milestone", "Due", "Status"], p["milestones"])
    body += "\n\n## Blockers\n" + bullets(p["blockers"])
    body += "\n\n## Decisions\n" + bullets([f"{L(a)} ({ADRS[a]['status']})" for a in p["adrs"]])
    body += "\n\n## Meetings\n" + bullets([L(m) for m in meet_by_proj[pt]])
    body += "\n\n## Next steps\n" + "\n".join(f"- [ ] {t} ({L(o)}, due {d})" for t, o, d in p["next"]) + "\n"
    add("03_Projects", pt, dict(type="project", department=p["dept"], owner=p["owner"], status=p["status"], date=TODAY,
        tags=["project", slug(p["dept"]), p["status"]]), body, f"{STAT[p['status']]}. {p['summary']}")

# ---------- Clients / vendors ----------
for ct, c in CLIENTS.items():
    is_v = c["kind"] == "vendor"
    rows = [("Type", "Vendor" if is_v else "Client"), ("Region", c["region"]), ("Annual spend" if is_v else "ARR", money(c["value"])),
            ("Health", f"**{c['health']}**"), ("Relationship owner", L(c["owner"])), ("Since", c["since"]),
            ("Contract end" if is_v else "Renewal", c["renewal"]), ("Products", ", ".join(L(x) for x in c["products"]))]
    body = f"# {ct}\n\n> {c['summary']}\n\n" + table(["Field", "Value"], rows)
    body += "\n\n## Health drivers\n" + bullets(c["drivers"])
    body += "\n\n## Related projects\n" + table(["Project", "Owner", "Status"], [(L(x), L(PROJECTS[x]["owner"]), STAT[PROJECTS[x]["status"]]) for x in proj_by_client[ct]])
    adrs = sorted({a for x in proj_by_client[ct] for a in PROJECTS[x]["adrs"] if ct in str(ADRS[a]) or a in ("ADR-006 APAC Data Residency in Singapore", "ADR-003 Dual-Source Gateway SoC", "ADR-008 Nimbus Three-Year Commit")})
    if adrs: body += "\n\n## Decisions affecting this account\n" + bullets([L(a) for a in adrs])
    body += "\n\n## Meetings\n" + bullets([L(m) for m in meet_by_client[ct]])
    body += "\n\n## Key contacts (external)\n" + bullets(c["contacts"])
    dept = "Operations" if is_v and ct != "Nimbus Cloud Services" else ("Engineering" if is_v else "Sales")
    add("06_Clients", ct, dict(type="vendor" if is_v else "client", department=dept, owner=c["owner"], status="active", date=TODAY,
        health=c["health"], value_usd=c["value"], tags=["vendor" if is_v else "client", c["health"].lower(), slug(c["region"].split(" ")[0])]),
        body, f"{'Vendor' if is_v else 'Client'}, {c['health']}, {'spend' if is_v else 'ARR'} {money(c['value'])}. {c['summary']}")

# ---------- Products ----------
for pt, p in PRODUCTS.items():
    rows = [("Product owner", L(p["owner"])), ("Department", L(D(p["dept"]))), ("Category", p["kind"]), ("Revenue", p["revenue"])]
    body = f"# {pt}\n\n> {p['summary']}\n\n" + table(["Field", "Value"], rows)
    body += "\n\n## Metrics\n" + table(["Metric", "Value"], p["metrics"])
    body += "\n\n## Roadmap\n" + table(["Item", "Timing"], p["roadmap"])
    body += "\n\n## Projects\n" + table(["Project", "Owner", "Status"], [(L(x), L(PROJECTS[x]["owner"]), STAT[PROJECTS[x]["status"]]) for x in proj_by_product[pt]])
    cl = clients_by_product[pt]
    body += "\n\n## Customers and suppliers\n" + table(["Account", "Type", "Health"], [(L(x), CLIENTS[x]["kind"].title(), CLIENTS[x]["health"]) for x in cl])
    body += "\n\n## Decisions\n" + bullets([L(a) for a in adr_by_product[pt]]) + "\n"
    add("07_Products", pt, dict(type="product", department=p["dept"], owner=p["owner"], status=p["status"], date=TODAY,
        tags=["product", slug(p["kind"])]), body, f"{p['kind']}, {p['revenue']}. {p['summary']}")

# ---------- ADRs ----------
for at, a in ADRS.items():
    rows = [("Status", a["status"].title()), ("Date", a["date"]), ("Owner", L(a["owner"])), ("Department", L(D(a["dept"]))),
            ("Deciders", ", ".join(L(x) for x in a["deciders"]))]
    body = f"# {at}\n\n" + table(["Field", "Value"], rows)
    body += f"\n\n## Context\n{a['context']}\n\n## Decision\n{a['decision']}\n\n## Consequences\n" + bullets(a["consequences"])
    body += "\n\n## Alternatives considered\n" + bullets(a["alternatives"])
    body += "\n\n## Impact\n" + table(["Affected", "Type"], [(L(x), "Project") for x in sorted(set(a["projects"]) | set(proj_by_adr[at]))] + [(L(x), "Product") for x in a["products"]])
    ms = sorted(set(a["meetings"]) | set(meet_by_adr[at]))
    body += "\n\n## Discussed in\n" + bullets([L(m) for m in ms])
    if a["related"]: body += "\n\n## Related decisions\n" + bullets([L(x) for x in a["related"]])
    add("08_Decisions", at, dict(type="decision", department=a["dept"], owner=a["owner"], status=a["status"], date=a["date"],
        tags=["adr", a["status"], slug(a["dept"])]), body, f"{a['status'].title()} {a['date']}. {a['decision']}")

# ---------- Meetings ----------
for mt, m in MEETINGS.items():
    rows = [("Date", m["date"]), ("Organizer", L(m["organizer"])), ("Department", L(D(m["dept"]))), ("Attendees", len(m["attendees"]))]
    body = f"# {mt}\n\n" + table(["Field", "Value"], rows)
    body += "\n\n## Attendees\n" + table(["Person", "Role", "Department"], [(L(x), PEOPLE_BY[x]["role"], L(D(PEOPLE_BY[x]["dept"]))) for x in m["attendees"]])
    rel = [L(x) for x in m["projects"]] + [L(x) for x in m["adrs"]] + [L(x) for x in m["clients"]]
    body += "\n\n## Related\n" + bullets([f"Projects: {', '.join(L(x) for x in m['projects'])}"] + ([f"Decisions: {', '.join(L(x) for x in m['adrs'])}"] if m["adrs"] else []) + ([f"Accounts: {', '.join(L(x) for x in m['clients'])}"] if m["clients"] else []))
    body += "\n\n## Notes\n" + bullets(m["notes"])
    body += "\n\n## Action items\n" + table(["Owner", "Action", "Due", "Status"], [(L(o), t, d, "Done" if d < "2026-11-14" else "Open") for o, t, d in m["actions"]]) + "\n"
    add("05_Meetings", mt, dict(type="meeting", department=m["dept"], owner=m["organizer"], status="held", date=m["date"],
        tags=["meeting", slug(m["dept"])]), body, f"Meeting on {m['date']}: " + " ".join(m["notes"][:2]))

# ---------- Processes ----------
for pt, p in PROCESSES.items():
    rows = [("Owner", L(p["owner"])), ("Department", L(D(p["dept"]))), ("Type", p["kind"]), ("Review cadence", "Annual"), ("Last reviewed", "2026-09-30")]
    body = f"# {pt}\n\n> {p['summary']}\n\n" + table(["Field", "Value"], rows)
    body += "\n\n## Procedure\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(p["steps"]))
    body += "\n\n## Related\n" + bullets([L(x) for x in p["links"]]) + "\n"
    add("04_Processes", pt, dict(type="process", department=p["dept"], owner=p["owner"], status="active", date="2026-09-30",
        tags=["process", slug(p["kind"]), slug(p["dept"])]), body, f"{p['kind']}. {p['summary']}")

# ---------- Departments ----------
for d in DEPTS:
    i = DEPT_INFO[d]
    ppl = [n for n, p in PEOPLE_BY.items() if p["dept"] == d]
    projs = [pt for pt, p in PROJECTS.items() if p["dept"] == d]
    rows = [("Head", L(i["head"])), ("Headcount", i["hc"]), ("FY2026 budget", f"${i['fy26']:.1f}M"), ("FY2027 request", f"${i['req']:.1f}M"),
            ("FY2027 target", f"${i['tgt']:.1f}M"), ("Gap to target", f"${i['req']-i['tgt']:+.1f}M")]
    body = f"# {D(d)}\n\n> {i['mission']}\n\n" + table(["Field", "Value"], rows)
    body += "\n\n## People in the vault\n" + table(["Person", "Role", "Manager", "Location"], [(L(n), PEOPLE_BY[n]["role"], L(PEOPLE_BY[n]["mgr"]) if PEOPLE_BY[n]["mgr"] else "Board", PEOPLE_BY[n]["loc"]) for n in ppl])
    body += "\n\n## Projects owned\n" + (table(["Project", "Owner", "Status"], [(L(x), L(PROJECTS[x]["owner"]), STAT[PROJECTS[x]["status"]]) for x in projs]) if projs else "- Sponsors cross-company work; see [[Company OKRs FY2026]]")
    xp = sorted({pt for n in ppl for pt, _ in proj_team[n]} - set(projs))
    if xp: body += "\n\n## Contributes to\n" + bullets([L(x) for x in xp])
    prods = [x for x, p in PRODUCTS.items() if p["dept"] == d]
    if prods: body += "\n\n## Products\n" + bullets([L(x) for x in prods])
    procs = [x for x, p in PROCESSES.items() if p["dept"] == d]
    if procs: body += "\n\n## Processes\n" + bullets([L(x) for x in procs])
    mts = [x for x, m in MEETINGS.items() if m["dept"] == d]
    if mts: body += "\n\n## Meetings run\n" + bullets([L(x) for x in mts])
    adrs = [x for x, a in ADRS.items() if a["dept"] == d]
    if adrs: body += "\n\n## Decisions\n" + bullets([L(x) for x in adrs])
    body += "\n\n## Key risks\n" + bullets(i["risks"])
    body += f"\n\nBack to {L('Acme HQ')} | {L('Org Chart')}\n"
    add("01_Departments", D(d), dict(type="department", department=d, owner=i["head"], status="active", date=TODAY,
        tags=["department", slug(d)]), body, f"{d}: {i['hc']} staff, FY2027 request ${i['req']}M vs target ${i['tgt']}M. {i['mission']}")

# ---------- Home ----------
tot = lambda k: sum(DEPT_INFO[d][k] for d in DEPTS)
hq = f"""# Acme HQ

> Acme Inc. builds the Acme Cloud Platform for industrial operations and the Sense line of IoT gateways and sensors. 412 people across Austin (HQ), London and Singapore. FY2026 subscription ARR $54.2M plus $14.8M hardware revenue.

## Start here
- {L('Org Chart')}
- {L('Company OKRs FY2026')}
- {L('Office Locations')}
- {L('Acme Glossary')}

## Departments
""" + table(["Department", "Head", "Headcount", "FY2027 request", "Target"], [(L(D(d)), L(DEPT_INFO[d]["head"]), DEPT_INFO[d]["hc"], f"${DEPT_INFO[d]['req']:.1f}M", f"${DEPT_INFO[d]['tgt']:.1f}M") for d in DEPTS]) + \
f"\n| **Total** | | **{tot('hc')}** | **${tot('req'):.1f}M** | **${tot('tgt'):.1f}M** |\n\n## Products\n" + \
table(["Product", "Owner", "Revenue"], [(L(p), L(PRODUCTS[p]["owner"]), PRODUCTS[p]["revenue"]) for p in PRODUCTS]) + \
"""

## What leadership is watching (November 2026)
1. **Phoenix is at risk.** [[Project Phoenix]] is six weeks behind; [[ADR-005 Phased Phoenix Cutover]] proposes moving GA to Q2 2027.
2. **One engineer is carrying too much.** [[Aisha Bello]] is on five projects; see [[2026-11-06 Engineering Capacity Planning]].
3. **Chip supply.** [[Silvercrest Semiconductor]] slipped SC-7 by ten weeks, delaying [[Sense Gateway G3 Launch]] and $3.1M of Q1 2027 revenue. Response: [[ADR-003 Dual-Source Gateway SoC]].
4. **APAC churn risk.** [[Kairos Logistics]] ($2.4M ARR) is Red; see [[Kairos Retention Plan]] and [[ADR-006 APAC Data Residency in Singapore]].
5. **Budget over target.** [[FY2027 Budget and Hiring Plan]] is $6.4M over; [[ADR-007 FY2027 Hiring Freeze]] is proposed.

## Accounts
""" + table(["Account", "Type", "Value", "Health"], [(L(c), CLIENTS[c]["kind"].title(), money(CLIENTS[c]["value"]), CLIENTS[c]["health"]) for c in CLIENTS]) + \
"\n\n## Recent decisions\n" + bullets([f"{L(a)} ({ADRS[a]['status']}, {ADRS[a]['date']})" for a in ADRS]) + \
"\n\n## Recent meetings\n" + bullets([L(m) for m in list(MEETINGS)[-5:]]) + "\n"
add("00_Home", "Acme HQ", dict(type="hub", department="Executive", owner="Leo Brandt", status="active", date=TODAY, tags=["hub", "home"]),
    hq, "Main hub: company overview, departments, products, accounts and the five storylines leadership is watching.")

def tree(n, depth=0):
    p = PEOPLE_BY[n]
    out = ["  " * depth + f"- {L(n)}, {p['role']} ({L(D(p['dept']))}, {p['loc']})"]
    for r in reports[n]: out += tree(r, depth + 1)
    return out
org = "# Org Chart\n\n> Reporting lines for the people in this vault. Full headcount is 412.\n\n" + "\n".join(tree("Dana Whitfield")) + \
    "\n\n## Leadership team\n" + table(["Leader", "Title", "Department"], [(L(DEPT_INFO[d]["head"]), PEOPLE_BY[DEPT_INFO[d]["head"]]["role"], L(D(d))) for d in DEPTS]) + \
    f"\n\nSee also {L('Office Locations')} and {L('Acme HQ')}.\n"
add("00_Home", "Org Chart", dict(type="hub", department="HR", owner="Grace Mwangi", status="active", date=TODAY, tags=["hub", "org"]),
    org, "Reporting tree for all 26 people and the leadership team.")

okrs = [
 ("O1. Re-platform for scale", "Priya Raman", [("Phoenix GA by 2026-12-15", "Project Phoenix", "Off track"), ("Uptime 99.9%", "Acme Cloud Platform", "Off track (99.71%)"), ("Cloud cost per tenant down 15%", "Cloud Cost Optimization", "At risk")]),
 ("O2. Win in industrial IoT hardware", "Rachel Kim", [("G3 ship in Q1 2027", "Sense Gateway G3 Launch", "Off track"), ("S2 battery life 5 years", "Sensor S2 Firmware 4.0", "On track"), ("Second source for every key part", "Supplier Diversification", "In progress")]),
 ("O3. Grow and keep customers", "James Calloway", [("Gross revenue retention 92%", "Kairos Retention Plan", "At risk"), ("Health score in CRM", "Customer Health Scoring", "In progress"), ("Two EMEA partners signed", "EMEA Channel Partner Program", "On track"), ("Insights attach rate 40%", "Acme Insights 2.0", "On track")]),
 ("O4. Operate efficiently", "Marcus Oyelaran", [("FY2027 plan at $62.0M", "FY2027 Budget and Hiring Plan", "At risk"), ("SOC 2 Type II clean report", "SOC 2 Type II Renewal", "On track")]),
]
ob = "# Company OKRs FY2026\n\n> Company objectives set by [[Dana Whitfield]] and tracked by [[Leo Brandt]].\n"
for o, own, krs in okrs:
    ob += f"\n## {o}\nOwner: {L(own)}\n\n" + table(["Key result", "Linked work", "Status"], [(k, L(w), s) for k, w, s in krs]) + "\n"
ob += f"\nSee {L('Performance Review Cycle')} for how OKRs feed reviews.\n"
add("00_Home", "Company OKRs FY2026", dict(type="hub", department="Executive", owner="Leo Brandt", status="active", date="2026-01-15", tags=["hub", "okr"]),
    ob, "Four FY2026 company objectives with key results linked to projects; Phoenix, G3 and retention KRs are off track.")

offices = [("Austin", "HQ, 1100 Congress Ave", 236, "Victor Novak", "Executive, Sales NA, Engineering, Finance, HR"),
           ("London", "Shoreditch, 3 floors (expansion paused)", 98, "Tomasz Kowalczyk", "Platform Engineering, EMEA Sales, Product"),
           ("Singapore", "One-North", 78, "Wei Jie Ng", "APAC Sales, Hardware, Supply Chain, Data")]
offb = "# Office Locations\n\n" + table(["Office", "Address", "Headcount", "Site lead", "Main teams"], [(o, a, h, L(s), t) for o, a, h, s, t in offices])
for o, *_ in offices:
    offb += f"\n\n## {o}\n" + bullets([L(n) for n, p in PEOPLE_BY.items() if p["loc"] == o])
offb += f"\n\n## Notes\n- London growth plan is on hold: {L('London Office Expansion')}.\n- Expense limits by office: {L('Expense Policy')}.\n"
add("00_Home", "Office Locations", dict(type="hub", department="Operations", owner="Victor Novak", status="active", date=TODAY, tags=["hub", "offices"]),
    offb, "Austin (236), London (98) and Singapore (78) offices, site leads and who sits where.")

gloss = [("ADR", "Architecture or business decision record, see [[ADR-001 Kubernetes for Cloud Platform]] for the format."),
 ("ARR", "Annual recurring revenue from subscriptions."), ("CAB", "Change advisory board, see [[Change Management Policy]]."),
 ("EVT, DVT, PVT", "Engineering, design and production validation builds for hardware, see [[Sense Gateway G3 Launch]]."),
 ("G3", "Third-generation [[Acme Sense Gateway]]."), ("Health score", "Red, Yellow or Green account rating from [[Customer Health Scoring]]."),
 ("OTA", "Over-the-air firmware update, see [[Sensor S2 Firmware 4.0]]."), ("P1", "Highest incident severity, see [[Incident Response Runbook]]."),
 ("Phoenix", "Code name for the platform re-platform, [[Project Phoenix]]."), ("QBR", "Quarterly business review, for example [[2026-10-21 Kairos QBR]]."),
 ("RMA", "Return merchandise authorization, see [[Hardware RMA Process]]."), ("SC-7", "Silvercrest SoC used in the G3, see [[Silvercrest Semiconductor]]."),
 ("SoC", "System on chip."), ("SOC 2", "Security audit standard, see [[SOC 2 Type II Renewal]]."),
 ("Residency", "Keeping customer data in a named region, see [[ADR-006 APAC Data Residency in Singapore]]."),
 ("Deal desk", "Discount and terms approval, see [[Deal Desk and Discount Approval]].")]
add("00_Home", "Acme Glossary", dict(type="hub", department="Executive", owner="Leo Brandt", status="active", date=TODAY, tags=["hub", "glossary"]),
    "# Acme Glossary\n\n" + table(["Term", "Meaning"], gloss) + f"\n\nNew here? Start at {L('Acme HQ')} and {L('Employee Onboarding Checklist')}.\n",
    "Definitions of Acme acronyms and code names with links to where each is used.")

# ---------- links, backlinks, validation ----------
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
def outlinks(t): return [x for x in dict.fromkeys(LINK.findall(FILES[t]["body"])) if x != t]
broken = [(t, x) for t in FILES for x in outlinks(t) if x not in FILES]
assert not broken, broken[:10]
for _ in range(2):
    inbound = collections.defaultdict(set)
    for t in FILES:
        for x in outlinks(t): inbound[x].add(t)
    for t in FILES:
        missing = sorted(s for s in inbound[t] if s not in outlinks(t))
        if missing:
            FILES[t]["body"] = FILES[t]["body"].rstrip() + "\n\n## Linked from\n" + bullets([L(s) for s in missing]) + "\n"
inbound = collections.defaultdict(set)
for t in FILES:
    for x in outlinks(t): inbound[x].add(t)
orphans = [t for t in FILES if not inbound[t]]
oneway = [(a, b) for a in FILES for b in outlinks(a) if a not in outlinks(b)]
all_text = "".join(FILES[t]["body"] + json.dumps(FILES[t]["fm"]) for t in FILES)
assert "\u2014" not in all_text and "\u2013" not in all_text, "dash found"
total_links = sum(len(LINK.findall(FILES[t]["body"])) for t in FILES)
unique_pairs = {tuple(sorted((a, b))) for a in FILES for b in outlinks(a)}

def yaml_val(v):
    if isinstance(v, list): return "[" + ", ".join(v) + "]"
    if isinstance(v, int): return str(v)
    s = str(v)
    return f'"{s}"' if re.search(r"[:#\[\]{}&*!|>'\"%@`,]", s) or s[:1].isdigit() else s

if os.path.exists(ROOT): shutil.rmtree(ROOT)
for t, f in FILES.items():
    os.makedirs(f"{ROOT}/{f['folder']}", exist_ok=True)
    fm = "---\n" + "\n".join(f"{k}: {yaml_val(v)}" for k, v in f["fm"].items()) + "\n---\n\n"
    with open(f"{ROOT}/{f['folder']}/{t}.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(fm + f["body"])

json.dump([dict(t=t, f=f["folder"], fm=f["fm"], md=f["body"], s=f["summary"], out=outlinks(t)) for t, f in FILES.items()],
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vault.json"), "w"), ensure_ascii=False)

cnt = collections.Counter(f["folder"] for f in FILES.values())
print("files", len(FILES), dict(sorted(cnt.items())))
print("wikilinks", total_links, "unique linked pairs", len(unique_pairs))
print("broken", len(broken), "orphans", orphans, "one-way", len(oneway))
print("project load", sorted(((len(v), k) for k, v in proj_team.items()), reverse=True)[:5])
print("no meetings", [n for n in PEOPLE_BY if not meet_by_person[n]])
