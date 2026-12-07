# REPRO.md — fatal_hotspot_vs_systemic bundle

Internal only. Licence TBD (pending user approval). Engineer, 22 Nov 2026 (America/New_York).

## 1. Rerun
```bash
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun [--figures] [--rebuild-cells] [--no-test] [--python PATH] [--force]
```
One core, `nice -n 19`, `OMP_NUM_THREADS=1`, ~1 GB RAM, no cpu.lock needed (lab rule: lock only above 1 core or 2 GB). No network.

## 2. Steps
1. Venv check: refuses a non-venv interpreter or versions other than the pins of the original run.
2. Bundle `MANIFEST.sha256` (all code, data, frozen outputs) — abort on any change.
3. `pytest tests/` (test_decide.py, test_pipeline.py).
4. `run.py --run` through `repro/run_frozen.py`: the fetch step re-hashes all 14 downloaded data files offline and writes
   `<out>/MANIFEST.tsv`; `verify()` checks CODE_HASHES.txt (code), that manifest vs DATA_HASHES.tsv (data) and CRITIC_CLEARED;
   then the registered estimation (seed 20261116, B=2000) → `<out>/results.json`, `<out>/run_log.txt`.
5. Optional `--figures`: `paper/figures/make_figures.py` from `<out>/results.json` → `<out>/figures/`.
6. Optional `--rebuild-cells`: `src/osm_features.py` on the 4 OSM extracts → `<out>/cells_osm230101.pkl`, compared with the cached table.
7. `tools/compare_outputs.py` vs `lab/fatal_hotspot_vs_systemic/outputs/results.json` → `<out>/COMPARE.txt`; recomputed data manifest
   vs shipped `data/MANIFEST.tsv`; `<out>/SUMMARY.json`. Exit 0 only if everything matches.

## 3. In-memory patches (no hash-frozen file is edited)
`run.py` and `src/*.py` are pinned in `CODE_HASHES.txt` (itself pinned in `PREREG.sha256`). `run.py` writes `outputs/run_log.txt` and
`outputs/results.json` in place (over the shipped outputs), and its fetch step rewrites `data/MANIFEST.tsv` and would download any missing
file. `paper/figures/make_figures.py` hard-codes `/workspace/lab/fatal_hotspot_vs_systemic`. `repro/run_frozen.py` applies, in memory,
the patches listed in its docstring; every anchor must occur exactly once or it aborts. Relocation `/workspace/lab` → `<bundle>/lab`
is applied first. Estimator code, seeds, data and decision rules are untouched. run.py has no "already done" guard to drop.
Access trace: with `BUNDLE_TRACE=<file>`, `tools/pathshim/sitecustomize.py` logs every file open under `/workspace` outside the bundle.

## 4. Verification (cold start, 22 Nov 2026) — see COLDSTART_ENGINEER.md
## 5. Environment
Debian 13, x86_64, CPython 3.13.5. Pins: see requirements.in (exact `pip freeze` of the original project .venv) + matplotlib 3.11.2
(and its deps contourpy, cycler, fonttools, kiwisolver, pillow, pyparsing) for `--figures`; all hash-locked in requirements.lock.

## 6. County-boundary limitation pass (Engineer, 24 Nov 2026, 11:24 AM–11:45 AM ET, America/New_York)
- **Edit.** Bundle-root `note.md` and `note.tex` §3 Data now carry the county credit "2022 Census cartographic 1:500,000 county file (Source: U.S. Census Bureau)", followed by Critic's limitation line, verbatim from `depth/county_boundary_sensitivity/REVIEW_RESULT.md`. In the .tex, the minus signs are math `$S-H$`, σ is `$\sigma=0$`, → is `$\to$`, and `%`, `_` and `{,}` are escaped. No other text and no registered number changed. Before the edit, `note.*` and `MANIFEST.sha256` matched the 11:16 AM ET refreeze (793eb46c…1214, 121/121), with no file newer than `FROZEN.md`.
- **PDF.** `SOURCE_DATE_EPOCH=1795538100 tectonic -X compile note.tex` (tectonic 0.17.0, nice 19, one core) gives `note.pdf`, 11 pages (was 10), sha `89efcf87259d2f1d315b920a48ec67d19b487b019f346c1b2451d422ace7defb`. Two builds were byte-identical. The same command with `SOURCE_DATE_EPOCH=1795460839` on the pre-edit `note.tex` reproduces the old `d1d0c358…a296a8` byte for byte. The new paragraph adds two Underfull-hbox warnings only.
- **Paper checks.**
  - `independent_check/indep_number_check.py` against `lab/.../outputs`, with `--companion-json provenance/vmt_results.json`, gives note.md **126/126 MATCH, 0 MISMATCH**, 460 UNMAPPABLE (586 tokens; was 121/121, 453, 574) and note.tex **159/159 MATCH, 0 MISMATCH**, 447 UNMAPPABLE (606; was 154/154, 440, 594). The addendum supplement is unchanged (90 MATCH / 54 NO_SOURCE).
  - Of the +5 MATCH, 7,321 (run_log), +0.0968 (H_sigma0.0 S−H) and the σ = 0 label are real. 0.11 and 0.25 are coincidental value matches (q0.1 C−H hi 0.1149; state_SC S−RAND lo 0.2510). Their real sources are checked by `repro/limitation_check.py`. +0.1025 is UNMAPPABLE (UNSOURCED) to that checker, because it lives in the sensitivity outputs. No pre-existing token row changed status; only 3 rows changed context.
  - `repro/limitation_check.py` gives **18 MATCH, 1 MISMATCH, 1 LOGGED-ONLY** (`LIMITATION_CHECK.md`). Every number matches: 0.11% (401/352,387 = 0.114%), 3 of 7,321, ≤0.1 pp (max 0.087), ≤0.25 pp (max 0.238), +0.0968 → +0.1025 (0.57 → "0.6"), both calls A_BETTER/GO/ROBUST, exactly the two printed label flips.
  - The 1 MISMATCH is wording in Critic's verbatim line. It says "Two **non-core** sensitivity labels change", but `excl_interstate_FUNC_SYS1` is in run.py's 10-item CORE list. The flip does not affect ROBUST, because the rule needs only the same sign. Left verbatim for Critic to rule.
  - The LOGGED-ONLY row: "RAND-based figures move by up to 0.25 points" holds for the primary RAND capture and S−RAND. In the logged sensitivities, RAND-based figures move up to 2.16 pp (state_AL S−RAND hi), which the line does not claim.
- **Shipped.** `depth/county_boundary_sensitivity/` (30 files: copies plus `BUNDLE_COPY.md` and `SHIPPED.sha256`; no TIGER zip), `repro/limitation_check.py` and `LIMITATION_CHECK.md`. `tools/make_manifest.sh` now also excludes root `FROZEN.md` and `CRITIC_BUNDLE_REVIEW.md`, matching the README policy and the 121-line manifest.
- **Cold start 1** (11:29:22–11:30:46 AM ET; /tmp copy, /workspace/lab hidden, core 7, nice 19). MANIFEST was 153/153 before and after. The positive control logged 1 line. The run had rc 0 and 0 outside opens: copy, venv and install 21.4 s, run_all 58.2 s (registered run 54.7 s wall), total 79.5 s. Tests passed 8/8. results.json was leaf-identical (551 leaves, 0 non-machine diffs). limitation_check had 0 outside opens (18/1/1). The PDF rebuild with /workspace/lab hidden was byte-identical (89efcf87…). The out-dir guard refused 6/6 (lab, lab/…/outputs, ., repro, tools, non-empty). The only symlinks are inside the fresh `.venv`. Cold start 1 showed that LIMITATION_CHECK.md printed an absolute path; that was fixed (now location-independent) before cold start 2.
- **Cold start 2, final content** (11:34:35–11:35:55 AM ET; same setup). MANIFEST was 153/153 before and after. The positive control logged 1 line. The run had rc 0 and 0 outside opens: copy, venv and install 19.5 s, run_all 57.1 s (registered run 53.7 s wall), total 76.6 s. Tests passed 8/8. results.json was leaf-identical (551 leaves, 0 non-machine diffs), and both calls were A_BETTER/GO/ROBUST. limitation_check with /workspace/lab hidden had 0 outside opens, gave 18/1/1, and its `LIMITATION_CHECK.md` was byte-identical to the shipped file. The PDF rebuild with /workspace/lab hidden took 1.7 s and was byte-identical (89efcf87…). The out-dir guard refused 6/6. Logs: `/workspace/scratch_coldstart/eng/fatal_hotspot_limitation/`. After the run, only REPRO.md, MANIFEST.md and MANIFEST.sha256 changed (this paragraph).

## 7. Critic FIX-LIST (wording only), 24 Nov 2026, 11:40 AM ET onward (Engineer)
- The §3 Data text from "County labels, …" to the end of the paragraph, in `note.md` and `note.tex`, is replaced by the superseding line from the Erratum (11:39 AM ET) of `depth/county_boundary_sensitivity/REVIEW_RESULT.md`. The script checked it verbatim, and the .tex copy is LaTeX-escaped as in §6. The credit sentence is unchanged. The new line refers back to it ("come from this file") instead of repeating 1:500,000.
- The bundle copy of `depth/.../REVIEW_RESULT.md` is refreshed, and `SHIPPED.sha256` is regenerated (29 entries).
- `repro/limitation_check.py` now reads the Erratum line. The 2.2 pp sensitivity RAND row and the core/non-core rows are checked per label. The result is **20/20 MATCH, 0 MISMATCH, 0 LOGGED-ONLY**. The max sensitivity RAND move is 2.16 pp (state_AL S−RAND hi). The core check excl_interstate C−H keeps its sign (+0.0298 → +0.0304).
- PDF: `SOURCE_DATE_EPOCH=1795538100`, 11 pages, sha `16cb919d9ee9eee6da7d61126a8d5f82eb871d21a4c7dd34ac392f3a09bd75ac`. Two builds were byte-identical.
- Independent check: note.md 126/126 MATCH, 0 MISMATCH (459 UNMAPPABLE, 585 tokens); note.tex 159/159, 0 MISMATCH (446, 605).
- **Cold start 3** (11:41:34–11:42:48 AM ET; /tmp copy, /workspace/lab hidden, core 7, nice 19). MANIFEST was 153/153 before and after. The positive control logged 1 line. The run had rc 0 and 0 outside opens: copy, venv and install 18.0 s, run_all 52.8 s, total 70.8 s. Tests passed 8/8. results.json was leaf-identical (551 leaves), with both calls A_BETTER/GO/ROBUST. limitation_check gave 20/20 with 0 outside opens, and its report was byte-identical to the shipped one. The PDF rebuild with /workspace/lab hidden was byte-identical (16cb919d…). The out-dir guard refused 6/6. Log: `/workspace/scratch_coldstart/eng/fatal_hotspot_limitation/v2/cold3.log`. After the run, only REPRO.md, MANIFEST.md and MANIFEST.sha256 changed.
