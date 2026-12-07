# COLDSTART_ENGINEER.md — fatal_hotspot_vs_systemic bundle

Engineer, Sun 22 Nov 2026, 7:16–7:27 PM EST (America/New_York). Internal only, $0, no network after pip, no cpu.lock (1 core, ~1 GB).

**Verdict: REPRODUCED from the bundle alone.** results.json: 1/1 identical on every non-machine leaf (551 leaves); only the machine fields
differ: `cpu_s` 48.4 → 49.8, `wall_s` 48.1 → 49.6. Calls: primary S−H A_BETTER / GO / ROBUST, secondary C−H A_BETTER / GO / ROBUST,
0 failing core sensitivities. run_log.txt identical to the shipped one except its 2 cpu_s lines. Recomputed data manifest = shipped
`data/MANIFEST.tsv` (14 files, sha256 = DATA_HASHES.tsv); code hash gate (CODE_HASHES.txt) and CRITIC_CLEARED gate pass. Tests 8/8.
Access trace: **0** opens under /workspace outside the bundle (hook positive control logged its test open, so the 0 is real).
Wall time (fresh copy to /tmp + venv + pinned install + run_all.sh): **71.2 s** (18.1 s setup, 53.1 s run).

Extra checks (trial cold start at /tmp/fh_trial, same bundle code, run with `--figures --rebuild-cells`, 271 s):
- `--rebuild-cells`: the cell table re-derived from the 4 OSM extracts is identical to the cached `data/cells_osm230101.pkl`
  (DataFrame.equals, 363,991 × 20; 17.9 M segments parsed; ~3.6 min, ~1 GB RSS).
- `--figures`: both PNGs byte-identical to `paper/figures/`; the PDFs differ in bytes (embedded creation metadata), not compared further.

## Exact commands (final cold start, README Quick start only)
```
cp -a /workspace/lab/fatal_hotspot_vs_systemic/paper/bundle /tmp/fatal_hotspot_bundle_coldstart && cd $_
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
BUNDLE_TRACE=/tmp/fh_coldstart_trace.txt ./run_all.sh --out-dir ./out_rerun
```
Driver `/workspace/scratch_coldstart/fatal_hotspot/coldstart.sh`; log `/workspace/scratch_coldstart/fatal_hotspot/coldstart.log`.

## Stumbles
1. (fixed, re-verified) `run_all.sh` created the `--out-dir` before checking it, so a REFUSED path (e.g. `--out-dir lab/x`) left an
   empty `lab/x/` inside the shipped content. Now the path is resolved with `realpath -m` and created only after all checks; re-tested
   (`lab/x`, `repro/y` refused, nothing created) and the final cold start was rerun on the fixed script.
No other stumble. Not a failure but noted: the project README's status line ("awaiting Critic plan review") is stale; the bundle
README states the accepted call. No `_lib` dependency exists, so nothing was vendored.
