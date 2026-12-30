# Declaration — Circle 5b: The River and the Second Number L

Frozen before the main run. Calibration runs first on separate cases and
does not enter the result. Nothing is published by this run.

## Question

Experiment 04's one-number rule ("information if cheap, deferral if
expensive", buy information iff k <= H/10) reached mean served 0.874869
against a vector-nomination ceiling of 0.881403: a gap of 0.006534.
Circle 5 added the late premium d as second number and lost: it closed
0.5% of the gap, not half. Its post-result diagnosis (labelled as such)
found late capacity L carries far more of the gap than d. This is a new
circle with a new declaration: does L as the second number close at
least one quarter of the gap?

## Rule under test (frozen)

Buy information iff **k <= H/4 - L**, otherwise defer.
The form k <= a*H - b*L with a in {0.05,0.10,0.15,0.20,0.25,0.30,0.35}
and b in {0,0.25,0.5,0.75,1.0,1.25,1.5,2.0} was searched on the
calibration grid only; (a,b) = (0.25,1.0) won there (0.888419 against
the old rule's 0.886133 on calibration) and is frozen here before the
main run. The rule sees only declared parameters, never the actual fee.
Intuition declared in advance: larger late capacity makes deferral
stronger, so information must be cheaper to be worth buying.

## Oracle ceilings by number groups (computed in calibration, pre-freeze)

Best aggregate info/defer choice knowing only the listed numbers.
Calibration grid (2,304 separate scenarios; old rule 0.886133 there):

| Numbers known | Oracle ceiling (calibration) |
|---|---:|
| (H,k) | 0.886914 |
| (k,L) | 0.888748 |
| (H,k,L) | 0.889587 |
| (H,k,d,L) | 0.889732 |

For reference, the same ceilings on experiment 04's main grid, computed
from its already-existing results before this declaration (old rule
0.874869, nomination ceiling 0.881403, gap 0.006534):

| Numbers known | Oracle ceiling (prior main grid) | Gap closure |
|---|---:|---:|
| (H,k) | 0.874969 | 1.5% |
| (k,L) | 0.876818 | 29.8% |
| (H,k,L) | 0.877387 | 38.5% |
| (H,k,d,L) | 0.877398 | 38.7% |

These ceilings separate the two ways to lose: if the frozen threshold
rule falls short while the (H,k,L) oracle closes more than a quarter,
the loss is in the threshold form, not in L itself; if the oracle also
fell short, the loss would be in L. Adding d to (H,k,L) buys almost
nothing (38.5% to 38.7%), consistent with Circle 5's loss.

## Model (unchanged from experiment 04)

- H houses; budget B; prep cost p per pot; transport fee f per pot from
  a declared set of three values, actual value unknown at order time.
  No frequencies assumed; the three answers are the outcome vector,
  weighted equally only as a declared summary.
- Policies choose by the full outcome vector; the guarantee is only an
  acceptance condition: an arm whose worst case is below blind's falls
  back to blind. The guarantee never ranks accepted arms.
- Governing number: mean served fraction over the outcome vector,
  aggregated over scenarios. δ = unserved fraction.
  censored_fraction beside δ at equal size: unserved fraction under
  free information (the resource ceiling).

## Grid (same deterministic 10,368 scenarios as experiment 04)

- H in {10, 20, 40}; p in {4, 6, 8}
- Fee sets: {3,4,5}, {2,4,6}, {4,5,8}
- Budget B = round(H * (p + f_mid) * t), t in {0.85, 0.95, 1.00, 1.05}
- Information fee k in {0, 1, 2, 3, 5, 8, 10, 15, 20}
- Late premium d in {0, 1, 2, 3}; late capacity L in
  {1, ceil(H/10), ceil(H/4)}

## Calibration (separate, first, excluded from results)

1. Reproduce the original river case: blind guarantee 9; free
   information 10/10/9; deferral (L>=1, d=0) 10/10/9.
2. Separate calibration grid (same H sizes; disjoint p in {5,7}, fee
   sets {2,3,5} and {3,5,6}, t in {0.90, 1.02}; 2,304 scenarios):
   compute the oracle ceilings above; the (a,b) maximizing mean served
   must be (0.25,1.0) and must beat the old rule, else stop and
   redesign before freezing.

## Predictions (frozen, losable)

- P1 (quarter of the gap): the L rule closes at least one quarter of
  the 0.006534 gap between the old rule and the ceiling, i.e. its mean
  served is at least old + gap/4 = 0.876502 on the main grid.
- P2 (guarantee): the new rule violates the guarantee in no scenario
  (its worst case is never below blind's after acceptance).

## Losing conditions

- P1 fails: gap closure below one quarter. Then read the oracle
  ceilings: shortfall against the (H,k,L) ceiling is the threshold
  form's loss; L itself is judged by its oracle ceiling, declared
  above before the run.
- P2 fails: any guarantee violation.
- Any calibration mismatch: run invalid, fix and re-freeze.

## Protocol

- Declaration frozen with SHA-256 lock before the main run.
- Script writes in its own folder; no device paths. Python 3.12,
  standard library only.
- Rerun must produce identical results files (hash-checked).
- Reservations last, symmetric. Try-and-avoid page included.
- Nothing published; no change to the repo owner's text.
