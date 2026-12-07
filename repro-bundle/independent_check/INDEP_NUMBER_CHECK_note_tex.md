# INDEP_NUMBER_CHECK — lab/fatal_hotspot_vs_systemic/paper/note.tex vs regenerated `/workspace/scratch_coldstart/fatal_hotspot/analyst/bundle/out_rerun`

Analyst, independent check (no hard-coded statuses; not the bundle number_check.md). Rules R0-R9 in the script docstring.

**154/154 MATCH over checkable tokens (0 MISMATCH); 435 UNMAPPABLE; 589 numeric tokens.**

MATCH by rule: R3 triplet +label 72, R6 scalar 31, R5 arm label 22, R3 triplet 15, R5 hyper label 8, R6a approx 5, R5 delta label 1

Wilson recomputes (R7 "k of n"/"k/n" patterns found): 0 tokens matched to a recompute.

## MISMATCH (every one)

| line | printed | computed | source | rule | context |
|---:|---|---|---|---|---|
| — | none | | | | |

## UNMAPPABLE by group

| group | n |
|---|---:|
| structural (R1) | 197 |
| addendum (companion JSON not in bundle) | 146 |
| small integer / count word | 42 |
| pre-registered constant | 25 |
| posthoc text (shipped, not regenerated: post-hoc/RESULTS) | 8 |
| external, found in sources/ | 7 |
| dryrun text (pre-registered constant) | 5 |
| posthoc text (pre-registered constant) | 2 |
| machine-dependent (cpu/wall) | 2 |
| external, NOT found in sources/ (unsourced) | 1 |

## UNSOURCED tokens (every one, by line)

| line | token | scope | group | nearest pool value | context |
|---:|---|---|---|---|---|
| 83 | 197,941 | external | UNSOURCED external: not found in sources/ with unit/context (restated in the lab's own SCREEN.md) | nearest 2016 run_log.txt:1 | an where crashes have occurred historically'' . The same page reports 197,941 people killed in crashes on U.S.\ public roads in |

## SUPPLEMENTARY: addendum tokens vs companion JSON outside the bundle (`/workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json`, shipped, NOT regenerated)

Not part of X/Y above. MATCH 98, NO_SOURCE 46

| line | printed | supp status | supp source | addendum R9 note |
|---:|---|---|---|---|
| 462 | 5 | NO_SOURCE | `` | small integer |
| 463 | 1 | NO_SOURCE | `` | small integer |
| 465 | 4 | NO_SOURCE | `` | small integer |
| 475 | 1 | NO_SOURCE | `` | small integer |
| 476 | 0.1 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 481 | 1 | NO_SOURCE | `` | small integer |
| 481 | 6 | NO_SOURCE | `` | small integer |
| 481 | 2 | NO_SOURCE | `` | small integer |
| 481 | 6 | NO_SOURCE | `` | small integer |
| 483 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 484 | 6 | NO_SOURCE | `` | small integer |
| 484 | 6 | NO_SOURCE | `` | small integer |
| 484 | 7 | NO_SOURCE | `` | small integer |
| 485 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 488 | 2000 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 489 | 0.04 | NO_SOURCE | `` | pre-registered constant (REVIEW_PLAN.md, rounded) |
| 489 | 0.03 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 499 | 5 | NO_SOURCE | `` | small integer |
| 502 | 4 | NO_SOURCE | `` | small integer |
| 505 | 3 | NO_SOURCE | `` | small integer |
| 508 | 5 | NO_SOURCE | `` | small integer |
| 509 | 10 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 510 | 4 | NO_SOURCE | `` | small integer |
| 514 | 4 | NO_SOURCE | `` | small integer |
| 521 | 5 | NO_SOURCE | `` | small integer |
| 521 | 1 | NO_SOURCE | `` | small integer |
| 530 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 546 | 4 | NO_SOURCE | `` | small integer |
| 548 | 4 | NO_SOURCE | `` | small integer |
| 549 | 5 | NO_SOURCE | `` | small integer |
| 549 | 6 | NO_SOURCE | `` | small integer |
| 556 | 1 | NO_SOURCE | `` | small integer |
| 556 | 6 | NO_SOURCE | `` | small integer |
| 559 | 2 | NO_SOURCE | `` | small integer |
| 567 | 5 | NO_SOURCE | `` | small integer |
| 568 | 0.4494 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 568 | 0.4347 | NO_SOURCE | `` | shipped, not regenerated: dry-run (outputs/dryrun_log.txt, rounded) |
| 569 | 0.4765 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 569 | 0.4622 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 570 | 0.464 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 571 | 0.441 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 577 | 5 | NO_SOURCE | `` | small integer |
| 580 | 4 | NO_SOURCE | `` | small integer |
| 581 | 2 | NO_SOURCE | `` | small integer |
| 581 | 3 | NO_SOURCE | `` | small integer |
| 582 | 3,400 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |

## Caveats
- R6 bare scalars can match a coincidentally equal value; R3/R4/R5 are the strong checks (see the rule column and MUTATION_TEST.md).
- Machine fields (cpu_s, wall_s) are excluded from the regenerated pool and reported as machine-dependent against the shipped JSON.
- UNMAPPABLE is not a pass. Addendum numbers cannot be checked from this bundle at all.
