# Path handling and the one change to the frozen bundle

All paths in this package's own files (README, scripts, number-check config) are relative to the repository root.

## Frozen files keep their absolute paths

The frozen project files under `repro-bundle/lab/fatal_hotspot_vs_systemic/` hard-code `/workspace/lab/...` (the lab
machine's layout). `run.py`, `src/*.py` and `tests/*.py` are hash-registered (`CODE_HASHES.txt`, pinned in `PREREG.sha256`),
so they are not edited. `repro-bundle/repro/run_frozen.py` reads a frozen script, replaces `/workspace/lab` with
`repro-bundle/lab` and redirects its outputs to the run's out-dir **in memory**, then runs it; it also turns the original
download step into an offline sha256 check. `repro-bundle/tools/pathshim` does the same relocation for the test suite and
can log any open of a `/workspace/lab` path outside the bundle (`BUNDLE_TRACE`). The cold start of this package ran with
`/workspace/lab` hidden and no network, and logged 0 such opens.

## The one edit inside repro-bundle/

`repro-bundle/run_all.sh` checked the full frozen manifest `MANIFEST.sha256` (153 files, including `run_all.sh` itself). Three
of those files are third-party documents that are not shipped (`repro-bundle/NOT_SHIPPED.tsv`). The gate now checks
`repro-bundle/MANIFEST.release.sha256`, which is the frozen manifest minus those three lines and with the `run_all.sh` line
updated to the edited file's hash (`repro-bundle/MODIFIED.tsv`). The two-line change is in `scripts/run_all.sh.diff`.
`scripts/verify_bundle_split.py` checks that split line by line (150 + 3 = 153). `MANIFEST.sha256` itself is shipped unchanged.

## Data restored before the run

The 14 data files in `repro-bundle/RESTORED_DATA.tsv` keep their frozen paths and hashes in `MANIFEST.release.sha256`.
`scripts/fetch_data.sh` restores the 13 upstream files; `scripts/rebuild_cells.sh` rebuilds the derived cell table. The
`run_all.sh` gate and the registered run's own `DATA_HASHES.tsv` gate then verify every byte.
