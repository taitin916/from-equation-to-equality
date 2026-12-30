# Subset-Sum Door — Declaration (frozen before run)

Goal γ: find exactly where subset-sum stops being easy as weight range W grows.
Inclination μ: both directions together — plant key, count cases, measure DP effort.
Archive A: two-directions-20261230 generator style (planted key, weights uniform 1..W).
Generator: weights uniform 1..W, planted key random half, target = key sum.
n ∈ {14,18,22,24}, 10 cases/size, seeds from 3000 (seed = 3000 + W_index*100000 + n*100 + rep).
W ∈ {100, 10000, 1000000, 2^n}.
Per case: S (full count of subsets hitting target, exact DP counting),
S/2^n, distinct sums DP visited (effort = number of distinct subset sums
reachable, capped at target), DP wall time.
Prediction: W=100 → S/2^n roughly constant across n, DP effort small
(≤ n*100). W=2^n → S/2^n falls to about 1/2^n (S≈1), DP effort grows
exponentially in n.
Losing condition: DP effort at W=2^n stays under n^3 at n=24.
δ: fraction of cases where filter/effort prediction fails; censored beside.
Python 3.12 stdlib only.
