#!/bin/bash
# Rebuild the 1 km cell table repro-bundle/lab/fatal_hotspot_vs_systemic/data/cells_osm230101.pkl from the 4 OSM extracts with
# the frozen src/osm_features.py (unchanged on disk; run through repro-bundle/repro/run_frozen.py), then require the result to be
# byte-identical to the file the registered run used (sha256 in repro-bundle/RESTORED_DATA.tsv). About 6 minutes on one core.
#   ./scripts/rebuild_cells.sh [PYTHON]     (default .venv/bin/python, built from repro-bundle/requirements.lock)
# The pickle is derived from OpenStreetMap data: © OpenStreetMap contributors, ODbL. It is a Python pickle; load it only from
# this rebuild or another source you trust.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); B="$ROOT/repro-bundle"; PY=${1:-$ROOT/.venv/bin/python}
P="$B/lab/fatal_hotspot_vs_systemic"; DST="$P/data/cells_osm230101.pkl"
WANT=$(awk -F'\t' '$3 ~ /cells_osm230101.pkl$/ {print $1}' "$B/RESTORED_DATA.tsv")
if [ -f "$DST" ] && [ "$(sha256sum "$DST" | cut -d' ' -f1)" = "$WANT" ]; then echo "   cell table present and identical"; exit 0; fi
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
cd "$P"
BUNDLE_OUT="$W" BUNDLE_LAB_ROOT="$B/lab" PYTHONPATH="$B/tools/pathshim" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
PYTHONDONTWRITEBYTECODE=1 nice -n 19 "$PY" "$B/repro/run_frozen.py" src/osm_features.py "$W/cells_osm230101.pkl" \
  data/osm/alabama-230101.osm.pbf data/osm/mississippi-230101.osm.pbf data/osm/south-carolina-230101.osm.pbf data/osm/tennessee-230101.osm.pbf \
  > "$W/osm_features.log" 2>&1 || { echo "   osm_features.py FAILED:"; tail -20 "$W/osm_features.log"; exit 1; }
GOT=$(sha256sum "$W/cells_osm230101.pkl" | cut -d' ' -f1)
[ "$GOT" = "$WANT" ] || { echo "   rebuilt cell table differs from the frozen one: $GOT (want $WANT)"; exit 1; }
mv "$W/cells_osm230101.pkl" "$DST"; echo "   cell table rebuilt, byte-identical to the frozen file ($WANT)"
