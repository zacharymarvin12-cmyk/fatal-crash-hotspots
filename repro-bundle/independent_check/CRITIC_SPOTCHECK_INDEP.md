# Critic spot-check: independent_check/RESULTS.md (sha256 12b33e1c…5de2): CLEAR (internal), 3 minor fixes
Mon 23 Nov 2026, 7:09 AM EST. Re-run in /tmp/critic_indep (copy of bundle), against Analyst's out_rerun, without --companion-json.

Confirmed
- Live MANIFEST.sha256: 72/72 OK (sha256sum -c, exit 0).
- Checker re-run reproduces the counts exactly: note.md 569 tokens = 121 MATCH / 0 MISMATCH / 448 UNMAPPABLE; note.tex 589 = 154/0/435;
  root note.md 574 = 121/0/453; root note.tex 594 = 154/0/440. MATCH rules (md): 51 triplet+label, 15 triplet, 16 arm label, 5 hyper, 1 delta, 28 R6 scalar, 5 R6a approx.
- All row differences vs the shipped CSVs are explained: 98 addendum `rule` cells + 2 repro rows differ only because I did not pass the
  companion JSON; plus 2 source-attribution diffs (fix 1).
- Mutation and R6 caveats are disclosed in §6. Not re-run (cold start, PDF rebuild): accepted on the logs listed in §7.

Fixes (one batch, none blocking)
1. Determinism: line 116 builds SRC from an unsorted glob, so external "found in sources/<file>" attribution varies between runs
   (md line 27 token 16 and line 29 token 74: shipped says mdpi_su16041537.txt, my run says alameda_hin_psn.pdf). Use sorted().
2. External "found in sources/" (9 md / 8 tex) is a bare-number any-file match, so it is weak and can name the wrong source: "74% of
   fatalities" is in sf_hin_2022.pdf (as 74%), but the checker credits mdpi/alameda. Say so in §6, or match number+unit against the cited file.
   (The paper's 74% itself is supported by sf_hin_2022.pdf.)
3. "One unsourced token" holds only with the out-of-bundle companion JSON. Bundle-alone, md line 113 / tex 614 (root 623) tokens 52.5 and
   51.5 (addendum CPU-s/wall) are also UNSOURCED. State: "bundle-alone 3 unsourced (197,941 plus the 2 addendum machine fields)".
Nit: R6a matched "about 40%" (md 63) to captures.C 0.4152 rather than the intended D2 share (0.407). The paper number is right; the mapping is coincidental. Optional to note.

Safe line: "With /workspace/lab hidden, the bundle reproduced the registered run (72/72 hashes, 551/551 results values), and an independent
checker found 0 mismatches over 121 (md) and 154 (tex) checkable numbers. Most printed numbers are unchecked by design (448/435 unmappable,
including all 146 addendum tokens), and one external count (197,941) is unsourced."
