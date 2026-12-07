# Errata and status notes

The public note (`paper/note.*`) is the reviewed note as frozen on 22–24 November 2026, with only licence, author and banner
text changed (`paper/RELEASE_EDITS.diff`). Later findings are recorded here instead of being edited into it. None changes a
registered number or call.

1. **Four-state S−VG lower bound (addendum §8), open in the frozen errata.** The companion project's RESULTS file prints
   −3.5 pp; the governing JSON field `4state.deltas.S-VG.lo` = −0.034494…, which is −3.4 pp at one decimal. The note prints
   −3.4 pp (correct). Source: `repro-bundle/ERRATA.md` item 1.
2. **Georgia in-period peek VG (addendum §8; not a JSON field).** The companion RESULTS prints 0.477; the dry-run value is
   0.4765. Logged only (`repro-bundle/ERRATA.md` item 2).
3. **§8 is labelled PROVISIONAL in this frozen note.** The label meant "pending a final file check". That check was completed
   on 25 November 2026: the companion bundle reproduced its results leaf-identically from a cold start. The lab's later
   revision of the note dropped the label and added a post-hoc descriptive ratio. That revision and the companion bundle
   are **not** part of this package. §8's numbers are checked here only against `repro-bundle/provenance/vmt_results.json`
   (a copy of the companion's result file); §8 cannot be regenerated from this package.
4. **`repro-bundle/REPRO.md` §6 quotes an older PDF sha256** (`89efcf87…`, a pre-erratum rebuild). The frozen reviewed PDF is
   `repro-bundle/note.pdf`, sha256 `16cb919d9ee9eee6da7d61126a8d5f82eb871d21a4c7dd34ac392f3a09bd75ac` (11 pages;
   `SOURCE_DATE_EPOCH=1795538100`). Lab erratum of 28 November 2026.
5. **`repro-bundle/independent_check/indep_number_check.py` needs `--stats`** pointing at the lab's `_lib/stats.py`, which
   this package does not include. The README's "no `_lib` dependency" holds for `run_all.sh` only. This package's own
   number check (`scripts/number_check/`, step 8 of `scripts/reproduce.sh`) does not need it. Lab erratum of 28 November 2026.
