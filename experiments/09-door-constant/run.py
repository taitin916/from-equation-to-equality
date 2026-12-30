import random, json, csv, statistics, math
from pathlib import Path
import numpy as np

# Python 3.12.3, numpy 1.26.4; rest standard library.
# Door constant session, declaration frozen in DECLARATION-EN.md / FREEZE.lock.
# center/planted: dense DP counting from 01-subset-door-law (uint64; every
# counter <= 2^n <= 2^40 < 2^64, so nothing overflows, nothing removed).
# door (exploratory): exact meet-in-the-middle counting, identical S.

HERE = Path(__file__).parent
NS = [16, 20, 24, 28, 32, 36, 40]
WS = [50, 200, 1000]
REPS = 30


def c_of(W):
    Ex = (W + 1) / 2
    Ex2 = (W + 1) * (2 * W + 1) / 6
    V = Ex2 / 2 - (Ex / 2) ** 2
    return W / math.sqrt(2 * math.pi * V)


def dp_dense(weights, target):
    counts = np.zeros(target + 1, dtype=np.uint64)
    counts[0] = 1
    for wi in weights:
        if wi <= target:
            counts[wi:] = counts[wi:] + counts[: target + 1 - wi]
    return int(counts[target])


def mitm(weights, target):
    half = len(weights) // 2
    def sums(part):
        s = np.zeros(1, dtype=np.int64)
        for wi in part:
            s = np.concatenate([s, s + wi])
        return s
    a = sums(weights[:half])
    b = np.sort(sums(weights[half:]))
    need = target - a
    lo = np.searchsorted(b, need, side="left")
    hi = np.searchsorted(b, need, side="right")
    return int(np.sum(hi - lo))


def calibration():
    rng = random.Random(719000001)
    for _ in range(200):
        n = rng.randint(1, 14)
        W = rng.choice(WS)
        w = [rng.randint(1, W) for _ in range(n)]
        t = rng.randint(0, sum(w))
        brute = sum(1 for mask in range(1 << n)
                    if sum(w[i] for i in range(n) if mask >> i & 1) == t)
        assert dp_dense(w, t) == brute
        assert mitm(w, t) == brute
    # MITM vs dense DP at larger n with huge weights (door-like)
    rng = random.Random(719200001)
    for n in [16, 20, 24]:
        W = int(0.1 * (1 << n) / math.sqrt(n) + 0.5)
        w = [rng.randint(1, W) for _ in range(n)]
        key = [rng.random() < 0.5 for _ in range(n)]
        t = sum(wi for wi, k in zip(w, key) if k)
        assert mitm(w, t) >= 1
    print("calibration ok: dense DP and meet-in-the-middle match brute force (200 cases)")


def main():
    calibration()
    rows = []
    for wi, W in enumerate(WS):
        c = c_of(W)
        for n in NS:
            for rep in range(REPS):
                seed = 730000000 + wi * 1000000 + n * 1000 + rep
                rng = random.Random(seed)
                w = [rng.randint(1, W) for _ in range(n)]
                key = [rng.random() < 0.5 for _ in range(n)]
                if not any(key):
                    key[0] = True
                targets = {
                    "center": round(n * ((W + 1) / 2) / 2),
                    "planted": sum(x for x, k in zip(w, key) if k),
                }
                predicted_S = (1 << n) / (W * math.sqrt(n))
                for version, target in targets.items():
                    S = dp_dense(w, target)
                    pred_r = c if version == "center" else 0.7965 * c
                    rows.append(dict(
                        version=version, n=n, W=W, seed=seed, target=target,
                        S=S, predicted_S=predicted_S, r=S / predicted_S,
                        c_W=c, prediction_r=pred_r,
                    ))
            print("done", W, n, flush=True)

    for n in NS:
        W = int(0.1 * (1 << n) / math.sqrt(n) + 0.5)
        c = c_of(W)
        for rep in range(REPS):
            seed = 740000000 + n * 1000 + rep
            rng = random.Random(seed)
            w = [rng.randint(1, W) for _ in range(n)]
            key = [rng.random() < 0.5 for _ in range(n)]
            if not any(key):
                key[0] = True
            target = sum(x for x, k in zip(w, key) if k)
            S = mitm(w, target)
            predicted_S = (1 << n) / (W * math.sqrt(n))
            rows.append(dict(
                version="door", n=n, W=W, seed=seed, target=target,
                S=S, predicted_S=predicted_S, r=S / predicted_S,
                c_W=c, prediction_r=0.7965 * c,
            ))
        print("done door", n, "W", W, flush=True)

    with open(HERE / "results.json", "w") as f:
        json.dump(rows, f, indent=1)
    with open(HERE / "results.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)

    for version in ["center", "planted"]:
        print(f"\n{version}: W n median_r mean_r prediction diff_median")
        for W in WS:
            for n in NS:
                sub = [r for r in rows if r["version"] == version
                       and r["W"] == W and r["n"] == n]
                med = statistics.median(r["r"] for r in sub)
                mean = statistics.mean(r["r"] for r in sub)
                pred = sub[0]["prediction_r"]
                print(W, n, round(med, 4), round(mean, 4), round(pred, 4),
                      round(med - pred, 4))
    print("\ndoor (exploratory): n W median_S median_r mean_r 0.7965*c(W)")
    for n in NS:
        sub = [r for r in rows if r["version"] == "door" and r["n"] == n]
        print(n, sub[0]["W"], statistics.median(r["S"] for r in sub),
              round(statistics.median(r["r"] for r in sub), 4),
              round(statistics.mean(r["r"] for r in sub), 4),
              round(sub[0]["prediction_r"], 4))

    # delta: fraction of cases outside the declared band, beside censored 0
    for version, band in [("center", 0.05), ("planted", 0.10)]:
        sub = [r for r in rows if r["version"] == version]
        out = sum(1 for r in sub if abs(r["r"] - r["prediction_r"]) > band)
        print(f"delta {version}: {out}/{len(sub)} = {out/len(sub):.4f} "
              f"| censored_fraction 0.0000")
    print("cases", len(rows))


if __name__ == "__main__":
    main()
