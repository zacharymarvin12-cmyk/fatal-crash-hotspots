# COLDSTART_ANALYST.md: fatal_hotspot_vs_systemic bundle

## Sun 22 Nov 2026, 10:07–10:25 PM EST (America/New_York): bundle-alone cold start (Analyst)

**Verdict: REPRODUCED.** The registered run reproduced from the bundle alone with /workspace/lab hidden. Nothing was patched or edited.
Paper verification is incomplete for the Section 8 addendum, whose source outputs are outside the bundle (stumble 1).

**Environment.** Debian 13 x86_64, CPython 3.13.5 (system `python3`), 1 core. Everything ran under `nice -n 19` with
OMP/MKL/OPENBLAS_NUM_THREADS=1. No cpu.lock was taken (Quantum holds it). $0 spent; nothing left the lab. The only network
use was the documented `pip install` and tectonic's own TeX-package fetch (stumble 2).

**Method (README Quick start only).**
```
cp -a /workspace/lab/fatal_hotspot_vs_systemic/paper/bundle /workspace/scratch_coldstart/fatal_hotspot/analyst/bundle      # 2 s, 0 symlinks
bwrap --dev-bind / / --tmpfs /workspace/lab  ../run1.sh      # /workspace/lab is an empty tmpfs inside (verified: 0 entries)
  python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock            # 20 s
  BUNDLE_TRACE=../trace1.txt ./run_all.sh --out-dir ./out_rerun                                     # 55 s, exit 0
bwrap ... ./run_all.sh --out-dir ./out_full --figures --rebuild-cells                               # 271 s, exit 0
bwrap ... (copy of paper/) ./build.sh                                                               # PDF rebuild, 3 s, exit 0
```
Driver scripts and logs are in `/workspace/scratch_coldstart/fatal_hotspot/analyst/` (run1.sh/.log, run2.sh/.log, pdf_build*.log).
Wall time: **75 s** from fresh copy to verdict (copy 2 s + venv/pip 20 s + run_all 55 s). The full run with `--figures --rebuild-cells` took 271 s.

**Results.**
- MANIFEST.sha256: 72/72 OK, checked by run_all.sh and again by `sha256sum -c` after all runs. The live bundle is also still OK
  after adding this file and independent_check/.
- Tests: 8/8 passed.
- results.json: **1/1 regenerated JSON leaf-identical, 551/551 leaves.** My own leaf walk agrees with tools/compare_outputs.py.
  The only differences are the 2 machine fields: cpu_s 48.38 → 51.59 and wall_s 48.13 → 51.55. Calls: S−H A_BETTER/GO/ROBUST and
  C−H A_BETTER/GO/ROBUST, with 0 failing core sensitivities. run_log.txt is identical to the shipped one except its cpu_s lines.
  The recomputed data MANIFEST.tsv equals the shipped one (14 files).
- `--rebuild-cells`: the cell table re-derived from the 4 OSM extracts is identical to the cached pkl (363,991 × 20).
  `--figures`: both PNGs are byte-identical to paper/figures/.
- Access trace: 0 opens outside the bundle in both runs (no trace file was created). Positive control: an open outside the bundle
  under the same hook was logged, so the 0 is real.
- **PDF rebuild:** `paper/build.sh` (tectonic 0.17.0) on a scratch copy of paper/ builds a 10-page note.pdf, the same page count as
  shipped. `pdftotext -layout` output is **identical** to the shipped PDF's. The bytes differ only by CreationDate/IDs. It is also
  text-identical when built with the regenerated `--figures` PDFs.
- **Bundle's own number check:** `paper/number_check.md` is a hand-maintained table, not a script, so there is nothing to execute.
  I re-resolved every backticked JSON field path in it against the regenerated results.json.
  - Parent rows: every resolvable path agrees with the printed values. My parser flagged 5 rows, and all 5 were checked by hand:
    pp-display rows (×100) and the derived ratio row.
  - Addendum rows: none resolve (48 JSON-backed rows), because they point to /workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json,
    which is not in the bundle.
  - Its claimed totals: 97 JSON-backed MATCH, 0 MISMATCH, 121 MATCH-tagged rows. Of these, the parent half (49) is confirmed and
    the addendum half (48) cannot be verified from the bundle.
- **Independent number check** (independent_check/, see its README):
  - note.md: **121/121** MATCH over checkable tokens, 0 MISMATCH, 448 UNMAPPABLE.
  - note.tex: **154/154**, 0 MISMATCH, 435 UNMAPPABLE.
  - 1 unsourced token: 197,941.
  - Addendum supplementary check vs the companion JSON outside the bundle: 98 MATCH / 0 MISMATCH.
  - Mutation catch rate: 99% (md) and 96% (tex).

**Stumbles** (0 blocker, 4 minor, 4 cosmetic)
1. MINOR: **The addendum's number authority is outside the bundle.** Section 8 has 146 numeric tokens and number_check.md has 48
   JSON-backed rows that come from `fatal_hotspot_vs_systemic_vmt/outputs/`, which is not shipped. With /workspace/lab hidden,
   none of them can be checked. *Fix:* vendor that project's results.json, run_log.txt and dryrun_stdout.txt (hash-listed) under
   `lab/fatal_hotspot_vs_systemic_vmt/outputs/`, or state in the README that §8 is verified outside the bundle.
2. MINOR: **The PDF rebuild is undocumented in the bundle and not offline.** The README says "the PDF build is not part of the repro".
   build.sh needs a system tectonic, which is not in requirements. With the box's cache, `--only-cached` fails (placeins.sty missing),
   and the normal build downloads 5 TeX files. *Fix:* add a REPRO.md step (or a `--pdf` option) that names the tectonic version and
   the network fetch, and compares `pdftotext` output. Alternatively, ship a tectonic cache.
3. MINOR: **The bundle's number check is not executable.** number_check.md is a hand-written table with absolute /workspace/lab paths,
   so a stranger cannot re-run it against `<out-dir>`. *Fix:* ship a small script that regenerates it from `<out-dir>/results.json`,
   or link independent_check/.
4. MINOR: **run_all.sh is not hash-pinned.** MANIFEST.sha256 skips it because docs are excluded, but it is the driver. *Fix:* add
   run_all.sh (and DATA_SOURCES.tsv) to make_manifest.sh.
5. COSMETIC: note.md is a lossy copy of the paper. It refers to "Table 1" but has neither Table 1 nor Table 2; those are only in
   note.tex/PDF. *Fix:* add the two tables to note.md, or have the README name note.tex as canonical.
6. COSMETIC: 197,941 (FHWA 2018–22 deaths, paper line 17) is not in `sources/fhwa_why_systemic.txt` (a 739-byte excerpt). It is
   only restated in SCREEN.md. *Fix:* extend the excerpt to include that sentence.
7. COSMETIC: the run writes into the bundle tree: `tools/pathshim/__pycache__/sitecustomize.cpython-313.pyc` appears after
   run_all.sh, and the shipped bundle has an empty `lab/.../src/__pycache__/`. *Fix:* export PYTHONDONTWRITEBYTECODE=1 in
   run_all.sh and drop the empty directory.
8. COSMETIC: BUNDLE_TRACE creates its file only on the first hit, so "0 leaks" shows up as a missing file, with no built-in
   positive control. *Fix:* have run_all.sh touch the file and log a control line. The paper's §9 still cites /workspace/lab paths
   rather than bundle paths.

### Late note, 10:30 PM EST: Writer packaging pass landed during this cold start
My copy was taken at 10:07 PM. Between 10:11 and 10:14 PM the Writer added a paper layer at the bundle root. It contains note.md,
note.tex and note.pdf (which add only ODbL credit lines and a licence-TBD line), number_check.md, ERRATA.md, REFERENCES_CHECK.md,
figures/, provenance/ (including vmt_results.json, byte-identical to the vmt project's results.json, and results.json, identical to
the shipped parent results.json), and MANIFEST.md. MANIFEST.sha256 is unchanged and still verifies 72/72. MANIFEST.md lists 29
sha256 entries, and all 29 are OK.
I checked the new root paper:
- `tectonic -X compile note.tex`, run under the hidden mount, builds 10 pages whose text is identical to the root note.pdf.
- Independent check of root note.md: 121/121. Root note.tex: 154/154, 0 MISMATCH. The addendum tokens checked against the
  **in-bundle** provenance/vmt_results.json: 90 MATCH / 0 MISMATCH / 54 no source. 8 fewer matches than with the vmt run_log,
  which is not shipped.
Effect on the stumbles above:
- Stumble 1 is PARTIAL. The addendum's JSON is now in the bundle, but only as a shipped copy. It is not in MANIFEST.sha256, the
  root number_check.md still cites /workspace/lab/..._vmt paths, and the vmt run_log and dry-run logs are absent.
- Stumble 2 is PARTIAL. MANIFEST.md now names the build command and tectonic 0.17.0, but not the network fetch.
- Stumble 5 is open: the root note.md still has no Tables 1–2.
- NEW 9 (MINOR): two copies of the paper now differ. The frozen `lab/fatal_hotspot_vs_systemic/paper/note.*` (hashed) lacks the ODbL
  lines that the root `note.*` (unhashed by MANIFEST.sha256) has. *Fix:* say in the README that the root copy is canonical and that
  the lab/ copy is the frozen run-time snapshot.
- NEW 10 (COSMETIC): `lab/fatal_hotspot_vs_systemic/src/__pycache__/pipeline.cpython-313.pyc` appeared in the **live** bundle at
  10:09 PM, from some other agent's run; mine ran on a scratch copy with /workspace/lab hidden. It is harmless to the MANIFEST
  (extra files are ignored), but the tree now has untracked bytecode. *Fix:* as in stumble 7.
Totals: 0 blocker, 5 minor, 5 cosmetic. The verdict is unchanged: **REPRODUCED**.
