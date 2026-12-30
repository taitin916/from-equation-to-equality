# Circle 6 — The Door Law in SAT, Closed

Does planted SAT have a law counting its solutions, like subset-sum, and where is its door?

| Step | Experiment | Frozen prediction | Outcome |
|---|---|---|---|
| 1 | 17-circle6-sat | first moment 2ⁿ × (7/8)ᵐ + 1, door where the median is near 10 | five held, one lost declared |
| 2 | 18-circle6b-median | median from the exact first two moments, lognormal form | held, all five |

**What closed.** The naive first moment holds at α ≤ 3 and fails, as written before the run, at α ≥ 5, where planting conditions the clauses and assignments near the key survive more than 7/8. The door, median near 10, sits between α = 5 and 6, not at the 4.26 threshold, where the median is 22–61.5. The median then pulls away from the mean as n grows (median ÷ μ at α = 4.26: 0.674 at n = 20 to 0.525 at n = 32); step 2 computes the median itself before running, from the exact conditional first two moments in lognormal form, typically within about 10%, and the mechanism is measured: pair correlations near the key inflate the variance faster than the mean.

δ 0.2317 and 0.3073 beside censored_fraction 0.0000. Reruns identical. Reservations last in the experiment folders.
