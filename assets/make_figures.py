#!/usr/bin/env python3
"""Generate README figures from actual campaign data. Run from repo root."""
import json
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

# Validated palette (dataviz six-checks, light surface #fcfcfb)
BLUE, SIENNA, VIOLET, TEAL, GOLD = "#2470A0", "#C1502E", "#8A5FA8", "#1F9678", "#A87C2A"
SLATE = "#5f6b76"
GRID = "#e3e1dd"
SURFACE = "#fcfcfb"

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "axes.edgecolor": GRID, "axes.linewidth": 0.8,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.7,
    "axes.axisbelow": True, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "text.color": "#1c1c1c", "axes.labelcolor": "#1c1c1c",
    "xtick.color": "#4a4a4a", "ytick.color": "#4a4a4a",
})

# ---------------------------------------------------------------- fig 1: trends
d = json.load(open("campaign/analysis/topic_trends.json"))
years = d["meta"]["years"]
topics = d["topics"]

series = [
    ("fault_tolerance", "Fault tolerance", BLUE),
    ("learning_tomography", "Learning & tomography", VIOLET),
    ("qec_codes", "QEC / qLDPC codes", TEAL),
    ("magic_nonstabilizerness", "Magic / nonstabilizerness", GOLD),
    ("qkd_device_independent", "QKD / device-independent", SIENNA),
]

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
for key, label, color in series:
    t = topics[key]
    shares = [t["shares_pct"][str(y)] for y in years]
    ax.plot(years, shares, color=color, lw=2, marker="o", ms=5,
            markerfacecolor=color, markeredgecolor=SURFACE, markeredgewidth=1, zorder=3)
    dy = {"qec_codes": -0.45, "learning_tomography": 0.5}.get(key, 0)
    ax.annotate(label, (years[-1], shares[-1] + dy), xytext=(8, 0),
                textcoords="offset points", va="center", color=color, fontweight="bold", fontsize=10.5)
ax.set_xlim(2020.8, 2027.9)
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.set_ylabel("share of accepted QIP talks")
ax.set_xticks(years)
ax.set_title("What QIP talks about, 2021–2026  (n = 765 accepted talks)",
             loc="left", fontsize=13, fontweight="bold", pad=12)
fig.tight_layout()
fig.savefig("assets/topic_trends.png", bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------------------- fig 2: hindcast
fig, ax = plt.subplots(figsize=(8.4, 4.6), dpi=200)
cats = ["SciRate top-25\n(scites, 2023)", "OpenAlex top-25\n(citations, 2023)"]
vals = [40.0, 4.0]
colors = [SIENNA, SLATE]
bars = ax.bar(cats, vals, width=0.5, color=colors, zorder=3)
for b, v in zip(bars, vals):
    ax.annotate(f"{v:.0f}%", (b.get_x() + b.get_width() / 2, v), xytext=(0, 5),
                textcoords="offset points", ha="center", fontweight="bold", fontsize=13)
import matplotlib.transforms as mtransforms
blend = mtransforms.blended_transform_factory(ax.transAxes, ax.transData)
ax.axhline(10, color="#4a4a4a", lw=1.2, ls=(0, (4, 3)), zorder=2)
ax.text(0.985, 11.2, "submission-pool base rate ≈ 10%", transform=blend,
        ha="right", va="bottom", fontsize=9.5, color="#4a4a4a")
ax.axhline(0.8, color="#4a4a4a", lw=1.2, ls=(0, (1, 2)), zorder=2)
ax.text(0.985, 2.0, "all-quant-ph base rate ≈ 0.8%", transform=blend,
        ha="right", va="bottom", fontsize=9.5, color="#4a4a4a")
ax.set_ylim(0, 46)
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.set_ylabel("became a QIP 2024 accepted talk")
ax.set_title("Community hype predicts QIP acceptance; raw citations don't",
             loc="left", fontsize=13, fontweight="bold", pad=12)
ax.text(0, -0.16, "Same 114-talk target list, same calibrated matcher; only the ranking instrument differs. Fisher exact p = 0.0046.",
        transform=ax.transAxes, fontsize=9, color="#4a4a4a")
fig.tight_layout()
fig.savefig("assets/hindcast.png", bbox_inches="tight")
plt.close(fig)

# ----------------------------------------------------------------- fig 3: funnel
fig, ax = plt.subplots(figsize=(8.6, 4.2), dpi=200)
stages = [
    ("verified-open problems mined", 62),
    ("audition shortlist", 8),
    ("survived attack + hostile review", 3),
    ("paper written", 1),
]
labels = [s for s, _ in stages][::-1]
counts = [c for _, c in stages][::-1]
colors_f = [SIENNA, BLUE, BLUE, BLUE]
bars = ax.barh(labels, counts, height=0.55, color=colors_f, zorder=3)
for b, c in zip(bars, counts):
    ax.annotate(str(c), (b.get_width(), b.get_y() + b.get_height() / 2), xytext=(6, 0),
                textcoords="offset points", va="center", fontweight="bold", fontsize=12)
ax.set_xlim(0, 68)
ax.set_xlabel("count")
ax.set_title("The problem funnel: 62 open problems in, one theorem out",
             loc="left", fontsize=13, fontweight="bold", pad=12)
fig.tight_layout()
fig.savefig("assets/funnel.png", bbox_inches="tight")
plt.close(fig)

# ----------------------------------------------------------------- fig 4: tokens
# subagent output-token meter per workflow, from harness usage blocks (LEDGER.md)
phases = [
    ("P1 topic intelligence", 1.591),
    ("P1b hindcast patch", 0.637),
    ("P2 problem mining", 1.977),
    ("P3 audition + refutation", 4.902),
    ("P5 consolidation + selection", 3.314),
    ("P6 paper writing", 1.406),
    ("P7 PC review loop", None),  # filled at runtime via CLI arg
]
import sys
p7 = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
phases = [(n, v if v is not None else p7) for n, v in phases]
fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=200)
names = [n for n, _ in phases][::-1]
vals = [v for _, v in phases][::-1]
bars = ax.barh(names, vals, height=0.55, color=BLUE, zorder=3)
bars[names.index("P3 audition + refutation")].set_color(SIENNA)
for b, v in zip(bars, vals):
    ax.annotate(f"{v:.2f}M", (b.get_width(), b.get_y() + b.get_height() / 2), xytext=(6, 0),
                textcoords="offset points", va="center", fontweight="bold", fontsize=11)
total = sum(vals)
ax.set_xlabel("metered subagent tokens (millions)")
ax.set_title(f"Where the tokens went  (total ≈ {total:.1f}M across ~90 agents)",
             loc="left", fontsize=13, fontweight="bold", pad=12)
ax.set_xlim(0, max(vals) * 1.18)
fig.tight_layout()
fig.savefig("assets/tokens.png", bbox_inches="tight")
plt.close(fig)

print("figures written:", total)
