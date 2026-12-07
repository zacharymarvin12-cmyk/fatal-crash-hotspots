"""OSM (Geofabrik 2023-01-01 snapshot) -> per-1km-cell road features in EPSG:5070. Ways deduped by id across state files."""
import math, re, sys
import numpy as np, osmium, pandas as pd
from pyproj import Transformer
CELL = 1000.0
CLASSES = ["motorway", "trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "link", "service"]
DRIVABLE = {"motorway","trunk","primary","secondary","tertiary","unclassified","residential","living_street","service",
            "motorway_link","trunk_link","primary_link","secondary_link","tertiary_link","road"}
TR = Transformer.from_crs(4326, 5070, always_xy=True)
def cls_of(h):
    if h.endswith("_link"): return "link"
    if h in ("living_street", "road"): return "residential"
    return h
def mph(v):
    if not v: return np.nan
    m = re.match(r"\s*(\d+(?:\.\d+)?)\s*(mph)?", v)
    if not m: return np.nan
    x = float(m.group(1)); return x if m.group(2) else x / 1.609
class H(osmium.SimpleHandler):
    def __init__(self, seen):
        super().__init__(); self.seen = seen; self.rows = []; self.pts = []
    def node(self, n):
        t = n.tags
        if "highway" in t and t["highway"] == "traffic_signals": self.pts.append((n.location.lon, n.location.lat, 0))
        elif "highway" in t and t["highway"] == "crossing": self.pts.append((n.location.lon, n.location.lat, 1))
        elif "shop" in t or "amenity" in t: self.pts.append((n.location.lon, n.location.lat, 2))
    def way(self, w):
        h = w.tags.get("highway")
        if h not in DRIVABLE or w.id in self.seen: return
        if h == "service" and w.tags.get("service") in ("parking_aisle", "driveway", "drive-through"): return
        try:
            lons = np.array([n.lon for n in w.nodes]); lats = np.array([n.lat for n in w.nodes])
            ids = np.array([n.ref for n in w.nodes], dtype=np.int64)
        except osmium.InvalidLocationError:
            return
        if len(lons) < 2: return
        self.seen.add(w.id)
        x, y = TR.transform(lons, lats)
        seg = np.hypot(np.diff(x), np.diff(y)) / 1000.0
        mx = (x[1:] + x[:-1]) / 2; my = (y[1:] + y[:-1]) / 2
        sp = mph(w.tags.get("maxspeed", ""))
        try: ln = float(w.tags.get("lanes", "nan").split(";")[0])
        except ValueError: ln = np.nan
        lit = 1 if w.tags.get("lit") == "yes" else 0
        c = CLASSES.index(cls_of(h))
        self.rows.append((np.floor(mx / CELL).astype(np.int32), np.floor(my / CELL).astype(np.int32), seg.astype(np.float32), c, sp, ln, lit,
                          ids, np.floor(x / CELL).astype(np.int32), np.floor(y / CELL).astype(np.int32)))
def parse_state(pbf, seen):
    """Returns (segment frame, junction-node frame, points list) for one extract; mutates `seen` (way ids)."""
    h = H(seen); h.apply_file(pbf, locations=True, idx="flex_mem")
    n = [len(r[0]) for r in h.rows]
    seg = pd.DataFrame({"cx": np.concatenate([r[0] for r in h.rows]), "cy": np.concatenate([r[1] for r in h.rows]),
                        "km": np.concatenate([r[2] for r in h.rows]),
                        "c": np.repeat([r[3] for r in h.rows], n).astype(np.int8), "sp": np.repeat([r[4] for r in h.rows], n).astype(np.float32),
                        "ln": np.repeat([r[5] for r in h.rows], n).astype(np.float32), "lit": np.repeat([r[6] for r in h.rows], n).astype(np.int8)})
    nid = np.concatenate([r[7] for r in h.rows]); ncx = np.concatenate([r[8] for r in h.rows]); ncy = np.concatenate([r[9] for r in h.rows])
    del h.rows
    uq, inv, cnt = np.unique(nid, return_inverse=True, return_counts=True)
    m = cnt[inv] >= 2   # node shared by >=2 way-memberships ~ junction
    jn = pd.DataFrame({"node": nid[m], "cx": ncx[m], "cy": ncy[m]}).drop_duplicates("node")
    return seg, jn, h.pts
def build(pbfs):
    seen = set(); segs = []; jns = []; pts = []
    for p in pbfs:
        s, j, pt = parse_state(p, seen); segs.append(s); jns.append(j); pts += pt
        print("parsed", p, len(s), "segments", flush=True)
    d = pd.concat(segs, ignore_index=True); del segs
    out = d.pivot_table(index=["cx", "cy"], columns="c", values="km", aggfunc="sum", fill_value=0.0)
    out.columns = [f"km_{CLASSES[i]}" for i in out.columns]
    for k in CLASSES:
        if f"km_{k}" not in out: out[f"km_{k}"] = 0.0
    g = d.groupby(["cx", "cy"])
    out["km_total"] = g.km.sum()
    out["km_sp45plus"] = d.assign(v=d.km * (d.sp >= 45)).groupby(["cx", "cy"]).v.sum()
    out["km_sp_tagged"] = d.assign(v=d.km * d.sp.notna()).groupby(["cx", "cy"]).v.sum()
    out["km_lanes4plus"] = d.assign(v=d.km * (d.ln >= 4)).groupby(["cx", "cy"]).v.sum()
    out["km_lit"] = d.assign(v=d.km * d.lit).groupby(["cx", "cy"]).v.sum()
    it = pd.concat(jns).drop_duplicates("node")
    out["n_intersections"] = it.groupby(["cx", "cy"]).size()
    if pts:
        pa = np.unique(np.array(pts), axis=0); x, y = TR.transform(pa[:, 0], pa[:, 1])
        pp = pd.DataFrame({"cx": np.floor(x / CELL).astype(int), "cy": np.floor(y / CELL).astype(int), "k": pa[:, 2].astype(int)})
        for k, nm in [(0, "n_signals"), (1, "n_crossings"), (2, "n_poi")]:
            out[nm] = pp[pp.k == k].groupby(["cx", "cy"]).size()
    return out.fillna(0.0).reset_index()
if __name__ == "__main__":
    f = build(sys.argv[2:]); f.to_pickle(sys.argv[1]); print(f.shape, f.km_total.sum())
