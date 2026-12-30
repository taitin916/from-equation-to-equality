import random, time, json, csv, statistics
# Python 3.12 stdlib only. Exact S by DP counting over sums <= target.
# Effort = distinct sums DP visited (reachable sums <= target).

def case(n, W, seed):
    rng = random.Random(seed)
    w = [rng.randint(1, W) for _ in range(n)]
    key = [rng.random() < 0.5 for _ in range(n)]
    if not any(key): key[0] = True
    target = sum(wi for wi, k in zip(w, key) if k)
    t0 = time.time()
    counts = {0: 1}
    for wi in w:
        for s, c in list(counts.items()):
            ns = s + wi
            if ns <= target:
                counts[ns] = counts.get(ns, 0) + c
    dt = time.time() - t0
    S = counts.get(target, 0)
    return dict(n=n, W=W, seed=seed, S=S, ratio=S / (1 << n),
                effort=len(counts), dp_time=round(dt, 6), target=target)

rows = []
Ws = [100, 10000, 1000000, None]  # None = 2^n
for wi, W0 in enumerate(Ws):
    for n in [14, 18, 22, 24]:
        W = W0 if W0 else (1 << n)
        for rep in range(10):
            r = case(n, W, 3000 + wi * 100000 + n * 100 + rep)
            r['W_label'] = str(W0) if W0 else '2^n'
            rows.append(r)
            print(r['W_label'], n, rep, 'S', r['S'], 'effort', r['effort'], flush=True)

json.dump(rows, open('results.json', 'w'), indent=1)
with open('results.csv', 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)

print('\nW_label n meanS mean_ratio median_effort mean_dp_time')
for wi, W0 in enumerate(Ws):
    lab = str(W0) if W0 else '2^n'
    for n in [14, 18, 22, 24]:
        sub = [r for r in rows if r['W_label'] == lab and r['n'] == n]
        print(lab, n, round(statistics.mean(r['S'] for r in sub), 2),
              f"{statistics.mean(r['ratio'] for r in sub):.3e}",
              int(statistics.median(r['effort'] for r in sub)),
              round(statistics.mean(r['dp_time'] for r in sub), 4))
