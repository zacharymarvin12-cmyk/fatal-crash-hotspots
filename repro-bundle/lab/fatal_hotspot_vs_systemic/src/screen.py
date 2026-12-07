"""Outcome-blind power screen. Uses ONLY FARS 2016-2022 (never loads 2023/2024).
Pseudo-prospective split: information 2016-2020 -> pseudo-test 2021-2022 (same 2-yr length as the real test).
Prints SEs, counts and concentration only; pseudo-test point estimates are computed in memory and NOT printed or saved."""
import json, os, resource, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import pipeline as P
t0 = time.time()
feat = pd.read_pickle("data/cells_osm230101.pkl")
u = P.universe(feat)
cr, nbad = P.load_fars(range(2016, 2023))
assert cr.YEAR.max() <= 2022
info, ptest = list(range(2016, 2021)), [2021, 2022]
y_info = P.counts(u, cr, info); y_pt = P.counts(u, cr, ptest)
H = P.arm_history(u, cr, info, 1.0)
X = P.design(u); S = P.arm_systemic(u, y_info, 1e-4, X)
C = P.arm_eb(S, y_info, P.nb_k(y_info, S))
R = u.km_total.to_numpy(float)
out = {"n_cells": len(u), "n_counties": int(u.county.nunique()), "cells_by_state": u.state.value_counts().to_dict(),
       "fars_bad_coords_2016_2022_US": nbad, "events_info_total": int(y_info.sum()), "events_pseudotest_total": int(y_pt.sum())}
for q in (0.01, 0.05, 0.10):
    sel = {a: P.select_top(v, q) for a, v in dict(H=H, S=S, C=C, R=R).items()}
    for a, b in [("S", "H"), ("C", "H"), ("C", "S"), ("S", "R")]:
        r = P.boot_delta(sel[a], sel[b], y_pt, u.county.values, B=2000)
        out[f"se_{a}{b}_q{q}"] = round(r["se"], 5)
    out[f"overlap_SH_q{q}"] = round(float((sel["S"] & sel["H"]).sum() / sel["S"].sum()), 3)  # structure of rankings, not outcome
cw = pd.Series(y_info).groupby(u.county.values).sum().sort_values(ascending=False)  # info-period total events per county (pre-period)
out["county_weights_file"] = "outputs/screen_county_weights.csv"; cw.to_csv(out["county_weights_file"], header=["events_2016_2020"])
ru = resource.getrusage(resource.RUSAGE_SELF); out["cpu_s"] = round(ru.ru_utime + ru.ru_stime, 1); out["wall_s"] = round(time.time() - t0, 1)
json.dump(out, open("outputs/screen.json", "w"), indent=1); print(json.dumps(out, indent=1))
