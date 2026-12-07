# MUTATION_TEST (note.md) — positive control for indep_number_check.py

79 printed decimals (d >= 2) that the checker MATCHed were perturbed (last digit +/-2 or +/-3; seed 20261122; one mutation per line per run, 17 runs; 3 candidates skipped as non-unique on their line).
**Flagged 78/79 (99%): 67 MISMATCH + 11 UNMAPPABLE; still MATCH (missed) 1; not found 0.**

| original rule | MISMATCH | UNMAPPABLE | MATCH (missed) |
|---|---:|---:|---:|
| R3 triplet | 9 | 0 | 0 |
| R3 triplet +label | 44 | 0 | 0 |
| R5 arm label | 12 | 4 | 0 |
| R5 delta label | 1 | 0 | 0 |
| R5 hyper label | 1 | 0 | 0 |
| R6 scalar | 0 | 7 | 0 |
| R6a approx | 0 | 0 | 1 |

## Missed (mutated value still matched some other value)

| line | original | mutated | matched source | rule |
|---:|---|---|---|---|
| 63 | 0.41 | 0.44 | `results.json:hyper.sel_S.0.01` | R6a approx |
