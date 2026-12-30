#!/usr/bin/env python3
"""Door-as-relation experiment. Python 3.12, standard library only.

Arms: blind commit, buy information, defer commitment (late capacity L,
premium d), Scope nomination (choose arm by declared parameters only).
Governing number: guaranteed delivered houses (worst fee).
"""
import argparse, csv, itertools, json, math, sys
from collections import defaultdict

def delivered(H, B, p, f, x, extra_cost=0):
    """Pots delivered when x prepared at prep p, fee f, extra sunk cost."""
    if p * x + extra_cost > B:
        return 0, B  # infeasible prep; spend capped reporting
    afford = (B - extra_cost - p * x) // f
    d = min(H, x, afford)
    spend = extra_cost + p * x + f * d
    return d, spend

def blind(H, B, p, fees):
    best = None
    for x in range(H + 1):
        if p * x > B: break
        outs = [delivered(H, B, p, f, x) for f in fees]
        g = min(o[0] for o in outs)
        worst_spend = max(o[1] for o in outs)
        key = (g, tuple(sorted(o[0] for o in outs)), -worst_spend)
        if best is None or key > best[0]:
            best = (key, x, [o[0] for o in outs], worst_spend)
    _, x, outs, ws = best
    return dict(guarantee=min(outs), outcomes=outs, worst_spend=ws, choice=x)

def informed(H, B, p, fees, k):
    outs, spends, choices = [], [], []
    for f in fees:
        best = None
        for x in range(H + 1):
            if p * x + k > B: break
            d, s = delivered(H, B, p, f, x, extra_cost=k)
            key = (d, -s)
            if best is None or key > best[0]:
                best = (key, x, d, s)
        _, x, d, s = best
        outs.append(d); spends.append(s); choices.append(x)
    return dict(guarantee=min(outs), outcomes=outs,
                worst_spend=max(spends), choice=choices)

def defer(H, B, p, fees, d_prem, L):
    best = None
    for x in range(H + 1):
        if p * x > B: break
        outs, spends = [], []
        for f in fees:
            # after f known: add y in [0, L], total t = x + y <= H,
            # cost p*x + (p+d)*y + f*delivered <= B, delivered <= t
            best_f = None
            for y in range(0, min(L, H - x) + 1):
                prep_cost = p * x + (p + d_prem) * y
                if prep_cost > B: break
                afford = (B - prep_cost) // f
                dlv = min(H, x + y, afford)
                spend = prep_cost + f * dlv
                key = (dlv, -spend)
                if best_f is None or key > best_f[0]:
                    best_f = (key, dlv, spend)
            outs.append(best_f[1]); spends.append(best_f[2])
        g = min(outs); ws = max(spends)
        key = (g, tuple(sorted(outs)), -ws)
        if best is None or key > best[0]:
            best = (key, x, outs, ws)
    _, x, outs, ws = best
    return dict(guarantee=min(outs), outcomes=outs, worst_spend=ws, choice=x)

ARMS = ["blind", "info", "defer"]

def nominate(results):
    """Scope nomination: parameters only. Highest guarantee, then lowest
    worst spend, then defer > info > blind (door stays open)."""
    pref = {"defer": 2, "info": 1, "blind": 0}
    return max(ARMS, key=lambda a: (results[a]["guarantee"],
                                    -results[a]["worst_spend"], pref[a]))

# ---------- calibration ----------
def calibration():
    ok = True
    # 1. original river case
    H, B, p, fees = 10, 100, 6, [3, 4, 5]
    b = blind(H, B, p, fees)
    i0 = informed(H, B, p, fees, 0)
    df = defer(H, B, p, fees, 0, 1)
    checks = [
        ("blind guarantee 9", b["guarantee"] == 9),
        ("free info 10/10/9", i0["outcomes"] == [10, 10, 9]),
        ("defer L=1 d=0 10/10/9", df["outcomes"] == [10, 10, 9]),
    ]
    # 2. brute-force cross-check on small grids: exhaustive deferral policy
    mismatches = 0; compared = 0
    for H in (4, 6):
        for p in (3, 5):
            for fees in ([2, 3, 4], [1, 4, 7]):
                for B in (20, 35, 50):
                    for d_prem in (0, 2):
                        for L in (1, 2):
                            got = defer(H, B, p, fees, d_prem, L)["guarantee"]
                            # exhaustive: choose x, then per fee choose y
                            best_g = -1
                            for x in range(H + 1):
                                if p * x > B: break
                                worst = H + 1
                                for f in fees:
                                    best_f = 0
                                    for y in range(min(L, H - x) + 1):
                                        pc = p * x + (p + d_prem) * y
                                        if pc > B: break
                                        dlv = min(H, x + y, (B - pc) // f)
                                        best_f = max(best_f, dlv)
                                    worst = min(worst, best_f)
                                best_g = max(best_g, worst)
                            compared += 1
                            if got != best_g: mismatches += 1
    checks.append((f"brute-force defer matches ({compared} cases)",
                   mismatches == 0))
    # 3. region visibility: arms must differ somewhere in a probe grid
    differ = 0; probe = 0
    for H, p, fees, t in itertools.product(
            (10, 20), (4, 6), ([3, 4, 5], [2, 4, 6]), (0.9, 1.0)):
        B = round(H * (p + fees[1]) * t)
        gs = {blind(H, B, p, fees)["guarantee"],
              informed(H, B, p, fees, 2)["guarantee"],
              defer(H, B, p, fees, 1, max(1, H // 10))["guarantee"]}
        probe += 1
        if len(gs) > 1: differ += 1
    checks.append((f"arms differ in probe region ({differ}/{probe})",
                   differ >= probe // 4))
    for name, passed in checks:
        print(f"calibration: {name}: {'PASS' if passed else 'FAIL'}")
        ok = ok and passed
    return ok

# ---------- main ----------
def main_run():
    rows = []
    for H in (10, 20, 40):
        Ls = sorted({1, math.ceil(H / 10), math.ceil(H / 4)})
        for p, fees, t, k, d_prem, L in itertools.product(
                (4, 6, 8), ([3, 4, 5], [2, 4, 6], [4, 5, 8]),
                (0.85, 0.95, 1.00, 1.05), (0, 1, 2, 5, 10),
                (0, 1, 2, 3), Ls):
            B = round(H * (p + fees[1]) * t)
            res = {
                "blind": blind(H, B, p, fees),
                "info": informed(H, B, p, fees, k),
                "defer": defer(H, B, p, fees, d_prem, L),
            }
            free = informed(H, B, p, fees, 0)
            nom = nominate(res)
            row = dict(H=H, p=p, fees="-".join(map(str, fees)), t=t, B=B,
                       k=k, d=d_prem, L=L,
                       censored=1 if free["guarantee"] < H else 0,
                       nominated=nom)
            for a in ARMS:
                row[f"{a}_g"] = res[a]["guarantee"]
                row[f"{a}_spend"] = res[a]["worst_spend"]
                row[f"{a}_mean"] = round(
                    sum(res[a]["outcomes"]) / len(fees), 4)
            row["nom_g"] = res[nom]["guarantee"]
            rows.append(row)
    return rows

def summarize(rows):
    n = len(rows)
    arms = ARMS + ["nom"]
    agg = {}
    total_houses = sum(r["H"] for r in rows)
    for a in arms:
        unserved = sum(r["H"] - r[f"{a}_g"] for r in rows)
        agg[a] = dict(delta=round(unserved / total_houses, 4),
                      mean_guarantee=round(
                          sum(r[f"{a}_g"] for r in rows) / n, 3))
    censored = round(sum(r["censored"] for r in rows) / n, 4)
    # P1
    p1 = [r for r in rows if r["k"] >= 2 and r["d"] <= 1
          and r["L"] >= math.ceil(r["H"] / 10)]
    p1_ge = sum(1 for r in p1 if r["defer_g"] >= r["info_g"]) / len(p1)
    p1_gt = sum(1 for r in p1 if r["defer_g"] > r["info_g"]) / len(p1)
    # P2
    p2 = [r for r in rows if r["d"] >= 3 or (r["L"] == 1 and r["H"] == 40)]
    p2_eq = sum(1 for r in p2 if r["defer_g"] == r["blind_g"]) / len(p2)
    # P3
    def improv(ts):
        sel = [r for r in rows if r["t"] in ts]
        return sum((r["nom_g"] - r["blind_g"]) / r["H"]
                   for r in sel) / len(sel)
    p3_tight = improv((0.95, 1.00)); p3_loose = improv((0.85, 1.05))
    # nomination distribution + sanity
    nom_dist = defaultdict(int)
    for r in rows: nom_dist[r["nominated"]] += 1
    sanity = all(r["nom_g"] >= max(r["blind_g"], r["info_g"], r["defer_g"])
                 for r in rows)
    # when deferral beats info, by k
    by_k = {}
    for k in (0, 1, 2, 5, 10):
        sel = [r for r in rows if r["k"] == k]
        by_k[str(k)] = dict(
            defer_ge_info=round(
                sum(1 for r in sel if r["defer_g"] >= r["info_g"])
                / len(sel), 4),
            defer_gt_info=round(
                sum(1 for r in sel if r["defer_g"] > r["info_g"])
                / len(sel), 4),
            defer_gt_blind=round(
                sum(1 for r in sel if r["defer_g"] > r["blind_g"])
                / len(sel), 4))
    # deferral value by late capacity share and premium
    by_d = {}
    for d in (0, 1, 2, 3):
        sel = [r for r in rows if r["d"] == d]
        by_d[str(d)] = round(
            sum(1 for r in sel if r["defer_g"] > r["blind_g"]) / len(sel), 4)
    return dict(
        scenarios=n, arms=agg, censored_fraction=censored,
        delta_max_nomination=0.10,
        nomination_within_delta_max=agg["nom"]["delta"] <= 0.10,
        P1=dict(scenarios=len(p1), defer_ge_info=round(p1_ge, 4),
                defer_gt_info=round(p1_gt, 4),
                holds=p1_ge >= 0.60 and p1_gt >= 0.15,
                losing_triggered=p1_ge < 0.50 or p1_gt < 0.05),
        P2=dict(scenarios=len(p2), defer_eq_blind=round(p2_eq, 4),
                holds=p2_eq >= 0.80, losing_triggered=p2_eq < 0.60),
        P3=dict(improvement_tight=round(p3_tight, 4),
                improvement_loose=round(p3_loose, 4),
                holds=p3_tight > p3_loose,
                losing_triggered=p3_tight <= p3_loose),
        nomination_distribution=dict(nom_dist),
        sanity_nomination_dominates=sanity,
        by_info_fee=by_k, defer_gt_blind_by_premium=by_d)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--calibration", action="store_true")
    ap.add_argument("--out-prefix", default="results")
    args = ap.parse_args()
    if args.calibration:
        sys.exit(0 if calibration() else 1)
    if not calibration():
        print("calibration failed; main run refused", file=sys.stderr)
        sys.exit(1)
    rows = main_run()
    summary = summarize(rows)
    with open(f"{args.out_prefix}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    with open(f"{args.out_prefix}.json", "w") as fh:
        json.dump(summary, fh, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
