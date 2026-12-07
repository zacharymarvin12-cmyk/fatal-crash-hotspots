"""Small check that the ORIGINAL county assignment reproduces with the frozen pipeline + cb_2022 500k file, and that the
cb500k rerun reproduced the frozen results.json (run ./run_sensitivity.sh first for the second test)."""
import json, os, sys
import pandas as pd
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PROJ = os.path.abspath(os.path.join(H, '..', '..'))

def test_cb500k_assignment_matches_frozen_universe():
    """Universe size and county count logged by the registered run (outputs/run_log.txt) are reproduced."""
    sys.dont_write_bytecode = True; cwd = os.getcwd(); os.chdir(PROJ); sys.path.insert(0, os.path.join(PROJ, 'src'))
    try:
        import pipeline as P
        u = P.universe(pd.read_pickle('data/cells_osm230101.pkl'))
        line = [l for l in open('outputs/run_log.txt') if l.startswith('universe cells')][0].split()
        assert len(u) == int(line[2]) and u.county.nunique() == int(line[4])
    finally: os.chdir(cwd)

def test_cb500k_rerun_identical_to_frozen_results():
    c = json.load(open(os.path.join(H, 'outputs', 'compare', 'compare.json')))
    assert c['reproduction']['identical'] and c['reproduction']['non_machine_diffs'] == []
