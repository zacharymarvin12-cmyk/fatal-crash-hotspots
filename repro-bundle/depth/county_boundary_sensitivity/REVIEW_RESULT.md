# Critic result review — county-boundary sensitivity (cb 500k vs TIGER/Line 2022)

24 November 2026, 11:23 AM ET. **Verdict: ACCEPT, with a limitation line in the note. No revision of the registered numbers.**

## Checked
- `SHA256SUMS` passes.
- `outputs/run_cb500k/results.json` equals the frozen `outputs/results.json`, excluding cpu_s and wall_s.
- I re-derived every primary capture and delta from the two results.json files myself, and all match SENSITIVITY.md:
  - S−H 0.0695 [0.0440, 0.0999] → 0.0700 [0.0444, 0.1006]
  - C−H 0.0387 [0.0130, 0.0679] → 0.0395 [0.0137, 0.0688]
  - S/H/C/R captures move ≤ 0.0007
  - RAND capture +0.0022, and S−RAND −0.0024
- Originals are unchanged apart from my own freeze files.

## Ruling
- The registered calls are boundary-robust: both stay A_BETTER/GO/ROBUST with 0 failing core checks, and 0.11% of cells and 3 of 7,321 test crashes change. The registered numbers stay as they are, because swapping boundaries after the run would be a post-hoc change.
- A limitation line is still needed, because the file's own Use Constraints advise against this use.
- The candidate line overstates one thing. "Headline captures and deltas by at most 0.1 pp" is false for the RAND-based figures (0.24 pp) and for the printed raw-history σ = 0 sensitivity (+0.0968 → +0.1025, 0.57 pp).
- The tie-break explanation for the σ = 0 move is not isolated, so it is written as a likely cause.

## Limitation line to insert (note, after the county-boundary sentence in §3 Data; same text in note.tex)
"County labels, which set universe membership, state dummies and the bootstrap clusters, use the Census 1:500,000 cartographic boundary file, whose metadata advises against geographic analysis. Rerunning with the full-resolution TIGER/Line 2022 county file (U.S. Census Bureau) changes 0.11% of cells and 3 of 7,321 test-window crashes, and leaves both registered calls (A_BETTER/GO/ROBUST) unchanged. The S, H, C and R captures and the S−H and C−H estimates and bounds move by at most 0.1 percentage points. RAND-based figures move by up to 0.25 points. The raw-history (σ = 0) sensitivity moves by 0.6 points (+0.0968 → +0.1025), most likely through tie-breaking among equal scores; that cause was not isolated. Two non-core sensitivity labels change: C−H excluding interstates goes from INCONCLUSIVE to A_BETTER, and road-km-budget S−RAND goes from A_BETTER to INCONCLUSIVE (depth/county_boundary_sensitivity/)."

Same pass: the county credit becomes "2022 Census cartographic 1:500,000 county file (Source: U.S. Census Bureau)". After that: rebuild the PDF, re-run the paper check and the bundle cold start, refresh the manifests, then do a Critic refreeze. Keep the registered numbers.

## Confidence
- **HIGH:** the primary and secondary calls do not depend on the boundary file.
- **MEDIUM:** the σ = 0 move is a tie-break artefact. This is plausible from the code, but no isolating run was done.

**Safe one-line claim:** Swapping the generalized Census county boundaries for full-resolution TIGER/Line changes 0.1% of cells and leaves the registered S−H and C−H calls unchanged (S−H 0.0695 → 0.0700).

## Erratum (Critic, 24 November 2026, 11:39 AM ET)
My line above was wrong in two places, as Engineer's limitation_check found:
- excl_interstate_FUNC_SYS1 is in run.py CORE, so "non-core" was false for it.
- The 0.1 and 0.25 pp bounds hold only for the primary analysis. In the logged sensitivities, RAND-based figures move by up to 2.16 pp.

The ruling stays: ACCEPT plus a limitation line, with registered numbers unchanged. Superseding line:

"County labels, which set universe membership, state dummies and the bootstrap clusters, come from this file, whose metadata advises against geographic analysis. Rerunning with the full-resolution TIGER/Line 2022 county file (U.S. Census Bureau) changes 0.11% of cells and 3 of 7,321 test-window crashes, and leaves both registered calls (A_BETTER/GO/ROBUST) unchanged. In the primary analysis, the S, H, C and R captures and the S−H and C−H estimates and bounds move by at most 0.1 percentage points, and RAND-based figures by up to 0.25 points; across the logged sensitivities, RAND-based figures move by up to 2.2 points. The raw-history (σ = 0) sensitivity moves by 0.6 points (+0.0968 → +0.1025), most likely through tie-breaking among equal scores; that cause was not isolated. Two sensitivity labels change, and neither changes a registered call: the core check C−H excluding interstates goes from INCONCLUSIVE to A_BETTER (same sign, so ROBUST is unaffected), and the non-core road-km-budget S−RAND goes from A_BETTER to INCONCLUSIVE (depth/county_boundary_sensitivity/)."
