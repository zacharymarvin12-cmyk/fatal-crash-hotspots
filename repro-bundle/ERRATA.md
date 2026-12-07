# ERRATA — fatal_hotspot_vs_systemic internal note

Frozen RESULTS files were not edited in this packaging pass. Display conflicts vs JSON are recorded here; the note follows the JSON.

## Open

1. **Four-state S−VG lower bound (addendum).** `/workspace/lab/fatal_hotspot_vs_systemic_vmt/RESULTS.md` prints −3.5 pp. The governing field `4state.deltas.S-VG.lo` in that project's `outputs/results.json` is −0.034494032609705155, which is **−3.4 pp** at one decimal place (Python half-even rounding of 100×value). The note prints −3.4 pp. See `number_check.md` conflict 6.

2. **Georgia in-period peek VG (not a `results.json` field).** VMT RESULTS prints 0.477 (vs S 0.462). The dry-run stdout value is 0.4765. Logged only in `number_check.md` conflict 7.

## Closed (parent RESULTS already corrected 18 November 2026, 3:04 PM ET)

3. **H−R upper bound.** An earlier parent RESULTS prose line used 0.7 pp. `primary.deltas.H-R.hi` = 0.006465505620831077 → **0.6 pp**. Parent RESULTS.md was corrected; the note prints −1.0 pp [−2.9, +0.6] and [−0.0291, 0.0065].

4. **“AMENDMENTS.md empty.”** An earlier RESULTS line 2 said AMENDMENTS.md was empty. That line was replaced the same day. The note never stated that the file was empty.
