"""Génère docs/gantt.png et docs/surcharge-conception.png à partir de docs/plan.json.

Usage : python scripts/charts.py docs/plan.json docs
"""
import json, sys
from datetime import datetime, timedelta
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

src, outdir = sys.argv[1], sys.argv[2]
d = json.load(open(src, encoding="utf-8"))

CRIT, NORM, SUMM = "#dc3c3d", "#257de0", "#191919"
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "Segoe UI", "font.size": 9, "text.color": INK,
                     "axes.edgecolor": AXIS, "xtick.color": INK2, "ytick.color": INK})
MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
fmt_mois = lambda x, _: (lambda dt: f"{MOIS[dt.month-1]}\n{dt.year}" if dt.month == 1 else MOIS[dt.month-1])(mdates.num2date(x))
P = lambda s: datetime.strptime(s, "%Y-%m-%d %H:%M")

# ---------- Gantt ----------
tasks = [t for t in d["tasks"] if t["id"] != 1]
cap = {r["name"]: r["max"] for r in d["resources"]}
def overlap(a, b):
    return P(a["start"]) <= P(b["finish"]) and P(b["start"]) <= P(a["finish"])
over_ids = set()
for t in tasks:
    for a in (t["res"] or []):
        load = sum(b["u"] for u in tasks if overlap(t, u) for b in (u["res"] or []) if b["r"] == a["r"])
        if load > cap[a["r"]]:
            over_ids.add(t["id"])
for t in tasks:
    t["overalloc"] = t["id"] in over_ids
n = len(tasks)
fig, ax = plt.subplots(figsize=(13, 0.28 * n + 1.6), dpi=150)
for i, t in enumerate(tasks):
    s, f = P(t["start"]), P(t["finish"])
    if t["milestone"]:
        ax.plot(s, i, marker="D", ms=7, color=CRIT if t["critical"] else NORM, mec="white", mew=1.2, zorder=3)
    elif t["summary"]:
        h = 0.32 if t["level"] == 2 else 0.22
        ax.barh(i, f - s, left=s, height=h, color=SUMM if t["level"] == 2 else "#666666", zorder=2)
    else:
        ax.barh(i, f - s, left=s, height=0.62, color=CRIT if t["critical"] else NORM, zorder=2,
                edgecolor="white", linewidth=1)
        if t["overalloc"]:
            lab = ", ".join(a["r"] + (f" {a['u']}%" if a["u"] != 100 else "") for a in t["res"])
            ax.text(f + timedelta(days=4), i, f"{lab}  ▲ surcharge", va="center", fontsize=7.5, color=CRIT, fontweight="bold")
    if not t["summary"] and not t["milestone"] and t["res"]:
        lab = ", ".join(a["r"] + (f" {a['u']}%" if a["u"] != 100 else "") for a in t["res"])
        if not t["overalloc"]:
            ax.text(f + timedelta(days=4), i, lab, va="center", fontsize=7, color=INK2)

labels = []
for t in tasks:
    ind = "    " * (t["level"] - 2)
    labels.append(f"{ind}{t['wbs'][2:] if t['wbs'].startswith('1.') else t['wbs']}  {t['name']}")
ax.set_yticks(range(n), labels)
for lbl, t in zip(ax.get_yticklabels(), tasks):
    if t["summary"]:
        lbl.set_fontweight("bold")
ax.invert_yaxis()
ax.set_ylim(n - 0.4, -0.6)
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(plt.FuncFormatter(fmt_mois))
ax.xaxis.tick_top()
ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
for sp in ["right", "bottom", "left"]:
    ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.set_xlim(P(d["tasks"][0]["start"]) - timedelta(days=5), P(d["tasks"][0]["finish"]) + timedelta(days=75))
ax.legend(handles=[Patch(color=CRIT, label="Tâche critique"), Patch(color=NORM, label="Tâche avec marge"),
                   Patch(color=SUMM, label="Phase / sous-phase"),
                   Line2D([], [], marker="D", ls="", color=CRIT, mec="white", ms=7, label="Jalon")],
          loc="upper center", bbox_to_anchor=(0.5, 0), ncol=4, frameon=False)
fig.tight_layout()
fig.savefig(f"{outdir}/gantt.png", facecolor="white")

# ---------- Charge de l'équipe de conception ----------
RES, CAP = "Equipe de conception", 200
iv = []
for t in d["tasks"]:
    for a in (t["res"] or []):
        if a["r"] == RES:
            iv.append((P(t["start"]).date(), P(t["finish"]).date(), a["u"], t["id"]))
day0, day1 = datetime(2027, 1, 1).date(), datetime(2027, 9, 1).date()
days, load = [], []
x = day0
while x <= day1:
    days.append(x)
    load.append(sum(u for s, f, u, _ in iv if s <= x <= f))
    x += timedelta(days=1)
fig, ax = plt.subplots(figsize=(11, 3.6), dpi=150)
ax.fill_between(days, load, step="post", color=NORM, alpha=0.25, linewidth=0)
ax.step(days, load, where="post", color=NORM, linewidth=2, label="Charge planifiée")
over = [max(l, CAP) if l > CAP else CAP for l in load]
ax.fill_between(days, CAP, over, step="post", color=CRIT, alpha=0.85, linewidth=0, label="Surcharge (au-delà de 200 %)")
ax.axhline(CAP, color=INK, linestyle=(0, (4, 3)), linewidth=1.2)
ax.text(days[-1], CAP + 8, "Capacité : 2 personnes (200 %)", ha="right", va="bottom", fontsize=8.5, color=INK)
ax.annotate("Tâches 16 (200 %) + 17 (100 %)\n= 300 % du 1er mars au 25 avril 2027",
            xy=(datetime(2027, 4, 20).date(), 255), xytext=(datetime(2027, 5, 12).date(), 270),
            fontsize=8.5, color=INK, va="center", arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
ax.set_ylim(0, 340)
ax.set_yticks([0, 100, 200, 300], ["0 %", "100 %", "200 %", "300 %"])
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(plt.FuncFormatter(fmt_mois))
ax.grid(axis="y", color=GRID, linewidth=0.8)
for sp in ["top", "right", "left"]:
    ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.set_title("Équipe de conception : charge planifiée en 2027", loc="left", fontsize=11, fontweight="bold", pad=12)
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.12), ncol=2, frameon=False)
fig.tight_layout()
fig.savefig(f"{outdir}/surcharge-conception.png", facecolor="white")
print("ok")
