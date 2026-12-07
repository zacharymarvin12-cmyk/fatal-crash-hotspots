#!/usr/bin/env python3
"""Show that repro-bundle/MANIFEST.release.sha256 is the frozen repro-bundle/MANIFEST.sha256 minus exactly the files listed in
repro-bundle/NOT_SHIPPED.tsv (same hashes), except for the lines listed in repro-bundle/MODIFIED.tsv (frozen hash -> release
hash), and that every release line whose file ships in git is present with that hash. Files restored by scripts/fetch_data.sh /
scripts/rebuild_cells.sh (repro-bundle/RESTORED_DATA.tsv) keep their frozen hash and are checked after the restore step.
Exit 0 = the split is exact."""
import sys, hashlib
from pathlib import Path
B = Path(__file__).resolve().parent.parent / 'repro-bundle'
rows = lambda name: [r.split('\t') for r in (B / name).read_text().splitlines()[1:] if r.strip()]
frozen = {p.lstrip('*'): h for h, p in (l.split(None, 1) for l in (B / 'MANIFEST.sha256').read_text().splitlines() if l.strip())}
rel = {p.lstrip('*'): h for h, p in (l.split(None, 1) for l in (B / 'MANIFEST.release.sha256').read_text().splitlines() if l.strip())}
ns = {r[2]: r[0] for r in rows('NOT_SHIPPED.tsv')}; mod = {r[2]: (r[0], r[1]) for r in rows('MODIFIED.tsv')}
restored = {r[2]: r[0] for r in rows('RESTORED_DATA.tsv')}
ok = True
def fail(*a):
    global ok; ok = False; print('FAIL:', *a)
if set(rel) & set(ns): fail('paths in both lists', sorted(set(rel) & set(ns))[:5])
if set(rel) | set(ns) != set(frozen): fail('union differs from the frozen MANIFEST', sorted(set(frozen) ^ (set(rel) | set(ns)))[:5])
for p, h in rel.items():
    want = mod[p][1] if p in mod else frozen.get(p)
    if p in mod and mod[p][0] != frozen.get(p): fail('MODIFIED.tsv frozen hash differs from MANIFEST.sha256 for', p)
    if h != want: fail('hash differs for', p)
for p, h in ns.items():
    if frozen.get(p) != h: fail('NOT_SHIPPED hash differs from the frozen MANIFEST for', p)
for p, h in restored.items():
    if frozen.get(p) != h or rel.get(p) != h: fail('RESTORED_DATA hash differs for', p)
present = 0
for p, h in rel.items():
    if p in restored: continue
    f = B / p
    if not f.is_file(): fail('missing shipped file', p); continue
    if hashlib.sha256(f.read_bytes()).hexdigest() != h: fail('shipped file differs from its release hash', p)
    present += 1
print(f'frozen MANIFEST.sha256: {len(frozen)} files = {len(rel)} in MANIFEST.release.sha256 ({len(rel) - len(restored)} shipped and '
      f'verified now, of which {len(mod)} modified; {len(restored)} restored later) + {len(ns)} not shipped: ', 'EXACT' if ok else 'NOT EXACT')
sys.exit(0 if ok else 1)
