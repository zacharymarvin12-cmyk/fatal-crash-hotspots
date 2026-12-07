# Number check — fatal_hotspot_vs_systemic note

Claims are split into JSON-checked rows (frozen `results.json` fields) and logged rows (non-JSON sources). All result numbers in the main note body were checked against `/workspace/lab/fatal_hotspot_vs_systemic/outputs/results.json`. All addendum numbers were checked against `/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json`. Where a RESULTS.md and the corresponding JSON disagree, the note follows the JSON and the disagreement is logged below. Rounded claims use Python half-even rounding at one decimal place on `100 *` the JSON value, except the off-Interstate Georgia S−VG lower bound, which is shown to two decimals (−0.25) as in the VMT RESULTS.md.

**Parent results JSON:** `/workspace/lab/fatal_hotspot_vs_systemic/outputs/results.json`

**Addendum results JSON:** `/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json`

**Headline used verbatim (Critic SAFE line, `REVIEW_RESULT.md` and `RESULTS.md`):**
> In AL, MS, SC and TN, ranking 1 km cells by OSM road length by class caught 44.6% of 2023–24 fatal crashes in its top 5%, vs 37.7% for a smoothed 2016–22 fatal-crash history map (+7.0 pp, 95% CI 4.4–10.0) and 38.7% for plain road length; fatal history did no better than road length, and the gap narrows off Interstates (+4.1 pp) and at 2 km cells.

## Conflicts and wording notes

1. **H−R upper bound (closed).** `primary.deltas.H-R.hi` = 0.006465505620831077 → 0.6466 pp, which rounds to **0.6 pp**. An earlier RESULTS.md prose line used 0.7 pp. Parent RESULTS.md was corrected at 3:04 PM ET (America/New_York) on 18 November 2026 to **−1.0 pp [−2.9, 0.6]**. The note prints `[−0.0291, 0.0065]` and **−1.0 pp [−2.9, +0.6]** everywhere, with no residual 0.7 mention. **Closed; note and RESULTS now both MATCH the JSON.**
2. **AMENDMENTS.md empty (closed).** An earlier RESULTS.md line 2 said “No amendments (AMENDMENTS.md empty).” That line was replaced in the same 3:04 PM ET amendment with “AMENDMENTS.md logs results-wording edits only (no numbers recomputed).” The note never stated that AMENDMENTS.md was empty. **Closed.**
3. **Off-Interstate captures in the RESULTS sensitivity list** are printed to three decimals (H 0.351, S 0.392, C 0.380, R 0.367). JSON four-decimal values are 0.3505, 0.3916, 0.3803, 0.3669. The note uses the JSON values. Display rounding only.
4. **No other RESULTS.md vs JSON conflict** was found on the point estimates and confidence limits used in the note (only trailing-zero / decimal-place display, as in S−RAND +0.401 vs JSON 0.4008).
5. **`dryrun_results.json` is not used as a result source.** Peek selection captures come from `outputs/dryrun_stdout.txt` / `dryrun_log.txt` (in-period selection only). Dry-run test-window values were cell-shuffled and are not quoted as results.
6. **Four-state S−VG lower bound (VMT RESULTS prose vs addendum JSON).** `4state.deltas.S-VG.lo` = −0.034494032609705155 → −3.4494 pp, which rounds to **−3.4 pp** at one decimal place (Python half-even). VMT `RESULTS.md` prints **−2.0 [−3.5, −0.4]**. The addendum prints **−2.0 pp [−3.4, −0.4]** and the four-decimal interval `[−0.0345, −0.0039]`. **Open conflict; JSON followed.** Source: `/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json`.
7. **Georgia in-period peek VG (VMT RESULTS vs dry-run stdout, not in results.json).** The addendum quotes RESULTS’s **0.477** (vs S 0.462). The dry-run stdout value is 0.4765, which would display as 0.476 or 0.477. Logged only; not a `results.json` number.

## Safe-line rounding (all MATCH)

| Claim in safe line | JSON field | JSON value | Display | Status |
|---|---|---|---|---|
| S 44.6% | `primary.captures.S` | 0.4461 | 44.61 → 44.6% | MATCH |
| H 37.7% | `primary.captures.H` | 0.3766 | 37.66 → 37.7% | MATCH |
| +7.0 pp | `primary.deltas.S-H.est` | 0.06952602103537768 | 6.9526 → 7.0 | MATCH |
| 95% CI 4.4 | `primary.deltas.S-H.lo` | 0.044045404137612036 | 4.4045 → 4.4 | MATCH |
| 95% CI 10.0 | `primary.deltas.S-H.hi` | 0.09992296218603884 | 9.9923 → 10.0 | MATCH |
| R 38.7% | `primary.captures.R` | 0.3866 | 38.66 → 38.7% | MATCH |
| off Interstate +4.1 pp | `sensitivities.excl_interstate_FUNC_SYS1.deltas.S-H.est` | 0.041159962582 | 4.116 → 4.1 | MATCH |

## Primary captures and contrasts (all MATCH)

| Claim | JSON field | JSON value | Display | Status |
|---|---|---|---|---|
| S 0.4461 | `primary.captures.S` | 0.4461 | 0.4461 | MATCH |
| H 0.3766 | `primary.captures.H` | 0.3766 | 0.3766 | MATCH |
| C 0.4152 | `primary.captures.C` | 0.4152 | 0.4152 | MATCH |
| R 0.3866 | `primary.captures.R` | 0.3866 | 0.3866 | MATCH |
| RAND 0.0453 | `primary.captures.RAND` | 0.0453 | 0.0453 | MATCH |
| NULL 0.0691 | `sensitivities.NULL_S_permuted_features.captures.S` | 0.0691 | 0.0691 | MATCH |
| S−H +0.0695 [0.0440, 0.0999] | `primary.deltas.S-H` | est 0.06952602103537768, lo 0.044045404137612036, hi 0.09992296218603884 | 4-decimal | MATCH |
| S−R +0.0596 [0.0415, 0.0789] / +6.0 pp [4.2, 7.9] | `primary.deltas.S-R` | est 0.059554705641305834, lo 0.041536176942200756, hi 0.07894450798894415 | 4-dec and 1-dec pp | MATCH |
| C−H +0.0387 [0.0130, 0.0679] | `primary.deltas.C-H` | est 0.03865592132222374, lo 0.013034449124047241, hi 0.06792649141256012 | 4-decimal | MATCH |
| C−S −0.0309 [−0.0428, −0.0191] | `primary.deltas.C-S` | est −0.03087009971315394, lo −0.04277510596535223, hi −0.01913155249694452 | 4-decimal | MATCH |
| H−R −0.0100 [−0.0291, 0.0065] / −1.0 pp [−2.9, +0.6] | `primary.deltas.H-R` | est −0.009971315394071848, lo −0.02907974579855151, hi 0.006465505620831077 | 4-dec MATCH; 0.6 pp vs RESULTS 0.7, see conflict 1 | MATCH to JSON |
| S−RAND +0.4008 [0.3315, 0.4683] | `primary.deltas.S-RAND` | est 0.40076492282475074, lo 0.3314678945316015, hi 0.46827988588176594 | 4-decimal (RESULTS used +0.401 [0.331, 0.468]) | MATCH |
| NULL−RAND +0.0238 [0.0010, 0.0471] | `sensitivities.NULL_S_permuted_features.deltas.S-RAND` | est 0.023767244911897283, lo 0.0009835789711570627, hi 0.04706055090708392 | 4-decimal | MATCH |
| Calls S−H and C−H: A_BETTER, GO, ROBUST, no failing core sensitivities | `calls.S-H`, `calls.C-H` | branch A_BETTER, lab_call GO, robustness ROBUST, failing_core_sensitivities [] | — | MATCH |
| k = 1.91 | `hyper.nb_k` | 1.9113633108649943 | 1.91 | MATCH |
| σ = 2 km | `hyper.sigma_km` | 2.0 | 2 | MATCH |
| α = 1 | `hyper.alpha` | 1.0 | 1 | MATCH |
| Selection H 0.353 | `hyper.sel_H["2.0"]` | 0.3529568697198755 | 0.353 | MATCH |
| Selection S 0.441 | `hyper.sel_S["1.0"]` | 0.44108492663405957 | 0.441 | MATCH |
| 48.4 CPU-s, wall 48.1 s | `cpu_s`, `wall_s` | 48.381329, 48.12604737281799 | 48.4, 48.1 | MATCH |

## Sensitivities cited in the body (all MATCH to JSON)

| Claim | JSON field | JSON (est, lo, hi or captures) | Status |
|---|---|---|---|
| q=10% S−H +0.0895 [0.0664, 0.1158] | `sensitivities.q0.1.deltas.S-H` | 0.08946865182352137, 0.06635266151822644, 0.11575835387322958 | MATCH |
| H σ=0 +0.0968 | `sensitivities.H_sigma0.0.deltas.S-H.est` | 0.09684469334790329 | MATCH |
| H 2020–22 only +0.0878 | `sensitivities.H_3yr_2020_2022.deltas.S-H.est` | 0.087829531485 | MATCH |
| HGB S−H +0.0735 [0.0479, 0.1041] | `sensitivities.S_hgb_countyCV.deltas.S-H` | 0.073487228521, 0.047879402803, 0.104136711525 | MATCH |
| 2023 only +0.0624 [0.0339, 0.0970] | `sensitivities.test_2023_only.deltas.S-H` | 0.062449745377, 0.033927571353, 0.096994579431 | MATCH |
| 2024 only +0.0769 [0.0499, 0.1075] | `sensitivities.test_2024_only.deltas.S-H` | 0.076880222841, 0.049878465651, 0.107525189312 | MATCH |
| excl. repeat coords +0.0709 [0.0454, 0.1012] | `sensitivities.excl_repeat_coords.deltas.S-H` | 0.070913127949, 0.045395883581, 0.101163418282 | MATCH |
| Off-Interstate captures H 0.3505, S 0.3916, C 0.3803, R 0.3669 | `sensitivities.excl_interstate_FUNC_SYS1.captures` | those values | MATCH |
| Off-Interstate S−H +0.0412 [0.0160, 0.0706] | `...deltas.S-H` | 0.041159962582, 0.015993334612, 0.070560571674 | MATCH |
| Off-Interstate S−R +0.0248 [0.0074, 0.0428] / +2.5 pp [0.7, 4.3] | `...deltas.S-R` | 0.024789522919, 0.007357638537, 0.042810212601 | MATCH |
| 2 km S−H +0.0242 [0.0070, 0.0439] | `sensitivities.cells_2km.deltas.S-H` | 0.024211099021, 0.006990019298, 0.043876013794 | MATCH |
| 2 km C−H +0.0328 [0.0170, 0.0506] | `sensitivities.cells_2km.deltas.C-H` | 0.032780195865, 0.016961516501, 0.050631519591 | MATCH |
| q=1% S−H +0.0132 [−0.0243, 0.0482] | `sensitivities.q0.01.deltas.S-H` | 0.013249556072, −0.024269784635, 0.048186555461 | MATCH |
| Road-km budget S−H −0.0447; ncells S 62,900, H 31,416 | `sensitivities.roadkm_budget_q0.05` | est −0.044666029231; ncells_S 62900, ncells_H 31416 | MATCH |
| Pedestrian-only S−H +0.0749 [0.0350, 0.1316] | `sensitivities.peds_only_DESCRIPTIVE.deltas.S-H` | 0.074900398406, 0.035044591070, 0.131608081307 | MATCH |
| AL +0.0768 | `sensitivities.state_AL_STRATUM.deltas.S-H.est` | 0.076750700280 | MATCH |
| MS +0.0728 | `sensitivities.state_MS_STRATUM.deltas.S-H.est` | 0.072796934866 | MATCH |
| SC +0.0849 | `sensitivities.state_SC_STRATUM.deltas.S-H.est` | 0.084940072955 | MATCH |
| TN +0.0389 [−0.0021, 0.1033] | `sensitivities.state_TN_STRATUM.deltas.S-H` | 0.038927335640, −0.002062555856, 0.103258372877 | MATCH |

Derived, from JSON (logged as derived, not a stored field):

| Claim | Derivation | Value | Status |
|---|---|---|---|
| “about 40%” / “≈ 0.41” of the S−H lead associated with Interstate crashes | (`primary.deltas.S-H.est` − `excl_interstate_FUNC_SYS1.deltas.S-H.est`) / `primary.deltas.S-H.est` = (0.069526021035 − 0.041159962582) / 0.069526021035 = 0.40799 | RESULTS says “about 40%”; note prints about 40% and ≈ 0.41, and flags this as an informal comparison of two outcome sets | MATCH to the derivation; not a JSON field |
| ~3,660 fatal crashes a year; ~250 a year inside the treated set | 7321/2 = 3660.5; 0.069526021035 × 7321 / 2 = 254.5 | “roughly 3,660” and “about 250” | MATCH as a rounded illustration; 7,321 itself is not in the JSON (see below) |

## Numbers not in `results.json` (methods / data / peek / post-hoc)

These appear in the note and are **not** treated as results from the JSON. Status is MATCH to the named source file.

| Claim | Source file | Field / location | Status |
|---|---|---|---|
| 352,387 universe cells, 290 counties | `outputs/run_log.txt`, `PREREG.md` | “universe cells 352387 counties 290”; PREREG derived-table line | MATCH (not in JSON) |
| 7,321 test fatal crashes | `outputs/run_log.txt` | “test events [2023, 2024] (universe) 7321” | MATCH (not in JSON) |
| 24,859 information-window fatal crashes | `outputs/run_log.txt` | “NB k 1.9114 info events 24859” | MATCH (not in JSON) |
| 1,381 FARS rows dropped for invalid coordinates, 2016–2024 | `outputs/run_log.txt` | “FARS rows dropped (invalid coords, US 2016-2024) 1381” | MATCH (not in JSON). Distinct from PREREG’s 1,082 dropped in 2016–2022 only; the note uses the 2016–2024 run_log figure. |
| q = 0.05 budget; margin m = 0.03; B = 2000; seed 20261116 | `PREREG.md` | Metric / CI / rule sections | MATCH (not in JSON) |
| ≥ 0.1 km OSM road; 1 km EPSG:5070; OSM 2023-01-01; Census 2022 | `PREREG.md` | Data / universe | MATCH (not in JSON) |
| 17 OSM features, 9 class features, α grid, σ grid | `PREREG.md` | Arms | MATCH (not in JSON) |
| FARS 2024 inner date 2025-11-20, believed ARF not final | `PREREG.md` | Data table | MATCH (not in JSON) |
| Peek: S ≈ 0.43 vs H ≈ 0.32; H at σ=3 km 0.325; S 0.430–0.435 | `outputs/dryrun_stdout.txt` / `dryrun_log.txt`, also `PREREG.md` | H σ=3 km 0.32492052788748677 → 0.325; S alpha grid 0.42992–0.43474 → 0.430–0.435 | MATCH to dry-run selection (not JSON) |
| “ahead by roughly 10 pp” on that peek split | same dry-run selection | 0.430–0.435 minus 0.325 ≈ 0.105–0.110 | MATCH as a rough description |
| Software versions; 8 tests passed | `PREREG.md` | Code pinning | MATCH (not in JSON) |
| PREREG sha256 `e7670e177c2bf6938fee142a9f1b8bac89c9060ede665232bd82edbed9ee498b` | `PREREG.sha256` | first line | MATCH (not in JSON) |
| Post-hoc state-only capture 0.068 vs NULL 0.069 | `RESULTS.md` / `REVIEW_RESULT.md` | Post-hoc check 1 | MATCH to those files; **not in JSON** |
| Per-cell test rates SC 0.028, TN 0.026, AL 0.017, MS 0.014 | `RESULTS.md` / `REVIEW_RESULT.md` | Post-hoc check 1 | MATCH to those files; **not in JSON** |
| Post-hoc class-only 0.441 vs S 0.446; difference +0.005 [−0.006, 0.017] | `RESULTS.md` / `REVIEW_RESULT.md` | Post-hoc check 2 | MATCH to those files; **not in JSON** |

## External benchmark numbers (opened sources; what they measure)

Quoted only after opening the document and recording the measure. None of these is a lab result.

| Claim | Source opened | What it measures | Status |
|---|---|---|---|
| 197,941 people killed in crashes on U.S. public roads, 2018–2022 | `https://highways.dot.gov/safety/data-analysis-tools/systemic/why-systemic-approach` (opened 18 Nov 2026; re-opened by WebFetch 23 Nov 2026, 23 November 2026, 7:08 AM ET; last updated 18 Feb 2026; curl HTTP 403). Saved excerpt including this count: project `sources/fhwa_why_systemic.txt` and bundle-root `sources/fhwa_why_systemic.txt`. The older hashed `lab/…/sources/fhwa_why_systemic.txt` excerpt omitted the count. | Five-year national fatality *count* of people killed in crashes on U.S. public roads in 2018–2022, not a rate and not a four-state figure. Verbatim on the opened page: “A total of 197,941 people lost their lives in crashes on public roads in the U.S. between 2018 and 2022.” | MATCH to the opened page |
| SF HIN: 12% of city street miles (12.2% in Table 1); 68% of severe and fatal injuries 2017–2021 (68.2% in Table 1); 74% of fatalities January–September 2022 | `sources/sf_hin_2022.pdf`, Executive Summary and Table 1 (opened). Title: *Vision Zero High Injury Network: 2022 Update — A Methodology for San Francisco, California*, 15 Nov 2022 v.1.0. | KSI (severe and fatal) from the linked TISS (hospital + police + medical examiner), San Francisco only. 12%/12.2% excludes freeways, the Presidio, Fort Mason and streets closed to vehicles. The 2017–2021 capture is **in-sample** (those years were used to draw the network). The 74% fatality figure is a short, only partly later follow-up (Jan–Sep 2022). Not comparable to this note’s fatal-only 1 km cell capture. | MATCH to the opened PDF |
| Alameda: “not all roads on the HINs are indicative of where crashes might happen again.” | `sources/alameda_hin_psn.pdf` (opened), p. 2 of *High-Injury Network and Proactive Safety Network Report*, September 2024. | Qualitative statement about history-based HINs. The 2024 update uses 2018–2022 fatal and severe collisions; the PSN uses roadway characteristics including high traffic volumes (ADT). | MATCH to the opened PDF |
| Khattak et al.: 2,467 segments, 268.80 km, Antwerp, 2010–2015 in two-year periods; EB better than PSI on HCCT/CSCT/ARDT | `sources/mdpi_su16041537.txt` (opened full text of *Sustainability* 2024, 16(4):1537). | Single-city urban-segment hotspot-identification comparison of EB vs PSI, with AADT among the covariates. Not a features-only systemic vs history test. | MATCH to the opened text |

## Citation verification (opened or metadata-only)

| Entry | How verified | Note |
|---|---|---|
| FHWA, “Why the Systemic Approach?” (2026) | Live page opened via WebFetch, 18 Nov 2026; quotes checked against the page. | Combined-approach recommendation and RTM remark for site-specific screening are from this page. |
| Preston et al., FHWA-SA-13-019 (July 2013) | Full PDF opened (GovInfo copy, 100 pages). | Complementary-to-site-analysis quotes are from the opened Tool. |
| AASHTO Highway Safety Manual, 1st ed., 2010, ISBN 978-1-56051-477-0 | Bibliographic details taken from the opened Tool’s reference list and from Khattak et al.’s reference 7. **The manual itself was not opened.** The note says so and quotes no HSM table or formula. | Flagged in the body. |
| Hauer (1980), *AAP* 12(2):113–117, doi 10.1016/0001-4575(80)90049-4 | Crossref record opened. **Article PDF not opened;** no result quoted. The RTM remark in the text is the opened FHWA-page sentence. | Flagged in a footnote. |
| SFDPH (2022) Vision Zero HIN update | Full PDF opened, `sources/sf_hin_2022.pdf`. | — |
| Alameda CTC (2024) HIN and PSN report | Full PDF opened, `sources/alameda_hin_psn.pdf`. | — |
| Khattak et al. (2024) | Full text opened, `sources/mdpi_su16041537.txt`. | — |
| Fawcett, Thorpe, Matthews and Kremer (2017), *AAP* 99:262–271, doi 10.1016/j.aap.2016.11.021 | Crossref record opened (four authors; metadata only). **Article text not opened and not relied on.** | Flagged in the body, as required. |

## Mandatory caveats (present in the body)

| Caveat | Where |
|---|---|
| Post-hoc checks disclosed as post-hoc | Abstract; Section 6 paragraph “Post-hoc checks (not registered; cannot change the call)” |
| Road-class mix is likely a traffic-volume proxy, LOW confidence | Abstract; Section 6 post-hoc paragraph; Section 7 |
| Data are fatal crashes only, not KSI | Abstract; Sections 1, 3, 5, 7 |
| Off-Interstate numbers and 2 km numbers are reported | Safe line (abstract); Section 6; Section 7 |
| AAP 2017 used for metadata only | Abstract; Section 2 |


## Addendum numbers (source: `/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json`)

Headline used verbatim (Critic SAFE line, VMT `REVIEW_RESULT.md` and `RESULTS.md`):
> In Georgia (outcomes unseen until the registered run), at the top 5% of 1 km road cells, an OSM road-class map and an HPMS 2022 traffic-volume map caught similar shares of 2023–24 fatal crashes (46.9% vs 47.6%; −0.8 pp, 95% CI −3.0 to +1.2, within a ±4 pp margin), consistent with traffic volume explaining much of road class's edge over plain road length; that agreement rests mainly on Interstates, and off Interstates volume barely beat road length (+0.9 pp) while adding OSM features to volume caught 3.9 pp more (registered sensitivity, not a confirmatory test).

Addendum is marked PROVISIONAL in the section title, with one sentence that it is pending a final file check.

### Addendum headline rounding (all MATCH to vmt results.json)

| Claim in addendum headline | JSON field | JSON value | Display | Status |
|---|---|---|---|---|
| GA S 46.9% | `GA.captures.S` | 0.4689 | 46.89 → 46.9% | MATCH |
| GA VG 47.6% | `GA.captures.VG` | 0.4764 | 47.64 → 47.6% | MATCH |
| −0.8 pp | `GA.deltas.S-VG.est` | −0.0075107296137339056 | −0.751 → −0.8 | MATCH |
| CI −3.0 | `GA.deltas.S-VG.lo` | −0.030100897826948594 | −3.010 → −3.0 | MATCH |
| CI +1.2 | `GA.deltas.S-VG.hi` | 0.012160022879718782 | 1.216 → 1.2 | MATCH |
| off-I VG−R +0.9 pp | `GA.sens.excl_interstate_FUNC_SYS1.deltas.VG-R.est` | 0.009220… | 0.922 → 0.9 | MATCH |
| off-I OSM add 3.9 pp | `GA.sens.excl_interstate_FUNC_SYS1.deltas.SV-VG.est` | 0.039396… | 3.940 → 3.9 | MATCH |

### Addendum table and primary contrasts (all MATCH to vmt results.json)

| Claim | JSON field | JSON value | Display | Status |
|---|---|---|---|---|
| GA S 0.4689 | `GA.captures.S` | 0.4689 | 0.4689 | MATCH |
| GA VG 0.4764 | `GA.captures.VG` | 0.4764 | 0.4764 | MATCH |
| GA SV 0.4843 | `GA.captures.SV` | 0.4843 | 0.4843 | MATCH |
| GA V 0.4757 | `GA.captures.V` | 0.4757 | 0.4757 | MATCH |
| GA CLS 0.4539 | `GA.captures.CLS` | 0.4539 | 0.4539 | MATCH |
| GA R 0.416 | `GA.captures.R` | 0.416 | 0.416 | MATCH |
| GA RAND 0.0465 | `GA.captures.RAND` | 0.0465 | 0.0465 | MATCH |
| GA NULL 0.0554 | `GA.sens.NULL_VG_permuted_vkt.captures.VG` | 0.0554 | 0.0554 | MATCH |
| 4-state S 0.4461 | `4state.captures.S` | 0.4461 | 0.4461 (parent integrity) | MATCH |
| 4-state VG 0.4659 | `4state.captures.VG` | 0.4659 | 0.4659 | MATCH |
| 4-state SV 0.4684 | `4state.captures.SV` | 0.4684 | 0.4684 | MATCH |
| 4-state V 0.4603 | `4state.captures.V` | 0.4603 | 0.4603 | MATCH |
| 4-state CLS 0.4409 | `4state.captures.CLS` | 0.4409 | 0.4409 | MATCH |
| 4-state R 0.3866 | `4state.captures.R` | 0.3866 | 0.3866 | MATCH |
| 4-state RAND 0.0453 | `4state.captures.RAND` | 0.0453 | 0.0453 | MATCH |
| 4-state NULL 0.0678 | `4state.sens.NULL_VG_permuted_vkt.captures.VG` | 0.0678 | 0.0678 | MATCH |
| GA S−VG −0.0075 [−0.0301, 0.0122] / −0.8 pp [−3.0, +1.2] | `GA.deltas.S-VG` | est −0.0075107, lo −0.0301009, hi 0.0121600 | 4-dec and 1-dec pp | MATCH |
| 4-state S−VG −0.0198 [−0.0345, −0.0039] / −2.0 pp [−3.4, −0.4] | `4state.deltas.S-VG` | est −0.0198…, lo −0.0344940, hi −0.0039… | 4-dec MATCH; −3.4 pp vs RESULTS −3.5, see conflict 6 | MATCH to JSON |
| GA SV−VG +0.8 pp [−1.3, +2.6] | `GA.deltas.SV-VG` | est 0.007868, lo −0.013266, hi 0.026118 | 0.787/−1.327/2.612 | MATCH |
| GA S−R +5.3 pp [2.6, 8.6] | `GA.deltas.S-R` | est 0.052933, lo 0.026176, hi 0.086361 | 5.293/2.618/8.636 | MATCH |
| GA VG−R +6.0 pp [2.7, 10.3] | `GA.deltas.VG-R` | est 0.060443, lo 0.026776, hi 0.103232 | 6.044/2.678/10.323 | MATCH |
| final EQUIVALENT, GA ROBUST, 4-state INCONCLUSIVE, agreement PARTIAL | `calls.S-VG` | final_branch EQUIVALENT; GA_robustness ROBUST; four_state_branch_nonblind INCONCLUSIVE; agreement PARTIAL | as printed | MATCH |
| SV−VG final EQUIVALENT (both sets) | `calls.SV-VG` | both branches EQUIVALENT, CONSISTENT, ROBUST | as printed | MATCH |
| cpu 52.5 s / wall 51.5 s | `cpu_s` / `wall_s` | 52.53076 / 51.51062 | 52.5 / 51.5 | MATCH |

### Addendum sensitivities and derived quantities (MATCH to vmt results.json)

| Claim | JSON field | JSON value | Display | Status |
|---|---|---|---|---|
| q=10% S−VG −3.6 pp [−5.4, −2.0] | `GA.sens.q0.1.deltas.S-VG` | est −0.036123, lo −0.054018, hi −0.019818 | −3.612/−5.402/−1.982 | MATCH |
| off-I VG−R +0.9 pp [−1.9, 4.4] | `GA.sens.excl_interstate_FUNC_SYS1.deltas.VG-R` | est 0.009220, lo −0.019378, hi 0.044134 | 0.922/−1.938/4.413 | MATCH |
| off-I S−VG +1.9 pp [−0.25, 3.9] | `GA.sens.excl_interstate_FUNC_SYS1.deltas.S-VG` | est 0.019279, lo −0.002527, hi 0.038763 | 1.928; lo shown at 2 dec as −0.25 | MATCH |
| off-I SV−VG +3.9 pp [2.1, 5.6] | `GA.sens.excl_interstate_FUNC_SYS1.deltas.SV-VG` | est 0.039396, lo 0.020758, hi 0.056217 | 3.940/2.076/5.622 | MATCH |
| FUNC_SYS 1–6 S−VG −1.3 pp [−3.7, +0.7] | `GA.sens.outcome_fedaid_FUNC_SYS_1to6.deltas.S-VG` | est −0.013377, lo −0.037299, hi 0.006918 | −1.338/−3.730/0.692 | MATCH |
| FUNC_SYS captures S 0.5022, VG 0.5156 | `…captures.S` / `.VG` | 0.5022 / 0.5156 | as printed (RESULTS used 0.502, 0.516) | MATCH |
| unimputed S−VG −0.7 pp [−2.9, +1.1] | `GA.sens.VG_obs_no_imputation.deltas.S-VG` | est −0.006795, lo −0.028844, hi 0.011435 | −0.680/−2.884/1.144 | MATCH |
| excl. imputed AADT S−VG −1.0 pp [−3.4, +1.0] | `GA.sens.excl_cells_with_imputed_AADT.deltas.S-VG` | est −0.010216, lo −0.034056, hi 0.010222 | −1.022/−3.406/1.022 | MATCH |
| 2 km S−VG +0.1 pp [−1.6, 1.9] | `GA.sens.cells_2km.deltas.S-VG` | est 0.001427, lo −0.016284, hi 0.019258 | 0.143/−1.628/1.926 | MATCH |
| 2023 only +0.6 pp | `GA.sens.test_2023_only.deltas.S-VG.est` | 0.006069 | 0.607 → 0.6 | MATCH |
| 2024 only −2.3 pp | `GA.sens.test_2024_only.deltas.S-VG.est` | −0.022848 | −2.285 → −2.3 | MATCH |
| NULL−RAND +0.0089 [−0.0063, 0.0228] | `GA.sens.NULL_VG_permuted_vkt.deltas.VG-RAND` | est 0.008941, lo −0.006299, hi 0.022830 | 4-decimal | MATCH |
| se(S−VG) 0.0107 | `GA.deltas.S-VG.se` | 0.01068731485961859 | 0.0107 | MATCH |
| ratio (VG−R)/(S−R) GA 1.14 | derived from `GA.deltas.VG-R.est` / `S-R.est` | 0.06044349 / 0.05293276 = 1.14189 | 1.14; descriptive, no CI | MATCH |
| ratio four-state 1.33 | derived from `4state.deltas.VG-R.est` / `S-R.est` | 0.07936074 / 0.05955471 = 1.33257 | 1.33; descriptive, no CI | MATCH |
| registered selection GA VG 0.482 vs S 0.468 | `GA.alpha_selection.VG['0.0']` / `S['1.0']` | 0.4820439 / 0.4682947 | 0.482 / 0.468 | MATCH |
| registered selection 4-state VG 0.464 vs S 0.441 | `4state.alpha_selection.VG['0.0']` / `S['1.0']` | 0.4639395 / 0.4410849 | 0.464 / 0.441 | MATCH |

### Addendum numbers not in vmt results.json (matched to other tagged sources)

| Claim | Source | Status |
|---|---|---|
| GA 2,796 test crashes; 120,803 cells; 159 counties | VMT `outputs/run_log.txt` / `PREREG.md` | MATCH to those sources (not JSON) |
| 17% of Georgia F1–6 km imputed | VMT PREREG / SCREEN (17.1% in SCREEN) | MATCH to those sources (display 17%) |
| Peek four-state VG 0.4494 vs S 0.4347; Georgia 0.4765 vs 0.4622 | VMT dry-run stdout (4 dp as printed) | MATCH to dry-run stdout and corrected RESULTS.md |
| ~3,400 suggested by 2021–22 screen; screened SE 0.0138 | VMT SCREEN / REVIEW (screen total 3,358) | MATCH to those sources (not JSON) |
| PREREG sha256 c514f689…82499f | VMT `PREREG.sha256` | MATCH |
| HPMS AADT definition and coverage caveat | Opened `sources/fhwa_hpms_public_release.txt` (FHWA page last updated 13 Sep 2022) | MATCH (opened source, not a result number) |

## Check count

Last updated: 23 November 2026, 7:08 AM ET (America/New_York). This packaging pass re-checked the official JSON fields used in the safe line and the closed H−R upper bound, and re-confirmed the open VMT four-state S−VG lower-bound conflict, against the frozen files `/workspace/lab/fatal_hotspot_vs_systemic/outputs/results.json` and `/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json`. No frozen RESULTS file was edited. Table row counts below are a recount of this file's claim tables (121 rows tagged MATCH, 0 tagged MISMATCH).

**Split.** A row is **JSON-checked** if its value is read or derived from one of the two frozen `results.json` files. A row is **logged** if it is taken from a non-JSON source (run logs, PREREG, SCREEN, dry-run stdout, opened external documents, or citation-verification notes).

- **JSON-checked: 97 MATCH** (parent 49 + addendum 48).
- **Logged: 24 MATCH** (parent 20 + addendum 6).
- **Combined MATCH: 121**.
- **MISMATCH: 0**.

Parent JSON-checked breakdown (unchanged): safe-line rounding 7; primary captures, contrasts, hyperparameters, timing, calls 20; sensitivities 20; derived JSON illustrations 2. Parent logged: 16 methods/data/peek/post-hoc + 4 opened-source benchmark numbers.

Addendum JSON-checked breakdown (unchanged): headline rounding 7; table and primary contrasts / calls / timing 24; sensitivities and derived JSON quantities 17. Addendum logged: 6 (run_log / PREREG / SCREEN / dry-run / opened HPMS source).

**Open conflicts (JSON followed, as required):**
1. Four-state S−VG lower bound: VMT `RESULTS.md` prints −3.5 pp; `4state.deltas.S-VG.lo` = -0.034494032609705155 → -3.4 pp at one decimal (Python half-even on 100×value). The note prints −3.4 pp. Logged in this file, conflict 6, and in `ERRATA.md`.
2. Georgia in-period peek VG: VMT RESULTS 0.477 vs dry-run stdout 0.4765 (not a `results.json` field). Logged only.

Two earlier parent conflicts (H−R upper 0.7 vs JSON 0.6, and “AMENDMENTS.md empty”) are closed: parent `RESULTS.md` was corrected at 3:04 PM ET on 18 November 2026, and the note matches the parent JSON.

**Page count:** 10 (`pdfinfo` of `paper/note.pdf`, rebuilt 22 November 2026, 10:12 PM ET).

## Update 3:16 PM ET (America/New_York), 18 Nov 2026
- Conflict 6 CLOSED: VMT RESULTS.md corrected to 4-state S−VG [−3.4, −0.4]; matches JSON and addendum.
- Conflict 7 CLOSED: peek values now quoted at printed 4 dp from outputs/dryrun_stdout.txt (GA VG 0.4765 vs S 0.4622; 4-state VG 0.4494 vs S 0.4347); note and RESULTS.md agree.
- Open conflicts: none.
