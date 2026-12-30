# Circle 2 — Poisson at the Door: Frozen Declaration

Date: 2026-12-30. One circle active at a time; this is circle 2.
Nothing is published by this session.

## Question

Circle 1 computed the number of subset-sum solutions from the weights
where that number is large. At the door, where the number of solutions
is small (about 3 to 35 here), does the whole distribution of the
solution count follow a Poisson law around the circle-1 prediction?

## Design

- Weights uniform integers 1..W, W = round(c * 2^n / sqrt(n)).
- n in {20, 24, 28, 32}; c in {0.03, 0.1, 0.3}; 500 cases per cell;
  6,000 cases in total.
- W table: n=20: 7034, 23447, 70341. n=24: 102739, 342463, 1027390.
  n=28: 1521886, 5072953, 15218860. n=32: 22777504, 75925012, 227775037.
- Planted key: each element included with probability 1/2 (forced
  non-empty). Target = planted sum. S = exact number of subsets summing
  to the target, counted by meet-in-the-middle.
- Seeds: 950000000 + ci*1000000 + n*1000 + rep, ci = 0,1,2 for
  c = 0.03, 0.1, 0.3; rep = 0..499. Separate from all earlier sessions.
- Python 3.12.3, numpy 1.26.4; rest standard library.

## Prediction

For each case, lambda is the circle-1 Edgeworth conditional prediction
computed from that case's own weights and target:

    mu = sum(x)/2,  sigma^2 = sum(x^2)/4
    gamma2 = -2 * sum(x^4) / (sum(x^2))^2,  z = (t - mu)/sigma
    lambda = g * 2^n / (sigma * sqrt(2*pi)) * exp(-z^2/2)
             * (1 + gamma2/24 * (z^4 - 6z^2 + 3))

Prediction: S = 1 + X with X ~ Poisson(lambda). Equivalently the total
mean is Lambda = 1 + lambda and the key share subtracted from Lambda
is exactly 1: the planted key sits on top of a Poisson count of other
solutions whose mean is lambda. The predicted distribution for any set
of cases is the mixture over cases of 1 + Poisson(lambda_i); predicted
proportions for S = 1, 2, 3, ... are compared with the observed ones.

The alternative key share (extra mean lambda - 1) is computed beside
the result as a named alternative, not as the prediction.

## Calibration (separate, before freezing, not in the result)

1. Meet-in-the-middle matched brute force on 200 cases, n <= 14.
2. lambda matched hand arithmetic on weights [1,2,3,4], target 5
   (lambda = 2.101578).
3. Separate calibration cases (n=24, c=0.3, 300 cases, seeds
   940100000..940100299) discriminate the key share: extra mean 3.3333
   against mean lambda 3.2042 and mean lambda-1 2.2042;
   KS(lambda) = 0.0294 against KS(lambda-1) = 0.2133. The grid
   discriminates, and the extra mean tracks lambda, which fixes the
   key-share definition above before the main run.

## Predictions and losing conditions (locked)

Governing distance: Kolmogorov distance (KS) between the empirical CDF
of S and the predicted mixture CDF.

- P1: pooled over n >= 24, per c (1,500 cases each), KS <= 0.055.
- P2: every cell (500 cases), KS <= 0.085.
- P3: pooled per c, |observed P(S=1) - predicted P(S=1)| <= 0.025.
- P4: pooled per c, mean(S-1) / mean(lambda) in [0.93, 1.07].
- P5: pooled per c, dispersion Var(S-1-lambda) / mean(lambda)
  in [0.75, 1.30] (Poisson value 1).

Losing: any of P1-P5 fails. In particular, if the distribution distance
exceeds its declared bound, the Poisson-at-the-door claim loses as
stated, whatever the mean does.

## Reported numbers

Per cell and pooled per c: cases, mean S, mean lambda, mean ratio,
dispersion, KS, raw total-variation distance (reported, not governing,
because its sampling noise grows with the width of the distribution),
KS of the lambda-1 alternative, P(S=1) observed and predicted, and
observed/predicted proportions for S = 1..15.

delta = fraction of cases whose S falls outside its own declared 90%
predictive interval under 1 + Poisson(lambda), reported beside
censored_fraction at equal size. Censored = fraction of cases removed
(lambda <= 0); if zero, zero is written.

## Protocol

Declaration frozen with SHA-256 in FREEZE.lock before the main run.
Script writes in its own folder; no device paths. Rerun must produce
identical S in every case. MANIFEST for all files. Reservations last.
Try-and-avoid file. No publication. No change to the repo owner's text.
