# Declaration — Circle 5: The River and the Second Number

Frozen before the main run. Calibration runs first on separate cases and
does not enter the result. Nothing is published by this run.

## Question

Experiment 04's one-number rule ("information if cheap, deferral if
expensive", buy information iff k <= H/10) reached mean served 0.87487
against a vector-nomination ceiling of 0.88140: a gap of 0.00653.
The best possible threshold on k alone reaches only 0.87497, so the
remaining gap lives in the other declared numbers. Circle 5 asks:
does adding the late premium d as a second number close at least half
the gap?

## Rule under test (frozen)

Buy information iff **k <= H/10 + 0.5*d**, otherwise defer.
The coefficient 0.5 was chosen on the calibration grid only (below),
from alpha in {-1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4}, and is
frozen here before the main run. The rule sees only declared
parameters, never the actual fee.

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
   the alpha maximizing mean served must be 0.5 and must beat alpha=0,
   else stop and redesign before freezing.

## Predictions (frozen, losable)

- P1 (half the gap): the two-number rule closes at least half the
  0.00653 gap between the old rule and the ceiling, i.e. its mean
  served is at least old + gap/2 on the main grid.
- P2 (guarantee): the new rule violates the guarantee in no scenario
  (its worst case is never below blind's after acceptance).

## Losing conditions

- P1 fails: gap closure below one half. Then d is not the second
  number that closes the gap, whatever it does on calibration.
- P2 fails: any guarantee violation.
- Any calibration mismatch: run invalid, fix and re-freeze.

## Protocol

- Declaration frozen with SHA-256 lock before the main run.
- Script writes in its own folder; no device paths. Python 3.12,
  standard library only.
- Rerun must produce identical results files (hash-checked).
- Reservations last, symmetric. Try-and-avoid page included.
- Nothing published; no change to the repo owner's text.
