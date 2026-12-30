import random, json, csv, statistics, math
from pathlib import Path
import numpy as np

# Python 3.12.3, numpy 1.26.4; rest standard library.
# Door constant II (conditional variance), declaration frozen in
# DECLARATION-EN.md / FREEZE.lock before the main run.
# Dense DP counting as in the previous session (uint64; every counter
# <= 2^n <= 2^40 < 2^64, so nothing overflows, nothing removed for counters).

HERE = Path(__file__).parent
NS = [16, 20, 24, 28, 32, 36, 40]
WS = [50, 200, 1000]
REPS = 100

# Previous session pooled center median r per W (calibration check only).
PREVIOUS_CENTER_MEDIAN = {
    50: 1.2700336474,
    200: 1.2886616999,
    1000: 1.2911962562,
}


def constants(W):
    Ex = (W + 1) / 2
    Ex2 = (W + 1) * (2 * W + 1) / 6
    Var = Ex2 - Ex ** 2
    V = Ex2 / 2 - Ex ** 2 / 4
    c = W / math.sqrt(2 * math.pi * V)
    k = math.sqrt(V / (Ex2 / 4))
    s2 = Var / Ex2
    return dict(Ex=Ex, Ex2=Ex2, Var=Var, V=V, c=c, k=k, s2=s2)


def predictions(W):
    ct = constants(W)
    c, k, s2 = ct["c"], ct["k"], ct["s2"]
    return {
        "center": dict(mean=c * k / math.sqrt(1 + s2),
                       median=c * k * math.exp(-0.4549 * s2 / 2)),
        "planted": dict(median=c * k * 0.7965,
                        mean=c * k / math.sqrt(2)),
    }


def dp_dense(weights, target):
    counts = np.zeros(target + 1, dtype=np.uint64)
    counts[0] = 1
    for wi in weights:
        if wi <= target:
            counts[wi:] = counts[wi:] + counts[: target + 1 - wi]
    return int(counts[target])


def calibration():
    rng = random.Random(819000001)
    for _ in range(200):
        n = rng.randint(1, 14)
        W = rng.choice(WS)
        w = [rng.randint(1, W) for _ in range(n)]
        t = rng.randint(0, sum(w))
        brute = sum(1 for mask in range(1 << n)
                    if sum(w[i] for i in range(n) if mask >> i & 1) == t)
        assert dp_dense(w, t) == brute
    print("calibration ok: dense DP matches brute force (200 cases, n <= 14)")
    for W in WS:
        pred = predictions(W)["center"]["median"]
        prev = PREVIOUS_CENTER_MEDIAN[W]
        print(f"calibration W={W}: previous pooled center median {prev:.10f}, "
              f"corrected prediction {pred:.10f}, diff {prev - pred:+.4f}")
        assert abs(prev - pred) <= 0.04


def main():
    calibration()
    rows = []
    for wi, W in enumerate(WS):
        ct = constants(W)
        pred = predictions(W)
        for n in NS:
            for rep in range(REPS):
                seed = 830000000 + wi * 1000000 + n * 1000 + rep
                rng = random.Random(seed)
                w = [rng.randint(1, W) for _ in range(n)]
                key = [rng.random() < 0.5 for _ in range(n)]
                if not any(key):
                    key[0] = True
                g = 0
                for x in w:
                    g = math.gcd(g, x)
                mu_c = sum(w) / 2
                sigma_c = math.sqrt(sum(x * x for x in w) / 4)
                targets = {
                    "center": round(n * ct["Ex"] / 2),
                    "planted": sum(x for x, kk in zip(w, key) if kk),
                }
                door_S = (1 << n) / (W * math.sqrt(n))
                for version, target in targets.items():
                    S = dp_dense(w, target)
                    if target % g != 0:
                        S_pred = 0.0
                        q = None
                        removed = "g_does_not_divide_target"
                    else:
                        S_pred = (g * (1 << n) / (sigma_c * math.sqrt(2 * math.pi))
                                  * math.exp(-((target - mu_c) ** 2)
                                             / (2 * sigma_c ** 2)))
                        q = S / S_pred
                        removed = ""
                    rows.append(dict(
                        version=version, n=n, W=W, seed=seed, target=target,
                        S=S, mu_c=mu_c, sigma_c=sigma_c, g=g, S_pred=S_pred,
                        q=q, door_predicted_S=door_S, r=S / door_S,
                        c_W=ct["c"], k_W=ct["k"], s2_W=ct["s2"],
                        prediction_r_median=pred[version]["median"],
                        prediction_r_mean=pred[version]["mean"],
                        removed_reason=removed,
                    ))
            print("done", W, n, flush=True)

    with open(HERE / "results.json", "w") as f:
        json.dump(rows, f, indent=1)
    with open(HERE / "results.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)

    def sub(version=None, W=None, n=None, n_min=None):
        out = rows
        if version is not None:
            out = [r for r in out if r["version"] == version]
        if W is not None:
            out = [r for r in out if r["W"] == W]
        if n is not None:
            out = [r for r in out if r["n"] == n]
        if n_min is not None:
            out = [r for r in out if r["n"] >= n_min]
        return out

    print("\nper-cell: version W n med_q mean_q med_r mean_r pred_med_r diff_med_r pred_mean_r diff_mean_r")
    for version in ["center", "planted"]:
        for W in WS:
            for n in NS:
                cell = sub(version, W, n)
                qs = [r["q"] for r in cell if r["q"] is not None]
                med_r = statistics.median(r["r"] for r in cell)
                mean_r = statistics.mean(r["r"] for r in cell)
                print(version, W, n,
                      f"{statistics.median(qs):.4f}", f"{statistics.mean(qs):.4f}",
                      f"{med_r:.4f}", f"{mean_r:.4f}",
                      f"{cell[0]['prediction_r_median']:.4f}",
                      f"{med_r - cell[0]['prediction_r_median']:+.4f}",
                      f"{cell[0]['prediction_r_mean']:.4f}",
                      f"{mean_r - cell[0]['prediction_r_mean']:+.4f}")

    print("\nP1 pooled n>=24 median q (band 1 +- 0.02):")
    for version in ["center", "planted"]:
        for W in WS:
            qs = [r["q"] for r in sub(version, W, n_min=24) if r["q"] is not None]
            med = statistics.median(qs)
            print(version, W, f"median_q={med:.6f}", f"diff={med - 1:+.6f}",
                  "PASS" if abs(med - 1) <= 0.02 else "LOSE", f"cases={len(qs)}")

    print("\nP2 |median q - 1| n=24 -> n=40 (must not grow):")
    for version in ["center", "planted"]:
        for W in WS:
            d = {}
            for n in [24, 40]:
                qs = [r["q"] for r in sub(version, W, n) if r["q"] is not None]
                d[n] = abs(statistics.median(qs) - 1)
            print(version, W, f"n24={d[24]:.6f}", f"n40={d[40]:.6f}",
                  "PASS" if d[40] <= d[24] else "LOSE")

    print("\nP3/P4 pooled all n (band +-0.04):")
    for version in ["center", "planted"]:
        for W in WS:
            cell = sub(version, W)
            med_r = statistics.median(r["r"] for r in cell)
            mean_r = statistics.mean(r["r"] for r in cell)
            pm = cell[0]["prediction_r_median"]
            pa = cell[0]["prediction_r_mean"]
            print(version, W,
                  f"median_r={med_r:.6f} pred={pm:.6f} diff={med_r - pm:+.6f}",
                  "PASS" if abs(med_r - pm) <= 0.04 else "LOSE",
                  f"| mean_r={mean_r:.6f} pred={pa:.6f} diff={mean_r - pa:+.6f}",
                  "PASS" if abs(mean_r - pa) <= 0.04 else "LOSE",
                  f"cases={len(cell)}")

    print("\ng and removals:")
    cases = {(r["W"], r["n"], r["seed"]): r["g"] for r in rows}
    print("cases with g > 1:", sum(1 for g in cases.values() if g > 1),
          "of", len(cases))
    print("rows with S_pred = 0:", sum(1 for r in rows if r["S_pred"] == 0),
          "of", len(rows))

    print("\ndelta beside censored_fraction:")
    for version in ["center", "planted", None]:
        cell = sub(version) if version else rows
        retained = [r for r in cell if r["q"] is not None]
        out = sum(1 for r in retained if abs(r["q"] - 1) > 0.10)
        removed = len(cell) - len(retained)
        print(version or "all",
              f"delta={out}/{len(retained)}={out / len(retained):.4f}",
              f"| censored_fraction={removed}/{len(cell)}={removed / len(cell):.4f}")
    print("rows", len(rows))


if __name__ == "__main__":
    main()
