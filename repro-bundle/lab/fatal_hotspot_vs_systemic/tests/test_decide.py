import sys, os, math, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from decide import call, robustness, final, M
def test_branches():
    assert call(0.05, 0.02, 0.08) == "A_BETTER"
    assert call(0.02, 0.005, 0.035) == "INCONCLUSIVE"   # excludes 0 but est < m and not equivalent
    assert call(-0.05, -0.08, -0.02) == "B_BETTER"
    assert call(0.0, -0.02, 0.02) == "EQUIVALENT"
    assert call(0.01, 0.002, 0.02) == "EQUIVALENT"      # CI inside +-m wins over small significant difference
    assert call(0.0, -0.04, 0.04) == "INCONCLUSIVE"
    assert call(0.03, 0.0, 0.06) == "INCONCLUSIVE"      # lo must be strictly > 0
    assert call(float("nan"), 0, 1) == "NOT_EVALUABLE"
def test_boundaries():
    assert call(M, 1e-9, 0.06) == "A_BETTER"
    assert call(0.0, -M, 0.01) == "INCONCLUSIVE"        # strict -m < lo
def test_bad_ci():
    with pytest.raises(ValueError): call(0.1, 0.0, 0.05)
def test_robustness():
    core = {"a": (0.05, 0.02, 0.08), "b": (0.04, -0.01, 0.09)}
    assert robustness("A_BETTER", core) == ("ROBUST", [])          # same sign, not opposite: tolerated (power)
    assert robustness("A_BETTER", {"c": (-0.01, -0.04, 0.02)}) == ("NARROW", ["c"])   # sign flip
    assert robustness("B_BETTER", {"d": (0.05, 0.02, 0.08)}) == ("NARROW", ["d"])     # opposite branch
    assert robustness("EQUIVALENT", {"a": (0.0, -0.01, 0.01), "b": (0.02, -0.02, 0.05)}) == ("ROBUST", [])
    assert robustness("EQUIVALENT", {"a": (0.05, 0.02, 0.08)})[0] == "NARROW"
    assert robustness("INCONCLUSIVE", {"a": (float("nan"),) * 3})[0] == "NARROW"
    f = final((0.05, 0.02, 0.08), {"x": (-0.05, -0.08, -0.02)})
    assert f["lab_call"] == "GO" and f["robustness"] == "NARROW"
