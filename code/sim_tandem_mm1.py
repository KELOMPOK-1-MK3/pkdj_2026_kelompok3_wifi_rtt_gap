
"""Tandem 8-hop M/M/1 discrete-event simulation (stdlib only).
Reproduces the analytical model numbers in the PKDJ report.
Convention: one-way path delay over 8 hops (same convention as model.py).
"""
import heapq, json, math, random

SEED = 42
MU = 100e6 / (1500 * 8)          # 8333.33 pkt/s  (100 Mbps, 1500 B)


def run(rho, n_pkts=200_000, seed=SEED):
    rnd = random.Random(seed)
    lam = rho * MU
    h = 8
    free_at = [0.0] * h
    rtts = []
    t_last = 0.0
    for _ in range(n_pkts):
        t = t_last - math.log(1 - rnd.random()) / lam
        t_last = t
        arr = t
        for k in range(h):
            svc = -math.log(1 - rnd.random()) / MU
            start = max(arr, free_at[k])
            free_at[k] = start + svc
            arr = free_at[k]
        rtts.append(arr - t)
    warm = 5000
    s = rtts[warm:]
    mean = sum(s) / len(s)
    sd = math.sqrt(sum((x - mean) ** 2 for x in s) / len(s))
    return {"rho": rho, "n": len(s), "mean_ms": round(mean * 1e3, 4),
            "sd_ms": round(sd * 1e3, 4), "p95_ms": round(sorted(s)[int(.95 * len(s))] * 1e3, 4)}


if __name__ == "__main__":
    out = []
    for rho in (0.15, 0.50, 0.80):
        r = run(rho)
        r["theory_ms"] = round(8 * 1 / (MU * (1 - rho)) * 1e3, 4)
        out.append(r)
        print(r)
    json.dump(out, open("sim_hasil.json", "w"), indent=2)
    # formal check: simulation within 3% of the analytical value
    for r in out:
        assert abs(r["mean_ms"] - r["theory_ms"]) / r["theory_ms"] < 0.03, r
    print("OK: simulasi cocok dengan model (<3%)")
