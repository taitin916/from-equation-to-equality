# Circle 6b — median vs mean in planted 3-SAT (frozen declaration)

Question: circle 6 computed the mean number of solutions exactly, but
the median fell away from it as n grew (median/mean 0.89 at n=16 to
0.52 at n=24, alpha=4.26): most cases have few solutions, a few cases
have very many and pull the mean up. Can the median itself be predicted
before the run, from the weights of the generator — here, from the
exact first two moments conditional on the planted key?

## Generator and count (declared)

Identical to circle 6: key uniform; each clause 3 distinct variables,
signs uniform, kept only if the key satisfies it. S = exact number of
satisfying assignments, counted by an exact DPLL model counter (unit
propagation, component decomposition, most-frequent-variable branching).
Grid: n in {20, 24, 28, 32}; alpha = m/n in {3, 3.5, 4.26, 5, 6},
m = round(alpha*n); 200 cases per cell, 20 cells, 4000 cases. Seeds
63000000 + cell_index*10000 + rep, new and separate from all previous
sessions. Python 3.12, standard library only.

## Exact moments and median formulas

Conditional on the planted key, assignments sit in Hamming shells d:

    mu = sum_d C(n,d) p_d^m,
         p_0 = 1, p_d = 1 - (1 - C(n-d,3)/C(n,3))/7  (d >= 1)

    E[S^2] = sum_{d,e,t} C(n,d) C(d,t) C(n-d,e-t) q(d,e,t)^m,
         q = 1 - Pa - Pb + I,
         Pa = (1 - C(n-d,3)/C(n,3))/7 (0 if d=0), Pb likewise,
         I = [C(agree,3) - C(both00,3)] / C(n,3) / 7,
         agree = n-d-e+2t, both00 = n-d-e+t.

Derivation: an assignment falsifies a kept clause for exactly one sign
pattern, and that pattern is excluded exactly when the clause avoids
the assignment's flipped set — hence Pa. Two assignments falsify the
same clause only when the clause lies inside their agreement set and
meets their flipped set there; that shared event has probability I.
Otherwise their falsification events are disjoint. var = E[S^2] - mu^2,
CV = sqrt(var)/mu. CV grows with n at fixed alpha (table below): pair
correlations near the key inflate the variance faster than the mean,
which is the mechanism that separates median from mean.

Three median predictions matched to (mu, var), all computed before the
run and tabulated below:

    lognormal: mu / sqrt(1 + CV^2)
    gamma:     median of Gamma(shape = mu^2/var, scale = var/mu)
    negbin:    1 + median of NegBin(mean = mu-1, var = var)   (Y = S-1)

| n | alpha | m | mu | CV | lognormal | LN/mu | gamma | negbin |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 3.0 | 60 | 617.99 | 0.748 | 494.94 | 0.801 | 507.42 | 507 |
| 20 | 3.5 | 70 | 216.91 | 0.899 | 161.32 | 0.744 | 162.08 | 162 |
| 20 | 4.26 | 85 | 54.13 | 1.100 | 36.41 | 0.673 | 34.48 | 34 |
| 20 | 5.0 | 100 | 17.57 | 1.215 | 11.17 | 0.636 | 10.03 | 10 |
| 20 | 6.0 | 120 | 5.99 | 1.183 | 3.87 | 0.646 | 3.53 | 3 |
| 24 | 3.0 | 72 | 2216.30 | 0.839 | 1697.62 | 0.766 | 1723.09 | 1723 |
| 24 | 3.5 | 84 | 628.98 | 1.020 | 440.30 | 0.700 | 428.97 | 429 |
| 24 | 4.26 | 102 | 118.52 | 1.268 | 73.40 | 0.619 | 63.98 | 64 |
| 24 | 5.0 | 120 | 30.74 | 1.411 | 17.78 | 0.578 | 14.05 | 14 |
| 24 | 6.0 | 144 | 8.51 | 1.367 | 5.02 | 0.590 | 4.10 | 4 |
| 28 | 3.0 | 84 | 7948.49 | 0.930 | 5821.87 | 0.732 | 5811.88 | 5812 |
| 28 | 3.5 | 98 | 1823.91 | 1.142 | 1201.45 | 0.659 | 1117.66 | 1117 |
| 28 | 4.26 | 119 | 259.53 | 1.441 | 147.95 | 0.570 | 114.08 | 114 |
| 28 | 5.0 | 140 | 53.81 | 1.616 | 28.31 | 0.526 | 18.52 | 18 |
| 28 | 6.0 | 168 | 12.09 | 1.559 | 6.53 | 0.540 | 4.53 | 4 |
| 32 | 3.0 | 96 | 28506.54 | 1.019 | 19963.60 | 0.700 | 19455.39 | 19455 |
| 32 | 3.5 | 112 | 5289.01 | 1.266 | 3277.85 | 0.620 | 2859.05 | 2859 |
| 32 | 4.26 | 136 | 568.37 | 1.623 | 298.15 | 0.525 | 193.68 | 194 |
| 32 | 5.0 | 160 | 94.22 | 1.835 | 45.09 | 0.479 | 22.59 | 23 |
| 32 | 6.0 | 192 | 17.19 | 1.762 | 8.49 | 0.494 | 4.69 | 5 |

## Calibration (separate, before freezing, not in results)

Seeds 62000000..., 40 cases per cell, same grid. Counter check:
130/130 exact matches (brute force n<=14; circle-6 bitmask at n=24).
Calibration discriminated the formulas: median/lognormal ranged
0.53-1.36 over the 20 cells, while median/gamma reached 2.45 at
n=32, alpha=6 and 1.88 at n=28, alpha=6 — gamma/negbin medians fall
too fast once CV exceeds about 1.4, lognormal stays closest. At
alpha=4.26 calibration median/mu was 0.563, 0.489, 0.634, 0.497 for
n=20..32 (noisy at 40 reps; the main run uses 200). Reproduce with
`python3 run.py --calibration`.

## Predictions (locked, losable)

- P1 (lognormal median): every cell, median S / lognormal prediction
  in [0.55, 1.45].
- P2 (formula choice): mean over the 20 cells of |log(median/pred)|
  is smaller for lognormal than for gamma, and lognormal's mean
  |log ratio| <= 0.30.
- P3 (separation grows): at alpha=4.26, observed median/mu at n=32 is
  below observed median/mu at n=20, and their ratio is in [0.55, 1.05]
  (lognormal predicts 0.525/0.673 = 0.78).
- P4 (mean still exact): every cell, mean S / mu in [0.65, 1.50].
- P5 (door order): median S strictly decreases from alpha=5 to
  alpha=6 at every n, and fraction of cases with S=1 at alpha=6
  <= 0.25 at every n.

Losing: any prediction fails. delta = fraction of cases with S outside
[lognormal/3, 3*lognormal] for their cell, reported beside
censored_fraction (cases removed from the grid; declared 0). Rerun must
reproduce S identically in every case. No publication. No change to the
repo owner's text.
