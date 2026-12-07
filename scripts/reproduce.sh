#!/bin/bash
# Reproduction of the fatal-crash hotspot note's numbers from a fresh clone.
#   ./scripts/reproduce.sh [OUTDIR]          (default OUTDIR: .repro-work/run; must not exist or be empty)
# Environment:
#   DATA_FROM_DIR=/dir  restore the 13 upstream data files from a local directory instead of downloading them (offline)
#   WHEELHOUSE=/dir     install the hash-pinned Python packages from a local wheel directory (no network)
#   PYTHON=/path        interpreter used to create .venv (CPython 3.13 was used)
# Steps: 1) SHA256SUMS of this package; 2) the frozen-manifest split (scripts/verify_bundle_split.py);
#        3) restore the 9 FARS zips and 4 OSM extracts (scripts/fetch_data.sh; sha256-checked); 4) .venv from
#        repro-bundle/requirements.lock (pip --require-hashes); 5) rebuild the OSM cell table, byte-identical to the frozen one
#        (scripts/rebuild_cells.sh, ~6 min); 6) repro-bundle/run_all.sh --figures: MANIFEST.release.sha256 gate, tests, the
#        registered run with its data/code hash gates, figures, leaf-by-leaf comparison with the frozen results.json;
#        7) the county-boundary limitation check (repro-bundle/repro/limitation_check.py); 8) scripted number check of the
#        public paper; 9) scripts/check_release_paper.py (public paper vs reviewed note: only licence/author/banner text differs).
# Exit 0 = reproduced.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); B="$ROOT/repro-bundle"
OUT=$(realpath -m "${1:-$ROOT/.repro-work/run}")
cd "$ROOT"
echo "== 1. SHA256SUMS"; sha256sum --quiet -c SHA256SUMS && echo "   OK ($(wc -l < SHA256SUMS) files)"
echo "== 2. frozen manifest split"; python3 scripts/verify_bundle_split.py
echo "== 3. restore upstream data (FARS, OSM)"
if [ -n "${DATA_FROM_DIR:-}" ]; then ./scripts/fetch_data.sh --from-dir "$DATA_FROM_DIR"; else ./scripts/fetch_data.sh; fi
echo "== 4. venv"
if [ ! -x "$ROOT/.venv/bin/python" ]; then
  "${PYTHON:-python3}" -m venv "$ROOT/.venv"
  if [ -n "${WHEELHOUSE:-}" ]; then "$ROOT/.venv/bin/pip" install --quiet --no-index --find-links "$WHEELHOUSE" --require-hashes -r "$B/requirements.lock"
  else "$ROOT/.venv/bin/pip" install --quiet --require-hashes -r "$B/requirements.lock"; fi
fi
echo "== 5. rebuild the OSM cell table  $(TZ=America/New_York date '+%H:%M:%S ET')"; ./scripts/rebuild_cells.sh "$ROOT/.venv/bin/python"
echo "== 6. repro-bundle/run_all.sh --figures  $(TZ=America/New_York date '+%H:%M:%S ET')"
mkdir -p "$(dirname "$OUT")"
nice -n 19 "$B/run_all.sh" --python "$ROOT/.venv/bin/python" --out-dir "$OUT" --figures | tee "$OUT.run_all.log"
grep -q "^SUMMARY: 1/1" "$OUT/COMPARE.txt" || { echo "   COMPARE did not report 1/1 identical"; exit 1; }
for f in primary_captures sh_forest; do
  cmp -s "$OUT/figures/$f.pdf" "$B/figures/$f.pdf" && echo "   figure $f.pdf redrawn byte-identical" || echo "   figure $f.pdf redrawn (bytes differ from the shipped copy; informational)"
done
echo "== 7. county-boundary limitation check"
PYTHONDONTWRITEBYTECODE=1 "$ROOT/.venv/bin/python" "$B/repro/limitation_check.py" --report "$OUT/LIMITATION_CHECK.md" | tail -2
echo "== 8. number check of the public paper"
python3 scripts/number_check/number_check.py scripts/number_check/config.json --tsv "$OUT/number_check.tsv" | tee "$OUT/number_check.jsonl" \
  | python3 -c "import json,sys; [print('  ', d['paper'], {k: d['counts'].get(k, 0) for k in ('MATCH','MATCH_WEAK','MISMATCH','UNMAPPED')}) for d in map(json.loads, sys.stdin)]"
echo "== 9. public paper vs reviewed note"
python3 scripts/check_release_paper.py
echo "== reproduced"
