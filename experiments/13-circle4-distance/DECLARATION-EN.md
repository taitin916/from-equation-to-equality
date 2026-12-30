# Declaration — Circle 4: The Distance Between Two Questions, Joint Probability

Frozen before the main run. Calibration ran first, on separate cases, and does
not enter the result. The numeric prediction below was computed from the
calibration cases only and is locked in this declaration.

## Question

Experiment 08 held: conversion fell with question distance
(1.000, 0.923, 0.442, 0.005) and the frozen prediction landed within 0.019.
But the d2 error had the same sign in calibration and main run
(predicted 0.460, actual 0.442), because the prediction multiplied
P(cardinality ≤ k) × P(contains first element) as if independent, while the
first element is counted inside the cardinality. Does computing the joint
probability directly make the d2 prediction accurate?

## Archive and ladder (identical to experiment 08)

- Family: subset-sum. n ∈ {12, 16, 20}; integer weights uniform in 1..W,
  W ∈ {50, 500}. 10 cases per (n, W) cell in the main run; 20 per cell in
  calibration. 2000 random attempts per case, planted target per case,
  failure rows are attempts with s ≠ T, all preserved.
- New seeds, disjoint from experiment 08 and from each other: calibration
  case seed = 1700000 + cell_index·10000 + case; main case seed =
  1800000 + cell_index·10000 + case; attempt RNG seed = case seed + 500000.
- Ladder: d0 bank = every sum s ∈ 0..nW; d1 adds cardinality ≤ k,
  k = ⌊2n/3⌋; d2 adds contains the first element; d3 difference bank
  {−200, −100, 0, 100, 200}. Distance = conditions not implied by the record.
  Conversion at d = failure rows answering ≥1 bank question ÷ all failure rows.
- The only change from experiment 08 is the prediction line: d2 is predicted
  by the joint probability P(cardinality ≤ k AND contains first element)
  measured on calibration failure rows, instead of the product of the two
  separate probabilities. The product prediction is also locked below, for
  comparison on the same main run.

## Calibration (first, separate, not in the result)

1. The 120 paper: 4 of 4 zero rows convert; 5 of 8 factor pairs from the
   first page. Pass.
2. d0 conversion exactly 1.0 in every calibration cell. Pass.
3. Ladder discriminates: d0 = 1.0000, d1 = 0.9206, d2 = 0.4428,
   d3 = 0.0054 on 239,307 calibration failure rows. Pass.
4. The correction discriminates: joint prediction 0.442774344252362 against
   product prediction 0.461801488881219, a correction of −0.019027144628857,
   larger than 0.01 in magnitude. Pass; had it been smaller, the session
   would stop before freezing.
- Locked predictions: d0 = 1.0; d1 = 0.9205831839436373;
  d2 (joint) = 0.442774344252362; d2 (product, comparison) =
  0.461801488881219; d3 = 0.005398922722695115.

## Predictions (locked, losable)

- **P1**: |joint d2 prediction − actual d2 conversion| < 0.005.
- **P2 (sign)**: the correction keeps its sign and wins on the same run:
  joint prediction < product prediction (locked above), and the joint
  absolute error at d2 is smaller than the product absolute error at d2.
- **P3**: Conversion does not increase with distance: d0 ≥ d1 ≥ d2 ≥ d3,
  overall and in every cell.
- **P4**: Every degree lands within ±0.05 of its locked prediction
  (experiment 08's bound, kept).

## Losing conditions

- P1 loses if the joint d2 error is 0.005 or more. Then computing the
  correlation is not enough to make the prediction accurate at this bound.
- P2 loses if the joint error is not smaller than the product error on the
  same main run. Then the correction did not help where it was aimed.
- P3 loses if any farther degree converts more than a nearer one.
- Any calibration failure: the run is void; fix and re-freeze.
  (Calibration passed; see above.)

## Numbers in the report

- Conversion at each d, overall and per (n, W) cell.
- δ = fraction of failure rows not converted at each d, with
  censored_fraction beside it at the same size: fraction of bank questions
  no subset at all answers, computed exactly by DP, averaged over cases.
- Joint prediction, product prediction, actual, and signed errors at d2;
  prediction against actual at every degree.

## Protocol

- This declaration is frozen with a SHA-256 lock before the main run.
- experiment.py is stdlib-only Python, writes results.csv and results.json in
  its own folder, contains no device paths. The locked predictions above are
  embedded in it as constants after freezing, unchanged.
- Re-running experiment.py must produce byte-identical results files.
- MANIFEST.txt lists SHA-256 for every other file. Reservations last.
  TRY-AND-AVOID: failures written as methods to avoid, not as problems.
- No publication. No change to the repo owner's words.
