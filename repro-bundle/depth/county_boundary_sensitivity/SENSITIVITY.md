# County-boundary sensitivity — fatal_hotspot_vs_systemic (cb_2022 500k vs TIGER/Line 2022)

Engineer, 24 November 2026, 11:13 AM–11:25 AM ET (America/New_York). Internal only. Depth study; the registered run, the frozen bundle (`paper/bundle/`), the paper and every original project file are untouched (before/after hashes below).

## Why
The Census cartographic-boundary metadata (`cb_2022_us_county_500k.shp.iso.xml`, read from the project's own zip) says: *"The boundary information is for visual display at appropriate small scales only. Cartographic boundary files should not be used for geographic analysis including area or perimeter calculation. Files should not be used for geocoding addresses. Files should not be used for determining precise geographic area relationships."* The registered pipeline assigns cells to counties with that file. This study swaps in the full-resolution TIGER/Line file and reruns everything.

## Where counties enter the pipeline (frozen code, read 24 Nov)
`src/pipeline.py:34 county_of_cells()` puts each 1 km cell's **centroid** in a county polygon (STRtree `within`, 4 study states only). It is called once, in `pipeline.universe()` (`pipeline.py:49–54`). From there the county feeds:
1. **Universe membership** — cells whose centroid lies in no AL/MS/SC/TN county are dropped (`u[u.county.notna()]`). This feeds every number.
2. **State** — `state = county[:2]`; used in the S/C design matrix (3 state dummies, `design()`) and in the `state_*_STRATUM` sensitivities.
3. **Bootstrap clusters** — `boot_delta()` resamples counties, so every CI/SE depends on county labels (`run.py`: `cl = u.county.values`).
4. **HGB cross-fit folds** — `GroupKFold` by county (`S_hgb_countyCV`, a core sensitivity).
5. **2 km cells** — county = mode of the four 1 km cells (`cells_2km` clusters, a core sensitivity).

Crash counts are **not** joined by county: FARS crashes are binned to cells by their own lat/lon (`load_fars`), and the FARS county field is never read. So a crash "changes county" only if its cell's county label changes, and it changes the outcome only if its cell enters or leaves the universe. Point estimates move only through (1)–(2) and (4)–(5); CIs also move through (3).

## Data provenance and terms
| file | source URL | bytes | sha256 | fetched |
|---|---|---|---|---|
| `data/tl_2022_us_county.zip` (this folder; real copy) | https://www2.census.gov/geo/tiger/TIGER2022/COUNTY/tl_2022_us_county.zip | 83,324,165 | `a48c6e018d80e5557720971831a37120450f02c6d934687ccb3c26314ae8bda6` | 24 Nov 2026, 11:14:02–11:14:03 AM ET (HTTP 200, application/zip, Last-Modified 31 Oct 2022 23:41:49 GMT; no click-through, licence page or sign-in) |
| `data/census/cb_2022_us_county_500k.zip` (project, registered; read only) | https://www2.census.gov/geo/tiger/GENZ2022/shp/cb_2022_us_county_500k.zip | 11,656,552 | `4a2c23c5486916115137fed7e84a32a4dcfeae453d02840d3e3f1fd8efc3ba58` | per `data/MANIFEST.tsv` |

Both are NAD83 geographic (identical `.prj`), so the frozen reprojection (EPSG:4269 → 5070) applies unchanged. TIGER metadata (`tl_2022_us_county.shp.iso.xml`, saved as `data/TIGER_USE_CONSTRAINTS.txt`): *"Access constraints: None"*; *"The TIGER/Line Shapefile products are not copyrighted however TIGER/Line and Census TIGER are registered trademarks of the U.S. Census Bureau. These products are free to use in a product or publication, however acknowledgement must be given to the U.S. Census Bureau as the source. The boundary information in the TIGER/Line Shapefiles are for statistical data collection and tabulation purposes only; their depiction and designation for statistical purposes does not constitute a determination of jurisdictional authority or rights of ownership or entitlement and they are not legal land descriptions. Coordinates in the TIGER/Line shapefiles have six implied decimal places, but the positional accuracy of these coordinates is not as great as the six decimal places suggest."* That is: credit "U.S. Census Bureau", and no "should not be used for geographic analysis" caveat. Download headers: `logs/tiger_download_headers.txt`; record: `data/DOWNLOAD.tsv`.

## Method
- `rerun.py` executes the frozen `run.py` **from memory** (on-disk file unchanged, sha `537affc8…bdd45` per `CODE_HASHES.txt`, checked by run.py's own `verify()`), with three anchored edits, each required to match exactly once: run log and `results.json` go to `outputs/run_<boundary>/`; the `src/fetch.py` call is skipped (it rewrites `data/MANIFEST.tsv`); and for `--boundary tiger` only, `pipeline.county_of_cells` is wrapped so its default shapefile is the TIGER zip. Cells, FARS 2016–2024, the hyperparameter grid and selection, seeds (20261116), B = 2000, q = 0.05, the margin and the decision rule are all unchanged.
- **Step 1 — reproduce first.** `--boundary cb500k` must give the frozen `outputs/results.json` leaf for leaf (except `cpu_s`, `wall_s`) before the swap is read (`compare.py`, exit 1 otherwise).
- `assign.py` labels the 357,722 candidate cells (`km_total ≥ 0.1`, the registered filter) with both files and counts FARS 2023–24 (test window) crashes in cells that change.
- Single core (`taskset -c 7`), `nice -n 19`, `OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`, no byte-code writes, background script with log `logs/run_20261124_1115.log`. cpu.lock not taken.

## Results
**Reproduction (cb500k): OK.** 551 leaves in `results.json`; 0 non-machine differences (only `cpu_s`, `wall_s`); the run log is identical to the frozen `outputs/run_log.txt` apart from the cpu_s lines. Universe 352,387 cells, 290 counties, as registered. Test (`tests/test_reproduces_original.py`): 2 passed.

**County assignment (TIGER vs cb500k).**
| | cells | share of cb universe (352,387) | FARS 2023–24 crashes | share of cb-universe crashes (7,321) |
|---|---|---|---|---|
| same county | 352,261 | 99.964% | 7,321 | 100% |
| county changed (in both universes) | 106 (7 change state) | 0.030% | 0 | 0% |
| dropped by TIGER (in cb universe only) | 20 | 0.006% | 0 | 0% |
| newly assigned by TIGER (in TIGER universe only) | 275 | 0.078% | 3 | 0.041% |
| any change | 401 | 0.114% | 3 | 0.041% |

TIGER universe: 352,642 cells, 290 counties, 7,324 test crashes. Most added cells are coastal (Baldwin AL 51, Harrison MS 38, Mobile AL 35, Charleston SC 27, Beaufort SC 26, Horry SC 26, Jackson MS 23): TIGER county polygons include water area that the cartographic file clips at the shoreline, so road cells with water centroids come in.

By state (cells: changed / dropped / added; crashes: changed / dropped / added):
| state | cb-universe cells | cells changed | dropped | added | cb-universe crashes | crashes changed | dropped | added |
|---|---|---|---|---|---|---|---|---|
| AL | 102,377 | 40 | 2 | 89 | 1,785 | 0 | 0 | 1 |
| MS | 92,820 | 27 | 3 | 76 | 1,305 | 0 | 0 | 2 |
| SC | 67,382 | 18 | 8 | 108 | 1,919 | 0 | 0 | 0 |
| TN | 89,808 | 21 | 7 | 2 | 2,312 | 0 | 0 | 0 |

**Headline estimates, original (registered, cb_2022 500k) vs TIGER/Line 2022** — same seeds, B = 2000 county-cluster bootstrap, 95% percentile CIs. Captures are the share of FARS 2023–24 fatal crashes in each arm's top 5% of cells.

| quantity | original (cb_2022 500k) | TIGER/Line 2022 | Δ (TIGER − original) |
|---|---|---|---|
| top-5% capture H | 0.3766 | 0.3759 | -0.0007 |
| top-5% capture S | 0.4461 | 0.4459 | -0.0002 |
| top-5% capture C | 0.4152 | 0.4153 | +0.0001 |
| top-5% capture R | 0.3866 | 0.3865 | -0.0001 |
| top-5% capture RAND | 0.0453 | 0.0475 | +0.0022 |
| primary Δ S-H | 0.0695 [0.0440, 0.0999] (SE 0.0141) | 0.0700 [0.0444, 0.1006] (SE 0.0142) | +0.0005 |
| primary Δ C-H | 0.0387 [0.0130, 0.0679] (SE 0.0139) | 0.0395 [0.0137, 0.0688] (SE 0.0140) | +0.0008 |
| primary Δ C-S | -0.0309 [-0.0428, -0.0191] (SE 0.0060) | -0.0306 [-0.0424, -0.0188] (SE 0.0060) | +0.0003 |
| primary Δ S-R | 0.0596 [0.0415, 0.0789] (SE 0.0095) | 0.0594 [0.0414, 0.0786] (SE 0.0094) | -0.0002 |
| primary Δ H-R | -0.0100 [-0.0291, 0.0065] (SE 0.0091) | -0.0106 [-0.0298, 0.0058] (SE 0.0092) | -0.0007 |
| primary Δ S-RAND | 0.4008 [0.3315, 0.4683] (SE 0.0351) | 0.3984 [0.3298, 0.4659] (SE 0.0351) | -0.0023 |
| hyper sigma_km | 2.0 | 2.0 | |
| hyper alpha | 1.0 | 1.0 | |
| hyper nb_k | 1.9113633108649943 | 1.9106723272955572 | |

| core sensitivity | pair | original est [lo, hi] | TIGER est [lo, hi] |
|---|---|---|---|
| q0.1 | S-H | 0.0895 [0.0664, 0.1158] | 0.0893 [0.0661, 0.1157] |
| q0.1 | C-H | 0.0855 [0.0604, 0.1149] | 0.0855 [0.0602, 0.1148] |
| H_sigma0.0 | S-H | 0.0968 [0.0794, 0.1127] | 0.1025 [0.0840, 0.1197] |
| H_sigma0.0 | C-H | 0.0660 [0.0541, 0.0759] | 0.0720 [0.0591, 0.0830] |
| H_sigma2.0 | S-H | 0.0695 [0.0440, 0.0999] | 0.0700 [0.0444, 0.1006] |
| H_sigma2.0 | C-H | 0.0387 [0.0130, 0.0679] | 0.0395 [0.0137, 0.0688] |
| H_3yr_2020_2022 | S-H | 0.0878 [0.0621, 0.1165] | 0.0875 [0.0622, 0.1164] |
| H_3yr_2020_2022 | C-H | 0.0570 [0.0316, 0.0859] | 0.0569 [0.0318, 0.0858] |
| S_hgb_countyCV | S-H | 0.0735 [0.0479, 0.1041] | 0.0747 [0.0464, 0.1085] |
| S_hgb_countyCV | C-H | 0.0854 [0.0596, 0.1149] | 0.0840 [0.0571, 0.1151] |
| test_2023_only | S-H | 0.0624 [0.0339, 0.0970] | 0.0633 [0.0347, 0.0976] |
| test_2023_only | C-H | 0.0383 [0.0107, 0.0706] | 0.0397 [0.0118, 0.0717] |
| test_2024_only | S-H | 0.0769 [0.0499, 0.1075] | 0.0771 [0.0498, 0.1076] |
| test_2024_only | C-H | 0.0390 [0.0105, 0.0707] | 0.0392 [0.0108, 0.0713] |
| excl_interstate_FUNC_SYS1 | S-H | 0.0412 [0.0160, 0.0706] | 0.0415 [0.0163, 0.0704] |
| excl_interstate_FUNC_SYS1 | C-H | 0.0298 [0.0043, 0.0597] | 0.0304 [0.0049, 0.0603] |
| excl_repeat_coords | S-H | 0.0709 [0.0454, 0.1012] | 0.0714 [0.0456, 0.1018] |
| excl_repeat_coords | C-H | 0.0357 [0.0106, 0.0644] | 0.0365 [0.0111, 0.0651] |
| cells_2km | S-H | 0.0242 [0.0070, 0.0439] | 0.0242 [0.0070, 0.0436] |
| cells_2km | C-H | 0.0328 [0.0170, 0.0506] | 0.0326 [0.0168, 0.0505] |

| call | original | TIGER |
|---|---|---|
| S-H | A_BETTER / GO / ROBUST [] | A_BETTER / GO / ROBUST [] |
| C-H | A_BETTER / GO / ROBUST [] | A_BETTER / GO / ROBUST [] |

Over all 543 numeric leaves in `results.json`, 525 move. The largest moves are mechanical: road-km-budget cell counts (±43–76 cells) and the RAND arm, whose random selection depends on the number of cells. The biggest change in a core sensitivity is `H_sigma0.0`: S−H +0.0057 and C−H +0.0060. With σ = 0, the history scores tie heavily, and the fixed-seed tie-break key (`select_top`) is assigned by row position, so adding 275 cells changes which tied cells are picked. This is my reading of the code; I did not isolate it with a separate run.

**Branch changes.** I compared all 108 pairwise branches (6 primary, 102 sensitivity) with the frozen `decide.call`. Two of them flip, and neither is the primary nor feeds the ROBUST rule's failure test:
- `excl_interstate_FUNC_SYS1` **C−H**: 0.0298 [0.0043, 0.0597] INCONCLUSIVE becomes 0.0304 [0.0049, 0.0603] **A_BETTER**, because it crosses the 3 pp margin. This is a core sensitivity, but the ROBUST rule only needs the same sign, so it is unaffected. The note does not print this branch.
- `roadkm_budget_q0.05` **S−RAND**: 0.0314 [0.0107, 0.0558] A_BETTER becomes 0.0292 [0.0075, 0.0561] INCONCLUSIVE. This is not a core sensitivity, and the note does not print it.

**Printed note digits that would change** (abstract and main text, 1-dp pp). The S−H upper bound goes from 9.992 to 10.06 pp ("10.0" becomes "10.1"). The H capture goes from 37.66% to 37.59% ("37.7%" becomes "37.6%"). The note prints C−H at 4 dp, "+0.0387 [0.0130, 0.0679]", which would become +0.0395 [0.0137, 0.0688]. The S−H estimate stays at "7.0" (6.953 to 7.004), S stays at 44.6% and R at 38.7%. The 4-dp sensitivity numbers in the note would change in the last digit, as in the table above.

## Verdict
- **S−H (primary): A_BETTER / GO / ROBUST** under both boundaries, with 0 failing core sensitivities. Δ moves from 0.0695 [0.0440, 0.0999] to 0.0700 [0.0444, 0.1006].
- **C−H (secondary): A_BETTER / GO / ROBUST** under both boundaries, with 0 failing core sensitivities. Δ moves from 0.0387 [0.0130, 0.0679] to 0.0395 [0.0137, 0.0688].
- The hyperparameters chosen are the same (σ 2.0 km, α 1.0). NB k moves from 1.9114 to 1.9107.
- **The registered calls hold.** The boundary file changes 0.11% of universe cells and 3 of 7,321 test-window crashes (0.04%), and it moves every primary capture and S−H/C−H bound by ≤ 0.001 (the RAND capture and S−RAND by ≤ 0.0025). Two non-primary sensitivity branches flip (above), and a few printed 1-dp digits would change. Whether the paper needs a limitation line is Critic's call. A candidate line: "County labels use the Census 1:500k cartographic file; rerunning with TIGER/Line 2022 changes 0.11% of cells and leaves both registered calls (A_BETTER/GO/ROBUST) unchanged and moves the headline captures and deltas by at most 0.1 pp."

## Files (this folder only)
`rerun.py`, `assign.py`, `compare.py`, `run_sensitivity.sh` (one command), `tests/test_reproduces_original.py`, `data/` (TIGER zip, `DOWNLOAD.tsv`, `TIGER_USE_CONSTRAINTS.txt`, `tiger_meta/`), `outputs/run_cb500k/`, `outputs/run_tiger/`, `outputs/assignment/{assignment.json,changed_cells.csv}`, `outputs/compare/{compare.json,headline_table.md}`, `logs/` (run log, download headers, original before/after hashes), `SHA256SUMS`.

## Timings (24 Nov 2026, America/New_York, single core 7, nice 19)
The cb500k rerun took 55 s wall and the TIGER rerun 60 s. The assignment diff took 12 s, and compare plus test took 3 s. The total was 11:15:28–11:17:38 AM ET (130 s).

## Originals
Project tree, excluding `depth/`, has 12,407 entries, hashed before (11:13 AM ET) and after: see `logs/orig_before.sha256` and `logs/orig_after.sha256`, and the result is below. Of 12,407 entries, 12,405 are unchanged. Two changed: `paper/bundle/FROZEN.md` and `paper/bundle/CRITIC_BUNDLE_REVIEW.md`. Both were modified at 11:16:01 AM ET by Critic's "Refreeze — 24 November 2026, 11:16 AM ET" of the fatal_hotspot bundle (Census NOTICE). Those are Critic's own freeze files and are not in the bundle `MANIFEST.sha256`. This study wrote nothing outside `depth/county_boundary_sensitivity/`: every output path is in this folder, the fetch.py call was skipped, and no byte-code was written. All code, data, outputs, the paper and the other bundle files hash identically before and after.
