"""Positive control for indep_number_check.py (fatal_hotspot note): perturb every printed decimal (d >= 2) that the checker MATCHed
in parent/repro scope (last digit +/-2 or +/-3, seed 20261122), re-run the checker on the mutated paper, and count how many
mutations it flags (MISMATCH or UNMAPPABLE) or wrongly still MATCHes.
Usage: python3 mutation_test.py <checker> <bundle> <outputs> <paper> <workdir> [N]"""
import csv, random, subprocess, sys, os, collections
ck, bundle, outputs, paper, work = sys.argv[1:6]; N = int(sys.argv[6]) if len(sys.argv) > 6 else 10**6
tag = os.path.basename(paper).replace('.', '_'); os.makedirs(work, exist_ok=True)
subprocess.run([sys.executable, ck, '--bundle', bundle, '--outputs', outputs, '--paper', paper, '--report-dir', os.path.join(work, 'base')], check=True)
rows = list(csv.DictReader(open(os.path.join(work, 'base', f'indep_number_check_{tag}.csv'), encoding='utf-8')))
cand = [r for r in rows if r['status'] == 'MATCH' and int(r['decimals']) >= 2]
rng = random.Random(20261122); pick = rng.sample(cand, min(N, len(cand)))
orig_lines = open(paper, encoding='utf-8').read().split('\n'); skipped = 0
byline = collections.defaultdict(list)
for r in pick:
    t = r['token'].lstrip('+−-')
    if orig_lines[int(r['line']) - 1].count(t) != 1: skipped += 1; continue      # token must be unique on its line
    byline[int(r['line'])].append(r)
rounds = max((len(v) for v in byline.values()), default=0)
c = collections.Counter(); by = collections.defaultdict(collections.Counter); missed = []; n = 0
ext = os.path.splitext(paper)[1]
for rd in range(rounds):                                   # round rd mutates the rd-th candidate of every line: one mutation per line per run
    lines = list(orig_lines); muts = {}
    for ln1, rs in byline.items():
        if rd >= len(rs): continue
        r = rs[rd]; t = r['token'].lstrip('+−-'); k = int(t[-1]); nk = (k + rng.choice([2, 3, -2, -3])) % 10
        nt = t[:-1] + str(nk); lines[ln1 - 1] = lines[ln1 - 1].replace(t, nt); muts[(ln1, nt)] = (t, r['rule'].split(' (')[0])
    mp = os.path.join(work, f'paper_mutated_r{rd}' + ext); open(mp, 'w', encoding='utf-8').write('\n'.join(lines))
    od = os.path.join(work, f'mut_r{rd}')
    subprocess.run([sys.executable, ck, '--bundle', bundle, '--outputs', outputs, '--paper', mp, '--report-dir', od, '--tag', tag], check=True, capture_output=True)
    res = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(od, f'indep_number_check_{tag}.csv'), encoding='utf-8')): res[(int(r['line']), r['token'].lstrip('+−-'))].append(r)
    for (ln, nt), (orig, rule) in sorted(muts.items()):
        rs = res.get((ln, nt)); st = rs[0]['status'] if rs else 'NOT_FOUND'; c[st] += 1; by[rule][st] += 1; n += 1
        if st == 'MATCH': missed.append((ln, orig, nt, rs[0]['source'], rs[0]['rule']))
flag = c['MISMATCH'] + c['UNMAPPABLE']
L = [f'# MUTATION_TEST ({os.path.basename(paper)}) — positive control for indep_number_check.py', '',
     f'{n} printed decimals (d >= 2) that the checker MATCHed were perturbed (last digit +/-2 or +/-3; seed 20261122; one mutation per line per run, {rounds} runs; {skipped} candidates skipped as non-unique on their line).',
     f'**Flagged {flag}/{n} ({100*flag/max(n,1):.0f}%): {c["MISMATCH"]} MISMATCH + {c["UNMAPPABLE"]} UNMAPPABLE; still MATCH (missed) {c["MATCH"]}; not found {c["NOT_FOUND"]}.**', '',
     '| original rule | MISMATCH | UNMAPPABLE | MATCH (missed) |', '|---|---:|---:|---:|']
L += [f'| {k} | {v["MISMATCH"]} | {v["UNMAPPABLE"]} | {v["MATCH"]} |' for k, v in sorted(by.items())]
L += ['', '## Missed (mutated value still matched some other value)', '', '| line | original | mutated | matched source | rule |', '|---:|---|---|---|---|']
L += [f'| {a} | {b} | {c_} | `{d}` | {e} |' for a, b, c_, d, e in missed] or ['| — | none | | | |']
open(os.path.join(work, f'MUTATION_TEST_{tag}.md'), 'w').write('\n'.join(L) + '\n')
print(f'mutations {n}: flagged {flag} ({100*flag/max(n,1):.0f}%) {dict(c)}'); [print('  ', k, dict(v)) for k, v in sorted(by.items())]
