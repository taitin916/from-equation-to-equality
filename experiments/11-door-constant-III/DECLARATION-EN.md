# Declaration — The Constant of the Door Law III (Edgeworth Correction)

Frozen before the main run.

## Idea (Tai, 2026-12-30)

Session II passed all four predictions with the conditional variance, but
its median q at center sat below 1 by about 0.01 at every W: the
conditional normal approximation overstates the center count by about 1%,
inside the declared ±0.02 band but not zero. The reservations of that
session named an Edgeworth-type correction as the possible explanation,
untested. This session tests exactly that correction, as locked
predictions before running, on new seeds.

## Correction (as ordered)

Same session II in every other respect: same grid, same two versions
(center and planted), 100 cases per cell, new seeds. For each case, with
weights x₁…xₙ, μ_c = Σxᵢ/2 and σ_c² = Σxᵢ²/4 as in session II:

    γ₂ = −2 × Σxᵢ⁴ ÷ (Σxᵢ²)²
    z  = (t − μ_c) ÷ σ_c
    S_pred₂ = S_pred × (1 + γ₂ ÷ 24 × (z⁴ − 6z² + 3))
    q₂ = S ÷ S_pred₂

where S_pred is session II's conditional-normal prediction
g × 2ⁿ ÷ (σ_c √(2π)) × exp(−z²/2), g the greatest common divisor of the
weights, and S_pred = 0 if g does not divide t. q = S ÷ S_pred is also
recorded for every case, so the correction's movement is visible case by
case, not only in the median.

## Targets and grid

- n in {16, 20, 24, 28, 32, 36, 40}; W in {50, 200, 1000}.
- 100 cases per (n, W), hence 700 cases per W in each version and 4,200
  version rows in all. New declared seeds, separate from all previous
  sessions: seed = 840000000 + W_index×1000000 + n×1000 + rep, rep in
  0..99, W_index in {0,1,2} for W in {50,200,1000}. (Session I used base
  730000000 and 740000000, session II base 830000000.)
- Same dense DP and same weight and planted-key generation as session II:
  the seed generates the weights uniformly on 1..W and then the planted
  key, each element with probability one half (if the key is empty, its
  first element is set true, as before), so center and planted share the
  case.
- center target = round(n·E[x]/2) with E[x] = (W+1)/2; planted target =
  sum of the planted key.
- No door version in this session.
- Every DP counter is at most 2ⁿ ≤ 2⁴⁰ < 2⁶⁴, so no case is removed for
  counter overflow. A row with S_pred = 0 (g does not divide t) is kept in
  the raw results with q and q₂ empty and is removed from q/q₂ statistics
  and from the δ denominator. A row whose Edgeworth factor
  (1 + γ₂/24 × (z⁴ − 6z² + 3)) is not positive is likewise kept raw with
  q recorded and q₂ empty, removed from q₂ statistics and from the δ
  denominator. Such removals are the censored_fraction.

## Calibration (first, separate, not in the result)

Run before this declaration was frozen, on separate seeds:

1. The dense DP matched brute-force counting on 200/200 cases at n ≤ 14
   (seed 849000001).
2. The Edgeworth implementation matched hand arithmetic on weights
   [1, 2, 3, 4], target 5: γ₂ = −0.786667, z = 0.000000, factor =
   0.901667, and S_pred₂ = S_pred × factor, each to within 10⁻¹².
3. On 210 separate calibration cases per version (10 per (n, W), seeds
   849100000 + W_index×100000 + n×100 + rep), the Edgeworth factor was
   finite and positive in every case, with median factor 0.988703 at
   center and 0.997706 at planted: the correction actually moves the
   prediction, by about 1.1% at center and 0.23% at planted, so the grid
   can discriminate q from q₂. These cases do not enter the result.

## Predictions (locked, losable)

Pooling all n ≥ 24 (500 cases per version and W before any removal), as
in session II's P1:

- **P1**: median q₂ is within ±0.005 of 1, for each version (center and
  planted) and each W.
- **P2**: |median q₂ − 1| is smaller than session II's |median q − 1|,
  for each version and each W. Session II's pooled (n ≥ 24) median q,
  recomputed from that session's results.csv and locked here as the
  baseline:

| version | W | session II median q | session II \|median q − 1\| |
|---|---|---|---|
| center | 50 | 0.9896983953 | 0.0103016047 |
| center | 200 | 0.9894111398 | 0.0105888602 |
| center | 1000 | 0.9899939923 | 0.0100060077 |
| planted | 50 | 0.9973652386 | 0.0026347614 |
| planted | 200 | 0.9958513391 | 0.0041486609 |
| planted | 1000 | 0.9967876378 | 0.0032123622 |

Note the asymmetry the predictions carry: at center the correction must
close a gap of about 0.010 down to at most 0.005; at planted the gap is
already 0.0026–0.0041, inside P1's band before any correction, so there
P2 is the sharper test — the correction must not overshoot past 1 by more
than the distance it was meant to close.

## Losing conditions

- P1 loses if any (version, W) has median q₂ outside 1 ± 0.005 at
  n ≥ 24 pooled. Then the Edgeworth correction, at this order, does not
  bring the single-case prediction to within half a percent.
- P2 loses if any (version, W) has |median q₂ − 1| greater than or equal
  to session II's |median q − 1| for the same version and W. Then the
  correction did not move the median closer to 1 than the uncorrected
  prediction already was.
- Any calibration failure: the run is void, fixed, and re-frozen.

## Numbers in the report

- Per (version, n, W): median q, median q₂, mean q₂, median r and mean r,
  where r = S ÷ (2ⁿ ÷ (W√n)) as before.
- P1 and P2 tables at n ≥ 24 pooled, with the session II baseline beside
  the new distance.
- The number of cases with g greater than 1, the number with S_pred = 0,
  and the number with a non-positive Edgeworth factor.
- δ = fraction of retained cases whose q₂ is outside 1 ± 0.10, beside
  censored_fraction at equal size: the fraction of planned rows removed
  from the grid (counters, g, or a non-positive Edgeworth factor). If
  zero, it is written as zero.

## Protocol

- This declaration is frozen with a SHA-256 lock (FREEZE.lock) before the
  main run.
- run.py writes only in its own folder; no device paths.
- A rerun must produce identical S in every case.
- MANIFEST for all files. Reservations last. A try-and-avoid file.
- No publication. No change to the repo owner's words.

## Environment

Python 3.12.3, numpy 1.26.4; everything else standard library.
