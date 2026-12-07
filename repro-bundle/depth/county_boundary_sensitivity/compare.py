"""Depth sensitivity (NEW code): (1) leaf-by-leaf check that the cb500k rerun reproduces the frozen outputs/results.json (only
cpu_s / wall_s may differ); (2) original-vs-TIGER table of the registered headline numbers and core sensitivities.
usage: python compare.py RUN_CB RUN_TIGER OUTDIR  -> OUTDIR/compare.json, OUTDIR/headline_table.md; exit 1 if (1) fails."""
import json, math, os, sys
PROJ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
cbd, tgd, O = sys.argv[1:4]
frozen = json.load(open(os.path.join(PROJ, 'outputs', 'results.json')))
cb = json.load(open(os.path.join(cbd, 'results.json'))); tg = json.load(open(os.path.join(tgd, 'results.json')))
MACHINE = {'cpu_s', 'wall_s'}
def leaves(d, p=''):
    if isinstance(d, dict):
        for k, v in d.items(): yield from leaves(v, f'{p}/{k}')
    elif isinstance(d, list):
        for i, v in enumerate(d): yield from leaves(v, f'{p}[{i}]')
    else: yield p, d
fl, cl = dict(leaves(frozen)), dict(leaves(cb))
diff = [k for k in set(fl) | set(cl) if k.split('/')[1] not in MACHINE and fl.get(k) != cl.get(k)]
mach = [k for k in set(fl) | set(cl) if k.split('/')[1] in MACHINE]
repro = {'leaves_frozen': len(fl), 'leaves_rerun': len(cl), 'non_machine_diffs': sorted(diff), 'machine_leaves': sorted(mach),
         'identical': not diff}
print(f"REPRO cb500k vs frozen outputs/results.json: {len(fl)} leaves; non-machine diffs {len(diff)}; machine leaves {len(mach)} -> {'IDENTICAL' if not diff else 'DIFFERS'}")
for k in sorted(diff)[:20]: print('   DIFF', k, fl.get(k), cl.get(k))
CORE = ["q0.1", "H_sigma0.0", "H_sigma2.0", "H_3yr_2020_2022", "S_hgb_countyCV", "test_2023_only", "test_2024_only",
        "excl_interstate_FUNC_SYS1", "excl_repeat_coords", "cells_2km"]
def f(x): return f'{x:.4f}'
def ci(d): return f"{f(d['est'])} [{f(d['lo'])}, {f(d['hi'])}] (SE {f(d['se'])})"
rows = ['| quantity | original (cb_2022 500k) | TIGER/Line 2022 | Δ (TIGER − original) |', '|---|---|---|---|']
for a in ('H', 'S', 'C', 'R', 'RAND'):
    o, t = frozen['primary']['captures'][a], tg['primary']['captures'][a]; rows.append(f'| top-5% capture {a} | {f(o)} | {f(t)} | {t - o:+.4f} |')
for pr in ('S-H', 'C-H', 'C-S', 'S-R', 'H-R', 'S-RAND'):
    o, t = frozen['primary']['deltas'][pr], tg['primary']['deltas'][pr]; rows.append(f'| primary Δ {pr} | {ci(o)} | {ci(t)} | {t["est"] - o["est"]:+.4f} |')
for k in ('sigma_km', 'alpha', 'nb_k'):
    rows.append(f"| hyper {k} | {frozen['hyper'][k]} | {tg['hyper'][k]} | |")
rows += ['', '| core sensitivity | pair | original est [lo, hi] | TIGER est [lo, hi] |', '|---|---|---|---|']
for c in CORE:
    for pr in ('S-H', 'C-H'):
        o, t = frozen['sensitivities'][c]['deltas'][pr], tg['sensitivities'][c]['deltas'][pr]
        rows.append(f"| {c} | {pr} | {f(o['est'])} [{f(o['lo'])}, {f(o['hi'])}] | {f(t['est'])} [{f(t['lo'])}, {f(t['hi'])}] |")
rows += ['', '| call | original | TIGER |', '|---|---|---|']
for pr in ('S-H', 'C-H'):
    o, t = frozen['calls'][pr], tg['calls'][pr]
    rows.append(f"| {pr} | {o['branch']} / {o['lab_call']} / {o['robustness']} {o['failing_core_sensitivities']} | {t['branch']} / {t['lab_call']} / {t['robustness']} {t['failing_core_sensitivities']} |")
# max abs change over every numeric leaf of the TIGER run vs the original
tl = dict(leaves(tg)); dd = {k: abs(tl[k] - fl[k]) for k in fl if k in tl and k.split('/')[1] not in MACHINE and isinstance(fl[k], (int, float)) and not isinstance(fl[k], bool) and isinstance(tl.get(k), (int, float))}
top = sorted(dd.items(), key=lambda kv: -kv[1])[:15]
out = {'reproduction': repro, 'tiger_calls': tg['calls'], 'original_calls': frozen['calls'], 'n_numeric_leaves_compared': len(dd),
       'n_leaves_changed': sum(v > 0 for v in dd.values()), 'largest_changes': top,
       'sensitivity_keys_same': sorted(frozen['sensitivities']) == sorted(tg['sensitivities'])}
json.dump(out, open(os.path.join(O, 'compare.json'), 'w'), indent=1, default=str)
open(os.path.join(O, 'headline_table.md'), 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows)); print(f"TIGER vs original: {out['n_leaves_changed']}/{len(dd)} numeric leaves changed; largest:", top[:5])
sys.exit(0 if repro['identical'] else 1)
