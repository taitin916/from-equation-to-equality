# Two Directions Together — First Experiment Declaration

Frozen before main run. Calibration instances excluded from main set.

## Idea (Tai, 2026-12-30)
Move in both directions at once inside the deficiency equation: build/encrypt
and solve/decrypt together. Determine the scope/range (door) for each problem
type, compare results and relations across types. Do not seek the operations;
seek the number of cases/ways reaching the result. Stages: (1) enumerate/count
cases reaching the result, growth vs n; (2) extract the numbers; (3) filter /
pattern-match against the correct key.

## Types
- T1 planted random 3-SAT, ratio 4.26, planted assignment = key.
- T2 subset-sum, random weights, planted subset = key, target = its sum.

## Measures per instance
- total states 2^n; solutions count S (exact enumeration, n<=24);
  ways ratio S/2^n; log2 S; stage-3 filter: does pattern filter
  (majority polarity for SAT / greedy largest-first for subset-sum)
  recover a key; time per stage.
- Growth fit across n: log2 S vs n (exponential if slope>0 sustained)
  and S vs n^2 (polynomial check).
- Door range per type: n-interval where S>=1 and filter recovers key
  within budget; censored = instances where enumeration budget exceeded.
- δ = fraction where stage-3 filter fails to recover any valid key
  (wrong direction), censored_fraction beside it at equal size.

## Sizes / seeds
Calibration: n in {12,16,20}, 5 instances/type, seeds 1000+.
Main: n in {14,18,22,24}, 10 instances/type/size, seeds 2000+.
Enumeration cap 2^24 states.

## Prediction (losable)
Case-count S grows exponentially in both types (log2 S slope > 0.1 per n),
so the register of cases is itself the problem; door range differs by type
(subset-sum filter recovers longer). Losing condition: S fits polynomial
growth (S <= n^2 sustained at largest n) in either type, or filter δ = 0
at all sizes in both types.

## Limits
Exact enumeration only to n=24; growth claims are fits on that range,
not asymptotics. Nothing published.
