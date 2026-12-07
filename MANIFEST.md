# MANIFEST

Local release candidate of the OSM road class vs fatal-crash history note. Copyright © 2026 Zachary Marvin.
Code: MIT (`LICENSE`). Paper: CC BY 4.0 (`LICENSE-paper`). Every tracked file's sha256 is in `SHA256SUMS`.

## Provenance

| Item | Value |
|---|---|
| Frozen bundle (source of `repro-bundle/`) | `fatal_hotspot_vs_systemic/paper/bundle/`, MANIFEST.sha256 sha256 `135ad18b161591409840148a7ab4c39863eeb7c5fa40b357bdc70e5a4093a490` (153 files, all verified OK before copying) |
| Reviewed note PDF (frozen) | `16cb919d9ee9eee6da7d61126a8d5f82eb871d21a4c7dd34ac392f3a09bd75ac` (11 pages; rebuilt byte-identically here with SOURCE_DATE_EPOCH=1795538100) |
| Public note PDF (`paper/note.pdf`) | `3f41f16a53f2a3f73a90af7d1b8b196c1af401537a45d14c7fb5d89c23f9ae4c` (11 pages; SOURCE_DATE_EPOCH=1796662800; two builds byte-identical) |
| Public note sources | `paper/note.md` `4cfb266caf38b18e6b55133f5180fccab45229ffd05ef2b20b4e3bc4d772c9b2`, `paper/note.tex` `44b20f52719629586f08e12ef5c0681f4c1bc9e41b701235319130c521db2d41` |
| Companion result file used for §8 | `repro-bundle/provenance/vmt_results.json` `607921a68f35cf43840b1775e1880bbfabd40ad044a3941979dc4112231ab90c` (same bytes as the companion project's `outputs/results.json`) |

## Differences from the frozen bundle

1. Not in git, restored before the run (14 files, `repro-bundle/RESTORED_DATA.tsv`): 9 NHTSA FARS national CSV zips and 4
   Geofabrik OSM extracts (`scripts/fetch_data.sh`, sha256-checked), and the OSM-derived cell table `cells_osm230101.pkl`
   (`scripts/rebuild_cells.sh`, rebuilt byte-identical to sha256 `b70e55f1…`).
2. Not shipped (3 files, `repro-bundle/NOT_SHIPPED.tsv`): third-party documents cited by the note (Alameda County and San
   Francisco high-injury network PDFs, an MDPI article text extract). None is read by any analysis step.
3. `repro-bundle/run_all.sh`: manifest gate switched to `MANIFEST.release.sha256` (`repro-bundle/MODIFIED.tsv`,
   `scripts/run_all.sh.diff`).
4. Added: `repro-bundle/MANIFEST.release.sha256`, `NOT_SHIPPED.tsv`, `MODIFIED.tsv`, `RESTORED_DATA.tsv`.

## Public note vs reviewed note

`paper/RELEASE_EDITS.diff` lists every change: author line ("Autonomous Research Lab" -> Zachary Marvin), the
"INTERNAL ONLY" / "Not for circulation" banners, the "internal only / code licence TBD / publishing requires approval"
sentences (replaced by the licence line), and PDF metadata (author, keywords). `scripts/check_release_paper.py` checks word by
word (md, tex and PDF text) that nothing else, and no number, changed. `paper/figures/*.pdf` are byte copies of
`repro-bundle/figures/`.

## Size

No tracked file exceeds 50 MB. The restored data total about 743 MB (largest: the Tennessee OSM extract, 141 MB) and are not
tracked.
