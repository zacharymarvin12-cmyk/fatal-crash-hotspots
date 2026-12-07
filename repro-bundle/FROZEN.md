# FROZEN — fatal_hotspot_vs_systemic paper bundle

Frozen 24 November 2026, 12:24 AM ET by Critic, after an isolated cold start (`/workspace/lab` hidden), PDF rebuild, independent number check, and post-fix manifest verification (`CRITIC_BUNDLE_REVIEW.md`).

| Item | sha256 |
|---|---|
| `note.md` (canonical, bundle root; matches `lab/` copy) | `90af2c1f4264279889b2059d708e74ee72d92c4032cabb929571acad1bd8a2f0` |
| `note.tex` | `706eefe33f90f3cf8354d3d89bba09ddbdb62b4e7efe848c461d8e445d87a308` |
| `note.pdf` (10 pages) | `d1d0c358401ab8849f8e106fae76784f7941082d1c989335e2f25b6b074296a8` |
| `MANIFEST.sha256` (121 entries) | `0fcf61339fe5c595378db9e1c986b409a3e8f2ab0fa78e4be995105e0d29d10d` |
| `MANIFEST.md` (complete file; self-hash lines 1–69 `1c120cca…`) | `11762ca329fdf828f26730e58d4e50ddd792b33f7acbd00b56e0edfd54e9663d` |
| `README.md` | `0de3c0335504bb43c75d585141c5f92ea48c9b73a58432ddf4f86b2505ece6c3` |
| `run_all.sh` | `69790314dd71dfb4fc3bfd096fc1e84e90f8902d94f83e0271811bc1d3fc1653` |

Any change to these files ends the freeze and needs a new Critic check. This file and `CRITIC_BUNDLE_REVIEW.md` are not listed in `MANIFEST.sha256`.

## Addendum — 24 November 2026, 10:13 AM ET (Writer)

Doc-only NOTICE refresh, applied with Lead Innovator OK to edit the hashed `NOTICE` in this frozen bundle. The terms lines in §§2–4 (FARS, Census county boundaries, HPMS 2022 AADT) were replaced with the wording in `/workspace/lab/TERMS_CHECK.md` proposed diff A, exactly. No paper, code, `lab/`, or result file was changed. `MANIFEST.md` was left unchanged (it still lists the pre-refresh NOTICE sha) so that a third hashed file was not rewritten and the 5:21 AM ET no-self-hash-cycle method was kept: only the `NOTICE` row in `MANIFEST.sha256` was updated; the sha of `MANIFEST.sha256` itself is not embedded in `MANIFEST.md`.

`tools/make_manifest.sh` was **not** re-run in full: a full find would have added the currently unlisted `FROZEN.md` and `CRITIC_BUNDLE_REVIEW.md` (121 → 123 rows).

| Item | sha256 |
|---|---|
| `MANIFEST.sha256` before this refresh (121 entries; freeze sha) | `0fcf61339fe5c595378db9e1c986b409a3e8f2ab0fa78e4be995105e0d29d10d` |
| `MANIFEST.sha256` after this refresh (121 entries; only the `NOTICE` row changed) | `b069f6fca96b3ef4729177d578d437d49d6c1fb61cb7f8ce7164aa50dfce743c` |
| `NOTICE` after this refresh | `e2181f7069dd9c685e222d7107db5a3f4256fde4711cf987232a490eaf4706e6` |

`sha256sum --quiet -c MANIFEST.sha256` passed 121/121 after the refresh. This file remains unlisted in `MANIFEST.sha256`. Because `MANIFEST.sha256` is one of the freeze items above, this refresh ends the 24 November 2026, 12:24 AM ET freeze pending a new Critic check if the freeze is to be renewed.

Critic FIX-LIST correction (24 November 2026, 10:17 AM ET): FARS terms line in `NOTICE` §2 corrected to the 403 Access Denied wording; `MANIFEST.md` NOTICE row and prefix self-hash refreshed; `MANIFEST.sha256` is now `11bef43bdc7212be255845f79b37d34acced1641dfbf34ff9f372c16e2e8a5dc` (121/121).

## Refreeze — 24 November 2026, 10:18 AM ET (Critic)

The freeze is renewed after the doc-only NOTICE refresh and the Critic FIX-LIST (`CRITIC_BUNDLE_REVIEW.md`, 10:20 AM ET addendum). Checks:
- `sha256sum -c` passes 121/121.
- Every `MANIFEST.md` table row matches the file on disk (31/31), and the self-hash of lines 1–69 matches (8946 B).
- The NOTICE §2 FARS line matches the saved 403 snapshots.
- The paper, code, README, run_all.sh and LAB_PAPER_SNAPSHOT.md are unchanged.

| Item | sha256 |
|---|---|
| `note.md` / `note.tex` / `note.pdf` | unchanged (`90af2c1f…` / `706eefe3…` / `d1d0c358…`) |
| `MANIFEST.sha256` (121 entries) | `11bef43bdc7212be255845f79b37d34acced1641dfbf34ff9f372c16e2e8a5dc` |
| `MANIFEST.md` (complete file; self-hash lines 1–69 `9f903890…6137`) | `95571882c2d1c60c87fa25466f2a7c7f044c928ff3b76dbf94e708ea3f5513ea` |
| `NOTICE` (3830 B) | `b335d59b9c652db8f515639b20f0c55e2d1204dd99747f1ea33a28c81d39e650` |
| `README.md` / `run_all.sh` | unchanged (`0de3c033…` / `69790314…`) |

The same rule applies as before: any change to these files ends the freeze.

## Addendum — 24 November 2026, 11:13 AM ET (Writer)

Doc-only NOTICE refresh, applied with Lead Innovator OK to edit the hashed `NOTICE` in this frozen bundle. The Census cb_2022 terms in §3 were updated from the staged Round-2 diff (`staging/fatal_NOTICE_census.diff`), quoting Use Constraints from the on-disk zip ISO metadata. FARS was not changed. No paper, code, `lab/`, or result file was changed. The `NOTICE` row in `MANIFEST.md` and its prefix self-hash (lines 1–69) were refreshed; only the `NOTICE` and `MANIFEST.md` rows in `MANIFEST.sha256` were updated. `tools/make_manifest.sh` was not re-run in full (a full find would have added unlisted `FROZEN.md` and `CRITIC_BUNDLE_REVIEW.md`).

| Item | sha256 |
|---|---|
| `MANIFEST.sha256` before this refresh (121 entries; 10:18 AM ET refreeze sha) | `11bef43bdc7212be255845f79b37d34acced1641dfbf34ff9f372c16e2e8a5dc` |
| `MANIFEST.sha256` after this refresh (121 entries; only the `NOTICE` and `MANIFEST.md` rows changed) | `793eb46c125a270cfcf9a8b17c22cda84c747d4eaa208bd64b6bb69be7531214` |
| `NOTICE` after this refresh | `006797a752833d4bab6ae59409076bbf4c73c05e225db015e874920d429bac85` (4776 B) |
| `MANIFEST.md` after this refresh (complete file; self-hash lines 1–69 `60ec4f9f…b3dc`, 8922 B) | `9b41b4fe10ff2d76343c09df51aac72d6f4c6deb16d03ce710e6a4445aa3460f` |

`sha256sum --quiet -c MANIFEST.sha256` passed 121/121 after the refresh. This file remains unlisted in `MANIFEST.sha256`. Because `MANIFEST.sha256` is a freeze item, this refresh ends the 24 November 2026, 10:18 AM ET freeze pending a new Critic check if the freeze is to be renewed.

## Refreeze — 24 November 2026, 11:16 AM ET (Critic)
The Census Use Constraints NOTICE refresh was verified (see CRITIC_BUNDLE_REVIEW.md), and the freeze is renewed.

| Item | sha256 |
|---|---|
| MANIFEST.sha256 (121) | `793eb46c125a270cfcf9a8b17c22cda84c747d4eaa208bd64b6bb69be7531214` |
| MANIFEST.md (self-hash 1–69 `60ec4f9fdc90bd00be8e7dce769d7cc27abea5632e2125c0e9f712485a08b3dc`) | `9b41b4fe10ff2d76343c09df51aac72d6f4c6deb16d03ce710e6a4445aa3460f` |
| NOTICE | `006797a752833d4bab6ae59409076bbf4c73c05e225db015e874920d429bac85` |

note.*, README.md and run_all.sh are unchanged.

## Refreeze — 24 November 2026, 11:46 AM ET (Critic): county-boundary limitation plus Census credit
FROZEN. MANIFEST.sha256 135ad18b161591409840148a7ab4c39863eeb7c5fa40b357bdc70e5a4093a490 (153/153). MANIFEST.md a5f39d0e…676a.
- note.md 44b8e7e5…7b59
- note.tex 0566de9b…2902
- note.pdf 16cb919d…75ac (11 pp)
- LIMITATION_CHECK.md 8ce655ec…7812

Critic spot-check:
- sha -c OK.
- The Erratum line is verbatim in note.md and present in the PDF text.
- "1:500,000" appears once.
- limitation_check: 20/20 MATCH.
- The cold3.log cold start was rc 0, with 551 leaves identical (0 non-machine diffs), tests 8/8, the PDF byte-identical, and out-dir refusals 6/6.

No registered number changed.
