# Circle 3 — Effort: the transition formula (frozen declaration)

Question: circle 1 explained the number of solutions, not the effort —
the distinct subset sums the DP visits up to the target. Can effort be
computed from the weights before running?

## Formula (declared before the main run)

For weights x_1..x_n, planted target T:

    mu = sum(x)/2,  sigma^2 = sum(x^2)/4
    gamma2 = -2 sum(x^4) / (sum(x^2))^2
    lambda(s) = 2^n/(sigma sqrt(2pi)) exp(-z^2/2)
                (1 + gamma2/24 (z^4 - 6z^2 + 3)),  z = (s-mu)/sigma
    effort_pred = sum_{s=0..T} (1 - exp(-lambda(s)))

lambda(s) is the circle-1 conditional count at sum s; 1-exp(-lambda)
is the Poisson occupancy probability that sum s is visited at all.
Regimes: lambda >> 1 over the range gives effort ~ T (saturation);
lambda << 1 gives effort ~ sum lambda ~ 2^(n-1) (sparse, distinct
possible sums); the transition sits where lambda ~ 1, i.e. near the
door W ~ 2^n/sqrt(n) (c ~ 1), with saturation fraction crossing 1/2
between c = 0.1 and c = 1.

## Grid

n in {20, 24, 28}; c in {0.001, 0.01, 0.1, 0.3, 1, 10},
W = round(c * 2^n / sqrt(n)); cell (28, 10) replaced before freezing
by (28, 3) for memory (bitset size); 20 cases per cell, 18 cells,
360 cases. Seeds 32000000 + cell_index*1000 + rep, new and separate
from all previous sessions. Effort exact by masked bitset subset-sum.
Python 3.12, standard library only.

## Calibration (separate, before freezing, not in results)

Seeds 31000000..., 6 cases per cell. Bitset matched brute force
100/100 at n <= 14. Median effort/effort_pred per cell ranged
0.9972-1.0167 over the 18 cells; median saturation e/(T+1) fell from
0.79-0.91 at c=0.001 through ~0.45-0.54 at c=0.3 to 0.03-0.05 at
c=10, so the grid discriminates the regimes. Reproduce with
`python3 run.py --calibration`.

## Predictions (locked, losable)

- P1: every cell median ratio effort/effort_pred in [0.97, 1.03].
- P2: pooled median ratio in [0.99, 1.01].
- P3 (regimes/transition): median saturation at c=0.001 >= 0.75;
  at c=10 <= 0.10; pooled median saturation > 0.4 at c=0.1 and
  < 0.4 at c=1 (crossing between, near the door).
- P4 (sparse scale): cells c >= 3, median effort/2^(n-1) in [0.4, 1.3].

Losing: any prediction fails. delta = fraction of cases with
|ratio - 1| > 0.05, reported beside censored_fraction (cases removed
from the grid; declared 0 — the (28,10)->(28,3) substitution was
made before freezing and is part of the grid, not a removal).
Rerun must reproduce effort identically in every case.
No publication. No change to the repo owner's text.
