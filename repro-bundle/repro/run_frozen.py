"""Run one frozen project script UNCHANGED ON DISK, inside this bundle, with every output redirected to an out-dir.
usage: BUNDLE_OUT=DIR BUNDLE_LAB_ROOT=<bundle>/lab python repro/run_frozen.py <script under lab/> [args]

run.py, src/*.py and tests/*.py are hash-registered (CODE_HASHES.txt, itself pinned in PREREG.sha256), so they are not edited.
This runner reads the source, applies the patches below IN MEMORY (each anchor must occur exactly once, or it aborts), and runs it:
  run.py         : run_log/dryrun_log + results/dryrun_results -> $BUNDLE_OUT; the fetch step goes through this runner;
                   verify() compares DATA_HASHES.tsv with the manifest the fetch step just recomputed in $BUNDLE_OUT
  src/fetch.py   : never downloads (aborts if a data file is missing/truncated); writes the recomputed sha256 manifest to
                   $BUNDLE_OUT/MANIFEST.tsv instead of overwriting data/MANIFEST.tsv
  paper/figures/make_figures.py : reads $BUNDLE_OUT/results.json, writes $BUNDLE_OUT/figures/ (it hard-codes /workspace/lab)
  src/osm_features.py : no patch (its output path is a command-line argument)
Also '/workspace/lab' -> $BUNDLE_LAB_ROOT everywhere (relocation). Estimator code, seeds, data and decision rules are untouched."""
import os, sys
LAB = os.path.abspath(os.environ['BUNDLE_LAB_ROOT']); OUTD = os.path.abspath(os.environ['BUNDLE_OUT']); ME = os.path.abspath(__file__)
o = lambda name: repr(os.path.join(OUTD, name))
SUBS = {
 'run.py': [
   ('"outputs/dryrun_log.txt"', o('dryrun_log.txt')),
   ('"outputs/run_log.txt"', o('run_log.txt')),
   ('"outputs/dryrun_results.json"', o('dryrun_results.json')),
   ('"outputs/results.json"', o('results.json')),
   ('subprocess.run([sys.executable, "src/fetch.py"], check=True)',
    'subprocess.run([sys.executable, ' + repr(ME) + ', os.path.join(HERE, "src/fetch.py")], check=True)'),
   ('man = pd.read_csv("data/MANIFEST.tsv", sep="\\t")', 'man = pd.read_csv(' + o('MANIFEST.tsv') + ', sep="\\t")')],
 'fetch.py': [
   ('subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", p, u], check=True)',
    'raise SystemExit(f"OFFLINE BUNDLE: {p} is missing or truncated; this bundle never downloads (see README Data)")'),
   ('open("data/MANIFEST.tsv", "w")', 'open(' + o('MANIFEST.tsv') + ', "w")')],
 'make_figures.py': [
   ('with open(ROOT / "outputs/results.json") as f:', 'with open(' + o('results.json') + ') as f:'),
   ('OUT = Path(__file__).resolve().parent', 'OUT = Path(' + o('figures') + '); OUT.mkdir(parents=True, exist_ok=True)')],
}
script = os.path.abspath(sys.argv[1])
if not script.startswith(LAB + os.sep): sys.exit(f'REFUSED: {script} is not under {LAB}')
src = open(script, encoding='utf-8').read().replace('/workspace/lab', LAB)   # relocation first (inserted paths may contain it)
for old, new in SUBS.get(os.path.basename(script), []):
    if src.count(old) != 1: sys.exit(f'REFUSED: patch anchor not found exactly once in {script}: {old[:80]!r}')
    src = src.replace(old, new)
os.makedirs(OUTD, exist_ok=True)
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(script))
exec(compile(src, script, 'exec'), {'__name__': '__main__', '__file__': script})
