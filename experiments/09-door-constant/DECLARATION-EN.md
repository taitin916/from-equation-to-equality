# Declaration — The Constant of the Door Law (frozen before the main run)

## Idea (Tai, 2026-12-30)

The door law S ≈ 2^n ÷ (W√n) held as a locked prediction. Question: can the
constant in front of it be computed from theory before running, and come out
right?

## Derivation (central limit theorem)

Each element enters the subset with probability one half; its weight x is
uniform on 1..W. The random subset sum has mean n·E[x]/2 and variance n·V:

    E[x]  = (W+1)/2
    E[x²] = (W+1)(2W+1)/6
    V     = E[x²]/2 − (E[x]/2)²

The number of subsets at sum t is near 2^n × the normal density at t:

    S(t) ≈ 2^n ÷ √(2π n V) × exp(−z²/2),   z = (t − n·E[x]/2) ÷ √(nV)

So the ratio to the door-law form, r = S ÷ (2^n ÷ (W√n)), is:

    r(t) ≈ c(W) × exp(−z²/2),   c(W) = W ÷ √(2π V)

As W grows, c(W) → √(48 ÷ 10π) ≈ 1.2360774465.

Computed constants, locked before the main run:

| W | V | c(W) | 0.7965 × c(W) | c(W) ÷ √2 |
|---|---|---|---|---|
| 50 | 266.687500 | 1.2214585675 | 0.9728917490 | 0.8637016360 |
| 200 | 4191.687500 | 1.2323827556 | 0.9815928648 | 0.8714262035 |
| 1000 | 104291.687500 | 1.2353363434 | 0.9839453975 | 0.8735147055 |

## Three target versions (same weights, same case)

1. **center**: target = round(n·E[x]/2). Expected r ≈ c(W).
2. **planted**: planted key as in the earlier experiments (each element with
   probability one half). Here z is itself random, standard normal, so:
   - median r ≈ c(W) × exp(−0.4549/2) ≈ 0.7965 × c(W)
     (0.4549 is the median of z² for a standard normal);
   - mean r ≈ c(W) ÷ √2.
3. **door**: same method as the first door-law experiment at c = 0.1,
   W = round(0.1 × 2^n ÷ √n), planted target. Here S is small (about 10), so
   the normal approximation is expected to drift. This is not a losable
   prediction; it is **labelled exploratory**.

## Grid

- n in {16, 20, 24, 28, 32, 36, 40}.
- W in {50, 200, 1000} for center and planted. (Here S is large and the
  approximation should work.)
- 30 cases per (n, W), declared seeds separate from all earlier experiments:
  seed = 730000000 + W_index×1000000 + n×1000 + rep, rep in 0..29,
  W_index in {0,1,2} for W in {50,200,1000}. The same seed generates the
  weights and then the planted key, so center and planted share the case.
- door: 30 cases per n, seed = 740000000 + n×1000 + rep, rep in 0..29.
- Counting: the dense DP of 01-subset-door-law for center and planted
  (numpy uint64). Every DP counter is at most the total number of subsets,
  2^n ≤ 2^40 < 2^64, so no case can overflow and no case is removed from
  the grid; censored_fraction from counter removal is 0 by construction,
  and the report states it.
- door counting: W is astronomically large at n = 40 (about 1.7×10^10), so a
  dense array over sums is impossible and a sparse DP over distinct sums
  explodes. S is counted exactly by meet-in-the-middle (enumerate both
  halves' subset sums, sort, count pairs hitting the target), which returns
  the identical exact S; calibration below checks it against brute force and
  against the dense DP. This changes the counting method for the exploratory
  arm only, not the quantity counted.

## Calibration (first, separate, not in the result)

Run before this declaration was frozen, on separate seeds:

1. n ≤ 14: dense DP matched brute-force counting on 200/200 cases
   (seed 719000001); meet-in-the-middle is checked the same way inside
   run.py before the main run and must match brute force and dense DP.
2. c(W) computed by the formula above for each W and written in this
   declaration before the main run (table above).
3. Discrimination check on separate calibration cases (n = 24, W = 200,
   30 cases, seeds 719100000..719100029): center median r = 1.3122,
   planted median r = 1.2396. Center came out above the planted median, so
   the grid discriminates and the session proceeds.

## Predictions (locked, losable)

- **P1 (constant at the center)**: at the largest n in the grid (n = 40),
  median r for center is within ±0.05 of c(W), for every W:
  W=50: [1.1715, 1.2715]; W=200: [1.1824, 1.2824]; W=1000: [1.1853, 1.2853].
- **P2 (approach)**: |median r − c(W)| for center does not increase with n,
  between the smallest (n = 16) and largest (n = 40) n, for every W.
- **P3 (planted target)**: at n = 40, median r for planted is within ±0.10
  of 0.7965 × c(W) (W=50: 0.9729; W=200: 0.9816; W=1000: 0.9839), and its
  mean is within ±0.10 of c(W) ÷ √2 (W=50: 0.8637; W=200: 0.8714;
  W=1000: 0.8735), for every W.

## Losing conditions

- P1 loses if any W is farther than 0.05 from c(W) at n = 40. Then the
  constant is not what the derivation says.
- P2 loses if the distance from c(W) grows with n. Then the approximation
  is not approaching.
- P3 loses if the planted median or mean is outside its band. Then the
  planted target does not behave as a random point of the distribution.
- Any calibration failure: the run is void, fixed, and re-frozen.

## Numbers in the report

- Per (n, W, version): median r, mean r, the prediction, the difference.
- δ = fraction of cases whose r is outside the prediction band, beside
  censored_fraction at equal size: fraction of cases removed from the grid
  for counter overflow (zero here, stated as zero).
- door in its own section titled exploratory, median r at c = 0.1 per n,
  beside 0.7965 × c(W) for comparison (c(W) at the door's own W).

## Protocol

- This declaration is frozen with a SHA-256 lock (FREEZE.lock) before the
  main run; the lock covers c(W) and the numeric predictions above.
- run.py writes only in its own folder; no device paths.
- A rerun must produce identical S in every case.
- MANIFEST for all files. Reservations last. A try-and-avoid file.
- No publication. No change to the repo owner's words.

## Environment

Python 3.12.3, numpy 1.26.4; everything else standard library.
