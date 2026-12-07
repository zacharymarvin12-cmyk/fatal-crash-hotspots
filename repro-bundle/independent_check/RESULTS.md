# RESULTS: Analyst cold start and independent number check, fatal_hotspot_vs_systemic bundle

Internal only. Analyst, written Mon 23 Nov 2026 (America/New_York); runs Sun 22 Nov 2026, 10:07–10:30 PM EST. $0 spent.
Every number below was re-read on 23 Nov from the run logs and outputs listed in §7. Critic CLEAR (internal), 23 Nov 7:09 AM EST,
with 3 minor fixes and a nit, all applied (§8).

**Headline (Critic safe line, verbatim):** "With /workspace/lab hidden, the bundle reproduced the registered run (72/72 hashes,
551/551 results values), and an independent checker found 0 mismatches over 121 (md) and 154 (tex) checkable numbers. Most printed
numbers are unchecked by design (448/435 unmappable, including all 146 addendum tokens), and one external count (197,941) is outside the checker's scope: it is sourced to a saved verbatim excerpt of the opened FHWA page at the bundle root (`sources/fhwa_why_systemic.txt`, sha256 9754aeb7…), which the checker does not read."
Safe line revised by Critic 23 Nov 2026, ~9:00 AM EST: 197,941 is no longer called unsourced, because Writer saved the opened FHWA page excerpt containing it verbatim (root `sources/`, listed in MANIFEST.md); Critic checked the quote against note.md line 17. The checker still reads only the frozen `lab/.../sources/`, so its CSV still labels the token UNSOURCED; no number changed. Across all tokens, though, there are 3
unsourced tokens bundle-alone (see §3).

## 1. Scope and question
Can a stranger reproduce the registered run and the paper (note.md, note.tex/PDF) using only this bundle? And does every
checkable printed number in the paper agree with the regenerated outputs, according to a checker that is independent of the
bundle's own number_check.md?

## 2. Method
- **Cold start.**
  - Steps: `cp -a` of the bundle to `/workspace/scratch_coldstart/fatal_hotspot/analyst/bundle` (0 symlinks), then a fresh
    `python3 -m venv .venv` and `pip install --require-hashes -r requirements.lock`, then `./run_all.sh --out-dir ./out_rerun`.
    I followed the README Quick start only.
  - Isolation: everything ran inside `bwrap --dev-bind / / --tmpfs /workspace/lab`, so /workspace/lab was empty inside (checked: 0 entries).
  - Run conditions: `nice -n 19`, OMP/MKL/OPENBLAS_NUM_THREADS=1, 1 core, no cpu.lock.
  - Second run: `--figures --rebuild-cells` into `./out_full`.
- **Open-file trace.** `BUNDLE_TRACE` (tools/pathshim) logs every open under /workspace that falls outside the bundle.
  Positive control: one deliberate open outside the bundle under the same hook was logged (`trace_pc.txt`).
- **PDF.** I ran `paper/build.sh` (tectonic 0.17.0) on a scratch copy of `paper/`, then compared it with the shipped PDF using
  `pdftotext -layout`. It was rebuilt a second time with the regenerated figure PDFs.
- **Independent checker** (`indep_number_check.py`, rules R0–R9 in its docstring).
  - Parsing: it tokenises every number in note.md (by line) and in note.tex (by paragraph or table row, after a light de-TeX).
  - Exclusions (UNMAPPABLE, with a reason): structural tokens such as years, dates, paths, labels, cross-references and the 95 of "95% CI".
  - Mapping rules, in order:
    - triplets: point plus [lo, hi], restricted to the delta named before it;
    - bare intervals;
    - labelled values: σ/α/k → hyper; an arm label → captures/selection; "A−B =" → that delta's est;
    - bare scalars;
    - derived values D1–D5 (e.g. test_events/2, the off-Interstate share);
    - Wilson recompute via /workspace/lab/_lib/stats.py for "k of n" patterns (none occur in this paper).
  - External credit (fix 2): a sources/ file (globbed in sorted order) is credited only when the number appears there with its unit
    (%, km, …) and/or a context word from the paper within 200 characters. A bare-number hit is not credited. Approximate (R6a)
    matches prefer the derived D-rules, then the closest value.
  - Tolerance is half a unit at the printed precision, with a ×100 form for %/pp. Integers must match exactly.
  - What it matches against: regenerated results.json (cpu_s/wall_s excluded) and run_log.txt.
  - Fallback for unmatched tokens: PREREG/AMENDMENTS/REVIEW_PLAN, shipped non-regenerated files, sources/, otherwise UNSOURCED.
  - It has no hard-coded statuses and does not read number_check.md or tools/compare_outputs.py.
  - Addendum (§8) tokens are UNMAPPABLE for the bundle. A supplementary column checks them against a companion JSON.
- **Mutation test** (`mutation_test.py`).
  - Mutation: every MATCHed decimal with ≥ 2 places that is unique on its line has its last digit changed by ±2/±3 (seed 20261122).
  - One mutation per line per run, repeated over as many runs as needed.
  - A mutation counts as caught if it comes back MISMATCH or UNMAPPABLE.

## 3. Results
- **Wall time:** 75 s from fresh copy to verdict: venv and pip 20 s, then `run_all.sh` 55 s, exit 0 (start 22:07:54, end 22:09:09 EST).
  `--figures --rebuild-cells` took 271 s, exit 0.
- **MANIFEST.sha256:** 72/72 OK, checked in-run and again on 23 Nov on the live bundle.
- **Tests:** 8/8 passed.
- **results.json:** 1/1 identical on all 551 values. Only the machine fields differ: cpu_s 48.38 → 51.59 and wall_s 48.13 → 51.55.
  run_log.txt is identical apart from its cpu_s lines. The data MANIFEST.tsv recomputed equal (14 files).
- **Calls:** S−H A_BETTER / GO / ROBUST and C−H A_BETTER / GO / ROBUST, with no failing core sensitivities.
- **Cells:** the table rebuilt from the 4 OSM extracts is identical to the cached pkl (363,991 × 20).
- **Figures:** both PNGs are byte-identical to `paper/figures/`.
- **Trace:** 0 opens outside the bundle in both runs (no trace file was created); the positive control was logged.
- **PDF:** 10 pages. Its text is identical to the shipped note.pdf, and also identical when built with the regenerated figures.
  The bytes differ only in metadata.
- **Bundle number_check.md:** it is a hand-written table, so there was nothing to execute. Its parent JSON paths re-resolve to the
  regenerated values. Its 48 addendum rows point outside the bundle.
- **Independent check:**
  - note.md: **121/121 MATCH over checkable tokens, 0 MISMATCH, 448 UNMAPPABLE** (569 tokens).
  - note.tex: **154/154, 0 MISMATCH, 435 UNMAPPABLE** (589 tokens).

| UNMAPPABLE group | note.md | note.tex |
|---|---:|---:|
| structural (R1) | 217 | 197 |
| addendum (source JSON not in bundle) | 146 | 146 |
| small integer / count word | 39 | 42 |
| pre-registered constant | 21 | 25 |
| post-hoc text (RESULTS.md 8, PREREG/AMENDMENTS 2) | 10 | 10 |
| external, found in sources/ (number+unit and/or context) | 7 | 7 |
| dry-run text (pre-registered constant) | 5 | 5 |
| machine fields (= shipped cpu_s/wall_s) | 2 | 2 |
| external, not found in sources/ (UNSOURCED) | 1 | 1 |

- **Mutation test:** note.md caught **78/79 (99%)**: 67 MISMATCH + 11 UNMAPPABLE, 1 missed. note.tex caught **105/109 (96%)**:
  91 + 14, 4 missed. Every miss is a bare scalar, a labelled scalar or the "≈ 0.41" approximation that coincidentally equals
  another value.
- **Unsourced:** bundle-alone (no companion JSON), there are **3 unsourced tokens**:
  - **197,941** (FHWA 2018–22 deaths; md line 17, tex line 83). Not in the frozen `lab/fatal_hotspot_vs_systemic/sources/fhwa_why_systemic.txt` that the checker reads; since 23 Nov 7:08 AM EST
    it is sourced verbatim in the root `sources/fhwa_why_systemic.txt` (Critic-verified), so "unsourced" here means "outside the checker's scope".
  - The addendum CPU and wall times **52.5 and 51.5** (md line 113, tex line 614; root tex line 623).

  With the companion JSON (the outside vmt JSON, or the in-bundle provenance/vmt_results.json for the root copies), there is 1:
  197,941. The 2 machine fields then equal the companion's cpu_s/wall_s.
- **Addendum side-check** (not part of X/Y; both JSONs are shipped copies, not regenerated):
  - against `/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json` plus its run_log (outside the bundle):
    **98 MATCH / 0 MISMATCH / 46 no source**;
  - against the in-bundle `provenance/vmt_results.json` (after Writer's files, root note.*): **90 / 0 / 54**. The 8 fewer matches
    are values found only in the vmt run_log, which is not shipped.

**Verdict: REPRODUCED.**

## 4. Stumbles (0 blocker, 5 minor, 5 cosmetic)
1. MINOR: the addendum's number authority (vmt outputs) is outside the bundle. This is PARTIAL after Writer's files: there is a JSON
   copy, but it is not in MANIFEST.sha256 and the run_log and dry-run logs are absent.
2. MINOR: the PDF rebuild is not documented in README/REPRO and is not offline. A system tectonic is needed, `--only-cached` fails
   (placeins.sty is missing), and 5 TeX files are downloaded.
3. MINOR: number_check.md is not executable and uses absolute /workspace/lab paths.
4. MINOR: run_all.sh (and DATA_SOURCES.tsv) are not in MANIFEST.sha256.
5. COSMETIC: note.md refers to "Table 1" but lacks Tables 1–2; they exist only in note.tex/PDF.
6. COSMETIC: 197,941 is not in the shipped FHWA source excerpt.
7. COSMETIC: the run writes `tools/pathshim/__pycache__/*.pyc` into the bundle tree, and the shipped tree has an empty `src/__pycache__/`.
8. COSMETIC: the trace file is created only on the first hit, and run_all.sh has no built-in positive control.
9. MINOR (new after Writer's pass): there are two copies of the paper, and they differ (see §5).
10. COSMETIC (new): a stray `.pyc` in the live bundle (see §6).

## 5. Writer's mid-run additions
At 10:11–10:14 PM EST, after my 10:07 PM copy, the Writer added a paper layer at the bundle root: note.md/.tex/.pdf (adding ODbL
credit and licence-TBD lines), number_check.md, ERRATA.md, REFERENCES_CHECK.md, figures/, provenance/ and MANIFEST.md.
- MANIFEST.md has 29 sha256 entries, all OK.
- The root PDF rebuilds to identical text, and the root notes check 121/121 (md) and 154/154 (tex) with 0 MISMATCH.
- **Two-copy issue:** the hashed `lab/fatal_hotspot_vs_systemic/paper/note.*` lacks the root copy's ODbL lines, and the root copy
  is not in MANIFEST.sha256.
- **Writer now owns the two-copy issue and the 197,941 citation.**
- Observed on 23 Nov, 7:08–7:10 AM EST (Writer; not re-verified by me): `LAB_PAPER_SNAPSHOT.md` now declares the root copy
  canonical. A new root `sources/fhwa_why_systemic.txt` contains "197,941". MANIFEST.md, README.md, REFERENCES_CHECK.md,
  number_check.md and note.pdf were updated, and the stray .pyc was removed. The root note.md and note.tex are unchanged.
  The checker reads only `lab/fatal_hotspot_vs_systemic/sources/` (frozen), so 197,941 stays unsourced in its output.

## 6. Limitations
- A MATCH on a bare number alone (R6) is weak evidence: it can coincide with another value, as the mutation misses show. The
  triplet, interval and labelled rules (R3/R4/R5) are the strong checks; the CSV `rule` column says which one applied.
- "Found in sources/" (7 md / 7 tex) means the number appears in some source file with its unit or a nearby context word. It does
  not check that the file is the one the paper cites, or that the sentence says the same thing. The test is now stricter (fix 2),
  but it is still a weak text match, not a citation check.
- UNMAPPABLE tokens are unchecked. That includes all 146 addendum tokens as far as the bundle is concerned.
- The PDF rebuild made a network fetch, so it did not test an offline build.
- The cold start and the main check ran against a snapshot taken at 10:07 PM EST. Only the root paper layer was re-checked afterwards.
- A stray `lab/fatal_hotspot_vs_systemic/src/__pycache__/pipeline.cpython-313.pyc` appeared in the live bundle at 10:09 PM EST.
  It came from some other agent's run, since mine ran on the scratch copy with /workspace/lab hidden. It does not affect the MANIFEST.

## 7. Files
- This folder (`paper/bundle/independent_check/`):
  - `indep_number_check.py`, `mutation_test.py`, `README.md`
  - `INDEP_NUMBER_CHECK_{note_md,note_tex,root_note_md,root_note_tex}.md` and the matching `.csv` files
  - `MUTATION_TEST_{note_md,note_tex,root_note_md,root_note_tex}.md`
- Cold start report: `paper/bundle/COLDSTART_ANALYST.md`.
- Runs, in `/workspace/scratch_coldstart/fatal_hotspot/analyst/`:
  - `run1.sh`/`run1.log` (main run), `run2.sh`/`run2.log` (figures and cell rebuild)
  - `trace_pc.txt` (positive control)
  - `pdf_cached.log`, `pdf_build.log`, `pdf_build2.log`, `pdfroot.log`
  - `bundle/out_rerun/`, `bundle/out_full/`
  - `numcheck_verify.txt`

## 8. Review fixes (Critic spot-check, 23 Nov 2026)
1. **Deterministic source credit.** `SRC` is now built from `sorted(glob(...))`. I re-ran the check on md and tex (both the lab/
   and root copies) and the mutation test, and regenerated all CSV and MD outputs.
   - Checkable counts **did not change**: md 121/121, tex 154/154, root md 121/121, root tex 154/154, 0 MISMATCH. UNMAPPABLE stays
     448 / 435 / 453 / 440.
   - Mutation results **did not change**: 78/79 (md) and 105/109 (tex). The root copies give the same.
   - Addendum side-check unchanged: 98/0/46 and 90/0/54.
   - Group counts shifted. Fix 2 moved md "16" (`16(4):1537`) and md/tex "99" (`99:262–271`) from "found in sources/" to
     structural (citation volume/pages), so the table rows are now 217/197 structural and 7/7 external-found.
2. **External credit by number+unit/context.** This is implemented in `ext_found()`.
   - "74% of fatalities" is now credited to sf_hin_2022.pdf (number+unit+context). Before, the bare number was credited to
     mdpi_su16041537.txt.
   - Also re-credited to sf_hin_2022.pdf: 12%, 68% and 68.2%. 2,467 and 268.80 km stay with mdpi_su16041537.txt.
   - This is stated as a limitation in §6.
3. **Unsourced count.** §3 now says: 3 unsourced bundle-alone (197,941, 52.5, 51.5), and 1 with the companion JSON.
4. **Nit.** "about 40%" (md line 63, tex line 379) now maps to D2 = 0.408 (0.40799, not 0.407 as the spot-check rounds it) instead
   of captures.C 0.4152. "≈ 0.41" on the same line maps to D2 too. The rule change: R6a prefers D-rules, then the closest value.
   - The mutation misses on that line still match a non-D value: 0.44 → hyper.sel_S["0.01"].
- Only files in independent_check/ changed, and CRITIC_SPOTCHECK_INDEP.md was not touched. That covers indep_number_check.py,
  the CSV/MD outputs, the MUTATION_TEST_*.md files (now including the root copies), README.md and this file.
