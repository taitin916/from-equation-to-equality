# Declaration — The Distance Between Two Questions

Frozen before the main run. Calibration ran first, on separate cases, and does
not enter the result. The numeric prediction below was computed from the
calibration cases only and is locked in this declaration.

## Question

In the paper "One Equality, Two Directions", all four failure rows converted
into answers, because the second question was the exact inverse of the change:
remaining × removed = target, which is always true and not a property of 120.
In the two-directions experiment on SAT and subset-sum, conversion was partial,
because the second question was a different filter, not the inverse.

Does the conversion rate of failure rows fall as the second question moves away
from the inverse? And can we predict that rate before computing it?

## Archive (first direction)

- Family: subset-sum. n ∈ {12, 16, 20}; integer weights uniform in 1..W,
  W ∈ {50, 500}.
- 10 cases per (n, W) cell in the main run; 20 cases per cell in calibration.
- Seeds declared: calibration case seed = 700000 + cell_index·10000 + case,
  main case seed = 800000 + cell_index·10000 + case, where cell_index runs
  over (n, W) in the order n ascending, then W ascending. Attempt RNG seed =
  case seed + 500000. Calibration and main seeds are disjoint.
- Each case has a planted target T: a uniformly random nonempty, non-full
  subset is planted; T is its sum.
- 2000 random attempts per case; each attempt includes each element
  independently with probability 1/2. Each attempt is a row: the subset, its
  sum s, its cardinality, whether it contains the first element, the
  difference between its sum and the sum of the rest, and whether s = T.
- Failure rows are attempts with s ≠ T. All are preserved in the counts;
  none are deleted.

## Ladder of second questions

The question bank at each degree is fixed, declared here, and not built from
the rows.

- **d = 0, exact inverse**: bank = { "a subset whose sum is s" : s ∈ 0..nW }.
- **d = 1, inverse + one condition**: bank = { "sum s and cardinality ≤ k" :
  s ∈ 0..nW }, with k = ⌊2n/3⌋ (k = 8, 10, 13 for n = 12, 16, 20).
- **d = 2, inverse + two conditions**: bank = { "sum s, cardinality ≤ k, and
  contains the first element" : s ∈ 0..nW }.
- **d = 3, a question with a different operation**: bank =
  { "the difference between the subset sum and the sum of the rest equals v" :
  v ∈ {−200, −100, 0, 100, 200} }.

**Distance definition**: d is the number of conditions in the second question
that are not implied by the record. At d = 0 the question asks only for the
recorded sum. At d = 1 it adds cardinality ≤ k, which the sum does not imply.
At d = 2 it adds containing the first element, which neither the sum nor the
cardinality implies. At d = 3 the question is stated in a different operation
(difference against the rest, against a fixed bank) instead of the inverse.
This definition is fixed here and does not change after numbers appear.

**Conversion rate at d** = failure rows answering at least one bank question
at degree d ÷ all failure rows.

## Calibration (first, separate, not in the result)

1. The 120 paper: removal rows of 1×2×3×4×5. Required: 4 of 4 zero rows
   convert, and 5 of 8 factor pairs come from the first page.
   Calibration result: 4 of 4 converted; 5 of 8 pairs from the first page. Pass.
2. d = 0 on the separate calibration cases. Required: conversion exactly 1.0.
   Calibration result: 1.0 in every cell. Pass.
3. The ladder discriminates: on calibration cases the conversion rates differ
   between at least two degrees. Calibration overall: d0 = 1.0000,
   d1 = 0.9219, d2 = 0.4416, d3 = 0.0066. Pass.
4. Prediction from calibration only: the probability of each condition alone
   over calibration failure rows (239,312 rows), multiplied as if independent.
   - P(cardinality ≤ k) = 0.921938724343117
   - P(contains first element) = 0.49943170421876043
   - P(difference in bank) = 0.006568830647857191
   - Locked prediction: d0 = 1.0; d1 = 0.921938724343117;
     d2 = 0.921938724343117 × 0.49943170421876043 = 0.4604454282839529;
     d3 = 0.006568830647857191.

## Predictions (locked, losable)

- **P1**: Conversion at d = 0 equals 1.0 on the whole grid.
- **P2**: Mean conversion does not increase as d increases:
  d0 ≥ d1 ≥ d2 ≥ d3.
- **P3**: At least one degree has conversion between 0.05 and 0.95.
  The door has a place.
- **P4**: The calibration prediction lands within ±0.05 of the actual rate at
  every degree in the main run.

## Losing conditions

- P2 loses if any farther degree comes out higher than a nearer one. Then
  "distance" under this definition is not what controls conversion.
- P4 loses if any degree lands more than 0.05 from its prediction. Then the
  conditions are not independent, and comparing the two questions alone is
  not enough to predict.
- Any calibration failure: the run is void; fix and re-freeze. (Calibration
  passed; see above.)

## Numbers in the report

- Conversion rate at each d, overall and at each n and W.
- δ = fraction of failure rows not converted at each d, with
  censored_fraction beside it at the same size: the fraction of bank
  questions that no subset at all answers. That is the ceiling no archive
  can pass. Censored fraction is computed exactly by DP over subsets
  (reachable sums under each degree's conditions), averaged over cases.
- Prediction against actual at each degree.

## Protocol

- This declaration is frozen with a SHA-256 lock before the main run.
- experiment.py is stdlib-only Python, writes results.csv and results.json in
  its own folder, and contains no device paths. No file in the package
  contains device paths.
- Re-running experiment.py must produce byte-identical results files.
- MANIFEST.txt lists SHA-256 for every other file in the package.
- Reservations last. TRY-AND-AVOID in the same style: rows that did not
  convert are written as methods to avoid, not as problems.
- No publication. No change to the repo owner's words.
