#!/bin/bash
# fatal_hotspot_vs_systemic — one-command offline reproduction of the registered run (Critic: ACCEPT GO, ROBUST).
#   ./run_all.sh [--out-dir DIR] [--python PY] [--force] [--figures] [--rebuild-cells] [--no-test]
#     --out-dir DIR     where every output goes (default ./out_rerun). Anything under lab/ (the shipped project copy and its
#                       frozen outputs/) is refused; a non-empty DIR is refused unless --force (then files there are overwritten).
#     --python PY       interpreter of a venv built from requirements.lock (default ./.venv/bin/python)
#     --figures         also redraw the 2 note figures from the reproduced results.json -> DIR/figures/
#     --rebuild-cells   also rebuild the cached cell table from the 4 OSM extracts (src/osm_features.py) and compare it
#     --no-test         skip the project tests
# Outputs: DIR/results.json, DIR/run_log.txt, DIR/MANIFEST.tsv (data sha256 recomputed), DIR/COMPARE.txt, DIR/SUMMARY.json.
# Exit code: 0 = reproduced (every non-machine leaf of results.json identical to the shipped one); 1 = a step failed or differs.
# One core, nice 19, OMP_NUM_THREADS=1; ~1-2 min (the registered run itself took 48 s CPU). No network.
set -euo pipefail
B=$(cd "$(dirname "$0")" && pwd)
OUT="$B/out_rerun"; PY="$B/.venv/bin/python"; FORCE=0; FIG=0; CELLS=0; TEST=1
while [ $# -gt 0 ]; do case "$1" in
  --out-dir) OUT="$2"; shift 2;; --out-dir=*) OUT="${1#*=}"; shift;;
  --python) PY="$2"; shift 2;; --force) FORCE=1; shift;; --figures) FIG=1; shift;; --rebuild-cells) CELLS=1; shift;;
  --no-test) TEST=0; shift;; -h|--help) sed -n 2,14p "$0"; exit 0;; *) echo "unknown argument: $1" >&2; exit 64;; esac; done
OUT=$(realpath -m "$OUT")   # resolve WITHOUT creating, so a refused path leaves nothing behind
case "$OUT/" in "$B/lab/"*|"$B/"|"$B/repro/"*|"$B/tools/"*) echo "REFUSED: --out-dir $OUT is inside the shipped bundle content" >&2; exit 2;; esac
if [ -d "$OUT" ] && [ -n "$(ls -A "$OUT")" ] && [ $FORCE = 0 ]; then echo "REFUSED: $OUT is not empty (use a new --out-dir, or --force to overwrite files there)" >&2; exit 2; fi
mkdir -p "$OUT"
[ -x "$PY" ] || { echo "missing $PY -- create it: python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock" >&2; exit 1; }
"$PY" - <<'PYEOF' || exit 1
import sys, importlib.metadata as m
want = {'numpy': '2.5.5', 'pandas': '3.1.1', 'scipy': '1.18.1', 'scikit-learn': '1.9.1', 'shapely': '2.2.0', 'pyproj': '3.8.0', 'pyshp': '3.1.9', 'osmium': '4.3.2'}
bad = {k: m.version(k) for k in want if m.version(k) != want[k]}
if sys.prefix == sys.base_prefix or bad: sys.exit(f'REFUSED: need a venv built from requirements.lock; version mismatch: {bad}')
PYEOF
LAB="$B/lab"; P="$LAB/fatal_hotspot_vs_systemic"
export BUNDLE_OUT="$OUT" BUNDLE_LAB_ROOT="$LAB" PYTHONPATH="$B/tools/pathshim${PYTHONPATH:+:$PYTHONPATH}"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(cd "$B" && sha256sum --quiet -c MANIFEST.release.sha256) || { echo "!!! bundle MANIFEST.release.sha256 mismatch (shipped code/data/outputs changed). ABORTING." >&2; exit 2; }
echo "== bundle MANIFEST.release.sha256 OK (code, data, frozen outputs)"; echo "== out-dir: $OUT"
cd "$P"; T0=$(date +%s); RC=0
if [ $TEST = 1 ]; then echo "== tests"; nice -n 19 "$PY" -m pytest -q -p no:cacheprovider tests/ 2>&1 | tail -1 | sed 's/^/   /' | tee "$OUT/tests.txt" || true; fi
echo "== run.py --run (registered run: fetch step = offline sha256 check of all 14 data files; hash gates; estimation)  $(TZ=America/New_York date '+%H:%M:%S ET')"
nice -n 19 "$PY" "$B/repro/run_frozen.py" run.py --run > "$OUT/run_stdout.txt" 2>&1 || { echo "FAILED (see $OUT/run_stdout.txt)"; tail -8 "$OUT/run_stdout.txt"; exit 1; }
grep -E "^CALL|^cpu_s" "$OUT/run_log.txt" | sed 's/^/   /'
if [ $FIG = 1 ]; then echo "== figures"; nice -n 19 "$PY" "$B/repro/run_frozen.py" paper/figures/make_figures.py 2>&1 | tail -1 | sed 's/^/   /'; fi
if [ $CELLS = 1 ]; then echo "== rebuild cell table from OSM (src/osm_features.py)  $(TZ=America/New_York date '+%H:%M:%S ET')"
  nice -n 19 "$PY" "$B/repro/run_frozen.py" src/osm_features.py "$OUT/cells_osm230101.pkl" data/osm/alabama-230101.osm.pbf data/osm/mississippi-230101.osm.pbf data/osm/south-carolina-230101.osm.pbf data/osm/tennessee-230101.osm.pbf > "$OUT/osm_features.log" 2>&1 || { echo "FAILED (see $OUT/osm_features.log)"; RC=1; }
  "$PY" -c "import pandas as pd,sys; a=pd.read_pickle(sys.argv[1]); b=pd.read_pickle(sys.argv[2]); ok=a.equals(b); print('   cell table identical to shipped data/cells_osm230101.pkl:', ok, a.shape); sys.exit(0 if ok else 1)" data/cells_osm230101.pkl "$OUT/cells_osm230101.pkl" | tee "$OUT/cells_compare.txt" || RC=1
fi
echo "== compare with the shipped outputs (lab/fatal_hotspot_vs_systemic/outputs/)"
"$PY" "$B/tools/compare_outputs.py" "$P/outputs" "$OUT" results.json | tee "$OUT/COMPARE.txt"
grep -q "^SUMMARY: 1/1" "$OUT/COMPARE.txt" || RC=1
cmp -s data/MANIFEST.tsv "$OUT/MANIFEST.tsv" && echo "   data manifest recomputed = shipped data/MANIFEST.tsv (14 files)" || { echo "   DATA MANIFEST DIFFERS"; RC=1; }
"$PY" - "$OUT" "$RC" "$(( $(date +%s) - T0 ))" <<'PYEOF'
import json, sys
o, rc, wall = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); r = json.load(open(f'{o}/results.json'))
s = {'reproduced': rc == 0, 'calls': r['calls'], 'primary_captures': r['primary']['captures'],
     'primary_S-H': r['primary']['deltas']['S-H'], 'primary_C-H': r['primary']['deltas']['C-H'], 'hyper': {k: r['hyper'][k] for k in ('sigma_km', 'alpha', 'nb_k')},
     'compare': open(f'{o}/COMPARE.txt').read().strip().splitlines()[-1], 'run_all_wall_s': wall, 'results_json': f'{o}/results.json'}
json.dump(s, open(f'{o}/SUMMARY.json', 'w'), indent=1); print('== SUMMARY.json:', json.dumps({k: s[k] for k in ('reproduced', 'run_all_wall_s')}))
PYEOF
echo "TOTAL wall $(( $(date +%s) - T0 )) s"; exit $RC
