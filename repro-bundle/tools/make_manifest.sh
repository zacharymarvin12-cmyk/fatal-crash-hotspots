#!/bin/bash
# Regenerate MANIFEST.sha256: EVERY shipped file in the bundle (code, data, frozen outputs, canonical note.*, NOTICE, README and
# other docs, figures, independent_check/, provenance/, run_all.sh) except MANIFEST.sha256 itself, transient *.box-store-snap-*
# backup copies, Critic's root FROZEN.md / CRITIC_BUNDLE_REVIEW.md (README policy; added 2026-11-24), and run artefacts (.venv/, out_rerun*/, __pycache__/, .pytest_cache/). run_all.sh verifies it before running, so
# any later doc/paper edit must be followed by this script (RULES.md bundled-paper rule). Scope widened 2026-11-23 (was: lab/,
# repro/, tools/, requirements.* only, which left Writer's 2:07 PM ET note/NOTICE/README edits unhashed).
cd "$(dirname "$0")/.." && find . \( -name .venv -o -name 'out_rerun*' -o -name __pycache__ -o -name .pytest_cache \) -prune -o -type f \
  ! -path ./MANIFEST.sha256 ! -path ./FROZEN.md ! -path ./CRITIC_BUNDLE_REVIEW.md ! -name '*.box-store-snap-*' -print0 | sed -z 's#^\./##' | LC_ALL=C sort -z | xargs -0 sha256sum > MANIFEST.sha256 && wc -l MANIFEST.sha256
