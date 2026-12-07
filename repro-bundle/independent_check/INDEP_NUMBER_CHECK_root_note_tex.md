# INDEP_NUMBER_CHECK — note.tex vs regenerated `/workspace/scratch_coldstart/fatal_hotspot/analyst/bundle/out_rerun`

Analyst, independent check (no hard-coded statuses; not the bundle number_check.md). Rules R0-R9 in the script docstring.

**154/154 MATCH over checkable tokens (0 MISMATCH); 440 UNMAPPABLE; 594 numeric tokens.**

MATCH by rule: R3 triplet +label 72, R6 scalar 31, R5 arm label 22, R3 triplet 15, R5 hyper label 8, R6a approx 5, R5 delta label 1

Wilson recomputes (R7 "k of n"/"k/n" patterns found): 0 tokens matched to a recompute.

## MISMATCH (every one)

| line | printed | computed | source | rule | context |
|---:|---|---|---|---|---|
| — | none | | | | |

## UNMAPPABLE by group

| group | n |
|---|---:|
| structural (R1) | 202 |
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

## SUPPLEMENTARY: addendum tokens vs companion JSON outside the bundle (`provenance/vmt_results.json`, shipped, NOT regenerated)

Not part of X/Y above. MATCH 90, NO_SOURCE 54

| line | printed | supp status | supp source | addendum R9 note |
|---:|---|---|---|---|
| 469 | 5 | NO_SOURCE | `` | small integer |
| 470 | 1 | NO_SOURCE | `` | small integer |
| 472 | 4 | NO_SOURCE | `` | small integer |
| 482 | 120,803 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 482 | 1 | NO_SOURCE | `` | small integer |
| 483 | 0.1 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 483 | 159 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 484 | 2,796 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 485 | 352,387 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 486 | 7,321 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 488 | 1 | NO_SOURCE | `` | small integer |
| 488 | 6 | NO_SOURCE | `` | small integer |
| 488 | 2 | NO_SOURCE | `` | small integer |
| 488 | 6 | NO_SOURCE | `` | small integer |
| 490 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 491 | 6 | NO_SOURCE | `` | small integer |
| 491 | 6 | NO_SOURCE | `` | small integer |
| 491 | 7 | NO_SOURCE | `` | small integer |
| 492 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 495 | 2000 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 496 | 0.04 | NO_SOURCE | `` | pre-registered constant (REVIEW_PLAN.md, rounded) |
| 496 | 0.03 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 506 | 5 | NO_SOURCE | `` | small integer |
| 509 | 4 | NO_SOURCE | `` | small integer |
| 512 | 3 | NO_SOURCE | `` | small integer |
| 515 | 5 | NO_SOURCE | `` | small integer |
| 516 | 10 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 517 | 4 | NO_SOURCE | `` | small integer |
| 521 | 4 | NO_SOURCE | `` | small integer |
| 528 | 5 | NO_SOURCE | `` | small integer |
| 528 | 1 | NO_SOURCE | `` | small integer |
| 535 | 2,796 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 535 | 7,321 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 537 | 17 | NO_SOURCE | `` | pre-registered constant (PREREG.md, verbatim) |
| 553 | 4 | NO_SOURCE | `` | small integer |
| 555 | 4 | NO_SOURCE | `` | small integer |
| 556 | 5 | NO_SOURCE | `` | small integer |
| 556 | 6 | NO_SOURCE | `` | small integer |
| 563 | 1 | NO_SOURCE | `` | small integer |
| 563 | 6 | NO_SOURCE | `` | small integer |
| 566 | 2 | NO_SOURCE | `` | small integer |
| 574 | 5 | NO_SOURCE | `` | small integer |
| 575 | 0.4494 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 575 | 0.4347 | NO_SOURCE | `` | shipped, not regenerated: dry-run (outputs/dryrun_log.txt, rounded) |
| 576 | 0.4765 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 576 | 0.4622 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 577 | 0.464 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 578 | 0.441 | NO_SOURCE | `` | shipped, not regenerated: post-hoc/RESULTS (RESULTS.md, verbatim) |
| 584 | 5 | NO_SOURCE | `` | small integer |
| 587 | 4 | NO_SOURCE | `` | small integer |
| 588 | 2 | NO_SOURCE | `` | small integer |
| 588 | 3 | NO_SOURCE | `` | small integer |
| 588 | 2,796 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |
| 589 | 3,400 | NO_SOURCE | `` | UNSOURCED: no source value in bundle |

## Caveats
- R6 bare scalars can match a coincidentally equal value; R3/R4/R5 are the strong checks (see the rule column and MUTATION_TEST.md).
- Machine fields (cpu_s, wall_s) are excluded from the regenerated pool and reported as machine-dependent against the shipped JSON.
- UNMAPPABLE is not a pass. Addendum numbers cannot be checked from this bundle at all.
