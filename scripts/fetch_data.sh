#!/bin/bash
# Restore the 13 upstream data files that this package does not redistribute (9 NHTSA FARS national CSV zips, 4 Geofabrik
# OpenStreetMap extracts dated 2023-01-01) into repro-bundle/, at the exact paths the frozen code reads, and check each against
# the sha256 the registered run used (repro-bundle/RESTORED_DATA.tsv). Files already present with the right sha256 are kept.
#   ./scripts/fetch_data.sh                 download from the upstream URLs (about 743 MB; needs network)
#   ./scripts/fetch_data.sh --from-dir DIR  copy from a local directory holding the same files (searched by file name; offline)
# Exit 0 = all 13 present and sha256-identical. A mismatch means the upstream file changed; the run's hash gate would then refuse.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); B="$ROOT/repro-bundle"; FROM=""
[ "${1:-}" = "--from-dir" ] && FROM=$(realpath "${2:?--from-dir needs a directory}")
ok=0; bad=0
while IFS=$'\t' read -r h n p url how; do
  [ "$how" = "scripts/fetch_data.sh" ] || continue
  f="$B/$p"; mkdir -p "$(dirname "$f")"
  if [ -f "$f" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$h" ]; then echo "   present  $p"; ok=$((ok+1)); continue; fi
  if [ -n "$FROM" ]; then
    s=$(find "$FROM" -type f -name "$(basename "$p")" -print -quit); [ -n "$s" ] || { echo "   MISSING in $FROM: $(basename "$p")"; bad=$((bad+1)); continue; }
    cp "$s" "$f.part"
  else
    curl -fsSL --retry 3 --retry-all-errors --connect-timeout 30 --max-time 1800 --speed-limit 10000 --speed-time 120 -o "$f.part" "$url" \
      || { echo "   DOWNLOAD FAILED (curl rc=$?) $p"; rm -f "$f.part"; bad=$((bad+1)); continue; }
  fi
  if [ "$(sha256sum "$f.part" | cut -d' ' -f1)" = "$h" ]; then mv "$f.part" "$f"; echo "   restored $p"; ok=$((ok+1))
  else echo "   SHA256 DIFFERS (upstream changed?) $p"; rm -f "$f.part"; bad=$((bad+1)); fi
done < <(tail -n +2 "$B/RESTORED_DATA.tsv")
echo "   $ok restored/present, $bad failed"; [ $bad = 0 ]
