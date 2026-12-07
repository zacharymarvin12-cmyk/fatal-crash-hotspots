import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pipeline as P
def test_select_capture():
    s = np.array([5, 4, 3, 2, 1, 0, 0, 0, 0, 0.]); y = np.array([1, 0, 0, 0, 0, 0, 0, 0, 0, 1.])
    sel = P.select_top(s, 0.2); assert sel.sum() == 2 and sel[0] and sel[1]
    assert P.capture(sel, y) == 0.5
    w = np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1.]); assert P.select_top(s, 0.3, weights=w).sum() == 3
def test_boot_identical_zero():
    rng = np.random.default_rng(0); y = rng.poisson(1, 200).astype(float); sel = rng.random(200) < .1
    r = P.boot_delta(sel, sel, y, np.repeat(np.arange(20), 10), B=200); assert r["est"] == 0 and r["se"] == 0
def test_smooth_mass():
    u = pd.DataFrame({"cx": np.repeat(np.arange(40), 40), "cy": np.tile(np.arange(40), 40)})
    v = pd.DataFrame({"cx": [20], "cy": [20], "n": [1.0]})
    assert abs(P.smooth_on_grid(u, v, 2.0).sum() - 1) < 1e-9 and P.smooth_on_grid(u, v, 0).sum() == 1
def test_eb():
    assert P.arm_eb(np.array([1.0]), np.array([3.0]), 0.0)[0] == 1.0
