# fatal_hotspot_vs_systemic — self-contained reproduction bundle

Internal only. Licence: **TBD (pending user approval)**. Do not publish. Built by Engineer, 22 Nov 2026 (America/New_York).
Project: history hotspot map (H) vs free OSM systemic map (S) vs EB combination (C) for locating 2023–24 FARS fatal crashes in
AL/MS/SC/TN, top 5% of 1 km cells. Registered call (Critic: ACCEPT the registered GO, ROBUST): **primary S−H A_BETTER → GO, ROBUST;
secondary C−H A_BETTER → GO, ROBUST.** (The project README status line was updated on 22 November 2026 to Critic-cleared / ACCEPT the registered GO.)

## Quick start (Linux x86_64, Python 3.13; no network after the pip install)
```bash
cd <this bundle>
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun          # ~1.5 min, 1 core, ~1 GB RAM
```
Exit code 0 = reproduced. Read `<out-dir>/SUMMARY.json` (calls, primary captures, S−H / C−H deltas, hyper-parameters, compare verdict).
Options: `--figures` (redraw the 2 note figures into `<out-dir>/figures/`, +5 s), `--rebuild-cells` (re-derive the cached 1 km cell
table from the OSM extracts and compare, +~6 min), `--no-test`, `--python PATH`, `--force`.
The out-dir defaults to `./out_rerun`; anything under `lab/`, `repro/` or `tools/` is refused, and so is a non-empty dir unless `--force`.

## For a wrapper (e.g. roadclass-fatal-cell-lookup)
Call `run_all.sh --out-dir <fresh dir>` and check the exit code; then read `<out-dir>/SUMMARY.json` or the full `<out-dir>/results.json`
(same schema as the shipped `lab/fatal_hotspot_vs_systemic/outputs/results.json`). The bundle does **not** export per-cell ranks:
the registered run writes only aggregate captures/deltas. The cell universe and features are in
`lab/fatal_hotspot_vs_systemic/data/cells_osm230101.pkl`; arm scores are built in memory by `run.py` (`arms()`), so a per-cell export
would be new code on top of the frozen pipeline (see COLDSTART_ENGINEER.md, flags).

## What is here
| Path | What |
|---|---|
| `lab/fatal_hotspot_vs_systemic/` | full project copy (run.py, src/, tests/, hash registers, PREREG, RESULTS, REVIEW_*, outputs/, paper/, sources/) with all data as **real files** (no symlinks; the project had none) |
| `repro/run_frozen.py` | runs a frozen script unchanged on disk, outputs redirected to `--out-dir`, no downloads (REPRO.md §3) |
| `tools/pathshim/` | access trace (+ in-memory relocation); `tools/compare_outputs.py` leaf-by-leaf JSON comparison |
| `run_all.sh` | tests → registered run → [figures] → [cell rebuild] → comparison → SUMMARY.json |
| `requirements.in`, `requirements.lock` | hash-pinned env = exact `pip freeze` of the project .venv that made the results (numpy 2.5.5, pandas 3.1.1, scipy 1.18.1, scikit-learn 1.9.1, shapely 2.2.0, pyproj 3.8.0, pyshp 3.1.9, osmium 4.3.2, pytest 9.2.0, …) + matplotlib 3.11.2 for `--figures` |
| `DATA_SOURCES.tsv` | sha256, bytes, bundle path, the original path each copy came from, and the upstream URL, for all 15 data files |
| `MANIFEST.sha256` | sha256 of all 153 shipped bundle files (root paper/docs/provenance/figures + `lab/`, `repro/`, `tools/`, `independent_check/`, `depth/`, requirements; excludes `MANIFEST.sha256`, `CRITIC_BUNDLE_REVIEW.md`, `FROZEN.md`); checked by `run_all.sh` |
| `COLDSTART_ENGINEER.md` | cold-start report |
No `_lib` dependency: the project imports nothing from `/workspace/lab/_lib` (checked), so nothing is vendored.

## County-boundary limitation (added 24 November 2026)
The canonical note's §3 Data now has the county credit "2022 Census cartographic 1:500,000 county file (Source: U.S. Census Bureau)" and Critic's limitation line, inserted verbatim from `depth/county_boundary_sensitivity/REVIEW_RESULT.md`. No registered number changed.
- `depth/county_boundary_sensitivity/` is a copy of the cited depth study (cb 500k vs TIGER/Line 2022): SENSITIVITY.md, Critic's REVIEW_RESULT.md, code, outputs and terms. It has real copies only, with sha256 in its `SHIPPED.sha256`. The 83 MB TIGER zip is not shipped; its URL and sha are in `BUNDLE_COPY.md`.
- `repro/limitation_check.py` ties every number and label in the line to those outputs and to the frozen `results.json`, writing `LIMITATION_CHECK.md`. Run it with `.venv/bin/python repro/limitation_check.py --report LIMITATION_CHECK.md`, offline and bundle-only.
- PDF rebuild, which is byte-reproducible: `SOURCE_DATE_EPOCH=1795538100 tectonic -X compile note.tex`, run in a copy holding `note.tex`, `references.bib` and `figures/`. See REPRO.md.

## Data (bundle is ~762 MB; 755 MB of it is data)
| Files | Size | Source | Redistribution |
|---|---|---|---|
| `data/fars/FARS2016…2024NationalCSV.zip` (9) | 263 MB | NHTSA FARS, static.nhtsa.gov | terms: see https://static.nhtsa.gov/nhtsa/downloads/FARS/; not verified (see `NOTICE`) |
| `data/census/cb_2022_us_county_500k.zip` | 12 MB | US Census cartographic boundaries 2022 | terms: see https://www2.census.gov/geo/tiger/GENZ2022/shp/cb_2022_us_county_500k.zip; not verified (see `NOTICE`) |
| `data/osm/{alabama,mississippi,south-carolina,tennessee}-230101.osm.pbf` | 446 MB | Geofabrik dated extracts = OpenStreetMap as of 2023-01-01 | Credit as in the note: © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). ODbL text: https://opendatacommons.org/licenses/odbl/ |
| `data/cells_osm230101.pkl` | 34 MB | derived from the 4 OSM extracts by `src/osm_features.py` | Derived from the OSM extracts. Same credit: © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). |
All upstream URLs and sha256 are in `DATA_SOURCES.tsv` (and the project's `DATA_HASHES.tsv`, which the run's hash gate checks).
Credit, as required: © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). See also `NOTICE`. The four Geofabrik extracts on disk are `data/osm/{alabama,mississippi,south-carolina,tennessee}-230101.osm.pbf` (OSM as of 2023-01-01); `data/cells_osm230101.pkl` is derived from them.
Internal use only in any case; any external sharing needs the user's approval and must carry the OSM attribution.

## Scope and limits
- Reproduces the registered `--run` from the shipped data: every data file is re-hashed against `DATA_HASHES.tsv` and the code
  against `CODE_HASHES.txt` at run time. The run uses the cached cell table; `--rebuild-cells` re-derives and compares it.
- `cpu_s`, `wall_s` in results.json are machine-dependent (excluded from the comparison).
- `paper/` (note, figures, number_check) is shipped as-is; the PDF build is not part of the repro. `--figures` redraws figures only.

See `REPRO.md` for steps, the in-memory patches and the verification.

## Canonical paper copy

The **canonical** note is at the bundle root: `note.md`, `note.tex`, `note.pdf` (plus `number_check.md`, `references.bib`, `figures/`). That is the packaging tree Critic spot-checked. The copy under `lab/fatal_hotspot_vs_systemic/paper/` is a **frozen pre-packaging snapshot** (18 November 2026), hashed in `MANIFEST.sha256`; it was not deleted, so that manifest still verifies. See `LAB_PAPER_SNAPSHOT.md`. The 197,941 FHWA fatality count is sourced from the opened page https://highways.dot.gov/safety/data-analysis-tools/systemic/why-systemic-approach; a saved excerpt, including that count, is at `sources/fhwa_why_systemic.txt` (bundle root, not the older hashed excerpt under `lab/…/sources/`).
