"""Pre-registered decision rule (pure functions). Estimand: delta = capture(S) - capture(H) (or C - H for the secondary)."""
M = 0.03  # margin, share of test-window fatal crashes (3 percentage points)

def call(est, lo, hi, m=M):
    """Branch for one comparison A - B with 95% CI [lo, hi].
    A_BETTER: lo > 0 and est >= m.  B_BETTER: hi < 0 and est <= -m.
    EQUIVALENT: -m < lo and hi < m.  Otherwise INCONCLUSIVE.  NaN anywhere -> NOT_EVALUABLE."""
    if any(v != v for v in (est, lo, hi)): return "NOT_EVALUABLE"
    if not lo <= est <= hi: raise ValueError("est outside CI")
    if lo > 0 and est >= m: return "A_BETTER"
    if hi < 0 and est <= -m: return "B_BETTER"
    if -m < lo and hi < m: return "EQUIVALENT"
    return "INCONCLUSIVE"

LAB = {"A_BETTER": "GO", "B_BETTER": "KILL", "EQUIVALENT": "PIVOT", "INCONCLUSIVE": "INCONCLUSIVE", "NOT_EVALUABLE": "NOT_EVALUABLE"}

def robustness(primary, core):
    """primary: branch string; core: dict name -> (est, lo, hi). A core sensitivity FAILS if it is NOT_EVALUABLE, gives the
    opposite decisive branch, or (decisive primary) its point estimate has the opposite sign / is zero, or (EQUIVALENT
    primary) it is decisive either way. ROBUST iff no core sensitivity fails, else NARROW. INCONCLUSIVE primaries are
    labelled by the same NOT_EVALUABLE check only. Returns (label, list of failing names)."""
    opp = {"A_BETTER": "B_BETTER", "B_BETTER": "A_BETTER"}.get(primary)
    sgn = {"A_BETTER": 1, "B_BETTER": -1}.get(primary)
    fails = []
    for k, (e, lo, hi) in core.items():
        b = call(e, lo, hi)
        if b == "NOT_EVALUABLE" or (opp and b == opp): fails.append(k)
        elif sgn and not e * sgn > 0: fails.append(k)
        elif primary == "EQUIVALENT" and b in ("A_BETTER", "B_BETTER"): fails.append(k)
    return ("ROBUST" if not fails else "NARROW"), fails

def final(primary_tuple, core):
    b = call(*primary_tuple); lab, fails = robustness(b, core)
    return {"branch": b, "lab_call": LAB[b], "robustness": lab, "failing_core_sensitivities": fails}
