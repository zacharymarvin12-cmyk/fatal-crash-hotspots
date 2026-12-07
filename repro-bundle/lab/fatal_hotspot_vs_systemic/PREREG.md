# PREREG: fatal_hotspot_vs_systemic (Spatial Systems; written 2026-11-18 ET, before any 2023-2024 outcome was loaded)
Definitions and procedures only. Changes after hashing go to AMENDMENTS.md (append-only, timestamped). Screen: SCREEN.md (PASS).

## Question
In AL, MS, SC and TN, at a fixed budget of the top 5% of road cells, does a free OSM-only systemic risk map (S) capture a different share of 2023-2024 fatal crashes than a fatal-crash-history hotspot map (H) built from 2016-2022? Secondary: does the empirical-Bayes combination (C) differ from H? No direction is predicted.

## Data (all anonymous downloads; sha256 in DATA_HASHES.tsv, verified by run.py)
| Item | Definition | Geography | As-of / vintage | Source |
|---|---|---|---|---|
| Outcome & history | FARS accident file rows (one row = one fatal crash, ST_CASE), LATITUDE/LONGITUD in [17,72]x[-180,-60] (drops 77.7777/88.8888/99.9999 codes) | all US rows, binned to cells; only universe cells count | 2016-2021 files as shipped (inner file dates 2020-10-09 .. 2024-11-11), 2022 (2025-10-15), 2023 (2025-10-06), 2024 (2025-11-20; believed to be the Annual Report File, not final, unverified) | https://static.nhtsa.gov/nhtsa/downloads/FARS/{Y}/National/FARS{Y}NationalCSV.zip |
| Road features | OSM ways highway in {motorway..residential, living_street, road, service minus parking_aisle/driveway/drive-through, *_link}; way ids deduped across extracts | AL, MS, SC, TN Geofabrik extracts | OSM as of 2023-01-01 (dated extracts *-230101), i.e. before the test window | https://download.geofabrik.de/north-america/us/{state}-230101.osm.pbf |
| Counties | Census cartographic boundary 1:500k | AL/MS/SC/TN | 2022 | https://www2.census.gov/geo/tiger/GENZ2022/shp/cb_2022_us_county_500k.zip |
Derived cell table data/cells_osm230101.pkl sha256 b70e55f10459f882e883293dc711adf691823138a7ec795d9999120da8377ea8 (352,387 universe cells, 290 counties).
Same-quantity check: H, S, C and the outcome all count the same FARS fatal-crash rows in the same cells; info (<=2022) and test (2023-2024) differ only in year. H is a FATAL-ONLY hotspot map, not the same quantity as city HINs built from killed+serious-injury (KSI) crashes; results do not speak to KSI-based HINs (not evaluable here: no anonymous multi-state KSI data).

## Universe and windows
Cell: 1 km EPSG:5070 grid; universe = cells with >= 0.1 km drivable OSM road whose centroid is in a study-state county. Info window 2016-2022; test window 2023-01-01..2024-12-31. Hyperparameter selection uses only info data: history 2016-2019 -> validation 2020-2022, criterion capture at q=5%.

## Arms (all use information dated <= 2022-12-31 plus the 2023-01-01 OSM snapshot)
- H (strongest cheap baseline, status-quo practice): Gaussian-kernel-smoothed count of 2016-2022 fatal crashes on the full grid (incl. neighbouring cells/states), sigma in {0,1,2,3,5} km chosen on the selection split.
- S (systemic): sklearn PoissonRegressor on standardised log1p of 17 OSM features (km by class x9, km maxspeed>=45 mph, km with maxspeed tagged, km lanes>=4, km lit, junction nodes, signals, crossings, shop/amenity nodes) + state dummies; alpha in {1e-6,1e-4,1e-2,1,10} chosen on the selection split; final fit on 2016-2022 counts.
- C (combined, HSM empirical Bayes): w=1/(1+k*mu_S), C = w*mu_S + (1-w)*N_2016-2022, k = method-of-moments NB overdispersion.
- Controls: R = total road-km (exposure-only), RAND = random ranking (expected capture = q), NULL = S refit on row-permuted features.
Ties broken by a fixed random key (seed 20261116).

## Metric, estimands, rule
capture(arm,q) = sum of test y in the arm's top ceil(q*n) cells / sum of test y over the universe.
Primary: Delta_SH = capture(S,0.05) - capture(H,0.05). Secondary: Delta_CH. Also reported: C-S, S-R, H-R, S-RAND and all per-arm captures.
CI: percentile county-cluster bootstrap (290 counties), B=2000, seed 20261116, selections held fixed.
Decision (src/decide.py `call`, m=0.03): A_BETTER (lab GO: systemic map better) if lo>0 and est>=0.03; B_BETTER (lab KILL for the systemic map: history better) if hi<0 and est<=-0.03; EQUIVALENT (lab PIVOT) if -0.03<lo and hi<0.03; else INCONCLUSIVE. Any KILL wording states the CI bound it excludes.
Robustness (`robustness`): a core sensitivity fails if NOT_EVALUABLE, if it gives the opposite decisive branch, if (decisive primary) its point estimate has the opposite sign or is 0, or if (EQUIVALENT primary) it is decisive. ROBUST iff none fails, else NARROW (reported with the failing names). Same rule applied to the secondary.

## Sensitivities (every one evaluated and logged, pass or fail)
Core: (1) q=10%; (2) H sigma=0 (raw counts); (3) H sigma=2 km; (4) H from 2020-2022 only (3-yr window, chosen sigma); (5) S as HistGradientBoosting-Poisson with 5-fold county-grouped cross-fitting (C recomputed); (6) 2023 only; (7) 2024 only; (8) outcome excludes Interstate crashes (FUNC_SYS==1); (9) outcome excludes test crashes whose 4-decimal coordinates match any 2016-2022 crash (geocode-repeat control); (10) 2 km cells (features summed, county by mode, sigma halved).
Reported, not core: q=1% (underpowered at screen, MDE 0.046); road-km budget at 5% ranking by score/road-km (dry run on cell-shuffled outcomes showed this budget favours arms that select many short-road cells: S-H +0.082 under the null, so it is descriptive only; selected-cell counts are logged); pedestrian crashes only (PEDS>0, descriptive); per-state strata AL/MS/SC/TN; NULL permuted-feature S.

## How it could pass for the wrong reason, and controls
- S wins only by finding Interstates/exposure: sensitivity (8) and control R (S-R reported).
- H wins through geocoding artifacts (crashes snapped to the same milepost/centroid coordinates year after year): sensitivity (9), and (10) for scale.
- Leakage of post-2022 information into S: OSM snapshot is 2023-01-01; NULL permuted-feature S must be ~RAND.
- One region driving the result: per-state strata; county concentration top1 4.4%, Kish n_eff 108, so no leave-top-k is decisive (20% rule).
- Pandemic-era shifts in the history window: sensitivity (4).
- FARS 2024 vintage (ARF vs final): sensitivity (6).
- Flexible models memorising cells: S is a 21-parameter GLM; the HGB variant is county cross-fitted.

## Already seen (disclosure)
- FARS 2022 accident.csv header; per-year inner file dates of all zips; totals of universe fatal crashes 2016-2020 (17,196) and 2021-2022 (7,663); 2016-2020 per-county totals (outputs/screen_county_weights.csv); count of invalid-coordinate rows 2016-2022 (1,082).
- Screen: bootstrap SEs of S-H, C-H, C-S, S-R on the 2016-2020 -> 2021-2022 pseudo split (point estimates computed in memory, not printed). Ranking overlap S vs H (41% at q=5%).
- PEEK (accidental, info period only, disclosed): dry runs of run.py printed the info-period hyperparameter-selection captures (history 2016-2017 -> validation 2018-2020, q=5%): H sigma 0/1/2/3/5 km = 0.165/0.306/0.324/0.325/0.314; S alpha 1e-6..10 = 0.430-0.435. These are pre-period, non-registered configurations (2-year history), saved in outputs/dryrun_stdout.txt and dryrun_log.txt. The registered run re-prints them as part of the procedure. The sigma grid was widened (3 -> 3,5 km) and alpha grid (1 -> 1,10) after seeing them, to avoid boundary choices; this can only strengthen H.
- Dry-run test values were cell-shuffled 2021-2022 counts (no information). FARS 2023 and 2024 rows have never been loaded by any analysis code.

## Compute (timed)
Dry run of the full pipeline (all arms + every sensitivity + bootstraps): 46.8 CPU-s (wall 46.5 s), OMP_NUM_THREADS=1, nice 19. OSM feature build if the cached table is missing: ~10 CPU-min (AL alone 167 s). Registered run total <= ~12 CPU-min (~1 min with the cache). No cpu.lock needed (single core, minutes).

## Code pinning
sha256 of run.py, src/{decide,pipeline,osm_features,fetch,screen}.py, tests/{test_decide,test_pipeline}.py in CODE_HASHES.txt (verified by run.py). Tests: 8 passed (pytest). Env: numpy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, osmium 4.3.2, pyproj 3.8.0, shapely 2.2.0, pyshp 3.1.9 (.venv).
run.py --run refuses to start unless CRITIC_CLEARED exists and code/data hashes match.
