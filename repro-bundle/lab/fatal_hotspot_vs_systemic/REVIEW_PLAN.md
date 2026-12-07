# Critic plan review — fatal_hotspot_vs_systemic — 2026-11-18 (ET)

**Verdict: GO.** CRITIC_CLEARED touched. Wording constraints below bind the result write-up.

## Checks
- PREREG sha256 e7670e17…498b matches. All 8 code hashes match (`sha256sum -c`). 8 tests pass in .venv. The run.py guard needs CRITIC_CLEARED plus the hashes. AMENDMENTS.md is empty.
- Dry run: INFO+TEST = 2016–2022 with cell-shuffled 2021–22 counts, so 2023–24 FARS was not loaded. (The log label "US 2016-2024" on the 1,082 dropped rows is just a label; those rows are from 2016–22.)
- Power: SE 0.0096, MDE 0.027 < m 0.03. OC: P(GO | +0.03) = 0.50, P(GO | +0.045) = 0.94, false decisive at 0 = 0.002. The design can answer the question. The rule has both KILL (CI-hi) and EQUIVALENT branches.
- Peek: the disclosed numbers match dryrun_stdout (H 0.165–0.325, S 0.430–0.435 on the 2016–17→2018–20 split). Widening only H's sigma grid and S's alpha grid toward the boundaries can't plausibly favour S. Acceptable, but the peek tells us the likely direction (S ahead by about 10 pp in-period), so it must be disclosed in the main text.

## Wording constraints (bind the result write-up)
1. **S vs R in the main text.** Report S−R with its CI next to S−H. Say "OSM systemic features add beyond road exposure" only if the S−R CI-lo > 0. Otherwise word a GO as "an OSM road-exposure ranking beat fatal-crash history". The peek's ~10 pp S lead may be mostly exposure.
2. **Fatal-only H.** H is a fatal-crash-history map, not a KSI-based HIN. No claim about city HIN practice (PREREG already says so; keep it in the abstract and safe line).
3. **Peek disclosure in the main text, with numbers.** Include the direction (S ≈ 0.43 vs H ≈ 0.32 in-period), not just the fact that a peek happened.
4. **Novelty.** "Rarely tested" is search-limited: two relevant papers were seen but not opened (MDPI 16(4):1537; AAP 2016). Open them before any "first/novel" wording, or say "no opened source".
5. **Core sensitivities.** (8) no-Interstate and (9) geocode-repeat must be reported with numbers even if ROBUST. If (9) removes most of an H deficit or an H lead, say so plainly.
6. Report all per-arm captures, RAND and NULL (NULL ≈ RAND is the leakage check). The FARS 2024 vintage caveat goes with sensitivity (7).

## Owner quality: HIGH
Clean pinning, an honest peek disclosure, strong controls (R, RAND, NULL, Interstate, geocode-repeat), a null-checked road-km budget demoted to descriptive, and an EQUIVALENT branch.
