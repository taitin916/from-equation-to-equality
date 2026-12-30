#!/usr/bin/env python3
"""Information-if-cheap rule experiment. Python 3.12, stdlib only.

Choice by full outcome vector; guarantee only an acceptance condition.
Rule: buy information if k <= H/10 else defer.
"""
import argparse, csv, itertools, json, math, sys
from collections import defaultdict

def delivered(H, B, p, f, x, extra=0):
    if p * x + extra > B:
        return 0, B
    afford = (B - extra - p * x) // f
    d = min(H, x, afford)
    return d, extra + p * x + f * d

def blind(H, B, p, fees):
    best = None
    for x in range(H + 1):
        if p * x > B: break
        outs = [delivered(H, B, p, f, x) for f in fees]
        o = [a[0] for a in outs]; ws = max(a[1] for a in outs)
        key = (tuple(sorted(o)), -ws)
        if best is None or key > best[0]:
            best = (key, o, ws)
    _, o, ws = best
    return dict(outcomes=o, guarantee=min(o), worst_spend=ws)

def informed(H, B, p, fees, k):
    outs, spends = [], []
    for f in fees:
        best = None
        for x in range(H + 1):
            if p * x + k > B: break
            d, s = delivered(H, B, p, f, x, k)
            if best is None or (d, -s) > best[0]:
                best = ((d, -s), d, s)
        outs.append(best[1]); spends.append(best[2])
    return dict(outcomes=outs, guarantee=min(outs), worst_spend=max(spends))

def defer(H, B, p, fees, d_prem, L):
    best = None
    for x in range(H + 1):
        if p * x > B: break
        outs, spends = [], []
        for f in fees:
            bf = None
            for y in range(min(L, H - x) + 1):
                pc = p * x + (p + d_prem) * y
                if pc > B: break
                dlv = min(H, x + y, (B - pc) // f)
                spend = pc + f * dlv
                if bf is None or (dlv, -spend) > bf[0]:
                    bf = ((dlv, -spend), dlv, spend)
            outs.append(bf[1]); spends.append(bf[2])
        ws = max(spends)
        key = (tuple(sorted(outs)), -ws)
        if best is None or key > best[0]:
            best = (key, outs, ws)
    _, o, ws = best
    return dict(outcomes=o, guarantee=min(o), worst_spend=ws)

def accepted(arm, blind_res):
    """Guarantee filter: fall back to blind if worst case is worse."""
    if arm["guarantee"] >= blind_res["guarantee"]:
        return arm, False
    return blind_res, True

def calibration():
    ok = True
    H, B, p, fees = 10, 100, 6, [3, 4, 5]
    b = blind(H, B, p, fees); i0 = informed(H, B, p, fees, 0)
    df = defer(H, B, p, fees, 0, 1)
    checks = [("blind guarantee 9", b["guarantee"] == 9),
              ("free info 10/10/9", i0["outcomes"] == [10, 10, 9]),
              ("defer 10/10/9", df["outcomes"] == [10, 10, 9])]
    mism = comp = 0
    for H in (4, 6):
        for p in (3, 5):
            for fees in ([2, 3, 4], [1, 4, 7]):
                for B in (20, 35, 50):
                    for d_prem in (0, 2):
                        for L in (1, 2):
                            got = defer(H, B, p, fees, d_prem, L)["guarantee"]
                            best_g = -1
                            for x in range(H + 1):
                                if p * x > B: break
                                worst = H + 1
                                for f in fees:
                                    bf = 0
                                    for y in range(min(L, H - x) + 1):
                                        pc = p * x + (p + d_prem) * y
                                        if pc > B: break
                                        bf = max(bf, min(H, x + y, (B - pc) // f))
                                    worst = min(worst, bf)
                                best_g = max(best_g, worst)
                            comp += 1
                            mism += got != best_g
    checks.append((f"brute-force defer ({comp})", mism == 0))
    differ = probe = 0
    for H, p, fees, t, k in itertools.product(
            (10, 20), (4, 6), ([3, 4, 5], [2, 4, 6]), (0.9, 1.0), (1, 10)):
        B = round(H * (p + fees[1]) * t)
        mi = sum(informed(H, B, p, fees, k)["outcomes"]) / 3
        md = sum(defer(H, B, p, fees, 1, max(1, H // 10))["outcomes"]) / 3
        probe += 1; differ += mi != md
    checks.append((f"info/defer differ in probe ({differ}/{probe})",
                   differ >= probe // 4))
    for name, passed in checks:
        print(f"calibration: {name}: {'PASS' if passed else 'FAIL'}")
        ok = ok and passed
    return ok

KS = (0, 1, 2, 3, 5, 8, 10, 15, 20)
STRATS = ("blind", "always_info", "always_defer", "rule", "nomination")

def main_run():
    rows = []
    for H in (10, 20, 40):
        Ls = sorted({1, math.ceil(H / 10), math.ceil(H / 4)})
        for p, fees, t, k, d_prem, L in itertools.product(
                (4, 6, 8), ([3, 4, 5], [2, 4, 6], [4, 5, 8]),
                (0.85, 0.95, 1.00, 1.05), KS, (0, 1, 2, 3), Ls):
            B = round(H * (p + fees[1]) * t)
            b = blind(H, B, p, fees)
            info_raw = informed(H, B, p, fees, k)
            dfr = defer(H, B, p, fees, d_prem, L)
            free = informed(H, B, p, fees, 0)
            info, info_filtered = accepted(info_raw, b)
            rule_choice = "info" if k <= H / 10 else "defer"
            rule_raw = info_raw if rule_choice == "info" else dfr
            rule, rule_filtered = accepted(rule_raw, b)
            nom = max((b, info, dfr),
                      key=lambda a: (sum(a["outcomes"]),
                                     tuple(sorted(a["outcomes"])),
                                     -a["worst_spend"]))
            res = dict(blind=b, always_info=info, always_defer=dfr,
                       rule=rule, nomination=nom)
            row = dict(H=H, p=p, fees="-".join(map(str, fees)), t=t, B=B,
                       k=k, d=d_prem, L=L, rule_choice=rule_choice,
                       info_filtered=int(info_filtered),
                       rule_filtered=int(rule_filtered),
                       free_mean_frac=round(
                           sum(free["outcomes"]) / (3 * H), 6))
            for s in STRATS:
                row[f"{s}_mean_frac"] = round(
                    sum(res[s]["outcomes"]) / (3 * H), 6)
                row[f"{s}_guarantee"] = res[s]["guarantee"]
            rows.append(row)
    return rows

def summarize(rows):
    n = len(rows)
    agg = {}
    censored = 1 - sum(r["free_mean_frac"] for r in rows) / n
    for s in STRATS:
        mean = sum(r[f"{s}_mean_frac"] for r in rows) / n
        agg[s] = dict(mean_served=round(mean, 6),
                      delta=round(1 - mean, 6),
                      censored_fraction=round(censored, 6))
    # deferral minus information (raw arms via strategies; always_defer
    # unfiltered equals raw, always_info filtered) by k and by H,k
    by_k, by_hk = {}, {}
    for k in KS:
        sel = [r for r in rows if r["k"] == k]
        by_k[str(k)] = round(sum(
            r["always_defer_mean_frac"] - r["always_info_mean_frac"]
            for r in sel) / len(sel), 6)
    crossover = {}
    for H in (10, 20, 40):
        star = None
        for k in KS:
            sel = [r for r in rows if r["H"] == H and r["k"] == k]
            diff = sum(r["always_defer_mean_frac"]
                       - r["always_info_mean_frac"] for r in sel) / len(sel)
            by_hk[f"H{H}_k{k}"] = round(diff, 6)
            if star is None and diff >= 0:
                star = k
        crossover[str(H)] = star
    rule_mean = agg["rule"]["mean_served"]
    best_always = max(agg["always_info"]["mean_served"],
                      agg["always_defer"]["mean_served"])
    filt = [r for r in rows if r["k"] >= 5]
    filt_share = sum(r["info_filtered"] for r in filt) / len(filt)
    stars = [crossover[str(H)] for H in (10, 20, 40)]
    return dict(
        scenarios=n, strategies=agg,
        defer_minus_info_by_k=by_k,
        defer_minus_info_by_H_k=by_hk,
        crossover_k_star=crossover,
        P1=dict(rule_minus_best_always=round(rule_mean - best_always, 6),
                holds=rule_mean - best_always >= 0.002,
                losing_triggered=rule_mean <= best_always),
        P2=dict(diff_k01=round((by_k["0"] + by_k["1"]) / 2, 6),
                diff_k1520=round((by_k["15"] + by_k["20"]) / 2, 6),
                holds=by_k["0"] < 0 and by_k["1"] < 0
                and by_k["15"] > 0 and by_k["20"] > 0),
        P3=dict(k_star=stars,
                holds=all(s is not None for s in stars)
                and stars == sorted(stars),
                losing_triggered=any(s is None for s in stars)
                or stars != sorted(stars)),
        P4=dict(info_filtered_share_k_ge_5=round(filt_share, 6),
                holds=filt_share >= 0.05),
        sanity_nomination_dominates=all(
            r["nomination_mean_frac"] >= max(
                r[f"{s}_mean_frac"] for s in STRATS[:4]) - 1e-9
            for r in rows))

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
    rows = main_run(); summary = summarize(rows)
    with open(f"{args.out_prefix}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    with open(f"{args.out_prefix}.json", "w") as fh:
        json.dump(summary, fh, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
