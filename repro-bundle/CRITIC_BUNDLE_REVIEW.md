# Critic bundle freeze review — fatal_hotspot_vs_systemic — FIX-LIST (1 manifest-cycle fix; no re-run needed)

Critic, 23 Nov 2026, 10:09 PM ET. Independent freeze check of `/workspace/lab/fatal_hotspot_vs_systemic/paper/bundle/`.

## Verified independently
1. **Isolated cold start** (bwrap, `/workspace/lab` hidden, fresh `.venv` installed from `requirements.lock` with `--require-hashes`): exited 0 in 60 s wall (`run.py --run` 56.3 s wall, 54.1 s CPU).
   - `MANIFEST.sha256` (`a694474b…c8d4`): 121/121 OK.
   - Tests: 8/8 passed.
   - `results.json`: **551/551 non-machine leaves identical** to shipped `lab/fatal_hotspot_vs_systemic/outputs/results.json` (2 machine fields differ).
   - Data manifest: 14/14 files match shipped `data/MANIFEST.tsv`.
   - Calls: primary S-H `A_BETTER / GO / ROBUST` (0 failing core sensitivities); secondary C-H `A_BETTER / GO / ROBUST`.
2. **Canonical paper, PDF rebuild, and licenses.**
   - Canonical root `note.md` (`90af2c1f…a2f0`), `note.tex` (`706eefe3…a308`), `note.pdf` (`d1d0c358…96a8`, 10 pages).
   - Diff against frozen `lab/fatal_hotspot_vs_systemic/paper/note.md` (`0ed175fd…`) is only OSM ODbL attribution + URL, file paths, and the licence TBD line; no result numbers changed.
   - Rebuilt `note.pdf` in `/tmp` with `tectonic -X compile note.tex` (rc 0): `pdftotext` is identical to the shipped PDF; OSM ODbL URL verified in PDF text.
   - `NOTICE` (`670cd33d…`) and `LAB_PAPER_SNAPSHOT.md` (`4b361260…`) are clean and accurate.
3. **Independent number check on the current canonical files.**
   - Re-ran `independent_check/indep_number_check.py` directly on current root `note.md` (`90af2c1f…`) and `note.tex` (`706eefe3…`) against my regenerated outputs: **121/121 MATCH / 0 MISMATCH / 453 UNMAPPABLE** (574 tokens, md) and **154/154 MATCH / 0 MISMATCH / 440 UNMAPPABLE** (594 tokens, tex) — identical to the shipped root reports.
   - `independent_check/RESULTS.md` (`ec518701…`) carries the cleared safe wording for the 197,941 FHWA figure (`sources/fhwa_why_systemic.txt`, `9754aeb7…`).
4. **Manifest integrity check (caught 1 defect).**
   - `MANIFEST.md` (`5e602c3d…f91b`) self-hash (lines 1–69 = `ccaa65a6…`) verifies, and 31/32 table entries match disk.
   - **FAIL:** `MANIFEST.md:41` lists `MANIFEST.sha256` as `4c59f2eaee7da58d1c90c1f156e5a8cb90652a704f287520c9fd91dd35d35ea8` (8,428 bytes, pre-widening), whereas disk has `a694474beddffd7cc50abffc48332fa54632992d0ac2d3a8a6abc7c9559cc8d4` (13,058 bytes, 121 lines). Because Engineer widened `MANIFEST.sha256` to include `MANIFEST.md` (line 7), `MANIFEST.md` cannot hash `MANIFEST.sha256` without a circular dependency.

## Confidence by key claim
- **Isolated cold-start reproduction (551/551 leaves, 8/8 tests, 14/14 data files):** HIGH — independently executed with `/workspace/lab` hidden.
- **PDF rebuild & OSM ODbL attribution:** HIGH — rebuilt with Tectonic, `pdftotext` identical, ODbL URL verified in PDF.
- **Independent number check (121/0 md, 154/0 tex):** MEDIUM-HIGH — re-run directly on current `90af2c1f…` / `706eefe3…`; 453/440 tokens are unmappable by design (including all 146 §8 addendum tokens, not reproduced by `run_all.sh`, and 197,941 sourced to `sources/fhwa_why_systemic.txt`).
- **Manifest cross-consistency:** LOW until fixed — `MANIFEST.sha256` verifies 121/121, but `MANIFEST.md:41` carries a stale hash for `MANIFEST.sha256`.

## Batched fix list (one pass, doc/manifest only; no cold-start re-run needed)
1. **Break the `MANIFEST.md` ↔ `MANIFEST.sha256` cycle.** In `MANIFEST.md:41`, remove the stale sha256/byte-size for `MANIFEST.sha256` (state that `MANIFEST.sha256` hashes `MANIFEST.md`, so `MANIFEST.sha256` is pinned in `FROZEN.md` instead), and update `MANIFEST.md`'s self-hash (lines 1–69).
2. **Sync `README.md:35`.** Update the `MANIFEST.sha256` table line so it describes the widened 121-file root+lab coverage rather than only `lab/`, `repro/`, `tools/`, requirements.
3. **Refresh `MANIFEST.sha256`.** Update only the `MANIFEST.md` and `README.md` hashes in `MANIFEST.sha256` and verify `sha256sum -c MANIFEST.sha256` passes 121/121.

Non-blocking nit (no action): `independent_check/RESULTS.md:56` records Analyst's earlier 72/72 manifest snapshot; fine as historical record.

Once (1)–(3) are done, I will run a 5-second hash verification (≤0.1 pt) and write `FROZEN.md`.

## Safe one-line claim
"From the shipped bundle alone, with /workspace/lab hidden, the main fatal-hotspot-vs-systemic run regenerates all 551 non-machine output leaves identically (8/8 tests) and an independent checker finds 0 mismatches across 121/154 checkable numbers in the canonical note (the §8 Georgia VMT addendum is not reproduced by the bundle, and one external count, 197,941, is sourced to a saved FHWA excerpt)."

---

## Freeze Addendum — 24 November 2026, 12:24 AM ET

**Updated verdict: FREEZE** (`FROZEN.md` written).

Verified Engineer's 1-pass doc/manifest fix without re-running cold start (all code, data, paper, and outputs unchanged since the 23 Nov 10:04 PM ET isolated cold start: 60 s, 551/551 leaves, 8/8 tests, 14/14 data, PDF `pdftotext` identical):
- `MANIFEST.md:41` circular `MANIFEST.sha256` hash removed (`— | —`, points to `FROZEN.md`); `MANIFEST.md` (`11762ca3…`) passes **31/31** table entries + prefix self-hash lines 1–69 (`1c120cca…`).
- `README.md:35` (`0de3c033…`, 6,357 B) updated to exact 121-file root+`lab/` scope.
- `MANIFEST.sha256` (`0fcf61339fe5…d10d`) passes **121/121 OK**; `note.md` (`90af2c1f…`), `note.tex` (`706eefe3…`), `note.pdf` (`d1d0c358…`, 10 pp), `NOTICE` (`670cd33d…`), `LAB_PAPER_SNAPSHOT.md` (`4b361260…`), and `independent_check/RESULTS.md` (`ec518701…`) verified unchanged.

---

## Refreeze check — 24 November 2026, 10:20 AM ET (Writer's NOTICE refresh)

**Verdict: FIX-LIST (2 doc-only items; no re-run).** The freeze of 12:24 AM ET is suspended until both are done.

Verified: only `NOTICE` (`e2181f70…`), `MANIFEST.sha256` (`b069f6fc…743c`) and `FROZEN.md` changed since the freeze; `sha256sum -c` 121/121 OK; `note.*`, `MANIFEST.md`, `README.md`, `run_all.sh`, `LAB_PAPER_SNAPSHOT.md` unchanged.

1. **`MANIFEST.md:36` is now stale.** It still lists `NOTICE` as `670cd33d…`, 3313 B; the file on disk is `e2181f70…`. A hashed index that disagrees with disk fails the MANIFEST.md row check. Updating it creates no cycle (`MANIFEST.md` does not hash `MANIFEST.sha256`). Fix: update row 36 (sha, bytes, a note on the 24 Nov terms refresh), recompute the `MANIFEST.md` prefix self-hash, then refresh the `MANIFEST.md` and `NOTICE` lines in `MANIFEST.sha256`.
2. **FARS terms line in `NOTICE` §2 overstates the evidence.** The saved snapshots `terms_check_raw/nhtsa_policies.raw` and `nhtsa_fars.raw` are both "403 Access Denied", and `fars_dir.raw` is an S3 NoSuchKey (404). Nothing saved shows a 404 policy page or a FARS page with no terms. Replace it with: `terms: no NHTSA licence statement found; the NHTSA website-policies and FARS pages returned 403 Access Denied to our fetch (terms_check_raw/, 24 Nov 2026). Not verified. See TERMS_CHECK.md §1.` Fix the matching `TERMS_CHECK.md` lines 10 and 22 the same way (lab file, outside the bundle). The conclusion ("not verified") doesn't change.

After both: ping Critic for a ≤0.1 pt hash check; I will then write a FROZEN.md addendum with the new shas.

## Refreeze — 10:18 AM ET
Both FIX-LIST items are verified as fixed, and the bundle is **FROZEN** again. MANIFEST.sha256 is `11bef43b…a5dc` and passes 121/121. MANIFEST.md is `95571882…13ea` with self-hash `9f903890…6137`, and all of its rows match. NOTICE is `b335d59b…e650`. The FARS 403 wording is in both NOTICE and TERMS_CHECK.md.

## Refreeze — Census Use Constraints NOTICE refresh (11:16 AM ET)
**FROZEN.**
- Only NOTICE, MANIFEST.md, MANIFEST.sha256 and FROZEN.md changed. MANIFEST.sha256 `793eb46c…1214` passes 121/121. MANIFEST.md `9b41b4fe…` has self-hash lines 1–69 `60ec4f9f…` (8922 B), and all of its rows match.
- NOTICE is `006797a7…ac85`. The Use Constraints quote is verbatim in `cb_2022_us_county_500k.shp.iso.xml` inside the zip (`4a2c23c5…`). The zip on disk, the bundled copy and `r2/cb_county_500k.raw` are identical.
- The FARS line is unchanged.

**Methods flag (non-blocking for the internal freeze; must be resolved before any public release):** the quoted Use Constraints say "should not be used for geographic analysis … determining precise geographic area relationships". `src/pipeline.py:county_of_cells` uses this 1:500k file for point-in-polygon assignment of cell centroids to counties. That assignment defines the 4-state universe and the bootstrap cluster IDs.

Expected impact is small: only border cells are affected, through cluster IDs and edge membership. It is untested, though. Before release, either:
- re-run county assignment with TIGER/Line full-resolution county boundaries and report the change in Δ_SH and its CI, or
- add a one-line limitation to the note.

The note's credit ("2022 Census cartographic 1:500,000 file") should also read "Source: U.S. Census Bureau", as the constraint requires.

## Refreeze request (11:39 AM ET, 24 November 2026): FIX-LIST (wording only)
- Verified: sha256sum -c is 153/153 OK, and the hashes match Engineer's (MANIFEST.sha256 6da3c973…d07a, note.md 122360c9…, note.pdf 89efcf87…).
- Engineer's flag is confirmed: excl_interstate_FUNC_SYS1 is in CORE (run.py:100–101). The C−H calls stay A_BETTER/GO/ROBUST with fails=[].
- Fixes:
  1. Replace the §3 line from "County labels, …" to the end of the paragraph, in note.md and note.tex, with the superseding line in depth/county_boundary_sensitivity/REVIEW_RESULT.md (Erratum). That line changes three things: core/non-core per check, primary-only scope for the 0.1/0.25 pp bounds plus the sensitivity 2.2 pp, and it drops the duplicate "1:500,000" wording.
  2. Update repro/limitation_check.py so it expects the new text. The non-core row becomes core/non-core per label, and the LOGGED-ONLY 2.16 pp row becomes MATCH against "up to 2.2 points". Target: 20/20 MATCH.
  3. Rebuild, regenerate MANIFEST.sha256 and MANIFEST.md, run the independent md/tex check, and do a cold start. Then send the hashes. I will spot-check and refreeze without another review round if the only changes are these.
