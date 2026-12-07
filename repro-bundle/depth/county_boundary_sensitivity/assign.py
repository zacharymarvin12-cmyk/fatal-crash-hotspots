"""Depth sensitivity (NEW code): county assignment of the candidate cells (km_total >= 0.1, the registered universe filter) under
the cb_2022 500k file (registered) and the TIGER/Line 2022 file, with the frozen pipeline.county_of_cells; and the FARS 2023-2024
fatal crashes (test window) that fall in cells whose county changes. Writes OUT/assignment.json and OUT/changed_cells.csv."""
import json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
sys.dont_write_bytecode = True; os.chdir(PROJ); sys.path.insert(0, 'src')
import pipeline as P
feat = pd.read_pickle('data/cells_osm230101.pkl'); cand = feat[feat.km_total >= 0.1].reset_index(drop=True)
cb = P.county_of_cells(cand); tg = P.county_of_cells(cand, os.path.join(HERE, 'data', 'tl_2022_us_county.zip'))
c = cand[['cx', 'cy']].copy(); c['county_cb'] = cb; c['county_tiger'] = tg
both = c.county_cb.notna() & c.county_tiger.notna()
c['status'] = np.select([both & (c.county_cb == c.county_tiger), both, c.county_cb.notna(), c.county_tiger.notna()],
                        ['same', 'county_changed', 'dropped_by_tiger', 'added_by_tiger'], 'outside_both')
cr, _ = P.load_fars([2023, 2024]); k = cr.groupby(['cx', 'cy']).size().rename('fars_2023_24').reset_index()
c = c.merge(k, on=['cx', 'cy'], how='left').fillna({'fars_2023_24': 0})
c['state'] = c.county_cb.fillna(c.county_tiger).str[:2].map(P.STATE_FIPS)   # cb state if assigned there, else TIGER state
uni_cb = c.county_cb.notna(); uni_tg = c.county_tiger.notna()
res = {'candidate_cells_km_total_ge_0.1': int(len(c)), 'universe_cells_cb500k': int(uni_cb.sum()), 'universe_cells_tiger': int(uni_tg.sum()),
       'cells': {s: int((c.status == s).sum()) for s in ['same', 'county_changed', 'dropped_by_tiger', 'added_by_tiger', 'outside_both']},
       'fars_2023_24_in_universe_cb500k': int(c.fars_2023_24[uni_cb].sum()), 'fars_2023_24_in_universe_tiger': int(c.fars_2023_24[uni_tg].sum()),
       'fars_2023_24': {s: int(c.fars_2023_24[c.status == s].sum()) for s in ['same', 'county_changed', 'dropped_by_tiger', 'added_by_tiger']},
       'state_changed_cells': int(((c.status == 'county_changed') & (c.county_cb.str[:2] != c.county_tiger.str[:2])).sum())}
res['share_cells_county_changed_of_cb_universe'] = res['cells']['county_changed'] / res['universe_cells_cb500k']
res['share_fars_county_changed_of_cb_universe'] = res['fars_2023_24']['county_changed'] / res['fars_2023_24_in_universe_cb500k']
res['share_cells_any_change_of_cb_universe'] = (res['cells']['county_changed'] + res['cells']['dropped_by_tiger'] + res['cells']['added_by_tiger']) / res['universe_cells_cb500k']
res['share_fars_any_change_of_cb_universe'] = (res['fars_2023_24']['county_changed'] + res['fars_2023_24']['dropped_by_tiger'] + res['fars_2023_24']['added_by_tiger']) / res['fars_2023_24_in_universe_cb500k']
by = {}
for s_, g in c[c.status != 'outside_both'].groupby('state'):
    by[s_] = {'cells_cb_universe': int(g.county_cb.notna().sum()), **{f'cells_{t}': int((g.status == t).sum()) for t in ['county_changed', 'dropped_by_tiger', 'added_by_tiger']},
              'fars_cb_universe': int(g.fars_2023_24[g.county_cb.notna()].sum()), **{f'fars_{t}': int(g.fars_2023_24[g.status == t].sum()) for t in ['county_changed', 'dropped_by_tiger', 'added_by_tiger']}}
res['by_state'] = by
c[c.status != 'same'].to_csv(os.path.join(OUT, 'changed_cells.csv'), index=False)
json.dump(res, open(os.path.join(OUT, 'assignment.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
