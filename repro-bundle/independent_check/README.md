# independent_check/: Analyst's independent number check, 22 Nov 2026 (America/New_York)

This folder is new. It is not covered by MANIFEST.sha256, which hashes only `lab/`, `repro/`, `tools/` and the requirements files, and `run_all.sh` checks only the files listed there. So adding this folder changes no shipped file, and the bundle's MANIFEST still verifies OK.
```
./run_all.sh --out-dir ./out_rerun                                   # regenerate first
.venv/bin/python independent_check/indep_number_check.py --outputs ./out_rerun --paper lab/fatal_hotspot_vs_systemic/paper/note.md
.venv/bin/python independent_check/indep_number_check.py --outputs ./out_rerun --paper lab/fatal_hotspot_vs_systemic/paper/note.tex
#   optional, supplementary only (outside the bundle, not regenerated):
#   --companion-json /workspace/lab/fatal_hotspot_vs_systemic_vmt/outputs/results.json --companion-log .../run_log.txt
.venv/bin/python independent_check/mutation_test.py independent_check/indep_number_check.py . ./out_rerun lab/fatal_hotspot_vs_systemic/paper/note.md <workdir>
```
The rules R0–R9 are in the script docstring. Wilson recomputes use `/workspace/lab/_lib/stats.py` (`--stats`). The script contains no hard-coded statuses. It does not use `paper/number_check.md` or `tools/compare_outputs.py`.

Shipped results (against `/workspace/scratch_coldstart/fatal_hotspot/analyst/bundle/out_rerun`, regenerated with /workspace/lab hidden):
- note.md: **121/121 MATCH over checkable tokens, 0 MISMATCH; 448 UNMAPPABLE (569 tokens).**
- note.tex (the PDF source; it has Tables 1 and 2): **154/154 MATCH, 0 MISMATCH; 435 UNMAPPABLE (589 tokens).**
- Unsourced: 1 token with the companion JSON: 197,941 (FHWA count), which is not in `sources/fhwa_why_systemic.txt` and appears only in the lab's own SCREEN.md. Bundle-alone there are 3, because the addendum's 52.5 / 51.5 CPU/wall values are also unsourced.
- The addendum (§8, 146 tokens) cannot be checked from the bundle because the companion `fatal_hotspot_vs_systemic_vmt` outputs are not shipped. As a supplementary check against that shipped companion JSON outside the bundle: 98 MATCH, 0 MISMATCH, 46 with no source in it.
- Mutation control: md 78/79 flagged (99%), tex 105/109 (96%). The misses are bare R6 scalars or the "≈ 0.41" approximation.
- Root paper layer (Writer, 10:14 PM): `INDEP_NUMBER_CHECK_root_note_{md,tex}.md` give 121/121 and 154/154, 0 MISMATCH. Run with `--companion-json provenance/vmt_results.json`,
  the addendum supplementary check is 90 MATCH / 0 MISMATCH / 54 no source.
- Review fixes (23 Nov): sorted sources/ glob, number+unit/context external credit, and R6a prefers D-rules. The checkable counts and the mutation results are unchanged. See RESULTS.md §8.
