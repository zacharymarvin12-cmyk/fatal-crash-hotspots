"""Bundle check of the §3 Data county-boundary limitation line (added 24 Nov 2026; text verbatim from the
superseding line in the Erratum of Critic's depth/county_boundary_sensitivity/REVIEW_RESULT.md, 11:39 AM ET). Ties every number and label in the line to the shipped sensitivity outputs
(depth/county_boundary_sensitivity/outputs/) and the frozen registered outputs (lab/.../outputs/). Bundle-relative paths only.
usage: python repro/limitation_check.py [--report FILE]   exit 0 iff 0 MISMATCH."""
import json, os, re, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(B, 'lab', 'fatal_hotspot_vs_systemic'); DP = os.path.join(B, 'depth', 'county_boundary_sensitivity')
sys.path.insert(0, os.path.join(P, 'src')); sys.dont_write_bytecode = True
import decide as D
J = lambda *p: json.load(open(os.path.join(*p)))
orig = J(P, 'outputs', 'results.json'); cb = J(DP, 'outputs', 'run_cb500k', 'results.json'); tg = J(DP, 'outputs', 'run_tiger', 'results.json')
asg = J(DP, 'outputs', 'assignment', 'assignment.json')
md = open(os.path.join(B, 'note.md')).read(); tex = open(os.path.join(B, 'note.tex')).read()
review = open(os.path.join(DP, 'REVIEW_RESULT.md')).read()
LINE = re.search(r'## Erratum.*?Superseding line:\s*\n\s*"([^"]+)"', review, re.S).group(1)
_rs = open(os.path.join(P, 'run.py')).read().replace('f"test_{TEST[0]}_only"', '"test_2023_only"').replace('f"test_{TEST[1]}_only"', '"test_2024_only"')
CORE = [c.strip().strip('"') for c in re.search(r'CORE = \[(.*?)\]', _rs, re.S).group(1).split(',')]
assert len(CORE) == 10, CORE
rows = []
def row(claim, printed, derived, ok, src):
    rows.append((('MATCH' if ok else 'MISMATCH'), claim, printed, derived, src))
def leaves(d, p=''):
    if isinstance(d, dict):
        for k, v in d.items(): yield from leaves(v, f'{p}/{k}')
    else: yield p, d
# 0. text placement
row('limitation line verbatim in note.md, after the county-boundary sentence', 'line', 'present' if LINE in md else 'absent',
    'County boundaries are the 2022 Census cartographic 1:500,000 county file (Source: U.S. Census Bureau). ' + LINE in md, 'REVIEW_RESULT.md')
tnorm = lambda s: re.sub(r'\s+', ' ', s.replace('(\\texttt{depth/county\\_boundary\\_sensitivity/})', '(depth/county_boundary_sensitivity/)').replace('{,}', ',').replace('\\%', '%').replace('\\_', '_').replace('U.S.\\ ', 'U.S. ').replace('$S-H$', 'S−H')
                  .replace('$C-H$', 'C−H').replace('$S-\\mathrm{RAND}$', 'S−RAND').replace('($\\sigma=0$)', '(σ = 0)').replace('($+0.0968 \\to +0.1025$)', '(+0.0968 → +0.1025)')
                  .replace('(\\texttt{depth/county\\_boundary\\_sensitivity/})', '(depth/county_boundary_sensitivity/)'))
row('same text in note.tex (LaTeX-normalised)', 'line', 'present' if LINE in tnorm(tex) else 'absent', LINE in tnorm(tex), 'note.tex')
row('county credit in note.md and note.tex', '2022 Census cartographic 1:500,000 county file (Source: U.S. Census Bureau)', '',
    'cartographic 1:500,000 county file (Source: U.S. Census Bureau)' in md and 'cartographic 1:500{,}000 county file (Source: U.S.\\ Census Bureau)' in tex, 'note.md/tex')
row('cited folder shipped', 'depth/county_boundary_sensitivity/', 'SENSITIVITY.md present' if os.path.isfile(os.path.join(DP, 'SENSITIVITY.md')) else 'missing', os.path.isfile(os.path.join(DP, 'SENSITIVITY.md')), 'bundle')
# 1. base reproduced (the sensitivity's original arm is the registered run)
diff = [k for k, v in leaves(orig) if k.split('/')[1] not in ('cpu_s', 'wall_s') and dict(leaves(cb)).get(k) != v]
row('cb500k arm of the sensitivity = frozen results.json (non-machine leaves)', '(premise)', f'{len(diff)} differing leaves', not diff, 'run_cb500k/results.json')
# 2. cells and crashes
n_any = sum(asg['cells'][k] for k in ('county_changed', 'dropped_by_tiger', 'added_by_tiger'))
pc = 100 * n_any / asg['universe_cells_cb500k']
row('share of cells changed', '0.11%', f'{n_any}/{asg["universe_cells_cb500k"]} = {pc:.4f}%', f'{pc:.2f}' == '0.11', 'assignment.json')
nf = sum(asg['fars_2023_24'][k] for k in ('county_changed', 'dropped_by_tiger', 'added_by_tiger'))
row('test-window crashes changed', '3', nf, nf == 3, 'assignment.json fars_2023_24')
row('test-window crashes in universe', '7,321', asg['fars_2023_24_in_universe_cb500k'], asg['fars_2023_24_in_universe_cb500k'] == 7321, 'assignment.json')
reg = [l for l in open(os.path.join(P, 'outputs', 'run_log.txt')) if l.startswith('test events')][0]
row('7,321 is the registered test-event count', '7,321', reg.strip(), reg.strip().endswith(' 7321'), 'lab/.../outputs/run_log.txt')
# 3. calls
for pr in ('S-H', 'C-H'):
    o, t = orig['calls'][pr], tg['calls'][pr]
    row(f'registered call {pr} unchanged', 'A_BETTER/GO/ROBUST', f"{t['branch']}/{t['lab_call']}/{t['robustness']} fails={t['failing_core_sensitivities']}",
        o == t and (t['branch'], t['lab_call'], t['robustness']) == ('A_BETTER', 'GO', 'ROBUST'), 'run_tiger/results.json calls')
# 4. magnitudes
m1 = max([abs(tg['primary']['captures'][a] - orig['primary']['captures'][a]) for a in 'SHCR'] +
         [abs(tg['primary']['deltas'][p][x] - orig['primary']['deltas'][p][x]) for p in ('S-H', 'C-H') for x in ('est', 'lo', 'hi')])
row('S,H,C,R captures and S−H, C−H est/lo/hi move ≤ 0.1 pp (primary)', 'at most 0.1 percentage points', f'max {100*m1:.4f} pp', m1 <= 0.001, 'primary')
m2 = max([abs(tg['primary']['captures']['RAND'] - orig['primary']['captures']['RAND'])] + [abs(tg['primary']['deltas']['S-RAND'][x] - orig['primary']['deltas']['S-RAND'][x]) for x in ('est', 'lo', 'hi')])
row('RAND-based figures move up to 0.25 pp (primary RAND capture, S−RAND est/lo/hi)', 'up to 0.25 points', f'max {100*m2:.4f} pp', 0.001 < m2 <= 0.0025, 'primary')
ms = max((abs(tg['sensitivities'][s]['deltas'][k][x] - v[x]), s, k, x) for s in orig['sensitivities'] for k, v in orig['sensitivities'][s]['deltas'].items() if 'RAND' in k for x in ('est', 'lo', 'hi'))
mc = max((abs(tg['sensitivities'][s]['captures']['RAND'] - orig['sensitivities'][s]['captures']['RAND']), s) for s in orig['sensitivities'] if 'RAND' in orig['sensitivities'][s]['captures'])
m3 = max(ms[0], mc[0])
row('logged sensitivities: RAND-based figures (RAND captures, *-RAND est/lo/hi) move up to 2.2 pp', 'up to 2.2 points',
    f'max {100*m3:.2f} pp (deltas: {ms[1]} {ms[2]} {ms[3]} {100*ms[0]:.2f}; captures: {mc[1]} {100*mc[0]:.2f})', f'{100*m3:.1f}' == '2.2', 'sensitivities')
o0, t0 = orig['sensitivities']['H_sigma0.0']['deltas']['S-H']['est'], tg['sensitivities']['H_sigma0.0']['deltas']['S-H']['est']
row('σ = 0 sensitivity S−H, original', '+0.0968', f'{o0:.6f}', f'{o0:+.4f}' == '+0.0968', 'H_sigma0.0 S-H est')
row('σ = 0 sensitivity S−H, TIGER', '+0.1025', f'{t0:.6f}', f'{t0:+.4f}' == '+0.1025', 'H_sigma0.0 S-H est')
row('σ = 0 sensitivity move', '0.6 points', f'{100*(t0-o0):.4f} pp', f'{100*(t0-o0):.1f}' == '0.6', 'H_sigma0.0 S-H est')
# 5. label changes
br = lambda d: D.call(d['est'], d['lo'], d['hi'])
flips = [(s, k, br(v), br(tg['sensitivities'][s]['deltas'][k])) for s in orig['sensitivities'] for k, v in orig['sensitivities'][s]['deltas'].items()
         if br(v) != br(tg['sensitivities'][s]['deltas'][k])] + [('primary', k, br(v), br(tg['primary']['deltas'][k])) for k, v in orig['primary']['deltas'].items() if br(v) != br(tg['primary']['deltas'][k])]
want = {('excl_interstate_FUNC_SYS1', 'C-H', 'INCONCLUSIVE', 'A_BETTER'), ('roadkm_budget_q0.05', 'S-RAND', 'A_BETTER', 'INCONCLUSIVE')}
row('exactly two sensitivity labels change, as printed', 'C−H excl. interstates INCONCLUSIVE→A_BETTER; road-km-budget S−RAND A_BETTER→INCONCLUSIVE', str(flips), set(flips) == want, 'decide.call on both results.json')
e_o, e_t = orig['sensitivities']['excl_interstate_FUNC_SYS1']['deltas']['C-H']['est'], tg['sensitivities']['excl_interstate_FUNC_SYS1']['deltas']['C-H']['est']
row('"the core check C−H excluding interstates" (in CORE; same sign)', 'core, same sign', f"{'in CORE' if 'excl_interstate_FUNC_SYS1' in CORE else 'not in CORE'}; est {e_o:+.4f} -> {e_t:+.4f}",
    'excl_interstate_FUNC_SYS1' in CORE and e_o * e_t > 0, 'lab/.../run.py CORE list; results.json')
row('"the non-core road-km-budget S−RAND"', 'non-core', 'in CORE' if 'roadkm_budget_q0.05' in CORE else 'not in CORE', 'roadkm_budget_q0.05' not in CORE, 'lab/.../run.py CORE list')
nm = sum(r[0] == 'MISMATCH' for r in rows); nmatch = sum(r[0] == 'MATCH' for r in rows); nl = sum(r[0] == 'LOGGED-ONLY' for r in rows)
out = [f'# LIMITATION_CHECK — §3 Data county-boundary line\n', f'**{nmatch} MATCH, {nm} MISMATCH, {nl} LOGGED-ONLY ({len(rows)} rows).** Generated by `repro/limitation_check.py`.\n',
       '| status | claim | printed | derived | source |', '|---|---|---|---|---|'] + [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in rows]
txt = '\n'.join(out) + '\n'; print(txt)
if '--report' in sys.argv: open(sys.argv[sys.argv.index('--report') + 1], 'w').write(txt)
sys.exit(1 if nm else 0)
