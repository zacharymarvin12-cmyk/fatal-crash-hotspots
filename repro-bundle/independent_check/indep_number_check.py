#!/usr/bin/env python3
"""indep_number_check.py — independent number check of the fatal_hotspot_vs_systemic note against REGENERATED outputs.

Analyst, 22 Nov 2026 (America/New_York). Adapted from the approach of c_vfc_tests_confirm/.../independent_check/indep_number_check.py
(written anew for this paper). Does not import, exec or read paper/number_check.md or tools/compare_outputs.py. Contains NO
hard-coded statuses: every MATCH / MISMATCH / UNMAPPABLE is decided by comparing a printed token with a value read from the
regenerated run (results.json, run_log.txt), a value derived from them by an explicit D-rule, or stats.wilson (lab/_lib/stats.py).

Usage: python3 indep_number_check.py --outputs <run_all --out-dir> [--bundle B] [--paper note.md|note.tex] [--report-dir D]
                                      [--stats /workspace/lab/_lib/stats.py] [--companion-json J --companion-log L]
Writes <report-dir>/indep_number_check[_<paper>].csv and INDEP_NUMBER_CHECK[_<paper>].md

RULES (per numeric token, in order)
 R0 tokenise every maximal number (thousands commas allowed) per unit (md: one line; tex: one paragraph or one table row, after a
    small de-TeX: $..$ minus -> U+2212, {,} -> ',', \\% -> %, & -> |). '−'/'-'/'+' is a sign only when not preceded by a letter or
    digit. Printed decimals d are kept.
 R1 structural exclusions -> UNMAPPABLE(structural): headings, inside `code`/\\texttt/paths, glued to a letter/':'/'^'/'_'
    (labels S1, F3, EPSG:5070, 10^-6), dotted versions (2.5.5), ISO dates, years 1900-2099 and their 'YYYY–YY' tails, day-of-month
    before a month name, 8-digit seeds, the '95' of '95% CI', Table/Figure/Section/Part/sensitivity N, '$0'.
 R2 scope by section: Introduction + Related Work -> external; Addendum -> addendum; Reproducibility -> repro; rest -> parent.
    Parent/repro tokens are checked against the regenerated pool. Addendum tokens have no source in the bundle
    (UNMAPPABLE(addendum)); they are additionally checked, as a SUPPLEMENTARY column only, against --companion-json/--companion-log.
 R3 triplets (an interval match outranks a point-only match): a point followed by '[L, H]' or '95% CI L–H' / 'L to H' with only '(', ',', '|', 'pp', '%', '95% CI' between.
    Scale 1 or 100 (pp). A delta label 'A−B' in the 40 chars before the point restricts candidates to deltas.A-B objects.
    MATCH if one object matches est, lo, hi at printed precision; if the point or the interval matches some candidate but not both,
    the non-matching part is MISMATCH (computed = that object's value); if nothing matches -> fall through to R9.
 R4 bare interval '[L, H]' -> both ends must match one object's (lo, hi).
 R5 labels: 'σ = v' -> hyper.sigma_km, 'α = v' -> hyper.alpha, 'k = v' -> hyper.nb_k; an arm label (S,H,C,R,RAND,NULL) right
    before a decimal (or at the start of a table row) restricts candidates to captures.<arm> and hyper.sel_<arm>; a delta label
    'A−B =|is' restricts to deltas.A-B.est. If the restricted set has no match -> MISMATCH (computed = nearest restricted value).
 R6 scalar: |x - v| <= 0.5*10^-d (+1e-9) against any pool value; integers (d=0) must be exact; a '%'/'pp'/'percentage point'
    suffix also allows 100x (only for d >= 1). R6a approximate: after about/roughly/≈/~/nearly, relative tolerance 5% (or the
    printed half-unit, whichever is larger).
 R7 recompute: for 'k of n' and 'k/n' (integers, k <= n), k/n, 100k/n and stats.wilson(k, n) lo/hi join the unit's pool.
 R8 integers < 10 not matched by R5/R6 in scope -> UNMAPPABLE(small integer / count word).
 R9 remaining tokens -> UNMAPPABLE with the first applicable group: external (found verbatim in sources/ or not), machine-dependent
    (CPU-s / wall: compared with the SHIPPED results.json cpu_s/wall_s), pre-registered constant (printed in PREREG/AMENDMENTS/
    REVIEW_PLAN), shipped-not-regenerated file (post-hoc / dry-run / screen / RESULTS / code), else UNSOURCED (nearest pool value).
 Pool (parent): regenerated results.json leaves (cpu_s, wall_s excluded), numbers in regenerated run_log.txt, and derived values:
    D1 test_events/2; D2 (primary S-H est − excl_interstate S-H est)/primary S-H est; D3 primary S-H est × test_events/2;
    D4 number of sensitivities; D5 keys of hyper.sel_H (σ grid).
 Review fixes (23 Nov): sources/ globbed in sorted order; external credit needs number+unit and/or a context word near the number
    in the source (bare-number hits are not credited); R6a prefers D-rules, then the closest value; volume(issue):pages is structural.
"""
import argparse, csv, glob, json, math, os, re, subprocess, sys, importlib.util
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--bundle', default=os.path.dirname(HERE))
ap.add_argument('--outputs', required=True)
ap.add_argument('--paper', default=None)
ap.add_argument('--report-dir', default=HERE)
ap.add_argument('--stats', default='/workspace/lab/_lib/stats.py')
ap.add_argument('--companion-json', default=None)
ap.add_argument('--companion-log', default=None)
ap.add_argument('--tag', default=None)
a = ap.parse_args()
PROJ = os.path.join(a.bundle, 'lab', 'fatal_hotspot_vs_systemic')
paper = a.paper or os.path.join(PROJ, 'paper', 'note.md')
tag = a.tag or os.path.basename(paper).replace('.', '_')
spec = importlib.util.spec_from_file_location('labstats', a.stats); stats = importlib.util.module_from_spec(spec); spec.loader.exec_module(stats)

# ---------------- pools ----------------
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f'{p}.{k}' if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f'{p}[{i}]')
    elif isinstance(o, bool) or o is None or isinstance(o, str): return
    else: yield p, float(o)
def objects(o, p=''):
    if isinstance(o, dict):
        if all(k in o for k in ('est', 'lo', 'hi')): yield p, o
        for k, v in o.items(): yield from objects(v, f'{p}.{k}' if p else k)
NUM = re.compile(r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?')
def nums_in(text):
    out = []
    for m in re.finditer(r'(?<![\w.])[-−+]?(?:\d+\.\d+|\d+)(?:e[-+]?\d+)?', text):
        try: out.append(float(m.group().replace('−', '-')))
        except ValueError: pass
    return out
def load_pool(results, runlog, tagp):
    R = json.load(open(results)); pool = []
    for p, v in leaves(R):
        if p in ('cpu_s', 'wall_s'): continue
        pool.append((f'{tagp}results.json:{p}', v))
    objs = [(f'{tagp}results.json:{p}', o) for p, o in objects(R)]
    if runlog and os.path.exists(runlog):
        for i, ln in enumerate(open(runlog, encoding='utf-8'), 1):
            if 'cpu_s' in ln: continue
            for v in nums_in(ln): pool.append((f'{tagp}run_log.txt:{i}', v))
    return R, pool, objs
R, POOL, OBJS = load_pool(os.path.join(a.outputs, 'results.json'), os.path.join(a.outputs, 'run_log.txt'), '')
te = None
for ln in open(os.path.join(a.outputs, 'run_log.txt'), encoding='utf-8'):
    m = re.match(r'test events .*\) (\d+)', ln)
    if m: te = int(m.group(1))
P = R['primary']['deltas']['S-H']['est']; X = R['sensitivities']['excl_interstate_FUNC_SYS1']['deltas']['S-H']['est']
POOL += [('D1 test_events/2', te / 2), ('D2 (P.S-H - offI.S-H)/P.S-H', (P - X) / P), ('D3 P.S-H*test_events/2', P * te / 2),
         ('D4 len(sensitivities)', float(len(R['sensitivities'])))]
POOL += [(f'D5 hyper.sel_H key', float(k)) for k in R['hyper']['sel_H']]
SHIPPED = json.load(open(os.path.join(PROJ, 'outputs', 'results.json')))
COMP = None
if a.companion_json:
    _, CPOOL, COBJS = load_pool(a.companion_json, a.companion_log, 'companion ')
    CR = json.load(open(a.companion_json))
    for st_ in ('GA', '4state'):  # CD1: (VG-R est)/(S-R est), the descriptive ratio the addendum prints
        dd = CR[st_]['deltas']; CPOOL.append((f'CD1 {st_} (VG-R)/(S-R)', dd['VG-R']['est'] / dd['S-R']['est']))
    COMP = (CPOOL, COBJS, CR)

def ftext(path):
    if path.endswith('.pdf'):
        try: return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout
        except Exception: return ''
    try: return open(path, encoding='utf-8', errors='replace').read()
    except Exception: return ''
SRC = {os.path.basename(f): ftext(f) for f in sorted(glob.glob(os.path.join(PROJ, 'sources', '*')))}   # sorted: deterministic credit
PREREG = {n: ftext(os.path.join(PROJ, n)) for n in ('PREREG.md', 'AMENDMENTS.md', 'REVIEW_PLAN.md')}
SHIPPED_TXT = {}
for f in sorted(glob.glob(os.path.join(PROJ, '*.md')) + glob.glob(os.path.join(PROJ, 'outputs', '*')) + glob.glob(os.path.join(PROJ, 'src', '*.py'))
                + glob.glob(os.path.join(PROJ, '*.py')) + glob.glob(os.path.join(PROJ, 'SCREEN.md'))):
    b = os.path.relpath(f, PROJ)
    if b in PREREG or b.startswith('paper') or b == 'outputs/results.json' or b == 'outputs/run_log.txt': continue
    SHIPPED_TXT[b] = ftext(f)

# ---------------- paper units ----------------
MATHMAP = {r'\sigma': 'σ', r'\alpha': 'α', r'\times': '×', r'\approx': '≈', r'\pm': '±', r'\mu': 'μ', r'\geq': '≥', r'\ge': '≥',
           r'\leq': '≤', r'\le': '≤', r'\ell': 'ℓ', r'\lceil': '⌈', r'\rceil': '⌉', r'\Delta': 'Δ', r'\to': '→', r'\ldots': '…', r'\dots': '…'}
def detex_line(s):
    s = re.sub(r'(?<!\\)%.*', '', s)
    s = s.replace('{,}', ',').replace('\\,', ' ').replace('\\%', '%').replace('\\_', '_').replace('\\&', '&').replace('~', ' ').replace('\\$', 'USD')
    s = re.sub(r'\\(?:texttt|url|path)\{([^{}]*)\}', lambda m: '`' + m.group(1) + '`', s)
    s = re.sub(r'\\href\{[^{}]*\}\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'\\(?:cite[pt]?|label|ref|eqref|includegraphics)(?:\[[^\]]*\])*\{[^{}]*\}', '', s)
    def m_(m):
        t = m.group(1).replace('-', '−')
        for k, v in sorted(MATHMAP.items(), key=lambda kv: -len(kv[0])): t = t.replace(k, v)
        return t
    s = re.sub(r'\$([^$]*)\$', m_, s)
    for k, v in sorted(MATHMAP.items(), key=lambda kv: -len(kv[0])): s = s.replace(k, v)
    s = s.replace('---', '—').replace('--', '–').replace('\\\\', ' ').replace('&', ' | ')
    for _ in range(3): s = re.sub(r'\\[a-zA-Z]+\*?(?:\[[^\]]*\])?\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'\\[a-zA-Z]+\*?', ' ', s).replace('{', '').replace('}', '')
    return s
def units_md(lines):
    sec = 'parent'; out = []; title = ''
    for i, ln in enumerate(lines, 1):
        h = ln.startswith('#')
        if ln.startswith('## '):
            t = ln[3:].lower(); title = t
            sec = ('external' if ('introduction' in t or 'related' in t) else 'addendum' if 'addendum' in t else 'repro' if 'reproducib' in t
                   else 'meta' if t.strip() in ('figures', 'references') else 'parent')
        out.append(dict(text=ln, lines=[(0, i)], sec=sec, heading=h, table=ln.lstrip().startswith('|'), title=title))
    return out
def units_tex(lines):
    sec = 'meta'; out = []; cur = None; intab = False; started = False; title = ''
    def flush():
        nonlocal cur
        if cur and cur['text'].strip(): out.append(cur)
        cur = None
    for i, raw in enumerate(lines, 1):
        if '\\begin{document}' in raw: started = True; sec = 'parent'; continue
        if not started: continue
        m = re.match(r'\s*\\section\*?\{(.*)\}', raw)
        if m:
            flush(); t = m.group(1).lower(); title = t
            sec = ('external' if ('introduction' in t or 'related' in t) else 'addendum' if 'addendum' in t else 'repro' if 'reproducib' in t else 'parent')
            out.append(dict(text=detex_line(raw), lines=[(0, i)], sec=sec, heading=True, table=False, title=title)); continue
        if '\\bibliography{' in raw: flush(); sec = 'meta'
        if '\\begin{tabular' in raw: flush(); intab = True; continue
        if '\\end{tabular' in raw: intab = False; continue
        if re.match(r'\s*\\(begin|end)\{', raw) and not re.match(r'\s*\\(begin|end)\{(quote|abstract)\}\s*\S', raw):
            if re.match(r'\s*\\(begin|end)\{(quote|abstract|table|figure)\}', raw): pass
            continue
        s = detex_line(raw)
        if intab:
            if re.fullmatch(r'\s*', s): continue
            out.append(dict(text=s, lines=[(0, i)], sec=sec, heading=False, table=True, title=title)); continue
        if not raw.strip(): flush(); continue
        if cur is None: cur = dict(text='', lines=[], sec=sec, heading=False, table=False, title=title)
        if cur['text']: cur['text'] += ' '
        cur['lines'].append((len(cur['text']), i)); cur['text'] += s
    flush(); return out
lines = open(paper, encoding='utf-8').read().split('\n')
UNITS = units_tex(lines) if paper.endswith('.tex') else units_md(lines)
def line_of(u, pos):
    ln = u['lines'][0][1]
    for off, l in u['lines']:
        if off <= pos: ln = l
    return ln

# ---------------- helpers ----------------
def close(x, v, d, scale=1.0): return abs(x * scale - v) <= 0.5 * 10 ** (-d) + 1e-9
MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'
def tokenize(t):
    toks = []
    for m in NUM.finditer(t):
        s, e = m.span(); txt = m.group(); pre = t[s - 1] if s else ' '; pre2 = t[s - 2] if s > 1 else ' '
        if s and t[s - 1] == '.' and pre2.isdigit(): continue  # tail of a dotted version, handled on the head token
        sign = 1; signed = ''
        if pre in '−-+' and not (pre2.isalnum()):
            sign = -1 if pre in '−-' else 1; signed = pre
        v = float(txt.replace(',', '')) * sign; d = len(txt.split('.')[1]) if '.' in txt else 0
        toks.append(dict(s=s - (1 if signed else 0), ns=s, e=e, txt=signed + txt, raw=txt, v=v, d=d, pre=pre, pre2=pre2))
    return toks
def structural(t, k, u):
    s, e = k['ns'], k['e']; txt = k['raw']; post = t[e:e + 1]
    if u['heading']: return 'heading'
    if t[:s].count('`') % 2 == 1: return 'code/path'
    if k['pre'].isalpha() or k['pre'] in ':^_\\/' or (k['pre'] in '−-' and k['pre2'].isalpha()): return 'label/exponent (glued)'
    if post.isalpha() and t[e:e + 2] not in ('pp',) and not re.match(r'[a-z]', post) is None and t[e:e+3] != ' km': pass
    if re.match(r'\.\d', t[e:e + 2]): return 'dotted version'
    if t[e:e + 1] == '^': return 'exponent base'
    if re.match(r'\(\d+\):\s*\d|:\s*\d+\s*[–-]\s*\d', t[e:]): return 'citation volume/pages'   # 16(4):1537, 99:262–271
    if k['pre'] == '-' and k['pre2'].isalnum(): return 'label (hyphenated id)'
    if re.search(r'\d+\s*(\(\d+\))?:\s*\d*\s*[–-]?\s*$', t[max(0, s - 12):s]) and re.match(r'\s*[–-]?\s*\d*', t[e:]) and re.search(r':\s*\d+\s*[–-]\s*$|\):\s*$|\d:\s*$', t[max(0, s - 12):s]): return 'citation volume/pages'
    if re.match(r'[A-Za-z]', post) and not t[e:].startswith(('pp', 'km', 'x', '×')): return 'label (glued suffix)'
    if re.search(r'\d{4}-\d{2}-\d{2}', t[max(0, s - 8):e + 8]) and re.fullmatch(r'\d{2,4}', txt): return 'ISO date'
    if re.fullmatch(r'(19|20)\d\d', txt) and not re.search(r'B\s*=\s*$', t[:s]): return 'year'
    if re.fullmatch(r'\d\d', txt) and re.search(r'(19|20)\d\d\s*[–-]\s*$', t[:s]): return 'year range tail'
    if re.fullmatch(r'\d{1,2}', txt) and re.match(r'\s*(' + MONTHS + ')', t[e:]): return 'day of month'
    if re.fullmatch(r'\d{8}', txt): return 'seed'
    if txt == '95' and re.match(r'\s*%\s*(CI|confidence|county|percentile|bootstrap)', t[e:]): return 'confidence level'
    if re.search(r'\b(Table|Figure|Section|Sections|Part|sensitivity|Fig\.)\s*$', t[:s]): return 'cross-reference'
    if t[max(0, s - 4):s].endswith(('$', 'USD')) and txt == '0': return 'spend statement'
    return None
DLAB = re.compile(r'\b(S|C|H|SV|VG|V|NULL)\s*[−-]\s*(H|R|S|RAND|VG)\b')
def dpaths(lab, objs):
    a_, b_ = lab
    if a_ == 'NULL' and b_ == 'RAND': return [(p, o) for p, o in objs if p.endswith('NULL_S_permuted_features.deltas.S-RAND')]
    return [(p, o) for p, o in objs if p.endswith(f'deltas.{a_}-{b_}')]
def pctlike(t, e):
    w = t[e:e + 22]
    return bool(re.match(r'\s*%', w) or re.match(r'\s*(pp|percentage point)', w))
def approx(t, s): return bool(re.search(r'(about|roughly|≈|~|nearly|approximately|around)\s*[+(]?\s*$', t[max(0, s - 16):s]))

# ---------------- main loop ----------------
rows = []
def add(u, k, status, computed, source, rule, group, supp=('', '', '')):
    rows.append([line_of(u, k['s']), k['txt'], k['v'], k['d'], status, computed, source, u['sec'], rule, group, supp[0], supp[1],
                 u['text'][max(0, k['s'] - 70):k['e'] + 50].replace('\n', ' ')])
def triplets(t, toks):
    """returns list of (i_point, i_lo, i_hi, scale_hint)"""
    res = []; ix = {k['s']: n for n, k in enumerate(toks)}
    for n in range(len(toks) - 2):
        p, lo, hi = toks[n], toks[n + 1], toks[n + 2]
        gap = t[p['e']:lo['s']]; mid = t[lo['e']:hi['s']]
        g2 = re.sub(r'95\s*%\s*CI', '', gap)
        if re.search(r'\d', re.sub(r'95\s*%\s*CI', '', gap)): continue
        if re.search(r'95\s*%\s*CI', gap) or '[' in gap:
            if not re.fullmatch(r'[\s,(|]*(pp|%|percentage points?)?[\s,(|]*(95\s*%\s*CI)?[\s(\[]*', gap): continue
            if not re.fullmatch(r'\s*(,|–|to)\s*', mid): continue
            pp = bool(re.search(r'pp|%|percentage', g2))
            res.append((n, n + 1, n + 2, pp))
    return res
def intervals(t, toks, used):
    res = []
    for n in range(len(toks) - 1):
        if n in used or n + 1 in used: continue
        lo, hi = toks[n], toks[n + 1]
        if t[lo['s'] - 1:lo['s']] == '[' and re.fullmatch(r'\s*,\s*', t[lo['e']:hi['s']]) and t[hi['e']:hi['e'] + 1] == ']': res.append((n, n + 1))
    return res
def tri_match(objs, pv, lv, hv, dp, dl, dh, scales):
    full = []; pt = []; iv = []
    for path, o in objs:
        for sc in scales:
            a1 = close(o['est'], pv, dp, sc); a2 = close(o['lo'], lv, dl, sc) and close(o['hi'], hv, dh, sc)
            if a1 and a2: full.append((path, o, sc))
            elif a1: pt.append((path, o, sc))
            elif a2: iv.append((path, o, sc))
    return full, pt, iv
def scalar(pool, v, d, pct, appr):
    hits = []
    for src, x in pool:
        if d == 0 and not appr:
            if x == v or (pct and False): hits.append((src, x, 1))
            continue
        tol = 0.5 * 10 ** (-d) + 1e-9
        for sc in ((1, 100) if pct else (1,)):
            if appr and d == 0: tol2 = max(tol, 0.05 * abs(v))
            else: tol2 = tol
            if abs(x * sc - v) <= tol2: hits.append((src, x, sc))
    if appr: hits.sort(key=lambda h: (not h[0].startswith('D'), abs(h[1] * h[2] - v)))   # R6a: derived D-rules first, then the closest value
    return hits
def fmt(x, sc): return f'{x * sc:.6g}'
STOP = {'the', 'of', 'in', 'and', 'a', 'an', 'to', 'on', 'for', 'by', 'with', 'from', 'at', 'or', 'as', 'is', 'that'}
def ext_found(k, t):
    """R9-ext: credit a source file only for number + unit (%, km, mph, people, ...) or number + a context word from the paper.
    Ranks: unit+context > unit > context. A bare number found in some file is NOT credited (stays UNSOURCED external, weak)."""
    txt = k['raw']; nums = [re.escape(txt)] + ([re.escape(txt.replace(',', ''))] if ',' in txt else [])
    tail = t[k['e']:k['e'] + 60]
    mu = re.match(r'\s*(%|km|mph|percent|people|segments|homogeneous)', tail)
    unit = mu.group(1) if mu else None
    words = [w.lower() for w in re.findall(r'[A-Za-z]{4,}', tail)[:4] if w.lower() not in STOP and w.lower() != (unit or '')]
    best = None
    for name, body in SRC.items():
        b = body.replace('−', '-').replace('\n', ' ')
        for npat in nums:
            for m in re.finditer(r'(?<![\d.,])' + npat + r'(?![\d])', b):
                after = b[m.end():m.end() + 200].lower(); win = b[max(0, m.start() - 200):m.end() + 200].lower()
                has_u = bool(unit) and re.match(r'\s*' + re.escape(unit.lower()), after) is not None
                has_c = any(w in win for w in words)
                nc = sum(w in win for w in words)
                rank = 3 if (has_u and has_c) else 2 if has_u else 1 if has_c else 0
                if rank and (best is None or (rank, nc) > best[:2]): best = (rank, nc, name)
    if not best: return None, None
    return best[2], {3: 'number+unit+context', 2: 'number+unit', 1: 'number+context'}[best[0]]
def r9(u, k, t, dry_first=False):
    v, d, txt = k['v'], k['d'], k['raw']
    def found_in(texts):
        for name, body in texts.items():
            body = body.replace('−', '-')
            if re.search(r'(?<![\d.])' + re.escape(txt) + r'(?![\d])', body): return name, 'verbatim'
            if ',' in txt and re.search(r'(?<![\d.,])' + re.escape(txt.replace(',', '')) + r'(?![\d])', body): return name, 'verbatim (no comma)'
        for name, body in texts.items():
            for w in nums_in(body.replace(',', '')):
                if d > 0 and close(abs(w), abs(v), d): return name, 'rounded'
        return None, None
    if u['sec'] == 'external':
        n, how = ext_found(k, t)
        if n: return 'external: found in sources/' + n + f' ({how})'
        nb, _ = found_in(SRC)
        n, how = found_in(SHIPPED_TXT)
        return ('UNSOURCED external: not found in sources/ with unit/context' + (f' (bare number only in {nb})' if nb else '')
                + (f' (restated in the lab\'s own {n})' if n else ''))
    ctx = t[k['e']:k['e'] + 12] + t[max(0, k['s'] - 8):k['s']]
    if re.search(r'CPU-s|wall', ctx):
        for f in ('cpu_s', 'wall_s'):
            if close(SHIPPED[f], v, d): return f'machine-dependent: = shipped results.json {f} {SHIPPED[f]:.4g} (regenerated {R[f]:.4g})'
            if COMP and close(COMP[2][f], v, d): return f'addendum machine field: = companion results.json {f} {COMP[2][f]:.4g} (outside bundle)'
    if not dry_first:
        n, how = found_in(PREREG)
        if n: return f'pre-registered constant ({n}, {how})'
    n, how = found_in(dict(sorted(SHIPPED_TXT.items(), key=lambda kv: 'dryrun' not in kv[0])) if dry_first else SHIPPED_TXT)
    if n and dry_first and 'dryrun' not in n:
        n2, how2 = found_in(PREREG)
        if n2: n, how = n2, how2
    if n in PREREG: return f'pre-registered constant ({n}, {how})'
    if n:
        kind = ('dry-run' if 'dryrun' in n else 'post-hoc/RESULTS' if n in ('RESULTS.md', 'REVIEW_RESULT.md') else
                'code constant' if n.endswith('.py') else 'screen' if 'screen' in n.lower() else 'shipped file')
        return f'shipped, not regenerated: {kind} ({n}, {how})'
    return 'UNSOURCED: no source value in bundle'

for u in UNITS:
    t = u['text']; toks = tokenize(t); done = set()
    if not toks: continue
    struct = {n: structural(t, k, u) for n, k in enumerate(toks)}
    for n, k in enumerate(toks):
        if struct[n]: add(u, k, 'UNMAPPABLE', '', '', 'R1', 'structural: ' + struct[n]); done.add(n)
    if u['sec'] == 'meta':
        for n, k in enumerate(toks):
            if n not in done: add(u, k, 'UNMAPPABLE', '', '', 'R1', 'structural: figures/references/front matter'); done.add(n)
        continue
    # R7 local recompute
    local = []; lobj = []
    for m in re.finditer(r'(\d[\d,]*)\s+(?:of(?: the)?|/)\s+(\d[\d,]*)\b', t):
        kk, nn = int(m.group(1).replace(',', '')), int(m.group(2).replace(',', ''))
        if 0 < nn and kk <= nn and not re.fullmatch(r'(19|20)\d\d', m.group(2)):
            p_, lo_, hi_ = stats.wilson(kk, nn)
            local += [(f'R7 {kk}/{nn}', kk / nn), (f'R7 wilson({kk},{nn}).lo', lo_), (f'R7 wilson({kk},{nn}).hi', hi_)]
            lobj.append((f'R7 wilson({kk},{nn})', dict(est=p_, lo=lo_, hi=hi_)))
    if u['sec'] == 'addendum':
        pool, objs = (COMP[0], COMP[1]) if COMP else ([], [])
    else:
        pool, objs = POOL + local, OBJS + lobj
    rule_rows = {}
    mode = ('posthoc' if re.search(r'post-hoc', t, re.I) and re.search(r'not in `outputs/results\.json`', t) else
            'dryrun' if re.search(r'Pre-registration peek|dry runs printed|Before registration, in-period', t) else
            'design' if re.match(r'(\d+\.\s*)?(methods|data)\b', u.get('title', '')) else '')
    # R3 triplets
    live = [n for n in range(len(toks)) if n not in done]
    for (jp, jl, jh, pp) in triplets(t, [toks[n] for n in live]):
        ip, il, ih = live[jp], live[jl], live[jh]
        if {ip, il, ih} & done: continue
        kp, kl, kh = toks[ip], toks[il], toks[ih]
        m = list(DLAB.finditer(t[max(0, kp['s'] - 40):kp['s']])); lab = (m[-1].group(1), m[-1].group(2)) if m else None
        cand = dpaths(lab, objs) if lab and dpaths(lab, objs) else objs
        scales = (100,) if pp else (1, 100)
        full, pt, iv = tri_match(cand, kp['v'], kl['v'], kh['v'], kp['d'], kl['d'], kh['d'], scales)
        res = None
        if full:
            path, o, sc = full[0]; res = {ip: ('MATCH', fmt(o['est'], sc), path + '.est'), il: ('MATCH', fmt(o['lo'], sc), path + '.lo'), ih: ('MATCH', fmt(o['hi'], sc), path + '.hi')}
            rr = 'R3 triplet' + (' +label' if lab else '')
        elif pt or iv:
            path, o, sc = (iv or pt)[0]   # an interval match (2 values) outranks a point-only match
            res = {}
            for i_, f in ((ip, 'est'), (il, 'lo'), (ih, 'hi')):
                ok = close(o[f], toks[i_]['v'], toks[i_]['d'], sc); res[i_] = ('MATCH' if ok else 'MISMATCH', fmt(o[f], sc), path + '.' + f)
            rr = 'R3b partial triplet' + (' +label' if lab else '')
        if res is None: continue
        for i_, (st, comp, src) in res.items():
            supp = ('', '', '')
            if u['sec'] == 'addendum': supp = (st, src); st = None
            rule_rows[i_] = (st, comp, src, rr, supp)
        done |= {ip, il, ih}
    # R4 bare intervals
    for (il, ih) in intervals(t, toks, done):
        kl, kh = toks[il], toks[ih]; hit = None
        for path, o in objs:
            for sc in (1, 100):
                if close(o['lo'], kl['v'], kl['d'], sc) and close(o['hi'], kh['v'], kh['d'], sc): hit = (path, o, sc); break
            if hit: break
        if hit:
            path, o, sc = hit
            for i_, f in ((il, 'lo'), (ih, 'hi')):
                st = 'MATCH'; supp = ('', '', '')
                if u['sec'] == 'addendum': supp = (st, path + '.' + f); st = None
                rule_rows[i_] = (st, fmt(o[f], sc), path + '.' + f, 'R4 interval', supp)
            done |= {il, ih}
    # R5 / R6 scalars
    for n, k in enumerate(toks):
        if n in done: continue
        pre = t[max(0, k['s'] - 22):k['s']]; appr = approx(t, k['s']); pct = pctlike(t, k['e']) and (k['d'] >= 1 or appr)
        restricted = None; rr = 'R6 scalar'
        mh = re.search(r'(σ|α|\bk)\s*=\s*$', pre)
        if mh:
            restricted = [(src, x) for src, x in pool if src.endswith({'σ': 'hyper.sigma_km', 'α': 'hyper.alpha', 'k': 'hyper.nb_k'}[mh.group(1).strip()])
                          or (mh.group(1) == 'σ' and src.startswith('D5'))]; rr = 'R5 hyper label'
        else:
            md_ = [] if re.search(r'\)\s*/\s*\(', pre) else list(DLAB.finditer(pre)); ma = re.search(r'\b(S|H|C|R|RAND|NULL|VG|SV|V|CLS)\b(?:\s+captures?(?:\s+is)?|\s+at|\s*\(|\s+\w+\s+\w+\s+(?:is|at))?\s*$', pre)
            if md_ and re.search(r'(=|is|at [^,;]*is)\s*[(+]?\s*$', pre[md_[-1].end():] + ' '):
                lab = (md_[-1].group(1), md_[-1].group(2)); rp = [p for p, _ in dpaths(lab, objs)]
                restricted = [(src, x) for src, x in pool if any(src == p + '.est' for p in rp)]; rr = 'R5 delta label'
            elif u['table'] and not t.lstrip(' |').startswith(('Arm', 'Contrast')):
                arm = re.match(r'\s*\|?\s*(S|H|C|R|RAND|NULL|VG|SV|V|CLS)\b', t)
                if arm and k['d'] >= 3: ma = arm
            if restricted is None and ma and k['d'] >= 3:
                arm = ma.group(1)
                if arm == 'NULL': keys = ('NULL_S_permuted_features.captures.S',)
                else: keys = (f'captures.{arm}',)
                restricted = [(src, x) for src, x in pool if src.endswith(keys) or (arm in 'SH' and f'hyper.sel_{arm}.' in src) or f'alpha_selection.{arm}.' in src
                              or (u['sec'] == 'addendum' and src.endswith(f'.{arm}'))]
                if re.search(r'selection', t[max(0, k['s'] - 90):k['s']]):   # 'selection step/capture' -> only the selection grids
                    restricted = [(src, x) for src, x in restricted if 'sel_' in src or 'alpha_selection' in src] or restricted
                rr = 'R5 arm label'
        if restricted is not None and restricted:
            hits = scalar(restricted, k['v'], k['d'], pct, appr)
            if hits: st, comp, src = 'MATCH', fmt(hits[0][1], hits[0][2]), hits[0][0]
            elif mode in ('posthoc', 'dryrun'): continue   # labelled value from another split/post-hoc run -> R9, not MISMATCH
            else:
                src, x = min(restricted, key=lambda sx: min(abs(sx[1] - k['v']), abs(100 * sx[1] - k['v'])))
                sc = 100 if abs(100 * x - k['v']) < abs(x - k['v']) else 1
                st, comp = 'MISMATCH', fmt(x, sc)
            supp = ('', '', '')
            if u['sec'] == 'addendum': supp = (st, src); st = None
            rule_rows[n] = (st, comp, src, rr + (' approx' if appr else ''), supp); done.add(n); continue
        if k['d'] == 0 and abs(k['v']) < 10 and not appr:
            continue  # R8 handled below (small ints are too ambiguous)
        if mode in ('posthoc', 'dryrun') and not pct and k['d'] > 0: continue      # R2b: no bare-scalar credit in post-hoc/dry-run text
        if re.search(r'\b(q|m|B)\s*=\s*$', pre) or re.match(r'\s*(km|mph)\b', t[k['e']:]): continue  # R2c design constants -> R9
        if mode == 'design' and (k['d'] > 0 or abs(k['v']) < 100) and r9(u, k, t).startswith('pre-registered'): continue  # R2c Methods/Data: PREREG lookup first
        hits = scalar(pool, k['v'], k['d'], pct, appr)
        if hits:
            st = 'MATCH'; supp = ('', '', '')
            if u['sec'] == 'addendum': supp = (st, hits[0][0]); st = None
            rule_rows[n] = (st, fmt(hits[0][1], hits[0][2]), hits[0][0], 'R6a approx' if appr else 'R6 scalar', supp); done.add(n)
    for n, k in enumerate(toks):
        if n in rule_rows:
            st, comp, src, rr, supp = rule_rows[n]
            if st is None:
                add(u, k, 'UNMAPPABLE', '', '', rr, 'addendum: companion results.json not in bundle', (supp[0], supp[1], ''))
            else: add(u, k, st, comp, src, rr, '')
            continue
        if n in done: continue
        supp = ('', '', '')
        if u['sec'] == 'addendum':
            if COMP: supp = ('NO_SOURCE', '', '')
            if not (k['d'] == 0 and abs(k['v']) < 10):
                g = r9(u, k, t)
                add(u, k, 'UNMAPPABLE', '', '', 'R2', 'addendum: companion results.json not in bundle', supp) if not g.startswith('UNSOURCED') or True else None
                rows[-1][9] = 'addendum: companion results.json not in bundle' ; rows[-1].append(g); continue
            add(u, k, 'UNMAPPABLE', '', '', 'R8', 'addendum: companion results.json not in bundle', supp); rows[-1].append('small integer'); continue
        if k['d'] == 0 and abs(k['v']) < 10:
            add(u, k, 'UNMAPPABLE', '', '', 'R8', 'small integer / count word'); continue
        g = r9(u, k, t, dry_first=(mode == 'dryrun'))
        if mode in ('posthoc', 'dryrun') and not g.startswith('UNSOURCED'): g = f'{mode} text: ' + g
        if g.startswith('UNSOURCED'):
            near = min(pool, key=lambda sx: min(abs(sx[1] - k['v']), abs(100 * sx[1] - k['v'])), default=('', 0))
            add(u, k, 'UNMAPPABLE', f'nearest {near[1]:.6g}', near[0], 'R9', g)
        else: add(u, k, 'UNMAPPABLE', '', '', 'R9', g)

# ---------------- report ----------------
os.makedirs(a.report_dir, exist_ok=True)
cp = os.path.join(a.report_dir, f'indep_number_check_{tag}.csv'); mp = os.path.join(a.report_dir, f'INDEP_NUMBER_CHECK_{tag}.md')
hdr = ['line', 'token', 'value', 'decimals', 'status', 'computed', 'source', 'scope', 'rule', 'group', 'supp_status', 'supp_source', 'context', 'note']
with open(cp, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(hdr)
    for r in rows: w.writerow(r + [''] * (len(hdr) - len(r)))
c = Counter(r[4] for r in rows); Xm, M = c['MATCH'], c['MISMATCH']; Y = Xm + M
def grp(r):
    g = r[9]
    if g.startswith('structural'): return 'structural (R1)'
    if g.startswith('addendum'): return 'addendum (companion JSON not in bundle)'
    if g.startswith('external: found'): return 'external, found in sources/'
    if g.startswith('UNSOURCED external'): return 'external, NOT found in sources/ (unsourced)'
    if g.startswith('machine'): return 'machine-dependent (cpu/wall)'
    if g.startswith('addendum machine'): return 'addendum (companion JSON not in bundle)'
    if g.startswith('pre-registered'): return 'pre-registered constant'
    if g.startswith(('posthoc', 'dryrun')): return g.split(':')[0] + ' (' + grp([None]*9 + [g.split(': ', 1)[1]]) + ')'
    if g.startswith('shipped'): return 'shipped, not regenerated: ' + g.split(': ')[1].split(' (')[0]
    if g.startswith('UNSOURCED'): return 'UNSOURCED (no value anywhere in bundle)'
    return g
ug = Counter(grp(r) for r in rows if r[4] == 'UNMAPPABLE')
sc_ = Counter(r[10] for r in rows if r[10])
L = [f'# INDEP_NUMBER_CHECK — {os.path.relpath(paper, a.bundle)} vs regenerated `{a.outputs}`', '',
     'Analyst, independent check (no hard-coded statuses; not the bundle number_check.md). Rules R0-R9 in the script docstring.', '',
     f'**{Xm}/{Y} MATCH over checkable tokens ({M} MISMATCH); {c["UNMAPPABLE"]} UNMAPPABLE; {len(rows)} numeric tokens.**', '',
     'MATCH by rule: ' + ', '.join(f'{k} {v}' for k, v in Counter(r[8] for r in rows if r[4] == 'MATCH').most_common()), '',
     f'Wilson recomputes (R7 "k of n"/"k/n" patterns found): {sum(1 for r in rows if str(r[6]).startswith("R7"))} tokens matched to a recompute.', '',
     '## MISMATCH (every one)', '', '| line | printed | computed | source | rule | context |', '|---:|---|---|---|---|---|']
L += [f'| {r[0]} | {r[1]} | {r[5]} | `{r[6]}` | {r[8]} | {r[12][:150].replace("|", "/")} |' for r in rows if r[4] == 'MISMATCH'] or ['| — | none | | | | |']
L += ['', '## UNMAPPABLE by group', '', '| group | n |', '|---|---:|'] + [f'| {k} | {v} |' for k, v in ug.most_common()]
L += ['', '## UNSOURCED tokens (every one, by line)', '', '| line | token | scope | group | nearest pool value | context |', '|---:|---|---|---|---|---|']
L += [f'| {r[0]} | {r[1]} | {r[7]} | {r[9]} | {r[5]} {r[6]} | {r[12][:130].replace("|", "/")} |' for r in rows if r[4] == 'UNMAPPABLE' and 'UNSOURCED' in r[9]] or ['| — | none | | | | |']
if COMP:
    L += ['', f'## SUPPLEMENTARY: addendum tokens vs companion JSON outside the bundle (`{a.companion_json}`, shipped, NOT regenerated)', '',
          'Not part of X/Y above. ' + ', '.join(f'{k} {v}' for k, v in sc_.most_common()), '',
          '| line | printed | supp status | supp source | addendum R9 note |', '|---:|---|---|---|---|']
    L += [f'| {r[0]} | {r[1]} | {r[10]} | `{r[11]}` | {r[13] if len(r) > 13 else ""} |' for r in rows if r[10] in ('MISMATCH', 'NO_SOURCE')]
L += ['', '## Caveats', '- R6 bare scalars can match a coincidentally equal value; R3/R4/R5 are the strong checks (see the rule column and MUTATION_TEST.md).',
      '- Machine fields (cpu_s, wall_s) are excluded from the regenerated pool and reported as machine-dependent against the shipped JSON.',
      '- UNMAPPABLE is not a pass. Addendum numbers cannot be checked from this bundle at all.']
open(mp, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f'indep[{tag}]: {Xm}/{Y} MATCH over checkable ({M} MISMATCH), {c["UNMAPPABLE"]} UNMAPPABLE, {len(rows)} tokens; supp {dict(sc_)} -> {cp}')
