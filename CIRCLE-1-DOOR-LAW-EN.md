# Circle 1 — The Door Law, Closed

Four frozen experiments on one question: how many subsets of n weights (uniform 1..W) reach a target, and can that number be predicted before counting?

| Step | Experiment | Frozen prediction | Outcome |
|---|---|---|---|
| 1 | 01-subset-door-law | S ≈ 2ⁿ ÷ (W√n), effort ≤ n·W | held |
| 2 | 09-door-constant | constant c(W) ≈ 1.236 from an unconditional variance | lost, declared |
| 3 | 10-door-constant-II | conditional variance (weights fixed per case): median S ÷ S_pred within 1 ± 0.02 | held, ≈ 0.99 |
| 4 | 11-door-constant-III | Edgeworth correction: median within 1 ± 0.005 | held, ≈ 0.9999 |

**What closed.** Given the weights of one case, the number of solutions at a target t is predicted without counting:

    μ = Σxᵢ / 2     σ² = Σxᵢ² / 4     z = (t − μ) / σ     γ₂ = −2 Σxᵢ⁴ / (Σxᵢ²)²
    S ≈ 2ⁿ ÷ (σ√(2π)) × exp(−z²/2) × (1 + γ₂/24 × (z⁴ − 6z² + 3))

At n ≥ 24 the median error is about one part in ten thousand, at the centre and at a planted target, for W = 50, 200 and 1000.

**What lost.** Step 2 treated the weights as random inside the variance. The loss is kept: it is the reason steps 3 and 4 exist.

**What stays outside.** Near the door (W of order 2ⁿ ÷ √n) the solution count is small, about 10, and the normal approximation no longer holds; small cells such as n = 16, W = 1000 already drift by 2–6%. That region is the next circle.

Every experiment here has a frozen declaration, a script that reruns to identical results, and its reservations last.
