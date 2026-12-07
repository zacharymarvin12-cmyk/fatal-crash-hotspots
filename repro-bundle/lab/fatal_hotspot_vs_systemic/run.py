"""Registered run: fatal_hotspot_vs_systemic. Usage: OMP_NUM_THREADS=1 nice -n 19 .venv/bin/python run.py --run
Refuses to load test-window outcomes (FARS 2023-2024) unless CRITIC_CLEARED exists and code/data hashes match PREREG."""
import hashlib, json, os, resource, subprocess, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, "src")
import pipeline as P, decide as D
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import GroupKFold
INFO, TEST = list(range(2016, 2023)), [2023, 2024]
SEL_HIST, SEL_VAL = list(range(2016, 2020)), [2020, 2021, 2022]   # hyperparameter selection, info period only
SIGMAS, ALPHAS, Q, B, SEED = [0.0, 1.0, 2.0, 3.0, 5.0], [1e-6, 1e-4, 1e-2, 1.0, 10.0], 0.05, 2000, 20261116
LOG = open("outputs/dryrun_log.txt" if "--dryrun" in sys.argv else "outputs/run_log.txt", "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.write(s + "\n"); LOG.flush()
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
def verify():
    for line in open("CODE_HASHES.txt"):
        h, p = line.split(); assert sha(p) == h, f"code hash mismatch: {p}"
    man = pd.read_csv("data/MANIFEST.tsv", sep="\t"); reg = pd.read_csv("DATA_HASHES.tsv", sep="\t")
    assert set(zip(man.path, man.sha256)) == set(zip(reg.path, reg.sha256)), "data hash mismatch vs DATA_HASHES.tsv"
    assert os.path.exists("CRITIC_CLEARED"), "CRITIC_CLEARED missing: plan review not done; refusing to compute outcomes"
def hgb_crossfit(u, y, X):
    pred = np.zeros(len(u))
    for tr, te in GroupKFold(5).split(X, y, u.county.values):
        m = HistGradientBoostingRegressor(loss="poisson", max_iter=300, learning_rate=0.05, random_state=SEED).fit(X[tr], y[tr])
        pred[te] = m.predict(X[te])
    return pred
def arms(u, cr, sigma, alpha, info=None, hist_years=None):
    info = INFO if info is None else info
    X = P.design(u); y = P.counts(u, cr, info)
    H = P.arm_history(u, cr, hist_years or info, sigma)
    S = P.arm_systemic(u, y, alpha, X); k = P.nb_k(y, S); C = P.arm_eb(S, y, k)
    return dict(H=H, S=S, C=C, R=u.km_total.to_numpy(float), RAND=np.zeros(len(u))), X, y, k
def compare(sc, y, clusters, q=Q, weights=None, pairs=(("S", "H"), ("C", "H"), ("C", "S"), ("S", "R"), ("H", "R"), ("S", "RAND"))):
    if weights is not None: sc = {a: (v / np.maximum(weights, 1e-9) if a not in ("RAND",) else v) for a, v in sc.items()}
    sel = {a: P.select_top(v, q, SEED, weights) for a, v in sc.items()}
    caps = {a: round(P.capture(s, y), 4) for a, s in sel.items()}
    if weights is not None: caps.update({f"ncells_{a}": int(s.sum()) for a, s in sel.items()})
    res = {f"{a}-{b}": P.boot_delta(sel[a], sel[b], y, clusters, B, SEED) for a, b in pairs if a in sel and b in sel}
    return caps, res
def to2km(u, cr):
    g = u.assign(cx=u.cx // 2, cy=u.cy // 2)
    agg = g.groupby(["cx", "cy"]).agg({**{f: "sum" for f in P.FEATS + ["km_total"]}, "county": lambda s: s.mode().iat[0], "state": lambda s: s.mode().iat[0]}).reset_index()
    return agg, cr.assign(cx=cr.cx // 2, cy=cr.cy // 2)
DRY = "--dryrun" in sys.argv
if DRY:  # code/timing check only: info 2016-2020, fake "test" 2021-2022 with cell-shuffled counts; never touches 2023-2024
    INFO, TEST, SEL_HIST, SEL_VAL = list(range(2016, 2021)), [2021, 2022], [2016, 2017], [2018, 2019, 2020]
    _counts = P.counts
    def _shuffled(u, crashes, years, mask=None):
        v = _counts(u, crashes, years, mask)
        return np.random.default_rng(7).permutation(v) if set(years) <= set(TEST) else v
    P.counts = _shuffled
def main():
    t0 = time.time()
    if "--run" not in sys.argv and not DRY: sys.exit("pass --run (or --dryrun)")
    subprocess.run([sys.executable, "src/fetch.py"], check=True)
    if not os.path.exists("data/cells_osm230101.pkl"):
        subprocess.run([sys.executable, "src/osm_features.py", "data/cells_osm230101.pkl"] + [f"data/osm/{s}-230101.osm.pbf" for s in ["alabama", "mississippi", "south-carolina", "tennessee"]], check=True)
    if not DRY: verify()
    u = P.universe(pd.read_pickle("data/cells_osm230101.pkl")); cl = u.county.values
    cr, nbad = P.load_fars(INFO + TEST)
    log("universe cells", len(u), "counties", u.county.nunique(), "FARS rows dropped (invalid coords, US 2016-2024)", nbad)
    # 1) hyperparameters on info period only
    yv = P.counts(u, cr, SEL_VAL); ys = P.counts(u, cr, SEL_HIST); X = P.design(u)
    hs = {s: P.capture(P.select_top(P.arm_history(u, cr, SEL_HIST, s), Q, SEED), yv) for s in SIGMAS}
    al = {a: P.capture(P.select_top(P.arm_systemic(u, ys, a, X), Q, SEED), yv) for a in ALPHAS}
    sigma = max(hs, key=hs.get); alpha = max(al, key=al.get)
    log("selection (info only) H sigma_km->capture", hs, "chosen", sigma); log("selection S alpha->capture", al, "chosen", alpha)
    # 2) final arms from all info years; test outcomes
    sc, X, yinfo, k = arms(u, cr, sigma, alpha); log("NB k", round(k, 4), "info events", int(yinfo.sum()))
    y = P.counts(u, cr, TEST); log(f"test events {TEST} (universe)" + (" [DRYRUN: cell-shuffled]" if DRY else ""), int(y.sum()))
    R = {}
    caps, res0 = compare(sc, y, cl); R["primary"] = {"captures": caps, "deltas": res0}
    log("PRIMARY q=0.05 captures", caps); [log("  ", k_, v, D.call(v["est"], v["lo"], v["hi"])) for k_, v in res0.items()]
    # 3) sensitivities (all evaluated and logged)
    S = {}
    for q in (0.01, 0.10): S[f"q{q}"] = compare(sc, y, cl, q=q)
    S["roadkm_budget_q0.05"] = compare({a: v for a, v in sc.items() if a != "R"}, y, cl, weights=u.km_total.to_numpy(float))
    for s in (0.0, 2.0):
        sc2 = dict(sc, H=P.arm_history(u, cr, INFO, s)); S[f"H_sigma{s}"] = compare(sc2, y, cl)
    S["H_3yr_2020_2022"] = compare(dict(sc, H=P.arm_history(u, cr, [2020, 2021, 2022], sigma)), y, cl)
    t1 = time.process_time(); Sg = hgb_crossfit(u, yinfo, X); log("HGB cross-fit cpu_s", round(time.process_time() - t1, 1))
    S["S_hgb_countyCV"] = compare(dict(sc, S=Sg, C=P.arm_eb(Sg, yinfo, P.nb_k(yinfo, Sg))), y, cl)
    for yr in TEST: S[f"test_{yr}_only"] = compare(sc, P.counts(u, cr, [yr]), cl)
    S["excl_interstate_FUNC_SYS1"] = compare(sc, P.counts(u, cr, TEST, mask=lambda c: c.FUNC_SYS != 1), cl)
    oldkeys = set(cr[cr.YEAR.isin(INFO)].coordkey)
    S["excl_repeat_coords"] = compare(sc, P.counts(u, cr, TEST, mask=lambda c: ~c.coordkey.isin(oldkeys)), cl)
    u2, cr2 = to2km(u, cr); sc2, _, _, _ = arms(u2, cr2, sigma / 2, alpha); S["cells_2km"] = compare(sc2, P.counts(u2, cr2, TEST), u2.county.values)
    S["peds_only_DESCRIPTIVE"] = compare(sc, P.counts(u, cr, TEST, mask=lambda c: c.PEDS > 0), cl)
    for st in ["AL", "MS", "SC", "TN"]:
        m = (u.state == st).to_numpy(); S[f"state_{st}_STRATUM"] = compare({a: v[m] for a, v in sc.items()}, y[m], cl[m])
    rng = np.random.default_rng(SEED); Xp = X.copy(); Xp[:, :len(P.FEATS)] = Xp[rng.permutation(len(X)), :len(P.FEATS)]
    S["NULL_S_permuted_features"] = compare(dict(sc, S=P.arm_systemic(u, yinfo, alpha, Xp)), y, cl, pairs=(("S", "RAND"), ("S", "H")))
    for name, (caps, res) in S.items():
        log(f"SENS {name} captures", caps)
        for k_, v in res.items(): log(f"   {k_}", {kk: round(vv, 4) for kk, vv in v.items()}, D.call(v["est"], v["lo"], v["hi"]))
    R["sensitivities"] = {k_: {"captures": c, "deltas": r} for k_, (c, r) in S.items()}
    CORE = ["q0.1", "H_sigma0.0", "H_sigma2.0", "H_3yr_2020_2022", "S_hgb_countyCV",
            f"test_{TEST[0]}_only", f"test_{TEST[1]}_only", "excl_interstate_FUNC_SYS1", "excl_repeat_coords", "cells_2km"]
    calls = {}
    for pair in ("S-H", "C-H"):
        p = res0[pair]; core = {c: (S[c][1][pair]["est"], S[c][1][pair]["lo"], S[c][1][pair]["hi"]) for c in CORE}
        calls[pair] = D.final((p["est"], p["lo"], p["hi"]), core)
    R["calls"] = calls; R["hyper"] = {"sigma_km": sigma, "alpha": alpha, "nb_k": k, "sel_H": hs, "sel_S": al}
    ru = resource.getrusage(resource.RUSAGE_SELF); R["cpu_s"] = ru.ru_utime + ru.ru_stime; R["wall_s"] = time.time() - t0
    json.dump(R, open("outputs/dryrun_results.json" if DRY else "outputs/results.json", "w"), indent=1, default=float)
    log("CALL (primary, S-H systemic vs history):", calls["S-H"]); log("CALL (secondary, C-H combined vs history):", calls["C-H"])
    log("cpu_s", round(R["cpu_s"], 1), "wall_s", round(R["wall_s"], 1))
if __name__ == "__main__": main()
