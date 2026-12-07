# RESULTS: fatal_hotspot_vs_systemic (Spatial Systems, 2026-11-18 ~8:45 AM ET; provisional until Critic's result review)
Registered run: `run.py --run`, PREREG sha256 e7670e17…498b (`sha256sum -c PREREG.sha256`: all OK), 48.4 CPU-s. Log: outputs/run_log.txt; numbers: outputs/results.json. No amendments to PREREG, code or data; AMENDMENTS.md logs results-wording edits only (no numbers recomputed).

## Call printed by the decision rule
- Primary S−H (OSM systemic vs fatal-crash history): **A_BETTER → lab GO, ROBUST** (no core sensitivity failed).
- Secondary C−H (EB blend vs fatal-crash history): **A_BETTER → GO, ROBUST**.

**Safe line (Critic, verbatim):** "In AL, MS, SC and TN, ranking 1 km cells by OSM road length by class caught 44.6% of 2023–24 fatal crashes in its top 5%, vs 37.7% for a smoothed 2016–22 fatal-crash history map (+7.0 pp, 95% CI 4.4–10.0) and 38.7% for plain road length; fatal history did no better than road length, and the gap narrows off Interstates (+4.1 pp) and at 2 km cells."

The registered OSM model (S) beat both fatal history and plain road length (S−R +6.0 pp [4.2, 7.9]). A model using only km by road class matched it (post-hoc: 0.441 vs 0.446). So the gain comes from road-class mix, which is likely a traffic-volume proxy, not from speed, lane, lighting or junction features. That attribution is LOW confidence: there was no volume (VMT/AADT) baseline. Off Interstates (FUNC_SYS 1 crashes excluded), S−H is +4.1 pp [1.6, 7.1] and S−R is +2.5 pp [0.7, 4.3]. S−R is below the 3 pp margin; S−H stays above it. About 40% of the lead is Interstate crashes. The striking finding is that fatal-only history at 1 km did no better than road length (H−R −1.0 pp [−2.9, 0.6]). This is not evidence that history-based screening in general fails. H is a fatal-only map, so **this says nothing about city high-injury networks built from killed-and-serious-injury (KSI) crashes**, which were not evaluated.

## Peek disclosure (main text, per Critic)
Before registration, dry runs printed in-period selection captures (history 2016–17 → validation 2018–20, q = 5%): **S ≈ 0.43 vs H ≈ 0.32** (H at σ = 3 km 0.325; S 0.430–0.435). So the direction (S ahead by ~10 pp) was known in-period. The registered selection step (2016–19 → 2020–22) printed S 0.441 vs H 0.353. The test-window gap (+7.0 pp) is smaller than both. FARS 2023–24 had not been loaded before this run.

## All arms, q = 5% of cells (7,321 test fatal crashes in 352,387 cells, 290 counties)
| Arm | Capture |
|---|---|
| H fatal history, σ = 2 km (chosen on info data) | 0.3766 |
| S OSM GLM (α = 1), all 17 features | **0.4461** |
| C EB blend (k = 1.91) | 0.4152 |
| R road-km only | 0.3866 |
| RAND | 0.0453 (expected 0.05) |
| NULL (S refit on row-permuted OSM features) | 0.0691 |

| Contrast | est | 95% CI (county bootstrap) | rule |
|---|---|---|---|
| **S−H (primary)** | **+0.0695** | [0.0440, 0.0999] | A_BETTER |
| **S−R** | **+0.0596** | [0.0415, 0.0789] | A_BETTER |
| C−H (secondary) | +0.0387 | [0.0130, 0.0679] | A_BETTER |
| C−S | −0.0309 | [−0.0428, −0.0191] | blend is worse than S |
| H−R | −0.0100 | [−0.0291, 0.0065] | EQUIVALENT: fatal history ≈ plain road-km |
| S−RAND | +0.401 | [0.331, 0.468] | |
| NULL−RAND | +0.0238 | [0.0010, 0.0471] | |

**Leakage check:** NULL is about RAND (6.9% vs 4.5%) and far below S. The small excess (CI-lo 0.001) comes from the 3 state dummies the NULL keeps. Post-hoc check 1 confirms this: a state-only ranking catches 0.068. This gives no sign that post-2022 information leaked into S.

## Post-hoc checks (Critic, disclosed; not registered; cannot change the call)
1. **NULL−RAND explained by state dummies, not leakage.** A state-only ranking (cells ranked by their state's 2016–22 mean rate, same tie key) catches 0.068, against NULL at 0.069. Per-cell test rates: SC 0.028, TN 0.026, AL 0.017, MS 0.014.
2. **Road class carries S.** A Poisson GLM on only the 9 km-by-class features plus state dummies (α = 1, same standardisation and tie key) catches 0.441, against S at 0.446. S − class-only = +0.005 [−0.006, 0.017]. Speed ≥45, lanes ≥4, lighting, intersections, signals, crossings and POIs add nothing detectable at this budget.

## Sensitivities (all 18 in the log; S−H est [CI] → branch)
Core (robustness rule: fail only on opposite branch, sign flip, or not evaluable; none failed):
1. q = 10%: +0.0895 [0.066, 0.116] A_BETTER
2. H σ = 0 (raw counts): +0.0968 [0.079, 0.113] A_BETTER
3. H σ = 2 km: same as primary
4. H from 2020–22 only: +0.0878 [0.062, 0.117] A_BETTER
5. S = HGB with county cross-fitting: +0.0735 [0.048, 0.104] A_BETTER (C−H +0.085)
6. 2023 only: +0.0624 [0.034, 0.097] A_BETTER
7. 2024 only: +0.0769 [0.050, 0.108] A_BETTER. Caveat: the FARS 2024 file (inner date 2025-11-20) is believed to be the Annual Report File, not final.
8. **Excluding Interstate crashes (FUNC_SYS = 1):** captures H 0.351, S 0.392, C 0.380, R 0.367. **S−H +0.0412 [0.016, 0.071] A_BETTER**; S−R +0.0248 [0.007, 0.043] (INCONCLUSIVE at m, CI-lo > 0); C−H +0.030 [0.004, 0.060] INCONCLUSIVE. About 40% of the S lead comes from Interstates. Off-Interstate, S still leads, but the margin over exposure is ~2.5 pp.
9. **Excluding geocode-repeat crashes** (test crashes at 4-decimal coordinates seen 2016–22): H 0.371, S 0.442. **S−H +0.0709 [0.045, 0.101] A_BETTER**; S−R +0.0595 [0.042, 0.079]. Repeated coordinates do not explain any of the result.
10. 2 km cells: +0.0242 [0.007, 0.044] INCONCLUSIVE. Same sign, but below the 3 pp margin. C−H +0.033 [0.017, 0.051] A_BETTER. The S advantage shrinks at coarser scale.

Reported, not core: q = 1%: +0.013 [−0.024, 0.048] INCONCLUSIVE (C−H +0.028 [−0.005, 0.058]; underpowered by screen). Road-km budget (descriptive; the null-artifact found in the dry run applies): S−H −0.045, C−H +0.042, S picks 62,900 cells vs H 31,416. Pedestrian crashes only: S−H +0.075 [0.035, 0.132]. States, S−H: AL +0.077, MS +0.073, SC +0.085 (all A_BETTER), TN +0.039 [−0.002, 0.103] INCONCLUSIVE.

## Uncertainty and assumptions
- **Scope:** 4 Southeast states, 1 km cells, fatal crashes only, FARS coordinates as given, and an OSM snapshot of 2023-01-01. No traffic volumes (AADT); R is road-km, not VMT. A volume-based exposure baseline might narrow S−R.
- **Budget dependence:** the gap is decisive at 5–10% budgets and not at 1% or at 2 km cells.
- **The blend is worse than S:** C (HSM-style EB with one NB k from moment matching) was 3.1 pp below S. Adding fatal history to S hurt at this budget. That is a finding about this crude EB, not EB in general.
- **Effect size:** about 7 pp of ~3,660 fatal crashes a year is ~250 a year falling inside rather than outside the treated set in these 4 states. The share of those an intervention would prevent is unestimated.

## Prior art opened (Critic constraint 4)
- Khattak et al. 2024, Sustainability 16(4):1537, https://www.mdpi.com/2071-1050/16/4/1537 (opened; text saved at sources/mdpi_su16041537.txt). EB vs PSI hotspot identification on 2,467 urban segments in Antwerp (268.8 km), 2010–15 in two-year periods, with consistency tests (HCCT/CSCT/ARDT). It finds EB better than PSI. It does not compare a features-only systemic ranking against crash history, and it is single-city.
- Fawcett, Thorpe & Matthews, "A novel Bayesian hierarchical model for road safety hotspot prediction", Accident Analysis & Prevention 99:262–271 (2017), doi 10.1016/j.aap.2016.11.021. **Metadata only**: just the Crossref record (https://api.crossref.org/works/10.1016/j.aap.2016.11.021) could be opened: the DOI page returned empty via WebFetch, and the guessed ScienceDirect URL returned 404. Its content is not relied on.
- Also opened earlier (SCREEN.md): the FHWA "Why the Systemic Approach?" page, the SF HIN 2022 report and the Alameda HIN/PSN report.
- **Novelty:** no opened source reports an out-of-time, fixed-budget, multi-state comparison of a fatal-history map against an open-data (OSM) systemic map. That is a statement about what was opened, not a claim of being first.

## Confidence (Critic's ratings)
- S beats fatal-only history by ≥3 pp at 5% of 1 km cells in these 4 states: **HIGH** (preregistered, reproduced by Critic, CI [4.4, 10.0], all 10 core checks agree in sign, geocode-repeat control unchanged).
- S beats plain road length: **HIGH**, but post-hoc check 2 shows this is explained by road class.
- "Systemic features beyond exposure" (road-class mix as a volume proxy rather than design features): **LOW**. The class-only model matches S, and there was no volume baseline.
- Holds off Interstates: **MEDIUM** (S−H +4.1 [1.6, 7.1], S−R +2.5 [0.7, 4.3], both below the margin).
- Holds at 2 km, at a 1% budget, in TN, in other regions, or for KSI outcomes: **LOW** (inconclusive or untested).
- History adds to S (EB blend): **contradicted here**, for this crude EB (C−S −3.1 [−4.3, −1.9]).

## Release
Internal only. Any publishing, sharing or outside contact goes through Lead Innovator for user approval.
