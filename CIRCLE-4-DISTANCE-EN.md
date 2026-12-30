# Circle 4 — The Distance Between Two Questions, Closed

Experiment 08 held: conversion of failure rows fell with question distance, 1.000, 0.923, 0.442, 0.005, with the frozen prediction within 0.019. But the d2 error carried the same sign in calibration and run, because "at most k elements" and "contains the first element" speak about the same size.

| Step | Experiment | Frozen prediction | Outcome |
|---|---|---|---|
| 1 | 13-circle4-distance | joint probability instead of the product: d2 error under 0.005 | held, error 0.000403 |

**What closed.** Same grid and ladder as 08, new seeds, one line changed: d2 predicted by the joint probability P(size ≤ k and contains the first element) instead of multiplying the two probabilities. Error fell from 0.018664 to 0.000403; on the same run the product still overestimated by +0.018625, so the cause was the independence assumption, not the seeds. Conversion fell with distance in every cell: 1.000 ≥ 0.921 ≥ 0.443 ≥ 0.007.

δ at d2 0.556823 beside censored_fraction 0.664014. Rerun identical. Reservations last in the experiment folder.
