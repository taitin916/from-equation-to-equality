# Subset-Sum Door Law — Declaration (frozen before run)

Goal γ: test, before seeing the numbers, whether the law
S ≈ 2^n / (W · √n) and the effort ceiling n·W hold.
Inclination μ: both directions together — plant the key, count all cases,
measure DP effort, compare against the law in the same motion.
Archive A: subset-door-20261230 (same generator, same planted key,
full DP counting).

Generator (unchanged): weights uniform integers 1..W, planted key random
half (each item in with probability 0.5; if empty, first item forced in),
target = sum of key weights. S = exact number of subsets summing to target,
by full DP counting over sums ≤ target. Effort = number of distinct subset
sums ≤ target that the DP visits. DP wall time recorded per case.
DP implementation: dense array counting (numpy uint64; per-sum counts are
≤ 2^n ≤ 2^44, exact) when target ≤ 20,000,000, sparse dict counting
otherwise; both compute the identical S and effort.
10 cases per cell. Seeds from 6000:
Part A seed = 6000 + c_index·100000 + n·100 + rep.
Part B seed = 6000 + 1000000 + W_index·100000 + n·100 + rep.

Part A, the law at the boundary: W = c · 2^n / √n rounded to nearest
integer (int(x + 0.5)), c ∈ {0.1, 1, 10}, n ∈ {14, 18, 22, 24}.
Part B, the ceiling at fixed weight: W ∈ {100, 10000}, n ∈ {20, 28, 36, 44};
W = 1,000,000 for n ∈ {20, 28, 32} only.

Per case: S, effort, DP time, predicted S = 2^n / (W · √n),
ratio = S / predicted S, effort / (n·W).

Predictions:
1. c = 0.1: median ratio (actual S ÷ predicted S) between 0.5 and 2
   at every n.
2. c = 10: most cases have S = 1 (the planted key only); operationalised
   as at least 6 of 10 cases with S = 1 at every n.
3. Fixed W: effort never exceeds n·W, and effort / (n·W) approaches a
   constant as n grows.

Losing conditions (any one is enough):
1. Median ratio at c = 0.1 outside [0.5, 2] at two or more sizes.
2. Effort exceeds n·W in any case.
3. Effort at W = 10,000 doubles or more between consecutive sizes
   (median effort, n = 20 → 28 → 36 → 44).

δ: fraction of declared prediction checks failed (checks: prediction 1 at
4 sizes, prediction 2 at 4 sizes, ceiling in prediction 3, no-doubling in
losing condition 3; 10 checks total), reported beside censored_fraction
(cases not completed ÷ total cases), equal size.
Python 3.12.3, numpy 1.26.4; everything else standard library.
