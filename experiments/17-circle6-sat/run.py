#!/usr/bin/env python3
"""Circle 6 — SAT door law. Python 3.12, standard library only.

Planted 3-SAT: key uniform; each clause 3 distinct variables, signs
uniform, kept only if the key satisfies it (same generator as
experiment 03-two-directions). Exact solution count S by assignment
bitmask (one bit per assignment, AND of clause masks).

Predictions per case (n, m):
  naive  = 2^n * (7/8)^m + 1          (first moment, unconditioned)
  exact  = sum_d C(n,d) p_d^m          (exact mean under this generator)
           p_0 = 1; p_d = 1 - (1 - C(n-d,3)/C(n,3)) / 7  for d >= 1
           (an assignment at Hamming distance d from the key falsifies
           a kept clause with probability (1 - C(n-d,3)/C(n,3))/7)
"""
import csv
import json
import math
import random
import statistics
import sys
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
NS = [16, 20, 24]
ALPHAS = [2.0, 3.0, 3.5, 4.26, 5.0, 6.0]
REPS_MAIN = 100
REPS_CAL = 30
SEED_MAIN = 61000000
SEED_CAL = 60000000


def var_masks(n):
    """masks[v]: bit a set iff assignment a sets variable v. negs: complement."""
    N = 1 << n
    ALL = (1 << N) - 1
    masks, negs = [], []
    for v in range(n):
        block = 1 << v
        mm = ((1 << block) - 1) << block
        size = block * 2
        while size < N:
            mm |= mm << size
            size *= 2
        masks.append(mm)
        negs.append(ALL ^ mm)
    return masks, negs, ALL


def gen_clauses(n, m, rng):
    key = [rng.random() < 0.5 for _ in range(n)]
    clauses = []
    while len(clauses) < m:
        vs = rng.sample(range(n), 3)
        lits = [(v, rng.random() < 0.5) for v in vs]
        if any(key[v] == s for v, s in lits):
            clauses.append(lits)
    return clauses, key


def count_bitmask(clauses, masks, negs, ALL):
    acc = ALL
    for cl in clauses:
        cm = 0
        for v, s in cl:
            cm |= masks[v] if s else negs[v]
        acc &= cm
        if acc == 0:
            break
    return acc.bit_count()


def count_brute(clauses, n):
    S = 0
    for a in range(1 << n):
        if all(any(((a >> v) & 1) == (1 if s else 0) for v, s in cl)
               for cl in clauses):
            S += 1
    return S


def predictions(n, m):
    naive = 2 ** n * (7 / 8) ** m + 1
    exact = 0.0
    for d in range(n + 1):
        if d == 0:
            p = 1.0
        else:
            q = comb(n - d, 3) / comb(n, 3) if n - d >= 3 else 0.0
            p = 1 - (1 - q) / 7
        exact += comb(n, d) * p ** m
    return naive, exact


def run_grid(seed_base, reps):
    rows = []
    cell = 0
    for n in NS:
        masks, negs, ALL = var_masks(n)
        for alpha in ALPHAS:
            m = round(alpha * n)
            naive, exact = predictions(n, m)
            for rep in range(reps):
                rng = random.Random(seed_base + cell * 1000 + rep)
                clauses, key = gen_clauses(n, m, rng)
                S = count_bitmask(clauses, masks, negs, ALL)
                rows.append(dict(n=n, alpha=alpha, m=m, rep=rep, S=S,
                                 naive=naive, exact_mean=exact))
            cell += 1
    return rows


def summarize(rows):
    out = []
    for n in NS:
        for alpha in ALPHAS:
            sub = [r for r in rows if r["n"] == n and r["alpha"] == alpha]
            Ss = [r["S"] for r in sub]
            naive, exact = sub[0]["naive"], sub[0]["exact_mean"]
            med, mean = statistics.median(Ss), statistics.mean(Ss)
            out.append(dict(
                n=n, alpha=alpha, m=sub[0]["m"], reps=len(sub),
                median_S=med, mean_S=mean,
                q1_S=statistics.quantiles(Ss, n=4)[0],
                q3_S=statistics.quantiles(Ss, n=4)[2],
                min_S=min(Ss), max_S=max(Ss),
                naive=naive, exact_mean=exact,
                median_over_naive=med / naive,
                median_over_exact=med / exact,
                mean_over_exact=mean / exact,
                frac_S_eq_1=sum(1 for s in Ss if s == 1) / len(Ss),
            ))
    return out


def calibration():
    # 1) bitmask counter vs brute force, n <= 14
    ok = tot = 0
    for n in [10, 12, 14]:
        masks, negs, ALL = var_masks(n)
        for rep in range(40):
            rng = random.Random(59000000 + n * 1000 + rep)
            m = round(4.26 * n)
            clauses, _ = gen_clauses(n, m, rng)
            tot += 1
            ok += count_bitmask(clauses, masks, negs, ALL) == count_brute(clauses, n)
    print(f"counter check: {ok}/{tot} match brute force at n<=14")
    # 2) calibration grid, separate seeds
    rows = run_grid(SEED_CAL, REPS_CAL)
    for c in summarize(rows):
        print(f"n={c['n']} alpha={c['alpha']} m={c['m']} medS={c['median_S']} "
              f"meanS={c['mean_S']:.2f} naive={c['naive']:.2f} "
              f"exact={c['exact_mean']:.2f} med/naive={c['median_over_naive']:.3f} "
              f"med/exact={c['median_over_exact']:.3f} "
              f"mean/exact={c['mean_over_exact']:.3f} frac1={c['frac_S_eq_1']:.3f}")


def main():
    rows = run_grid(SEED_MAIN, REPS_MAIN)
    cells = summarize(rows)
    with open(HERE / "results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "alpha", "m", "rep", "S", "naive", "exact_mean"])
        for r in rows:
            w.writerow([r["n"], r["alpha"], r["m"], r["rep"], r["S"],
                        f"{r['naive']:.6f}", f"{r['exact_mean']:.6f}"])
    # delta: cases whose S is outside a factor 3 of the exact mean
    outside = sum(1 for r in rows
                  if not (r["exact_mean"] / 3 <= r["S"] <= 3 * r["exact_mean"]))
    summary = dict(cells=cells, cases=len(rows),
                   delta_factor3=outside / len(rows),
                   censored_fraction=0.0)
    with open(HERE / "results.json", "w") as f:
        json.dump(summary, f, indent=1)
    for c in cells:
        print(f"n={c['n']} alpha={c['alpha']} m={c['m']} medS={c['median_S']} "
              f"meanS={c['mean_S']:.2f} naive={c['naive']:.2f} "
              f"exact={c['exact_mean']:.2f} med/naive={c['median_over_naive']:.3f} "
              f"med/exact={c['median_over_exact']:.3f} "
              f"mean/exact={c['mean_over_exact']:.3f} frac1={c['frac_S_eq_1']:.3f}")
    print(f"cases={len(rows)} delta(factor3)={outside/len(rows):.4f} "
          f"censored_fraction=0.0000")


if __name__ == "__main__":
    if "--calibration" in sys.argv:
        calibration()
    else:
        main()
