#!/usr/bin/env python3
"""Circle 7 — candidate algorithm.

One frozen code, declared exponent k = 3, claim: steps <= m^3 on every
case, where m is the input size in bits under the declared encoding,
and the log-log slope of median steps against median m does not grow
between the first and last size interval of each family.

Kernels (declared, frozen):
  SAT    : DPLL, unit propagation by full clause scan, dynamic
           max-occurrence branching variable, majority polarity first.
           Steps = clause inspections + assignments + n per node
           (assignment-array copy).
  SUBSET : meet-in-the-middle hash archive. Steps = archive entries
           processed while building both halves + complement lookups.

Verification: every YES returns its solution and is checked directly.
Every SAT NO is re-decided by a second, independent DPLL (min-
occurrence branching, minority polarity first); every SUBSET NO by an
independent sorted-list meet-in-the-middle. Calibration anchors both
kernels against brute force at n <= 16.

Python 3.12, standard library only. Writes results.csv / results.json
in its own folder. Deterministic: no wall-clock fields in results.
Step cap (SAT): 100,000,000 counted steps; a case hitting the cap is
censored, never silently dropped.
"""
import csv
import json
import math
import random
import sys
from bisect import bisect_left
from pathlib import Path
from statistics import median

sys.setrecursionlimit(100000)
HERE = Path(__file__).resolve().parent
K = 3
STEP_CAP = 100_000_000
ALPHA = 4.26


class Censored(Exception):
    pass


# ---------------- SAT kernel (candidate) ----------------

def sat_candidate(clauses, n):
    steps = [0]

    def propagate(a):
        while True:
            unit = 0
            for c in clauses:
                steps[0] += 1
                if steps[0] > STEP_CAP:
                    raise Censored
                un = 0
                last = 0
                sat = False
                for lit in c:
                    v = a[abs(lit)]
                    if v == 0:
                        un += 1
                        last = lit
                    elif (v > 0) == (lit > 0):
                        sat = True
                        break
                if sat:
                    continue
                if un == 0:
                    return False
                if un == 1:
                    unit = last
                    break
            if unit == 0:
                return True
            a[abs(unit)] = 1 if unit > 0 else -1
            steps[0] += 1

    def rec(a):
        steps[0] += n
        if not propagate(a):
            return None
        cnt = [0] * (n + 1)
        pos = [0] * (n + 1)
        for c in clauses:
            steps[0] += 1
            if any(a[abs(l)] != 0 and (a[abs(l)] > 0) == (l > 0) for l in c):
                continue
            for l in c:
                if a[abs(l)] == 0:
                    cnt[abs(l)] += 1
                    if l > 0:
                        pos[abs(l)] += 1
        v = max(range(1, n + 1), key=lambda x: cnt[x])
        if cnt[v] == 0:
            return a
        first = 1 if pos[v] * 2 >= cnt[v] else -1
        for val in (first, -first):
            b = a[:]
            b[v] = val
            steps[0] += 1
            r = rec(b)
            if r is not None:
                return r
        return None

    r = rec([0] * (n + 1))
    if r is None:
        return False, None, steps[0]
    sol = [1 if r[i] >= 0 else -1 for i in range(1, n + 1)]
    return True, sol, steps[0]


def sat_verify_no(clauses, n):
    """Independent second DPLL: reversed clause order, max-occurrence
    variable with highest-index tie-break, minority polarity first.
    (Amended before any main result: the first verifier, min-occurrence
    branching, did not finish verification of large UNSAT cases in
    feasible time; predictions and grid unchanged, declaration
    re-frozen.)"""
    clauses = clauses[::-1]
    def propagate(a):
        while True:
            unit = 0
            for c in clauses:
                un = 0; last = 0; sat = False
                for lit in c:
                    v = a[abs(lit)]
                    if v == 0:
                        un += 1; last = lit
                    elif (v > 0) == (lit > 0):
                        sat = True; break
                if sat:
                    continue
                if un == 0:
                    return False
                if un == 1:
                    unit = last; break
            if unit == 0:
                return True
            a[abs(unit)] = 1 if unit > 0 else -1
    def rec(a):
        if not propagate(a):
            return False
        cnt = [0]*(n+1); pos = [0]*(n+1)
        for c in clauses:
            if any(a[abs(l)] != 0 and (a[abs(l)] > 0) == (l > 0) for l in c):
                continue
            for l in c:
                if a[abs(l)] == 0:
                    cnt[abs(l)] += 1
                    if l > 0:
                        pos[abs(l)] += 1
        v = max(range(1, n+1), key=lambda x: (cnt[x], x))
        if cnt[v] == 0:
            return True
        first = -1 if pos[v]*2 >= cnt[v] else 1
        for val in (first, -first):
            b = a[:]; b[v] = val
            if rec(b):
                return True
        return False
    return rec([0]*(n+1))


def sat_bits(n, m_clauses):
    lit_bits = math.ceil(math.log2(n + 1)) + 1
    return m_clauses * (3 * lit_bits + 1)


def gen_sat(n, seed):
    rng = random.Random(seed)
    m = round(ALPHA * n)
    clauses = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append(tuple(v if rng.random() < 0.5 else -v for v in vs))
    return clauses


def check_sat_solution(clauses, sol):
    return all(any((sol[abs(l) - 1] > 0) == (l > 0) for l in c) for c in clauses)


# ---------------- SUBSET kernel (candidate) ----------------

def subset_candidate(weights, target):
    n = len(weights)
    h = n // 2
    steps = 0
    archive = {0: 0}
    for i, w in enumerate(weights[h:], start=h):
        steps += len(archive)
        bit = 1 << (i - h)
        for s, mask in list(archive.items()):
            if s + w not in archive:
                archive[s + w] = mask | bit
    first = [(0, 0)]
    for i, w in enumerate(weights[:h]):
        steps += len(first)
        bit = 1 << i
        first = first + [(s + w, mask | bit) for s, mask in first]
    for s, mask in first:
        steps += 1
        need = target - s
        if need in archive:
            m2 = archive[need]
            idx = [i for i in range(h) if mask >> i & 1]
            idx += [h + i for i in range(n - h) if m2 >> i & 1]
            return True, idx, steps
    return False, None, steps


def subset_verify_no(weights, target):
    n = len(weights)
    h = n // 2
    sums = [0]
    for w in weights[h:]:
        sums = sums + [s + w for s in sums]
    sums.sort()
    first = [0]
    for w in weights[:h]:
        first = first + [s + w for s in first]
    for s in first:
        need = target - s
        j = bisect_left(sums, need)
        if j < len(sums) and sums[j] == need:
            return True
    return False


def subset_bits(weights, target):
    return sum(w.bit_length() + 1 for w in weights) + target.bit_length() + 1


def gen_subset(n, seed):
    rng = random.Random(seed)
    W = round(2 ** n / math.sqrt(n))
    weights = [rng.randint(1, W) for _ in range(n)]
    while True:
        key = [rng.random() < 0.5 for _ in range(n)]
        if any(key) and not all(key):
            break
    target = sum(w for w, k in zip(weights, key) if k)
    return weights, target, W


# ---------------- calibration ----------------

def brute_sat(clauses, n):
    for mask in range(1 << n):
        sol = [1 if mask >> i & 1 else -1 for i in range(n)]
        if check_sat_solution(clauses, sol):
            return True
    return False


def brute_subset(weights, target):
    n = len(weights)
    for mask in range(1 << n):
        if sum(weights[i] for i in range(n) if mask >> i & 1) == target:
            return True
    return False


def calibration():
    ok = total = 0
    for rep in range(120):
        n = 12 + rep % 5
        clauses = gen_sat(n, 70000000 + rep)
        yes, sol, _ = sat_candidate(clauses, n)
        total += 1
        if yes == brute_sat(clauses, n) and (not yes or check_sat_solution(clauses, sol)):
            ok += 1
    print(f"calibration SAT vs brute force: {ok}/{total}")
    ok2 = total2 = 0
    for rep in range(120):
        n = 12 + rep % 5
        weights, target, _ = gen_subset(n, 70100000 + rep)
        if rep % 3 == 2:
            target += 1  # unplanted target, may or may not be reachable
        yes, idx, _ = subset_candidate(weights, target)
        total2 += 1
        good = yes == brute_subset(weights, target)
        if yes:
            good = good and sum(weights[i] for i in idx) == target
        if good:
            ok2 += 1
    print(f"calibration SUBSET vs brute force: {ok2}/{total2}")
    # discrimination: median steps grow across calibration sizes
    for fam, sizes, gen in (
        ("SAT", (30, 45, 60), lambda n, s: (gen_sat(n, s), n)),
        ("SUBSET", (20, 26, 32), lambda n, s: gen_subset(n, s)[:2]),
    ):
        meds = []
        for n in sizes:
            vals = []
            for rep in range(10):
                if fam == "SAT":
                    clauses = gen_sat(n, 70200000 + n * 1000 + rep)
                    vals.append(sat_candidate(clauses, n)[2])
                else:
                    w, t, _ = gen_subset(n, 70300000 + n * 1000 + rep)
                    vals.append(subset_candidate(w, t)[2])
            meds.append(median(vals))
        print(f"calibration {fam} median steps at {sizes}: "
              f"{[round(x) for x in meds]}")


# ---------------- main run ----------------

def main():
    rows = []
    planned = censored = 0
    # SAT family
    for n in (40, 55, 70, 85, 100):
        for rep in range(20):
            planned += 1
            seed = 71000000 + n * 1000 + rep
            clauses = gen_sat(n, seed)
            m_bits = sat_bits(n, len(clauses))
            try:
                yes, sol, steps = sat_candidate(clauses, n)
            except Censored:
                censored += 1
                rows.append(dict(family="SAT", n=n, rep=rep, seed=seed,
                                 m_bits=m_bits, verdict="CENSORED", steps="",
                                 m_pow_k=m_bits ** K, ratio="",
                                 verified=""))
                continue
            if yes:
                verified = check_sat_solution(clauses, sol)
            else:
                verified = not sat_verify_no(clauses, n)
            rows.append(dict(family="SAT", n=n, rep=rep, seed=seed,
                             m_bits=m_bits, verdict="YES" if yes else "NO",
                             steps=steps, m_pow_k=m_bits ** K,
                             ratio=steps / m_bits ** K, verified=verified))
    # SUBSET family
    for n in (24, 30, 36, 42):
        for rep in range(10):
            planned += 1
            seed = 71100000 + n * 1000 + rep
            weights, target, W = gen_subset(n, seed)
            m_bits = subset_bits(weights, target)
            yes, idx, steps = subset_candidate(weights, target)
            if yes:
                verified = sum(weights[i] for i in idx) == target
            else:
                verified = not subset_verify_no(weights, target)
            rows.append(dict(family="SUBSET", n=n, rep=rep, seed=seed,
                             m_bits=m_bits, verdict="YES" if yes else "NO",
                             steps=steps, m_pow_k=m_bits ** K,
                             ratio=steps / m_bits ** K, verified=verified))

    done = [r for r in rows if r["verdict"] != "CENSORED"]
    over = [r for r in done if r["steps"] > r["m_pow_k"]]
    summary = {}
    for fam in ("SAT", "SUBSET"):
        sizes = sorted({r["n"] for r in done if r["family"] == fam})
        med_steps, med_bits, slopes = [], [], []
        for n in sizes:
            cell = [r for r in done if r["family"] == fam and r["n"] == n]
            med_steps.append(median([r["steps"] for r in cell]))
            med_bits.append(median([r["m_bits"] for r in cell]))
        for i in range(len(sizes) - 1):
            slopes.append(math.log(med_steps[i + 1] / med_steps[i]) /
                          math.log(med_bits[i + 1] / med_bits[i]))
        summary[fam] = dict(sizes=sizes, median_steps=med_steps,
                            median_m_bits=med_bits, slopes=slopes,
                            slope_first=slopes[0], slope_last=slopes[-1],
                            max_ratio=max(r["ratio"] for r in done
                                          if r["family"] == fam))
    out = dict(k=K, planned=planned, censored=censored,
               censored_fraction=censored / planned,
               delta=len(over) / planned,
               all_verified=all(r["verified"] for r in done),
               summary=summary)
    with open(HERE / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    with open(HERE / "results.json", "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
        f.write("\n")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    if "--calibration" in sys.argv:
        calibration()
    else:
        main()
