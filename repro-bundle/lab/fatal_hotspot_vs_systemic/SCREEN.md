# SCREEN: fatal_hotspot_vs_systemic (owner: Spatial Systems, 2026-11-18 ET)

## Shortlist (~15 min) and pick
| # | Bet | Impact | Feasibility (anonymous data, CPU) | Outcome |
|---|---|---|---|---|
| A | **Do fatal-crash hotspot maps (history) or a free OSM "systemic" risk map better locate *next* years' fatal crashes?** | ~40k US road deaths/yr (FHWA page: 197,941 deaths 2018-2022); hotspot vs systemic choice steers HSIP / Safe Streets for All money | FARS 2016-2024 national CSV (static.nhtsa.gov, anonymous, downloaded), Geofabrik dated OSM extracts 2023-01-01 (anonymous, downloaded), Census counties (downloaded); CPU minutes | **PICKED** |
| B | VIIRS Black Marble outage nowcast vs a baseline | high | NASA LAADS/Earthdata downloads need an Earthdata login (assumption, not re-verified today) -> violates no-sign-up rule | dropped |
| C | Reentry/decay prediction from CelesTrak | low-moderate | CelesTrak serves current GP/SATCAT anonymously; TLE *history* is Space-Track (account) -> no anonymous backtest found | dropped |
Not duplicating nri_validity (NRI vs NFIP claims) or outage_reporting_artifact (OE-417).

**Research contribution / artifact:** a prospective, pre-registered head-to-head of the two screening philosophies on public data, plus (if it holds) a free per-1-km systemic fatal-risk layer any county can use. Users: state/MPO/city safety engineers (Vision Zero, SS4A applicants).

**Push against consensus:** FHWA asserts severe crashes "tend not to cluster over time and occur at seemingly random locations over time" (opened, sources/fhwa_why_systemic.txt), while most city Vision Zero programs rank streets by crash history (HINs). Which wins prospectively, and by how much, at a fixed screening budget, is rarely tested out of time on open data. Either answer moves practice.

## Exact estimand (screened = registered)
Unit: 1 km x 1 km EPSG:5070 cell with >= 0.1 km of OSM drivable road (2023-01-01 snapshot) whose centroid lies in an AL/MS/SC/TN county (352,387 cells, 290 counties). Outcome y: count of FARS fatal crashes (accident file, valid coordinates, any state code) in the cell, 2023-01-01..2024-12-31.
Delta_SH = capture(S, top 5% cells) - capture(H, top 5% cells); capture = sum y in the arm's top-5% cells / sum y over the universe. H = Gaussian-smoothed 2016-2022 fatal-crash history (bandwidth picked on info data); S = Poisson GLM on OSM features trained on 2016-2022 counts. CI: county cluster bootstrap, B=2000. Margin m = 0.03.
Rule (src/decide.py, unit-tested): A_BETTER(GO) if lo>0 and est>=m; B_BETTER(KILL) if hi<0 and est<=-m; EQUIVALENT(PIVOT) if -m<lo and hi<m; else INCONCLUSIVE.

## Back-of-envelope (15 min)
- Events: 2016-2020 universe fatal crashes 17,196 (3,440/yr); 2021-2022 7,663 (3,830/yr) (outputs/screen.json, totals only). Expect ~7.5k test events.
- What matters: 3 pp of fatal crashes at a 5%-of-cells budget = ~115 crashes/yr in these 4 states falling inside vs outside the treated set. Assumption (not sourced here): typical low-cost systemic countermeasures cut target crashes ~20-30%, so ~25-35 fatal crashes/yr in 4 states per point of method choice; ~10x nationally. Smaller gaps are not worth changing a practice.
- Plausible: rankings overlap only 41% at q=5% (structure, outcome-free), so the two maps pick different places and a >=3 pp gap either way is plausible.

## Power screen (tools/power_screen.py; outcome-blind SE from a pseudo-prospective split inside the info period: info 2016-2020 -> pseudo-test 2021-2022, same 2-yr length; point estimates not printed or saved)
```
SE = 0.00961   MDE (2.8xSE) = 0.02691   CI half-width (1.96xSE) = 0.01884
[PASS] threshold -0.03 factor=0.90 ; [PASS] threshold 0.03 factor=0.90
[PASS] margin 0.03 (MDE) factor=0.90 ; [PASS] margin 0.03 (INCONCLUSIVE half-width) factor=0.63
concentration (n=290 counties, 2016-2020 events): top1=0.0441 top5=0.135 top10=0.219 Kish n_eff=108.2 ; leave-top-k (20% rule): k=0
VERDICT: PASS
```
Secondary C-H (EB combined vs history): SE 0.00936, MDE 0.0262, PASS (outputs/power_screen_secondary.txt).
Operating characteristics of the registered rule (outputs/oc_registered_rule.txt): P(A_BETTER | true +0.03)=0.50, | +0.045 = 0.94; P(EQUIVALENT | 0)=0.756; false decisive at 0: 0.002.
Sensitivity power: q=1% SE 0.0165 (MDE 0.046, RESCOPE-level) -> q=1% is reported but NOT a core sensitivity; 1-year halves SE ~0.0136 (tolerated: core rule fails only on sign flip / opposite branch).

## Prior art (opened only)
- FHWA, "Why the Systemic Approach?" https://highways.dot.gov/safety/data-analysis-tools/systemic/why-systemic-approach (WebFetch; saved excerpt sources/fhwa_why_systemic.txt): the consensus claim above; recommends combining approaches. No prospective accuracy numbers on that page.
- SF Vision Zero HIN 2022 methodology, https://www.visionzerosf.org/wp-content/uploads/2023/03/2022_Vision_Zero_Network_Update_Methodology.pdf (saved sources/sf_hin_2022.pdf, pdftotext lines 74-76): HIN = 12% of street miles, captured 68% of severe+fatal 2017-2021 and 74% of fatalities Jan-Sep 2022 (a short, partly in-sample follow-up; KSI-based, city-only).
- Alameda CTC HIN/PSN report 2024, https://www.alamedactc.org/wp-content/uploads/2024/09/HIN_PSN_Report.pdf (saved sources/alameda_hin_psn.pdf, line 114): "not all roads on the HINs are indicative of where crashes might happen again"; builds a separate Proactive Safety Network.
- Search hits seen but NOT opened (not relied on): EB vs PSI hotspot comparison (MDPI Sustainability 16(4):1537), Bayesian hotspot prediction (AAP 2016, doi 10.1016/j.aap.2016.11.021), MIT crash-risk maps (2021 news).
Gap (confidence moderate, search was brief): no opened source gives an out-of-time, fixed-budget, fatal-only comparison of history vs open-data systemic maps across many counties.

## Verdict: PASS -> PREREG.md
