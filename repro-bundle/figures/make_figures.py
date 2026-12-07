#!/usr/bin/env python3
"""Figures for the fatal_hotspot_vs_systemic internal note. Numbers from outputs/results.json only."""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

ROOT = Path("/workspace/lab/fatal_hotspot_vs_systemic")
OUT = Path(__file__).resolve().parent
with open(ROOT / "outputs/results.json") as f:
    R = json.load(f)

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.linewidth": 0.6,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# Colorblind-safe (Okabe–Ito)
COLS = {
    "S": "#0072B2",
    "C": "#009E73",
    "R": "#CC79A7",
    "H": "#D55E00",
    "RAND": "#999999",
    "NULL": "#E69F00",
}

# ----- Figure 1: primary captures -----
caps = dict(R["primary"]["captures"])
caps["NULL"] = R["sensitivities"]["NULL_S_permuted_features"]["captures"]["S"]
order = ["S", "C", "R", "H", "NULL", "RAND"]
labels = {
    "S": "S  OSM GLM",
    "C": "C  EB blend",
    "R": "R  road-km",
    "H": "H  fatal history",
    "NULL": "NULL  permuted OSM",
    "RAND": "RAND  random",
}
vals = [caps[k] for k in order]

fig, ax = plt.subplots(figsize=(6.4, 2.70))
y = np.arange(len(order))[::-1]
bars = ax.barh(y, vals, color=[COLS[k] for k in order], height=0.72, edgecolor="none")
ax.axvline(0.05, color="#333333", lw=0.8, ls="--", zorder=0)
ax.set_yticks(y)
ax.set_yticklabels([labels[k] for k in order])
ax.set_xlabel("Share of 2023–24 fatal crashes in the top 5% of 1 km cells (capture)")
ax.set_xlim(0, 0.55)
ax.set_xticks([0, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50])
for yi, v in zip(y, vals):
    ax.text(v + 0.008, yi, f"{v:.4f}", va="center", ha="left", fontsize=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", color="#eeeeee", lw=0.6)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(OUT / "primary_captures.pdf")
fig.savefig(OUT / "primary_captures.png", dpi=160)
plt.close()

# ----- Figure 2: S-H forest across primary + sensitivities -----
# Display name, key in sensitivities or 'primary'
rows = [
    ("Primary (q = 5%, 1 km)", None),
    ("q = 10%", "q0.1"),
    ("q = 1% (not core)", "q0.01"),
    (r"H with $\sigma$ = 0 (raw counts)", "H_sigma0.0"),
    ("H from 2020–22 only", "H_3yr_2020_2022"),
    ("S = HGB, county cross-fit", "S_hgb_countyCV"),
    ("2023 test year only", "test_2023_only"),
    ("2024 test year only", "test_2024_only"),
    ("Exclude Interstate (FUNC_SYS = 1)", "excl_interstate_FUNC_SYS1"),
    ("Exclude geocode-repeat crashes", "excl_repeat_coords"),
    ("2 km cells", "cells_2km"),
    ("Pedestrian crashes only (descriptive)", "peds_only_DESCRIPTIVE"),
    ("Alabama only", "state_AL_STRATUM"),
    ("Mississippi only", "state_MS_STRATUM"),
    ("South Carolina only", "state_SC_STRATUM"),
    ("Tennessee only", "state_TN_STRATUM"),
]

ests, los, his, names = [], [], [], []
for name, key in rows:
    src = R["primary"] if key is None else R["sensitivities"][key]
    d = src["deltas"]["S-H"]
    names.append(name)
    ests.append(d["est"] * 100)
    los.append(d["lo"] * 100)
    his.append(d["hi"] * 100)

ests, los, his = map(np.array, (ests, los, his))
n = len(names)
y = np.arange(n)[::-1]

# colour: primary dark, core-ish blue, inconclusive (CI crosses 0 or est < 3 with note) grey/orange
# Just use one color; mark primary with a larger marker.
fig, ax = plt.subplots(figsize=(6.4, 5.05))
ax.axvline(0, color="#333333", lw=0.7)
ax.axvline(3, color="#0072B2", lw=0.7, ls="--")
for i, (yi, e, lo, hi) in enumerate(zip(y, ests, los, his)):
    is_primary = i == 0
    color = "#0072B2" if is_primary else "#444444"
    ax.plot([lo, hi], [yi, yi], color=color, lw=1.6 if is_primary else 1.1, solid_capstyle="butt")
    ax.plot(e, yi, "o", color=color, ms=5.5 if is_primary else 4.0, zorder=3)
    ax.text(max(hi, e) + 0.35, yi, f"{e:+.1f} [{lo:+.1f}, {hi:+.1f}]", va="center", fontsize=6.5, color=color)

ax.set_yticks(y)
ax.set_yticklabels(names)
ax.set_xlabel("S − H capture difference (percentage points), 95% county-bootstrap CI")
ax.set_xlim(-4.5, 22)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", color="#eeeeee", lw=0.6)
ax.set_axisbelow(True)
# annotations for the two reference lines, placed in the top margin area
ax.text(0, n - 0.35 + 0.15, "0", ha="center", va="bottom", fontsize=7, color="#333333")
ax.text(3, n - 0.35 + 0.15, "3 pp margin", ha="center", va="bottom", fontsize=7, color="#0072B2")
fig.tight_layout()
fig.savefig(OUT / "sh_forest.pdf")
fig.savefig(OUT / "sh_forest.png", dpi=160)
plt.close()
print("wrote", OUT / "primary_captures.pdf", "and", OUT / "sh_forest.pdf")
