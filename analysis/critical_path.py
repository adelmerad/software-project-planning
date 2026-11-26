"""Recompute the critical path of the MS Project plan (forward + backward pass) and test fixes.

project.json is an export of the .mpp file made with MPXJ (https://www.mpxj.org).
Run: python analysis/critical_path.py
"""
import json
from pathlib import Path
from datetime import date, timedelta

d = json.load(open(Path(__file__).with_name("project.json"), encoding="utf-8"))
DAY = 28800  # seconds in an 8-hour working day

tasks = {t["unique_id"]: t for t in d["tasks"] if t.get("unique_id") and not t.get("summary")}
dur = {u: (t.get("duration") or 0) // DAY for u, t in tasks.items()}
links = [(p["predecessor_task_unique_id"], u, p["type"]) for u, t in tasks.items() for p in (t.get("predecessors") or [])]

def cpm(links, dur):
    succ, pred = {}, {}
    for a, b, k in links:
        succ.setdefault(a, []).append((b, k)); pred.setdefault(b, []).append((a, k))
    order, seen = [], set()
    def visit(u):
        if u in seen: return
        seen.add(u)
        for a, _ in pred.get(u, []): visit(a)
        order.append(u)
    for u in dur: visit(u)
    es, ef = {}, {}
    for u in order:  # forward pass
        es[u] = max([ef[a] if k == "FS" else es[a] for a, k in pred.get(u, [])], default=0)
        ef[u] = es[u] + dur[u]
    end = max(ef.values())
    ls, lf = {}, {}
    for u in reversed(order):  # backward pass
        lf[u] = min([ls[b] if k == "FS" else ls[b] + dur[u] for b, k in succ.get(u, [])], default=end)
        ls[u] = lf[u] - dur[u]
    return es, ef, ls, lf, end

def name(u): return tasks[u]["name"]

es, ef, ls, lf, end = cpm(links, dur)
print(f"Project length: {end} working days")
ok = True
for u in sorted(tasks, key=lambda u: (es[u], u)):
    slack = ls[u] - es[u]
    ms_slack = (tasks[u].get("total_slack") or 0) // DAY
    ms_crit = bool(tasks[u].get("critical"))
    match = slack == ms_slack and (slack == 0) == ms_crit
    ok &= match
    print(f"{tasks[u]['outline_number']:>4} {name(u)[:48]:48} ES {es[u]:>3} EF {ef[u]:>3} slack {slack:>3} {'CRIT' if slack == 0 else '    '} {'=' if match else 'MISMATCH ms=' + str(ms_slack)}")
print("Matches MS Project:", ok)

# Fix 1: the "final execution schedule" milestone (uid 7) must come before tools setup (uid 16)
es2, ef2, ls2, lf2, end2 = cpm(links + [(7, 16, "FS")], dur)
print(f"\nFix 1 (link milestone 1.6 -> 3.1): length {end2}, planning slack {ls2[3] - es2[3]} days (was {ls[3] - es[3]})")

# Bureau d'etudes load (capacity 200%)
res = {r.get("unique_id"): r.get("name") for r in d["resources"]}
load = {}
for a in d["assignments"]:
    u, r = a["task_unique_id"], res.get(a.get("resource_unique_id"))
    if r and u in tasks:
        for day in range(es[u], ef[u]): load[(r, day)] = load.get((r, day), 0) + a["assignment_units"]
cap = {r.get("name"): max(x["units"] for x in r["availability_table"]) for r in d["resources"] if r.get("name")}
over = {}
for (r, day), v in load.items():
    if v > cap[r]: over.setdefault(r, []).append((day, v))
for r, days in over.items():
    print(f"Overallocated: {r} at {max(v for _, v in days):.0f}% for {len(days)} days (capacity {cap[r]:.0f}%), days {min(x for x, _ in days)}-{max(x for x, _ in days)}")

# Fix 2a: level by doing 2.4 (uid 12) after 2.3 (uid 11)
_, _, _, _, end3 = cpm(links + [(11, 12, "FS")], dur)
print(f"Fix 2a (database design after module design): length {end3} (+{end3 - end})")

# Calendar: working-day index -> date, with and without religious holidays
cal = d["calendars"][0]
fixed = {date.fromisoformat(e["from"]) for e in cal["exceptions"]}
religious = {  # estimated, the exact day depends on the moon sighting
    "Eid al-Fitr 2027": ["2027-03-10", "2027-03-11"], "Eid al-Adha 2027": ["2027-05-16", "2027-05-17"],
    "Awal Muharram 2027": ["2027-06-06"], "Achoura 2027": ["2027-06-15"], "Mawlid 2027": ["2027-08-15"],
    "Eid al-Fitr 2028": ["2028-02-27", "2028-02-28"], "Eid al-Adha 2028": ["2028-05-05", "2028-05-06"],
    "Awal Muharram 2028": ["2028-05-25"], "Achoura 2028": ["2028-06-03"],
}
rel = {date.fromisoformat(x) for v in religious.values() for x in v}
def working(day, holidays): return day.weekday() not in (4, 5) and day not in holidays  # Fri, Sat off
def finish(n, holidays, start=date(2027, 1, 3)):
    day, count = start, 0
    while True:
        if working(day, holidays):
            count += 1
            if count == n: return day
        day += timedelta(1)
print("\nEnd date, plan calendar :", finish(end, fixed))
lost = sorted(x for x in rel if working(x, fixed) and x <= date(2028, 6, 22))
print("Religious holidays on working days before the end:", len(lost), [str(x) for x in lost])
print("End date, with them     :", finish(end, fixed | rel))
print("End date, fix 2a + them :", finish(end3, fixed | rel))
