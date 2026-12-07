# MUTATION_TEST (note.tex) — positive control for indep_number_check.py

109 printed decimals (d >= 2) that the checker MATCHed were perturbed (last digit +/-2 or +/-3; seed 20261122; one mutation per line per run, 4 runs; 1 candidates skipped as non-unique on their line).
**Flagged 105/109 (96%): 91 MISMATCH + 14 UNMAPPABLE; still MATCH (missed) 4; not found 0.**

| original rule | MISMATCH | UNMAPPABLE | MATCH (missed) |
|---|---:|---:|---:|
| R3 triplet | 7 | 2 | 0 |
| R3 triplet +label | 64 | 2 | 0 |
| R5 arm label | 17 | 4 | 1 |
| R5 delta label | 1 | 0 | 0 |
| R5 hyper label | 2 | 0 | 0 |
| R6 scalar | 0 | 6 | 2 |
| R6a approx | 0 | 0 | 1 |

## Missed (mutated value still matched some other value)

| line | original | mutated | matched source | rule |
|---:|---|---|---|---|
| 230 | 0.353 | 0.351 | `results.json:sensitivities.excl_interstate_FUNC_SYS1.captures.H` | R6 scalar |
| 388 | 0.41 | 0.44 | `results.json:hyper.sel_S.0.01` | R6a approx |
| 388 | 0.0412 | 0.0415 | `results.json:primary.deltas.S-R.lo` | R6 scalar |
| 407 | 0.0453 | 0.0455 | `results.json:sensitivities.excl_repeat_coords.captures.RAND` | R5 arm label |
