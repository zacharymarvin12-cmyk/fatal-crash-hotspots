#!/bin/bash
# usage: orig_hash.sh OUTFILE -- sha256 of every file in the fatal_hotspot project tree except depth/ (symlinks: link target)
cd /workspace/lab/fatal_hotspot_vs_systemic && { find . -path ./depth -prune -o -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum
  find . -path ./depth -prune -o -type l -printf 'LINK %p -> %l\n' | LC_ALL=C sort; } > "$1"; wc -l "$1"
