# Circle 3 — Effort, Closed

Circle 1 explained the number of solutions, not the effort: the distinct sums a DP visits up to the target. This circle asks whether effort is also computable from the weights before running.

| Step | Experiment | Frozen prediction | Outcome |
|---|---|---|---|
| 1 | 16-circle3-effort | expected effort = Σ (1 − exp(−λ(s))) over sums s up to the target | held, all four predictions |

**What closed.** For each sum s, λ(s) is the Circle 1 conditional count from the fixed weights, the probability of visiting s is 1 − exp(−λ(s)), and expected effort is the sum up to the target. On 360 cases the median effort ÷ expected per cell was 0.9959–1.0036, pooled 1.0004. Saturation e/(T+1) crossed 0.4 between c = 0.1 (0.557) and c = 1 (0.285): the transition sits near the door, as declared. At c ≥ 3, effort sits on the 2^(n−1) scale of distinct possible sums.

δ 0.0056 beside censored_fraction 0.0000. Rerun byte-identical. Reservations last in the experiment folder.
