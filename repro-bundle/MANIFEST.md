# MANIFEST — fatal_hotspot_vs_systemic paper source bundle

Internal only. Licence: **TBD (pending user approval)**. Do not publish.

**Bundle path:** `/workspace/lab/fatal_hotspot_vs_systemic/paper/bundle/`

**Built / last updated:** 23 November 2026, 2:08 PM ET; county-boundary limitation pass 24 November 2026 (America/New_York; see the last row).

**Paper PDF:** `note.pdf`, 11 pages. Rebuilt 24 November 2026 after the §3 Data county-boundary limitation line (Critic `depth/county_boundary_sensitivity/REVIEW_RESULT.md`). Command (copy of note.tex, references.bib, figures/): `SOURCE_DATE_EPOCH=1795538100 nice -n 19 tectonic -X compile note.tex` (byte-reproducible; REPRO.md §6). Earlier: 10 pages, ODbL-link rebuild 23 November. Tool versions: pandoc not used for this note (hand-maintained `.tex`); tectonic 0.17.0.

**Number check:** JSON-checked 97 MATCH / logged 24 MATCH / combined 121 MATCH / **MISMATCH 0** (`number_check.md`, pre-limitation text; registered numbers unchanged since). 24 Nov limitation pass: independent check note.md 126/126, note.tex 159/159 MATCH, 0 MISMATCH; the line (Critic Erratum superseding text, 11:39 AM ET) is checked by `repro/limitation_check.py` → `LIMITATION_CHECK.md`: 20/20 MATCH, 0 MISMATCH. See REPRO.md §6–7.

**Canonical paper:** bundle-root `note.md` / `note.tex` / `note.pdf`. The copy under `lab/fatal_hotspot_vs_systemic/paper/` is the frozen pre-packaging snapshot (18 November 2026), hashed in `MANIFEST.sha256` and not deleted. See `LAB_PAPER_SNAPSHOT.md` and the bundle README.

**Attribution:** `NOTICE` (bundle root, outside `lab/`) lists third-party data and terms as stated in project source files. OSM credit in the note, README, and NOTICE: © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). FARS, Census, and addendum HPMS terms are flagged not verified.

**Clearance relied on:** `REVIEW_RESULT.md` (18 November 2026): ACCEPT the registered GO (ROBUST); fix-check **CLEARED for Writer** (internal).

**OSM data on disk:** Geofabrik dated extracts `data/osm/alabama-230101.osm.pbf`, `mississippi-230101.osm.pbf`, `south-carolina-230101.osm.pbf`, `tennessee-230101.osm.pbf` (OSM as of 2023-01-01), plus the derived `data/cells_osm230101.pkl`. Credit: © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright).

**Engineer's reproduction tree** (`lab/`, `repro/`, `tools/`, `run_all.sh`, `MANIFEST.sha256`) is part of this bundle and is not re-hashed file-by-file here; see `MANIFEST.sha256`. No hashed file under `lab/` was edited this pass.

## Files (paper packaging layer)

| File | sha256 | bytes | Source / notes |
|---|---|---:|---|
| `note.md` | `44b8e7e5aac84df471b017f6d3c299d0b46ad362e70b1dbf93161916067b7b59` | 29752 | **24 Nov 2026: §3 Data county credit + Critic limitation line (verbatim), no number changed.** paper/note.md — Canonical Markdown source. This pass: ODbL credit in §3 Data now includes the link https://www.openstreetmap.org/copyright. The reproducibility-statement credit is unchanged (no second URL). No number changes. |
| `note.tex` | `0566de9b281605dbb0e08302cbc6436b5b21eb6a6a08ffddbc8b704a46c22902` | 34961 | **24 Nov 2026: same limitation edit, LaTeX-escaped.** paper/note.tex — Canonical LaTeX source, same ODbL-link edit as note.md. Hand-maintained; not pandoc-generated. |
| `note.pdf` | `16cb919d9ee9eee6da7d61126a8d5f82eb871d21a4c7dd34ac392f3a09bd75ac` | 153147 | **24 Nov 2026: rebuilt, 11 pages, SOURCE_DATE_EPOCH=1795538100 (byte-reproducible).** paper/note.pdf — Rebuilt 23 November 2026, 2:07 PM ET with tectonic 0.17.0 under nice -n 19 after the ODbL-link edit. Still 10 pages. Command: nice -n 19 tectonic -X compile note.tex. |
| `references.bib` | `64c953f2b7e93fc4ff0c43b1df554308c9f8d140b1133d875a87c5fba983fc54` | 3656 | paper/references.bib — Bibliography (9 entries). Unchanged this pass. |
| `number_check.md` | `b75f4d86955dbce9ab4a2d8600a0462b0939982e5fdf9197c932759492c461df` | 27874 | paper/number_check.md — Number check, last updated 23 November 2026, 7:08 AM ET. JSON-checked 97 / logged 24 / MATCH 121 / MISMATCH 0. Not re-tabulated this pass: the only paper-text change is the ODbL URL, which introduces no new numeric tokens. |
| `REFERENCES_CHECK.md` | `008108f943eb6d9a88196b003b68288a0f041b589e04a54ce7d6d7a19eb7f9aa` | 5192 | Locator status for bib entries. Not re-opened this pass. |
| `ERRATA.md` | `0468833e54dcc600d09b6dfd30bb07d9888351f1aa95210fb26cc4d30d3ca603` | 1256 | Open JSON-vs-RESULTS display conflicts; frozen RESULTS not edited. |
| `README.md` | `45b75533f15500660a01a97fc3b01be7ed77be78cf5f67a7face090725f45767` | 7454 | **24 Nov 2026: county-boundary limitation section; 153-file manifest.** Bundle README. Canonical-paper note retained; ODbL credit with https://www.openstreetmap.org/copyright; pointer to NOTICE; line 35 updated (24 November 2026, 5:21 AM ET) to the 121-file root+lab manifest scope. |
| `LAB_PAPER_SNAPSHOT.md` | `c59b19d3f4cf15a0b3828f88c0c3609d96459650e3e0f1dd4ae8f4f6e2a9df8d` | 1175 | **24 Nov 2026: notes project paper/note.* is now a pre-limitation copy.** Marks lab/fatal_hotspot_vs_systemic/paper/ as the frozen pre-packaging snapshot (hashed in MANIFEST.sha256). Canonical note is the bundle-root note.*. Placed outside lab/ so MANIFEST.sha256 still verifies. |
| `NOTICE` | `006797a752833d4bab6ae59409076bbf4c73c05e225db015e874920d429bac85` | 4776 | Updated 24 November 2026, 11:13 AM ET (Lead Innovator OK to apply staged Census Use Constraints). FARS terms line remains the 403 Access Denied wording. HPMS terms unchanged. OSM credit © OpenStreetMap contributors, ODbL, with copyright link. Code licence TBD (pending user approval). |
| `sources/fhwa_why_systemic.txt` | `9754aeb78479c34d3e3b7778215dd49445306376c2d1270462beab21ff5e00b8` | 1617 | Complete saved excerpt of the opened FHWA page, including the verbatim 197,941 sentence. The older hashed lab/…/sources/ excerpt omitted the count and was not changed. |
| `REPRO.md` | `eb5a444294e96e50aca78380a30099f310d0d2a7fae2f163023010018b879e53` | 9490 | **24 Nov 2026: §6 limitation pass, PDF command, checks, cold starts.** Engineer's repro bundle — Reproduction steps for run_all.sh. |
| `COLDSTART_ENGINEER.md` | `fdc3169e9eac8e8912a8435016b5ae543c5bf48c35abe6cee17b52d708b86614` | 2503 | Engineer's repro bundle — Cold-start report. |
| `DATA_SOURCES.tsv` | `9ad6b9565f495a151d0305f40fad708706be0b27d39d14ea5925c201d12b275b` | 4488 | Engineer's repro bundle — sha256, bytes, paths, upstream URLs for the 15 data files, including the four OSM extracts. |
| `MANIFEST.sha256` | — | — | Engineer's repro bundle — sha256 of all 153 shipped files (root + `lab/` + `depth/`; excludes itself, root `FROZEN.md`, `CRITIC_BUNDLE_REVIEW.md`); checked by `run_all.sh`. Not hashed here because `MANIFEST.sha256` hashes `MANIFEST.md` (circular); pinned in `FROZEN.md` instead. |
| `requirements.in` | `13e63696c804afb1f94fc49af983830ce4dfda8a922cc0352e1388c760f03a29` | 554 | Engineer's repro bundle |
| `requirements.lock` | `8b7f64bf2eb6eb6e2fed2b41ce31767203a8b42e64d5eff514fabb1456ba0d43` | 88966 | Engineer's repro bundle — Hash-pinned env. |
| `run_all.sh` | `69790314dd71dfb4fc3bfd096fc1e84e90f8902d94f83e0271811bc1d3fc1653` | 5885 | Engineer's repro bundle — One-command reproduction. |
| `figures/make_figures.py` | `64f434420addbe7c00f5674329c0dc481939d42a1b14d4a834dab3031e03778a` | 4799 | paper/figures/make_figures.py — Figure-build script. |
| `figures/primary_captures.pdf` | `ca8b94c80cf9d3bae5a5da93815c7ec34db56dedbf3ed31422adb523ddb80614` | 14944 | paper/figures/primary_captures.pdf — Figure used by note.tex. |
| `figures/primary_captures.png` | `440e14761f0483ef0b7761779b3a3f6de0c1a066c091757af0ccb73606e60c5b` | 39877 | paper/figures/primary_captures.png — Figure used by note.tex. |
| `figures/sh_forest.pdf` | `9d888d9a0369d0f14f7be02c1239cb178e9df43430197ca5f653ac3382db0de0` | 28384 | paper/figures/sh_forest.pdf — Figure used by note.tex. |
| `figures/sh_forest.png` | `f8b1cebcd6dff3c8bdb5e48da5fba25aec8d2cecb66a231aee47ed88a90ffbe2` | 104566 | paper/figures/sh_forest.png — Figure used by note.tex. |
| `LIMITATION_CHECK.md` | `8ce655ec9002edd30502354886fded2b22e953a9f2b9ea20ce84457af4de7812` | 2801 | 24 Nov 2026: output of `repro/limitation_check.py` (the §3 Data limitation line vs the shipped sensitivity outputs). |
| `repro/limitation_check.py` | `d11026c84557db84f5ead3a76f789b8b212585c5528de7ada19a0a42a8a62353` | 8958 | 24 Nov 2026: bundle-only check of the limitation line (Erratum text); 20/20 MATCH, exit 0. |
| `depth/county_boundary_sensitivity/SHIPPED.sha256` | `956f2cb252488fa9b191cd0da4b0b630e83a0fcccab808247f71c32c06463e82` | 2667 | 24 Nov 2026: sha256 of the 29 other files of the shipped depth-study copy (SENSITIVITY.md, REVIEW_RESULT.md, code, outputs, TIGER terms/metadata; TIGER zip not shipped, see BUNDLE_COPY.md). All 30 are also in MANIFEST.sha256. |

## Provenance (results and preregistration)

| File | sha256 | bytes | Source / notes |
|---|---|---:|---|
| `provenance/AMENDMENTS.md` | `b620d0d5834e81065d5cf150896be5c0c42f003eabae56d22c4e26234eebe145` | 864 | project AMENDMENTS.md |
| `provenance/DATA_HASHES.tsv` | `62c227aa05cc2a0a342c71632d7340b4047f1a4d7f658d11591290b70aedad7e` | 2670 | project DATA_HASHES.tsv (includes the four OSM PBF hashes) |
| `provenance/PREREG.md` | `e7670e177c2bf6938fee142a9f1b8bac89c9060ede665232bd82edbed9ee498b` | 8197 | project PREREG.md |
| `provenance/PREREG.sha256` | `b8be88d6770cfe5de8373729598551ab92b52f311237c893eafa3b118d923eb5` | 240 | project PREREG.sha256 |
| `provenance/REVIEW_RESULT.md` | `d26c129a48f42909b7fce8e56e8faef3ff9ed5bd566387c81a0d1cd5e7b5d955` | 4177 | project REVIEW_RESULT.md (Critic ACCEPT / CLEARED for Writer) |
| `provenance/results.json` | `0794de44de16d488119342a3134a1484be95b2c307859e820672ee249d91f4bf` | 20048 | lab outputs/results.json (parent, number authority) |
| `provenance/run_log.txt` | `166f3134247cc3c79ad01bbab237ad6e8af8b696efa75ed5ff98b4eed4a6222d` | 11291 | outputs/run_log.txt (logged n, dropped rows, etc.) |
| `provenance/vmt_PREREG.sha256` | `cf886a37353ad584fc9125e096982c04c46b5cb90294d4b8eee53b5008beb812` | 240 | project fatal_hotspot_vs_systemic_vmt/PREREG.sha256 |
| `provenance/vmt_results.json` | `607921a68f35cf43840b1775e1880bbfabd40ad044a3941979dc4112231ab90c` | 43158 | fatal_hotspot_vs_systemic_vmt/outputs/results.json (addendum number authority) |

## This manifest

| file | sha256 | size (bytes) | source |
|---|---|---:|---|
The `MANIFEST.md` sha256 and size in the next row are of this file through the previous line (lines 1–72): everything except its own row. Recompute `sha256sum MANIFEST.md` on the bundled file if a hash of the complete file is required.
| `MANIFEST.md` | `2da3760c18af6d74f457edf0218b5ded8c4c1e2ce6826257e9793e32eadcfeab` | 10776 | updated 24 November 2026, 11:46 AM ET (FIX-LIST) (county-boundary limitation pass: note/README/REPRO/LAB_PAPER_SNAPSHOT rows, new LIMITATION_CHECK / limitation_check.py / depth rows, 153-file manifest) — Self-hash is of lines 1–72, everything except this row. |
