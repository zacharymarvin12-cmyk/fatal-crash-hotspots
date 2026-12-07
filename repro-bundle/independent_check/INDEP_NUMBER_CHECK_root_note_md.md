# INDEP_NUMBER_CHECK — note.md vs regenerated `/workspace/scratch_coldstart/fatal_hotspot/analyst/bundle/out_rerun`

Analyst, independent check (no hard-coded statuses; not the bundle number_check.md). Rules R0-R9 in the script docstring.

**121/121 MATCH over checkable tokens (0 MISMATCH); 453 UNMAPPABLE; 574 numeric tokens.**

MATCH by rule: R3 triplet +label 51, R6 scalar 28, R5 arm label 16, R3 triplet 15, R5 hyper label 5, R6a approx 5, R5 delta label 1

Wilson recomputes (R7 "k of n"/"k/n" patterns found): 0 tokens matched to a recompute.

## MISMATCH (every one)

| line | printed | computed | source | rule | context |
|---:|---|---|---|---|---|
| — | none | | | | |

## UNMAPPABLE by group

| group | n |
|---|---:|
| structural (R1) | 222 |
| addendum (companion JSON not in bundle) | 146 |
| small integer / count word | 39 |
| pre-registered constant | 21 |
| posthoc text (shipped, not regenerated: post-hoc/RESULTS) | 8 |
| external, found in sources/ | 7 |
| dryrun text (pre-registered constant) | 5 |
| posthoc text (pre-registered constant) | 2 |
| machine-dependent (cpu/wall) | 2 |
| external, NOT found in sources/ (unsourced) | 1 |

## UNSOURCED tokens (every one, by line)

| line | token | scope | group | nearest pool value | context |
|---:|---|---|---|---|---|
| 17 | 197,941 | external | UNSOURCED external: not found in sources/ with unit/context (restated in the lab's own SCREEN.md) | nearest 2016 run_log.txt:1 | pproach?”, page last updated 18 February 2026). The same page reports 197,941 people killed in crashes on U.S. public roads in  |

## SUPPLEMENTARY: addendum tokens vs companion JSON outside the bundle (`provenance/vmt_results.json`, shipped, NOT regenerated)

Not part of X/Y above. MATCH 90, NO_SOURCE 54

| line | printed | supp status | supp source | addendum R9 note |
|---:|---|---|---|---|
| 84 | 5 | NO_SOURCE | `` | small integer |
| 84 | 1 | NO_SOURCE | `` | small integer |
| 84 | 4 | NO_SOURCE | `` | small integer |
| 86 | 120,803 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 86 | 1 | NO_SOURCE | `` | small integer |
| 86 | 0.1 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 86 | 159 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 86 | 2,796 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 86 | 352,387 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 86 | 7,321 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 86 | 1 | NO_SOURCE | `` | small integer |
| 86 | 6 | NO_SOURCE | `` | small integer |
| 86 | 2 | NO_SOURCE | `` | small integer |
| 86 | 6 | NO_SOURCE | `` | small integer |
| 86 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 86 | 6 | NO_SOURCE | `` | small integer |
| 86 | 6 | NO_SOURCE | `` | small integer |
| 86 | 7 | NO_SOURCE | `` | small integer |
| 86 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 86 | 2000 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 86 | 0.04 | NO_SOURCE | `` | pre-registered constant (REVIEW_PLAN.md, rounded) |
| 86 | 0.03 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 88 | 5 | NO_SOURCE | `` | small integer |
| 88 | 4 | NO_SOURCE | `` | small integer |
| 88 | 3 | NO_SOURCE | `` | small integer |
| 88 | 5 | NO_SOURCE | `` | small integer |
| 88 | 10 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 88 | 4 | NO_SOURCE | `` | small integer |
| 88 | 4 | NO_SOURCE | `` | small integer |
| 90 | 5 | NO_SOURCE | `` | small integer |
| 90 | 1 | NO_SOURCE | `` | small integer |
| 92 | 2,796 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 92 | 7,321 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 94 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 103 | 4 | NO_SOURCE | `` | small integer |
| 103 | 4 | NO_SOURCE | `` | small integer |
| 103 | 5 | NO_SOURCE | `` | small integer |
| 103 | 6 | NO_SOURCE | `` | small integer |
| 105 | 1 | NO_SOURCE | `` | small integer |
| 105 | 6 | NO_SOURCE | `` | small integer |
| 105 | 2 | NO_SOURCE | `` | small integer |
| 107 | 5 | NO_SOURCE | `` | small integer |
| 107 | 0.4494 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 107 | 0.4347 | NO_SOURCE | `` | shipped, not regenerated: dry-run (outputs/dryrun_log.txt, rounded) |
| 107 | 0.4765 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 107 | 0.4622 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 107 | 0.464 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 107 | 0.441 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 109 | 5 | NO_SOURCE | `` | small integer |
| 109 | 4 | NO_SOURCE | `` | small integer |
| 109 | 2 | NO_SOURCE | `` | small integer |
| 109 | 3 | NO_SOURCE | `` | small integer |
| 109 | 2,796 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 109 | 3,400 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |

## Caveats
- R6 bare scalars can match a coincidentally equal value; R3/R4/R5 are the strong checks (see the rule column and MUTATION_TEST.md).
- Machine fields (cpu_s, wall_s) are excluded from the regenerated pool and reported as machine-dependent against the shipped JSON.
- UNMAPPABLE is not a pass. Addendum numbers cannot be checked from this bundle at all.
