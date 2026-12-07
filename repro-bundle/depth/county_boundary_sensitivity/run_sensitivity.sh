#!/bin/bash
# One-command rerun of the county-boundary sensitivity (background-safe; logs to logs/run_<timestamp>.log).
#   ./run_sensitivity.sh            -> outputs/run_cb500k/, outputs/run_tiger/, outputs/assignment/, outputs/compare/ + test
# Single core (taskset 0 if available), nice 19, one thread. Never writes outside this folder. Exit 0 = original reproduced.
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); PROJ=$(cd "$H/../.." && pwd); PY=${PY:-$PROJ/.venv/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 TZ=America/New_York
CORE=${CORE:-7}; RUN="taskset -c $CORE nice -n 19"
ts() { date '+%F %T %Z'; }
echo "== start $(ts)"; echo "   TIGER zip sha256 $(sha256sum "$H/data/tl_2022_us_county.zip" | cut -c1-64) (expected a48c6e018d80e5557720971831a37120450f02c6d934687ccb3c26314ae8bda6)"
RC=0
for b in cb500k tiger; do t=$(date +%s); echo "== rerun --boundary $b  $(ts)"
  $RUN "$PY" "$H/rerun.py" --boundary $b --out "$H/outputs/run_$b" > "$H/outputs/run_$b.stdout" 2>&1 || { echo "   FAILED"; tail -5 "$H/outputs/run_$b.stdout"; RC=1; }
  grep -E "^CALL|^universe" "$H/outputs/run_$b.stdout" | sed 's/^/   /'; echo "   wall $(( $(date +%s) - t )) s"; done
t=$(date +%s); echo "== county assignment diff  $(ts)"; $RUN "$PY" "$H/assign.py" "$H/outputs/assignment" > "$H/outputs/assignment.stdout" 2>&1 || { echo "   FAILED"; RC=1; }; echo "   wall $(( $(date +%s) - t )) s"
echo "== compare  $(ts)"; mkdir -p "$H/outputs/compare"; "$PY" "$H/compare.py" "$H/outputs/run_cb500k" "$H/outputs/run_tiger" "$H/outputs/compare" > "$H/outputs/compare.stdout" 2>&1 || RC=1; head -1 "$H/outputs/compare.stdout" | sed 's/^/   /'
echo "== test  $(ts)"; (cd "$H" && $RUN "$PY" -m pytest -q -p no:cacheprovider tests 2>&1 | tail -2 | sed 's/^/   /') ; [ "${PIPESTATUS[0]}" = 0 ] || RC=1
echo "== done $(ts) rc=$RC"; exit $RC
