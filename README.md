# OSM Road Class versus Fatal-Crash History at a Fixed 1 km Cell Budget in Four Southeast States

Research note, 18 November 2026 (America/New_York), with a later addendum (§8) on an HPMS traffic-volume baseline.

Public release. Copyright and authorship: Zachary Marvin. The public repository is [https://github.com/zacharymarvin12-cmyk/fatal-crash-hotspots](https://github.com/zacharymarvin12-cmyk/fatal-crash-hotspots).

## Licences

- **Code** (analysis, tests and reproduction scripts): MIT. See `LICENSE`.
- **Paper text** (`paper/note.md`, `paper/note.tex`, `paper/note.pdf`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See `LICENSE-paper`.
- **Copyright holder and author:** Zachary Marvin.
- **Data:** road features are OpenStreetMap data, © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). The OSM extracts are **not redistributed** here. The NHTSA FARS files are U.S. Government public-domain data (terms checked 7 December 2026, see `NOTICE`) but are not shipped, to keep the repository small (about 275 MB). `scripts/fetch_data.sh` downloads both and checks each sha256. The Census county boundary file is shipped (source: U.S. Census Bureau). Details are in `NOTICE`.

## Headline result

Pre-registered, out-of-time test; formal call on the primary contrast **GO (ROBUST)**:

> In AL, MS, SC and TN, ranking 1 km cells by OSM road length by class caught 44.6% of 2023–24 fatal crashes in its top 5%, vs 37.7% for a smoothed 2016–22 fatal-crash history map (+7.0 pp, 95% CI 4.4–10.0) and 38.7% for plain road length; fatal history did no better than road length, and the gap narrows off Interstates (+4.1 pp) and at 2 km cells.

The outcome is FARS fatal crashes only, not killed-or-seriously-injured counts. A post-hoc class-only model matched the full OSM model, so the gain is attributed to road-class mix, a likely traffic-volume proxy (LOW confidence). The addendum (§8) reports a later pre-registered comparison with an HPMS 2022 volume map in Georgia: EQUIVALENT, ROBUST. §8 is labelled PROVISIONAL in this frozen note; see `ERRATA.md` item 3.

## What is in this package

| Path | Role |
|---|---|
| `paper/note.pdf`, `paper/note.tex`, `paper/note.md`, `paper/references.bib`, `paper/figures/` | Public note: a licence-cleaned rebuild of the reviewed note (11 pages). |
| `paper/RELEASE_EDITS.diff` | Every change from the reviewed note: author, licence line, "internal / not for circulation / licence TBD" text, and lab-machine paths replaced by repo-relative paths. No number changed. |
| `paper/build.sh` | PDF rebuild with tectonic from your `PATH`. |
| `ERRATA.md` | Post-freeze errata and status notes (none changes a number). |
| `repro-bundle/` | The frozen, reviewed reproduction bundle: code, hash registers, pre-registration, frozen outputs, tests, county-boundary sensitivity study, independent number check. |
| `repro-bundle/RESTORED_DATA.tsv` | The 14 data files the run needs that are not in git (9 FARS zips, 4 OSM extracts, 1 derived cell table): sha256, size, upstream URL, and how each is restored. |
| `repro-bundle/NOT_SHIPPED.tsv`, `repro-bundle/MODIFIED.tsv`, `repro-bundle/MANIFEST.release.sha256` | The 3 third-party documents not shipped; the one modified frozen file (`run_all.sh`); the frozen manifest with those changes. |
| `scripts/fetch_data.sh` | Download (or copy with `--from-dir`) the 13 upstream data files; sha256-checked. About 743 MB. |
| `scripts/rebuild_cells.sh` | Rebuild the OSM cell table with the frozen code and require byte identity with the frozen file. About 6 minutes. |
| `scripts/reproduce.sh` | One-command reproduction (below). |
| `scripts/number_check/` | Scripted check of every number in the public note against the result JSONs. |
| `scripts/check_release_paper.py`, `scripts/verify_bundle_split.py` | Public note vs reviewed note; frozen-manifest split check. |
| `scripts/PATH_REWRITES.md`, `scripts/run_all.sh.diff` | The one change to the frozen bundle and how absolute lab paths are handled. |
| `NOTICE`, `CITATION.cff`, `MANIFEST.md`, `SHA256SUMS` | Third-party terms, citation, inventory and checksums. |

## Reproduce (Linux x86_64, CPython 3.13, one core, about 10 minutes after the downloads)

```bash
git clone <this repository> && cd <repository>
./scripts/reproduce.sh       # downloads ~743 MB of FARS/OSM data and the pinned Python packages
DATA_FROM_DIR=/path/to/data WHEELHOUSE=/path/to/wheels ./scripts/reproduce.sh   # fully offline from local copies
```

Expected: data restored with matching sha256; cell table rebuilt byte-identical; tests 8 passed; registered run primary S−H GO (ROBUST) and secondary C−H GO (ROBUST); `results.json` leaf-identical to the frozen output on every non-machine field (551 leaves; only `cpu_s` and `wall_s` differ); recomputed data manifest equals the frozen one (14 files); county-boundary limitation check 0 MISMATCH; number check of the public note 0 MISMATCH (note.md 201 MATCH + 18 MATCH_WEAK; note.tex 185 + 16); `check_release_paper.py` prints `RESULT: OK`. The two figures are redrawn too; their PDF bytes differ from the shipped copies (embedded metadata), so that step is informational.

If an upstream file has changed since November 2026, `fetch_data.sh` reports `SHA256 DIFFERS` and the run stops: the registered run's hash gate accepts only the exact files it used.

## Rebuild the public PDF

```bash
cd paper && ./build.sh     # tectonic 0.17.0 on PATH; SOURCE_DATE_EPOCH=1796662800
```

Two offline builds of the shipped sources were byte-identical (sha256 in `MANIFEST.md`).

## Historical labels inside repro-bundle/

`repro-bundle/` is kept byte-identical apart from the manifest gate in `run_all.sh` (see `scripts/run_all.sh.diff`), so its hash gates still pass. Those files are not the public paper. Their old "internal only", "licence TBD" and "do not publish" wording is historical and is superseded by this package's `LICENSE`, `LICENSE-paper` and `NOTICE`. They also contain the lab's internal role labels for its AI agents (an independent reviewer, and the lab agents that built and checked the bundle; the work was done by AI agents) and absolute lab-machine path literals, which `repro-bundle/repro/run_frozen.py` and `repro-bundle/tools/pathshim` rewrite in memory at run time.

**Provenance note.** Internal lab identifiers remain in the frozen record under `repro-bundle/` for hash integrity: internal agent role labels and absolute lab-machine paths. No internal agent ids or storage ids were found there, and none appear in any file outside `repro-bundle/`. (The three UUIDs in `repro-bundle/depth/county_boundary_sensitivity/data/tiger_meta/*.iso.xml` are the U.S. Census Bureau's own public metadata identifiers, not lab identifiers.)

## Limitations

See the note's §7. In short: four Southeast states, a 1 km cell size, fatal crashes only, FARS coordinates as given, and one OSM snapshot; it does not evaluate official HSM network-screening protocols or city KSI high-injury networks. The gap is decisive at 5–10% cell budgets but not at a 1% budget or at 2 km cells; off Interstates S−R falls below the margin; the Tennessee stratum is inconclusive; and other regions were not tested. The roughly 250 crashes a year that fall inside rather than outside the treated set is not a lives-saved estimate. FARS 2024 may still be revised, and OSM completeness was not audited. The direction of S−H was known on a different split before registration (the in-period peek, disclosed in §4). In the §8 addendum, the OSM map and an HPMS volume map are equivalent in Georgia, which is consistent with traffic volume explaining much of road class's edge.
