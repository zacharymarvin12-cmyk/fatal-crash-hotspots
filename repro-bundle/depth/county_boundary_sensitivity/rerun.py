"""Depth sensitivity (NEW code; frozen files untouched): run the registered fatal_hotspot analysis (run.py --run) UNCHANGED ON DISK,
executed from memory with these edits only (each anchor must match exactly once):
  1. run log -> OUT/run_log.txt and results -> OUT/results.json (the frozen outputs/ are never written);
  2. the `subprocess.run(... src/fetch.py ...)` line is skipped (fetch.py rewrites data/MANIFEST.tsv; all inputs are present and
     run.py's own verify() still checks every code and data hash against PREREG);
  3. --boundary tiger: right after `import pipeline as P`, pipeline.county_of_cells is wrapped so its default shapefile is the
     TIGER/Line 2022 county file. Nothing else changes (same cells, FARS, seeds, B, hyperparameter grid, decision rule).
usage: OMP_NUM_THREADS=1 nice -n 19 <project>/.venv/bin/python rerun.py --boundary cb500k|tiger --out DIR"""
import argparse, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, '..', '..'))
TIGER = os.path.join(HERE, 'data', 'tl_2022_us_county.zip')
ap = argparse.ArgumentParser(); ap.add_argument('--boundary', choices=['cb500k', 'tiger'], required=True); ap.add_argument('--out', required=True)
a = ap.parse_args(); OUT = os.path.abspath(a.out); os.makedirs(OUT, exist_ok=True)
src = open(os.path.join(PROJ, 'run.py')).read()
patches = [
    ('LOG = open("outputs/dryrun_log.txt" if "--dryrun" in sys.argv else "outputs/run_log.txt", "w")', 'LOG = open(%r, "w")' % os.path.join(OUT, 'run_log.txt')),
    ('subprocess.run([sys.executable, "src/fetch.py"], check=True)', 'pass  # depth rerun: fetch.py skipped (it rewrites data/MANIFEST.tsv); verify() checks hashes'),
    ('json.dump(R, open("outputs/dryrun_results.json" if DRY else "outputs/results.json", "w"), indent=1, default=float)',
     'json.dump(R, open(%r, "w"), indent=1, default=float)' % os.path.join(OUT, 'results.json')),
]
if a.boundary == 'tiger':
    patches.append(('import pipeline as P, decide as D\n',
                    'import pipeline as P, decide as D\n_cc = P.county_of_cells\nP.county_of_cells = lambda cells, shp=%r: _cc(cells, shp)  # depth: TIGER boundary swap\n' % TIGER))
for x, y in patches:
    n = src.count(x)
    if n != 1: sys.exit(f'patch anchor matched {n} times in run.py: {x}')
    src = src.replace(x, y)
sys.argv = [os.path.join(PROJ, 'run.py'), '--run']
sys.dont_write_bytecode = True
g = {'__name__': '__main__', '__file__': os.path.join(PROJ, 'run.py')}
exec(compile(src, os.path.join(PROJ, 'run.py'), 'exec'), g)
print('BOUNDARY', a.boundary, 'pipeline.county_of_cells default shp:', g['P'].county_of_cells.__defaults__)
