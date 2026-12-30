# Declaration — The Constant of the Door Law II (Conditional Variance)

Frozen before the main run.

## Idea (Tai, 2026-12-30)

The previous session lost all three predictions, and the reason was in the
derivation itself: the variance was computed as if the weights were random,
although in each case the weights are drawn once and then fixed, and the
count runs over subsets only. The reading that came after the result in that
report was right. This session turns it into locked predictions before
running, on new seeds.

## Derivation (as ordered)

For a case with weights x₁…xₙ, each element entering with probability one
half:

    μ_c = Σxᵢ / 2            σ_c² = Σxᵢ² / 4
    S_pred(t) = g × 2ⁿ ÷ (σ_c √(2π)) × exp(−(t − μ_c)² ÷ (2σ_c²))

where g is the greatest common divisor of the weights. If g does not divide
t, then S_pred = 0. The number of cases with g greater than 1 is recorded.

Grid constants, from the exact moments of x uniform on 1..W:

    E[x] = (W+1)/2     E[x²] = (W+1)(2W+1)/6     Var(x) = E[x²] − E[x]²
    V    = E[x²]/2 − E[x]²/4
    c(W) = W ÷ √(2πV)                 (same as the previous session)
    k(W) = √( V ÷ (E[x²]/4) )         (≈ 1.118 as W grows)
    s²(W) = Var(x) ÷ E[x²]            (≈ 0.25 as W grows)

Computed constants, locked before the main run:

| W | E[x] | E[x²] | Var(x) | V | c(W) | k(W) | s²(W) |
|---|---|---|---|---|---|---|---|
| 50 | 25.5000000000 | 858.5000000000 | 208.2500000000 | 266.6875000000 | 1.2214585675 | 1.1147081490 | 0.2425742574 |
| 200 | 100.5000000000 | 13433.5000000000 | 3333.2500000000 | 4191.6875000000 | 1.2323827556 | 1.1171972412 | 0.2481296758 |
| 1000 | 500.5000000000 | 333833.5000000000 | 83333.2500000000 | 104291.6875000000 | 1.2353363434 | 1.1178663549 | 0.2496251874 |

## Targets and grid

- n in {16, 20, 24, 28, 32, 36, 40}; W in {50, 200, 1000}.
- 100 cases per (n, W), hence 700 cases per W in each version and 4,200
  version rows in all. New declared seeds, separate from all previous
  sessions: seed = 830000000 + W_index×1000000 + n×1000 + rep, rep in
  0..99, W_index in {0,1,2} for W in {50,200,1000}.
- Same dense DP and same weight and planted-key generation as the previous
  session: the seed generates the weights uniformly on 1..W and then the
  planted key, each element with probability one half (if the key is empty,
  its first element is set true, as before), so center and planted share the
  case.
- center target = round(n·E[x]/2); planted target = sum of the planted key.
- No door version in this session.
- Every DP counter is at most 2ⁿ ≤ 2⁴⁰ < 2⁶⁴, so no case is removed for
  counter overflow. A row with S_pred = 0 (g does not divide t) is kept in
  the raw results with q empty and is removed from q statistics and from the
  δ denominator; such removals are the g part of censored_fraction.

## Calibration (first, separate, not in the result)

Run before this declaration was frozen, on separate seeds:

1. The dense DP matched brute-force counting on 200/200 cases at n ≤ 14
   (seed 819000001).
2. The previous session's pooled center median r (all n, 210 cases per W)
   lies within ±0.04 of the corrected center-median prediction
   c·k·exp(−0.4549·s²/2) at every W:
   W=50: previous 1.2700336474, corrected 1.2884820212, difference −0.0184;
   W=200: previous 1.2886616999, corrected 1.3012632014, difference −0.0126;
   W=1000: previous 1.2911962562, corrected 1.3047192129, difference −0.0135.
   The derivation therefore passes calibration and the session proceeds.
3. k(W), s²(W), and every prediction below are computed numerically and
   written in this declaration before the main run.

## Predictions (locked, losable)

r = S ÷ (2ⁿ ÷ (W√n)), as in the previous session. The numbers below are
computed for each W and locked before the main run.

**Single-case level (the sharpest):**

- **P1**: for each case, q = S ÷ S_pred(t). Pooling all n ≥ 24 (500 cases
  per version and W before any g removal), median q is within ±0.02 of 1,
  for each version (center and planted) and each W.
- **P2**: |median q − 1| at n = 40 does not exceed its value at n = 24, for
  each W and version. The approximation approaches or stays; it does not
  move away.

**Grid level (what lost last time, corrected):**

- **P3, center**: mean r ≈ c·k ÷ √(1+s²), and
  median r ≈ c·k·exp(−0.4549·s²/2).
- **P4, planted**: median r ≈ c·k·0.7965, and mean r ≈ c·k ÷ √2.
- The band in P3 and P4 is ±0.04, pooling all cases across n (700 per
  version and W), for each W. (For reference, as W grows: center mean ≈ c,
  median ≈ 1.056·c; planted median ≈ 0.890·c, mean ≈ 0.791·c.)

Locked numeric predictions:

| W | P3 center mean c·k÷√(1+s²) | P3 center median c·k·exp(−0.4549·s²/2) | P4 planted median c·k·0.7965 | P4 planted mean c·k÷√2 |
|---|---|---|---|---|
| 50 | 1.2214585675 | 1.2884820212 | 1.0844903607 | 0.9627752519 |
| 200 | 1.2323827556 | 1.3012632014 | 1.0966328406 | 0.9735549505 |
| 1000 | 1.2353363434 | 1.3047192129 | 1.0999194550 | 0.9764726998 |

## Losing conditions

- P1 loses if any (version, W) has median q outside 1 ± 0.02 at n ≥ 24.
  Then the conditional normal approximation is not enough even for a single
  case.
- P2 loses if the distance from 1 grows between n = 24 and n = 40.
- P3 or P4 loses if any number is farther than 0.04 from its prediction.
- Any calibration failure: the run is void, fixed, and re-frozen.

## Numbers in the report

- Per (version, n, W): median q and mean q, median r and mean r, the
  predictions, and the differences.
- The number of cases with g greater than 1, and the number with S_pred = 0.
- δ = fraction of retained cases whose q is outside 1 ± 0.10, beside
  censored_fraction at equal size: the fraction of planned rows removed from
  the grid (counters or g). If zero, it is written as zero.
- A small comparison table: the previous session's prediction, the corrected
  prediction, and the actual value.

## Protocol

- This declaration is frozen with a SHA-256 lock (FREEZE.lock) before the
  main run.
- run.py writes only in its own folder; no device paths.
- A rerun must produce identical S in every case.
- MANIFEST for all files. Reservations last. A try-and-avoid file, including
  the previous session's line: computing the variance over the randomness of
  the weights while they are fixed in the case.
- No publication. No change to the repo owner's words.

## Environment

Python 3.12.3, numpy 1.26.4; everything else standard library.
