
"""Bangun hasil_ukur.json / hasil_ukur_3kondisi.json dari raw log 1 Jan 2027."""
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")

def parse_ping(txt, n=30):
    rtts = [float(m) for m in re.findall(r"time[=<](\d+(?:\.\d+)?)\s*ms", txt)]
    m = re.search(r"(\d+) packets transmitted, (\d+) (?:packets )?received", txt)
    sent, recv = (int(m.group(1)), int(m.group(2))) if m else (n, len(rtts))
    return {"sent": sent, "received": recv,
            "loss_pct": round(100.0*(sent-recv)/sent, 2) if sent else None,
            "rtt_min_ms": round(min(rtts), 3), "rtt_avg_ms": round(sum(rtts)/len(rtts), 3),
            "rtt_max_ms": round(max(rtts), 3), "jitter_ms": round(max(rtts)-min(rtts), 3),
            "samples": rtts}

def parse_tr(txt):
    hops, prev = [], 0.0
    for line in txt.splitlines():
        m = re.match(r"\s*(\d+)\s+(.*)$", line)
        if not m or " ms" not in line:
            continue
        rest = m.group(2)
        rtts = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\s*ms", rest)]
        if not rtts:
            continue
        ipm = re.search(r"\((\d+\.\d+\.\d+\.\d+)\)", rest)
        ip = ipm.group(1) if ipm else rest.split()[0]
        hops.append({"hop": int(m.group(1)), "ip": ip,
                     "rtt_min_ms": round(min(rtts), 3),
                     "delta_ms": round(min(rtts)-prev, 3)})
        prev = min(rtts)
    return hops

def cond(label, note, pingfile, trfile):
    p = parse_ping(open(os.path.join(RAW, pingfile)).read())
    p.update({"target": "8.8.8.8", "count": p["sent"], "payload_bytes": 56})
    h = parse_tr(open(os.path.join(RAW, trfile)).read())
    return {"kondisi": label, "keterangan": note, "target": "8.8.8.8",
            "jumlah_probe": p["sent"], "payload_bytes": 56,
            "ping": p, "hops": h, "n_hops": len(h)}

res = [cond("A-Idle", "tanpa beban, dekat AP (Wi-Fi rumah, laptop yang sama)", "ping_a-idle.txt", "traceroute_a-idle.txt"),
       cond("C-Beban", "16 unduhan HTTPS paralel (~100 MB tiap stream) dari laptop yang sama", "ping_c-beban.txt", "traceroute_c-beban.txt")]
json.dump(res, open(os.path.join(HERE, "hasil_ukur_3kondisi.json"), "w"), indent=2)
json.dump(res[0], open(os.path.join(HERE, "hasil_ukur.json"), "w"), indent=2)
for r in res:
    p = r["ping"]
    print(r["kondisi"], "sent", p["sent"], "min", p["rtt_min_ms"], "avg", p["rtt_avg_ms"],
          "max", p["rtt_max_ms"], "jit", p["jitter_ms"], "loss", p["loss_pct"], "hops", r["n_hops"])
print("last hop:", res[0]["hops"][-1])
print([ (h["hop"], h["rtt_min_ms"], h["delta_ms"]) for h in res[0]["hops"] ])
print([ (h["hop"], h["rtt_min_ms"], h["delta_ms"]) for h in res[1]["hops"] ])
