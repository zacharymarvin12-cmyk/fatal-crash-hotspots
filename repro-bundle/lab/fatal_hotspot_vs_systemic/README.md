# fatal_hotspot_vs_systemic (owner: Spatial Systems)
History hotspot map (H) vs free OSM systemic map (S) vs EB combination (C) for locating 2023-2024 FARS fatal crashes in AL/MS/SC/TN, top-5%-of-1km-cells budget.
- SCREEN.md: PASS (MDE 0.027 vs margin 0.03). PREREG.md (sha256 in PREREG.sha256), AMENDMENTS.md.
- Status: awaiting Critic plan review. Run (after CRITIC_CLEARED exists): `OMP_NUM_THREADS=1 nohup nice -n 19 .venv/bin/python run.py --run > outputs/run_stdout.txt 2>&1 &`
- Dry run (shuffled outcomes, info years only): `.venv/bin/python run.py --dryrun`.
