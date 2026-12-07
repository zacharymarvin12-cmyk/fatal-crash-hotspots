"""Shared pipeline: FARS crashes -> 1 km cells (EPSG:5070); universe; arms H/S/C/R; capture metric; cluster bootstrap.
No function here reads a test-window outcome unless called from run.py --run after CRITIC_CLEARED exists."""
import glob, io, zipfile
import numpy as np, pandas as pd, shapefile
from pyproj import Transformer
from shapely import points, STRtree
from shapely.geometry import shape
from sklearn.linear_model import PoissonRegressor
CELL = 1000.0
STATE_FIPS = {"01": "AL", "28": "MS", "45": "SC", "47": "TN"}
TR = Transformer.from_crs(4326, 5070, always_xy=True)
FEATS = ["km_motorway", "km_trunk", "km_primary", "km_secondary", "km_tertiary", "km_unclassified", "km_residential",
         "km_link", "km_service", "km_sp45plus", "km_sp_tagged", "km_lanes4plus", "km_lit", "n_intersections",
         "n_signals", "n_crossings", "n_poi"]

def load_fars(years, zdir="data/fars"):
    """All US fatal crashes (accident file) for `years`, valid coordinates only. Returns cx, cy cell ids."""
    out = []
    for y in years:
        z = zipfile.ZipFile(f"{zdir}/FARS{y}NationalCSV.zip")
        name = [n for n in z.namelist() if n.lower().endswith("accident.csv")][0]
        d = pd.read_csv(z.open(name), encoding="latin-1", low_memory=False,
                        usecols=lambda c: c.upper() in {"STATE", "ST_CASE", "YEAR", "LATITUDE", "LONGITUD", "PEDS", "FUNC_SYS", "ROUTE", "FATALS"})
        d.columns = [c.upper() for c in d.columns]; d["YEAR"] = y
        out.append(d)
    d = pd.concat(out, ignore_index=True)
    ok = d.LATITUDE.between(17, 72) & d.LONGITUD.between(-180, -60)   # drops 77.7777/88.8888/99.9999 and 777.7777... codes
    d = d[ok].copy()
    x, y = TR.transform(d.LONGITUD.values, d.LATITUDE.values)
    d["cx"] = np.floor(x / CELL).astype(np.int64); d["cy"] = np.floor(y / CELL).astype(np.int64)
    d["coordkey"] = d.LATITUDE.round(4).astype(str) + "," + d.LONGITUD.round(4).astype(str)
    return d, int((~ok).sum())

def county_of_cells(cells, shp="data/census/cb_2022_us_county_500k.zip"):
    """Assign each cell centroid to a county GEOID in the 4 study states (else None)."""
    r = shapefile.Reader(shp)
    geoms, ids = [], []
    tr = Transformer.from_crs(4269, 5070, always_xy=True)
    from shapely.ops import transform as stransform
    for sr in r.iterShapeRecords():
        rec = sr.record.as_dict()
        if rec["STATEFP"] not in STATE_FIPS: continue
        geoms.append(stransform(lambda x, y, z=None: tr.transform(x, y), shape(sr.shape.__geo_interface__))); ids.append(rec["GEOID"])
    tree = STRtree(geoms)
    pts = points((cells.cx.values + 0.5) * CELL, (cells.cy.values + 0.5) * CELL)
    pi, gi = tree.query(pts, predicate="within")
    res = np.full(len(cells), None, dtype=object); res[pi] = np.array(ids)[gi]
    return res

def universe(feat, min_km=0.1):
    u = feat[feat.km_total >= min_km].copy()
    u["county"] = county_of_cells(u)
    u = u[u.county.notna()].reset_index(drop=True)
    u["state"] = u.county.str[:2].map(STATE_FIPS)
    return u

def counts(u, crashes, years, mask=None):
    c = crashes[crashes.YEAR.isin(years)]
    if mask is not None: c = c[mask(c)]
    k = c.groupby(["cx", "cy"]).size()
    return k.reindex(pd.MultiIndex.from_frame(u[["cx", "cy"]])).fillna(0).to_numpy(dtype=float)

def smooth_on_grid(u, vals_all, sigma_km):
    """Gaussian-smooth crash counts on the full grid (vals_all: DataFrame cx,cy,n incl. cells outside universe); return universe values."""
    if sigma_km == 0:
        s = vals_all.set_index(["cx", "cy"]).n
        return s.reindex(pd.MultiIndex.from_frame(u[["cx", "cy"]])).fillna(0).to_numpy(float)
    pad = int(np.ceil(4 * sigma_km))
    x0, y0 = u.cx.min() - pad, u.cy.min() - pad; nx, ny = u.cx.max() - x0 + pad + 1, u.cy.max() - y0 + pad + 1
    g = np.zeros((nx, ny))
    v = vals_all[(vals_all.cx >= x0) & (vals_all.cx < x0 + nx) & (vals_all.cy >= y0) & (vals_all.cy < y0 + ny)]
    np.add.at(g, (v.cx - x0, v.cy - y0), v.n)
    k = np.exp(-0.5 * (np.arange(-pad, pad + 1) / sigma_km) ** 2); k /= k.sum()
    g = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), 0, g)
    g = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), 1, g)
    return g[u.cx - x0, u.cy - y0]

def arm_history(u, crashes, years, sigma_km):
    c = crashes[crashes.YEAR.isin(years)].groupby(["cx", "cy"]).size().rename("n").reset_index()
    return smooth_on_grid(u, c, sigma_km)

def design(u):
    X = np.log1p(u[FEATS].to_numpy(float))
    st = pd.get_dummies(u.state).reindex(columns=["AL", "MS", "SC", "TN"], fill_value=0).to_numpy(float)[:, 1:]
    return np.hstack([X, st])

def arm_systemic(u, y_train, alpha=1e-4, X=None):
    X = design(u) if X is None else X
    mu, sd = X.mean(0), X.std(0) + 1e-9
    m = PoissonRegressor(alpha=alpha, max_iter=1000).fit((X - mu) / sd, y_train)
    return m.predict((X - mu) / sd)

def nb_k(y, mu):
    """Method-of-moments NB overdispersion: Var = mu + k mu^2."""
    return max(1e-6, float(((y - mu) ** 2 - y).sum() / (mu ** 2).sum()))

def arm_eb(mu, y_obs, k):
    w = 1.0 / (1.0 + k * mu)
    return w * mu + (1 - w) * y_obs

def select_top(score, q, seed=20261116, weights=None):
    """Boolean mask of the top-q share of cells (or of road-km if weights given). Ties broken by a fixed random key."""
    n = len(score); rk = np.random.default_rng(seed).random(n)
    order = np.lexsort((rk, -score))
    sel = np.zeros(n, bool)
    if weights is None:
        sel[order[: int(np.ceil(q * n))]] = True
    else:
        cw = np.cumsum(weights[order]); sel[order[cw <= q * weights.sum()]] = True
    return sel

def capture(sel, y):
    return float(y[sel].sum() / y.sum())

def boot_delta(selA, selB, y, clusters, B=2000, seed=20261116):
    """County cluster bootstrap of capture(A)-capture(B) with fixed selections. Returns dict."""
    cl = pd.factorize(clusters)[0]; ncl = cl.max() + 1
    yA = np.bincount(cl, y * selA, ncl); yB = np.bincount(cl, y * selB, ncl); yt = np.bincount(cl, y, ncl)
    rng = np.random.default_rng(seed); d = np.empty(B)
    for b in range(B):
        w = np.bincount(rng.integers(0, ncl, ncl), minlength=ncl)
        T = (w * yt).sum(); d[b] = ((w * yA).sum() - (w * yB).sum()) / T
    est = (yA.sum() - yB.sum()) / yt.sum()
    return {"est": float(est), "se": float(d.std(ddof=1)), "lo": float(np.percentile(d, 2.5)), "hi": float(np.percentile(d, 97.5))}
