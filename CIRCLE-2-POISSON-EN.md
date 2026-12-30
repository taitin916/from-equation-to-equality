# Circle 2 — Poisson at the Door, Closed

At the door (W of order 2ⁿ ÷ √n) the solution count is small and the normal approximation stops. This circle asks whether the distribution of the count is still computable there.

| Step | Experiment | Frozen prediction | Outcome |
|---|---|---|---|
| 1 | 12-circle2-poisson | S = 1 + X, X Poisson with mean λ from the Circle 1 equation | held, all five predictions |

**What closed.** With a planted key, S = 1 + X where X is Poisson with mean λ, the Circle 1 (conditional Edgeworth) prediction for that case: total mean Λ = 1 + λ, the key's share exactly 1. Grid W = c × 2ⁿ ÷ √n, c in {0.03, 0.1, 0.3}, n in {20, 24, 28, 32}, 500 cases per cell, exact meet-in-the-middle counting. Pooled n ≥ 24: KS 0.0145, 0.0267, 0.0200 (bound 0.055); P(S = 1) within 0.0068; dispersion 0.9109–1.0511 around the Poisson value 1. The alternative λ − 1 lost on the same numbers (KS up to 0.1747).

δ 0.0643 beside censored_fraction 0.0000. Rerun identical. Reservations last in the experiment folder.
