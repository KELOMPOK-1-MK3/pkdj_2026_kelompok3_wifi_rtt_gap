"""
Measure 3 kondisi sekali jalan — Final Project PKDJ
Jalankan: python3 measure3.py            (tanya interaktif nama kondisi)
          KONDISI="idle" python3 measure3.py

Setiap kondisi: ping 30x + traceroute 10 probe/hop, simpan raw log terpisah.
Kalau kamu tidak sempat Wireshark, script ini tetap mencatat jitter & loss
sebagai proksi variabilitas — sebutkan itu di laporan sebagai pengganti.

PENTING: jalankan dari device yang sama, dalam satu duduk, supaya kondisi
A/B/C sebanding. Kalau pindah ruangan, isi KETERANGAN supaya tidak lupa.
"""
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
os.makedirs(RAW, exist_ok=True)

TARGET = os.environ.get("TARGET", "8.8.8.8")
N = int(os.environ.get("PING_N", "30"))
SIZE = 56
Q = 10
WIN = sys.platform.startswith("win")

PING = (["ping", "-n", str(N), "-l", str(SIZE), TARGET] if WIN
        else ["ping", "-c", str(N), "-s", str(SIZE), "-i", "0.3", TARGET])
TR = (["tracert", "-h", "20", TARGET] if WIN
      else ["traceroute", "-q", str(Q), "-w", "2", "-m", "20", TARGET])

CONDITIONS = [
    ("A-Idle", "dekat AP, tidak ada aktivitas lain"),
    ("B-Jarak", "2-3 ruangan dari AP"),
    ("C-Beban", "3 device download bersamaan"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    return p.stdout + p.stderr


def parse_ping(txt):
    rtts = [float(m) for m in re.findall(r"time[=<](\d+(?:\.\d+)?)\s*ms", txt)]
    if not rtts:  # Windows
        rtts = [float(m) for m in re.findall(r"[=<](\d+)\s*ms", txt)]
    m = re.search(r"(\d+) packets transmitted, (\d+) (?:packets )?received", txt)
    sent, recv = (int(m.group(1)), int(m.group(2))) if m else (N, len(rtts))
    return {
        "sent": sent, "received": recv,
        "loss_pct": round(100.0 * (sent - recv) / sent, 2) if sent else None,
        "rtt_min_ms": round(min(rtts), 3) if rtts else None,
        "rtt_avg_ms": round(sum(rtts) / len(rtts), 3) if rtts else None,
        "rtt_max_ms": round(max(rtts), 3) if rtts else None,
        "jitter_ms": round(max(rtts) - min(rtts), 3) if rtts else None,
        "samples": rtts,
    }


def parse_tr(txt):
    hops, prev = [], 0.0
    for line in txt.splitlines():
        m = re.match(r"\s*(\d+)\s+(.*)$", line)
        if not m or not re.search(r"\d+\.\d+\s*ms", line):
            continue
        rest = m.group(2)
        rtts = [float(x) for x in re.findall(r"(\d+\.\d+)\s*ms", rest)]
        if not rtts:
            continue
        ipm = re.search(r"\((\d+\.\d+\.\d+\.\d+)\)", rest)
        hops.append({
            "hop": int(m.group(1)),
            "ip": ipm.group(1) if ipm else rest.split()[0],
            "rtt_min_ms": round(min(rtts), 3),
            "delta_ms": round(min(rtts) - prev, 3),
        })
        prev = min(rtts)
    return hops


def one(label, note):
    print(f"\n=== {label} — {note} ===")
    print(f"ping {N}x {SIZE}B + traceroute {Q} probe, 5 detik...")
    ptxt = run(PING)
    ttxt = run(TR)
    tag = label.lower().replace("/", "-")
    open(os.path.join(RAW, f"ping_{tag}.txt"), "w").write(ptxt)
    open(os.path.join(RAW, f"traceroute_{tag}.txt"), "w").write(ttxt)

    ping = parse_ping(ptxt)
    hops = parse_tr(ttxt)
    if not ping["rtt_avg_ms"]:
        print("  TIDAK ADA BALASAN — target mungkin diblokir. Ganti TARGET=...")
        return None
    d = {"kondisi": label, "keterangan": note, "target": TARGET,
         "jumlah_probe": N, "payload_bytes": SIZE,
         "ping": ping, "hops": hops, "n_hops": len(hops)}
    print(f"  RTT min/avg/max : {ping['rtt_min_ms']} / {ping['rtt_avg_ms']} / "
          f"{ping['rtt_max_ms']} ms")
    print(f"  jitter          : {ping['jitter_ms']} ms")
    print(f"  loss            : {ping['loss_pct']}%")
    print(f"  hop             : {len(hops)}")
    return d


def main():
    only = os.environ.get("KONDISI")
    results = []
    for label, note in CONDITIONS:
        if only and only.lower() not in label.lower():
            continue
        inp = input(f"\nSiap kondisi {label} ({note})? Enter=jalan, s=skip: ").strip().lower()
        if inp == "s":
            continue
        r = one(label, note)
        if r:
            results.append(r)

    if not results:
        sys.exit("tidak ada hasil — cek koneksi / TARGET")

    path = os.path.join(HERE, "hasil_ukur_3kondisi.json")
    json.dump(results, open(path, "w"), indent=2)
    # compare.py membaca hasil_ukur.json dengan bentuk yang sama seperti measure.py
    r0 = results[0]
    r0["ping"].update({"target": r0["target"], "count": r0["jumlah_probe"],
                       "payload_bytes": r0["payload_bytes"]})
    json.dump(r0, open(os.path.join(HERE, "hasil_ukur.json"), "w"), indent=2)

    # ---- self-check ----
    assert len(results) >= 1
    for r in results:
        assert r["ping"]["received"] > 0
        assert r["n_hops"] >= 1
        assert r["ping"]["jitter_ms"] >= 0

    # ---- ringkasan ----
    print("\n" + "=" * 62)
    print(f"{'kondisi':<12}{'min':>9}{'avg':>9}{'jitter':>9}{'loss%':>8}{'hop':>5}")
    print("-" * 62)
    for r in results:
        p = r["ping"]
        print(f"{r['kondisi']:<12}{p['rtt_min_ms']:>9.2f}{p['rtt_avg_ms']:>9.2f}"
              f"{p['jitter_ms']:>9.2f}{p['loss_pct']:>8.2f}{r['n_hops']:>5}")
    print("=" * 62)
    print(f"OK -> hasil_ukur_3kondisi.json + raw/ ({len(results)} kondisi)")
    if len(results) >= 2:
        a, b = results[0]["ping"], results[-1]["ping"]
        for k in ("rtt_min_ms", "rtt_avg_ms", "jitter_ms"):
            va, vb = a[k], b[k]
            pct = 100 * (vb - va) / va if va else 0
            print(f"  {k:<12} {va:>8.2f} -> {vb:>8.2f}  ({pct:+.1f}%)")


if __name__ == "__main__":
    main()
