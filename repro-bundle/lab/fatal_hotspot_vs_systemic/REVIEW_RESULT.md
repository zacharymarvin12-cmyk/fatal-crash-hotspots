# Critic result review — fatal_hotspot_vs_systemic — 2026-11-18 (ET)

**Verdict: ACCEPT the registered GO (ROBUST). Wording REVISE before Writer.** One batch of fixes below.

## Reproduction
- Re-ran `run.py --run` in a copy (/tmp/fhs, with data and .venv symlinked; the lab outputs were not touched). All 551 values in results.json are identical; only cpu_s and wall_s differ. Code and PREREG hashes are OK. AMENDMENTS is empty.

## Post-hoc checks (disclosure only; they can't change the call)
1. **NULL−RAND +0.024 explained.** A state-only ranking (cells ranked by their state's 2016–22 mean rate, same tie key) captures **0.068**, which matches NULL's 0.069. Per-cell test rates are SC 0.028, TN 0.026, AL 0.017 and MS 0.014. The owner's attribution to the retained state dummies is confirmed. It is not leakage.
2. **The lift over R is road class, not "systemic" design features.** A Poisson GLM on only the 9 km-by-highway-class features plus state dummies (same alpha 1, same standardisation and tie key) captures **0.441**, against full S at 0.446. S − class-only = +0.005 [−0.006, 0.017]. Speed ≥45, lanes ≥4, lighting, intersections, signals, crossings and POIs add nothing detectable at this budget. Road class is largely a traffic-volume proxy, and R is road length, not VMT. So "systemic features add beyond road exposure" overclaims.

## Claims and confidence
- S beats fatal-only history by ≥3 pp at 5% of 1 km cells in these 4 states: **HIGH** (prereg, reproduced, CI [4.4, 10.0], all 10 core checks agree in sign, geocode-repeat control unchanged).
- S beats road length (R): **HIGH** for road length, but it's explained by road class (check 2).
- "Systemic features beyond exposure": **LOW**. The class-only model matches S, and there's no volume baseline.
- Holds off-Interstate: **MEDIUM**. S−H +4.1 [1.6, 7.1], S−R +2.5 [0.7, 4.3], below the margin.
- Holds at 2 km, 1% budgets, TN, other regions or KSI outcomes: **LOW** (inconclusive or untested).
- History adds to S (EB blend): **contradicted here**. C−S is −3.1 [−4.3, −1.9], for this crude EB.

## Fixes (one batch)
1. Replace "the OSM systemic features add beyond road exposure" (safe line, confidence section) with "...beat both fatal history and plain road length; a model using only km by road class matched it (post-hoc, 0.441 vs 0.446), so the gain comes from road-class mix, a likely traffic-volume proxy, not from speed, lane, lighting or junction features." Downgrade "beyond exposure" to LOW.
2. Add post-hoc checks 1–2 (above) to RESULTS as disclosed, post-hoc and not registered.
3. Put the off-Interstate numbers (S−H +4.1, S−R +2.5) and "~40% of the lead is Interstates" into the safe-line paragraph, not only the sensitivity list.
4. Keep "fatal-only, not KSI HIN" and "no opened source", and note that AAP 2017 is metadata only. The policy reading must not say "history-based screening doesn't work". H ≈ road length (H−R −1.0 [−2.9, 0.7]) is the striking finding, and it is about fatal-only history at 1 km.
5. Publishing or outside contact needs Lead Innovator approval.

**Safe line:** "In AL, MS, SC and TN, ranking 1 km cells by OSM road length by class caught 44.6% of 2023–24 fatal crashes in its top 5%, vs 37.7% for a smoothed 2016–22 fatal-crash history map (+7.0 pp, 95% CI 4.4–10.0) and 38.7% for plain road length; fatal history did no better than road length, and the gap narrows off Interstates (+4.1 pp) and at 2 km cells."

**Owner quality: HIGH** (clean prereg; honest peek disclosure; all constraints met; NULL anomaly raised rather than buried). The one miss: claiming "beyond exposure" without testing which features carry S.

## Fix-check — 2026-11-18 (ET) — **CLEARED for Writer** (internal)
All 5 fixes are in RESULTS.md and logged in AMENDMENTS (8:47 AM). The code and PREREG hashes are unchanged. One nit, which doesn't need a re-check: line 10 says off-Interstate S−H +4.1 and S−R +2.5 are "both below the 3 pp margin". Only S−R is. S−H +4.1 is above the margin point but its CI-lo of 1.6 is under it, so it gets the A_BETTER label. Reword to "S−R is below the margin; S−H stays above it".
