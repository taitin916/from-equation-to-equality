# Circle 6 — SAT door law (frozen declaration)

Question: does planted 3-SAT have a law counting its solutions like
subset-sum's door law, and where is its door?

## Generator and count (declared)

Key uniform; each clause 3 distinct variables, signs uniform, kept
only if the key satisfies it — the same planted generator as
experiment 03-two-directions. S = exact number of satisfying
assignments, counted by assignment bitmask. Grid: n in {16, 20, 24};
alpha = m/n in {2, 3, 3.5, 4.26, 5, 6}, m = round(alpha*n);
100 cases per cell, 18 cells, 1800 cases. Seeds
61000000 + cell_index*1000 + rep, new and separate from all previous
sessions. Python 3.12, standard library only.

## Two predictions per case

    naive = 2^n * (7/8)^m + 1
    exact = sum_d C(n,d) p_d^m,
            p_0 = 1, p_d = 1 - (1 - C(n-d,3)/C(n,3))/7  (d >= 1)

naive is the proposed first moment: each assignment survives a random
clause with probability 7/8, plus the planted key. exact is the exact
mean of S under this generator: an assignment at Hamming distance d
from the key falsifies a kept clause with probability
(1 - C(n-d,3)/C(n,3))/7, because the one sign pattern that falsifies
it is excluded from the kept clauses only when all 3 variables lie
where it agrees with the key. Planting conditions the clauses, so
assignments near the key survive more often than 7/8 per clause;
naive ignores that conditioning.

## Known failure, written before the run

Near and above alpha = 4.26 (the unplanted satisfiability threshold)
the naive first moment is expected to fail as a median prediction, for
two declared reasons: (i) planting conditioning inflates S above
naive, increasingly with alpha; (ii) the count concentrates in few
cases, so the median sits below the mean. A loss of P1 at high alpha
is therefore not read after the fact as a surprise; P2 predicts the
failure itself. The door for the median count (median S near 10) is
expected between alpha = 5 and alpha = 6, not at 4.26, because the
planted key keeps the formula satisfiable at every alpha.

## Calibration (separate, before freezing, not in results)

Seeds 60000000..., 30 cases per cell. Bitmask counter matched brute
force 120/120 at n <= 14. Calibration medians: median/naive ranged
1.20-1.24 at alpha=2, 1.13-1.33 at alpha=3, 1.78-2.92 at alpha=4.26,
3.40-7.91 at alpha=5; mean/exact ranged 0.77-1.37 over all cells;
median/exact ranged 0.32-1.05 at alpha >= 3.5; median S at alpha=5
was 8.5-22.5 and at alpha=6 was 4-5. The grid discriminates the
regimes. Reproduce with `python3 run.py --calibration`.

## Predictions (locked, losable)

- P1 (naive first moment, low alpha): for alpha in {2, 3}, every n,
  median S / naive in [0.67, 1.5].
- P2 (declared failure): for alpha in {5, 6}, every n,
  median S / naive > 2.
- P3 (corrected mean): every cell, mean S / exact in [0.65, 1.45].
- P4 (median below mean): for alpha >= 3.5, every n,
  median S / exact in [0.25, 1.1].
- P5 (door location): median S at alpha=5 >= 8 for every n; median S
  at alpha=6 <= 6 for every n; fraction of cases with S=1 at alpha=6
  < 0.25 for every n.
- P6 (monotone door): median S strictly decreases with alpha for
  every n.

Losing: any prediction fails. delta = fraction of cases with S
outside [exact/3, 3*exact], reported beside censored_fraction (cases
removed from the grid; declared 0). Rerun must reproduce S identically
in every case. No publication. No change to the repo owner's text.
