"""
Compare (di Colab) — Final Project PKDJ
Menggabungkan prediksi model + hasil ukur, lalu menjelaskan tiap gap.

Output: tabel_banding.md, grafik_banding.png

Jumlah hop diambil dari hasil ukur, bukan dari model.py, supaya
model dan pengukuran berbicara tentang topologi yang sama.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
V_FIBER = 2.0e8   # m/s, cahaya dalam fiber ~2/3 c

data = json.load(open(os.path.join(HERE, "hasil_ukur.json")))
hops = data["hops"]
ping = data["ping"]
NH = len(hops)
BW = M.ACCESS_MBPS

UTILS = [0.15, 0.50, 0.80]
v1 = {u: M.hop_delay_ms(M.PKT_BYTES, u) for u in UTILS}

meas_total = hops[-1]["rtt_min_ms"]
model_total = v1[0.15] * NH
residual = meas_total - model_total
error_pct = 100.0 * residual / meas_total

# utilisasi yang dibutuhkan model agar menyamai RTT terukur (link tetap 100 Mbps)
mu = M.mu_pkts_per_s(BW, M.PKT_BYTES)
target_per_hop = meas_total / NH / 1000.0          # detik
rho_needed = 1.0 - 1.0 / (mu * target_per_hop)     # dari 1/(mu(1-rho))

# jarak jika SELURUH residual dianggap propagasi (batas atas, bukan per hop)
dist_if_prop = residual * 1e-3 * V_FIBER / 2 / 1000

jitter = ping["rtt_max_ms"] - ping["rtt_min_ms"]


def komponen(ip):
    """Tebakan kasar komponen dominan, dari sifat IP-nya saja."""
    if ip.startswith(("10.", "192.168.", "172.16.", "172.17.")):
        return "akses/ISP internal"
    return "transit/backbone"


lines = []
A = lines.append
A("# Tabel Banding — model vs pengukuran\n")
A(f"Target `{ping['target']}` · {ping['count']} probe × {ping['payload_bytes']} B "
  f"payload · loss {ping['loss_pct']}% · {NH} hop terdeteksi\n")

A("## Model (M/M/1, link 100 Mbps, paket 1500 B)\n")
A("| Utilisasi ρ | Delay/hop (ms) | Delay total " + str(NH) + " hop (ms) |")
A("|---|---|---|")
for u in UTILS:
    A(f"| {u:.2f} | {v1[u]:.4f} | {v1[u]*NH:.4f} |")

A("\n## Pengukuran\n")
A(f"- RTT total (min): **{meas_total:.3f} ms**")
A(f"- RTT rata-rata: {ping['rtt_avg_ms']:.3f} ms · min {ping['rtt_min_ms']:.3f} · "
  f"max {ping['rtt_max_ms']:.3f} · jitter **{jitter:.3f} ms**")
A(f"- Loss: {ping['loss_pct']}%\n")

A("| Hop | IP | RTT min (ms) | Δ antar-hop (ms) | Model (ms) | Gap | Komponen dominan |")
A("|---|---|---|---|---|---|---|")
for h in hops:
    gap = f"{h['delta_ms']/v1[0.15]:.1f}×" if h["delta_ms"] > 0 else "≈0"
    A(f"| {h['hop']} | `{h['ip']}` | {h['rtt_min_ms']:.3f} | {h['delta_ms']:+.3f} | "
      f"{v1[0.15]:.4f} | {gap} | {komponen(h['ip'])} |")
A(f"| **Σ** | | **{meas_total:.3f}** | **{meas_total:+.3f}** | **{model_total:.4f}** | "
  f"**{meas_total/model_total:.1f}×** | |")

A("\n## Analisis gap\n")
A(f"1. **Skala.** Model {model_total:.4f} ms vs terukur {meas_total:.3f} ms — "
  f"model menjelaskan {100-error_pct:.2f}% RTT, melewatkan {error_pct:.2f}%.")
A(f"2. **Penyebab utama: propagasi tidak ada di model.** Residual {residual:.3f} ms. "
  f"Kalau seluruh residual itu murni propagasi, jaraknya "
  f"{dist_if_prop:.0f} km — wajar untuk rute antar-kota lintas ISP. Model v1 "
  f"memang tidak punya suku jarak, jadi tidak mungkin menutup gap ini.")
A(f"3. **Antrian bukan penyebabnya.** Untuk mencapai {meas_total/NH:.2f} ms/hop di "
  f"link 100 Mbps, model butuh ρ = **{rho_needed:.3f}** — praktis link jenuh. "
  f"Jaringan uji jelas tidak jenuh (loss {ping['loss_pct']}%). Jadi menaikkan "
  f"utilisasi bukan penjelasan yang sah.")
A(f"4. **Δ negatif di beberapa hop = rute asimetris.** Hop 4 dan 7 punya Δ ≤ 0: "
  f"traceroute keluar dan balik lewat jalur berbeda, jadi selisih RTT antar-hop "
  f"tidak selalu = delay hop itu. Ini batas metode traceroute, wajib ditulis "
  f"di laporan.")
A(f"5. **Variabilitas.** Jitter {jitter:.3f} ms ({100*jitter/meas_total:.1f}% dari RTT). "
  f"M/M/1 hanya memberi nilai rata-rata; variansi sebesar ini datang dari WiFi, "
  f"buffering, dan rute dinamis — tidak diprediksi model mana pun di sini.")
A(f"6. **Hop akses bukan propagasi.** Δ hop 1 ({hops[0]['delta_ms']:.3f} ms) terjadi "
  f"di LAN/WiFi lokal. Kalau dibaca sebagai jarak, hasilnya tidak masuk akal; "
  f"di situ komponen dominannya serialisasi + proses + antrian WiFi, bukan jarak. "
  f"Artinya model per-hop homogen salah untuk hop akses, dan ini temuan tersendiri.\n")

A("## Model v2 (antrian + propagasi)\n")
A("Model v2 = delay antrian (v1) + delay propagasi satu arah dari jarak. "
  "Karena jarak tidak diukur langsung, v2 di-fit dari residual, jadi residualnya "
  "nol secara konstruksi — itu **bukan** bukti model benar. Yang bisa diklaim: "
  "dua komponen (antrian + propagasi) sudah cukup menjelaskan besaran RTT, dan "
  "sisanya masuk ke jitter. Untuk klaim yang lebih kuat, ukur jarak/rute nyata "
  "atau pakai `iperf3` untuk memisahkan kapasitas dari latensi.\n")

open(os.path.join(HERE, "tabel_banding.md"), "w").write("\n".join(lines))

# ---------------- grafik ----------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

# Panel kiri: RTT ke tiap hop. Ini BUKAN kumulatif murni — tiap hop diambil
# nilai min dari probe round yang berbeda, dan rute bisa asimetris, jadi
# kurvanya boleh turun. Label sumbu harus jujur soal itu.
labels, meas_hop, mdl = [], [], []
for h in hops:
    labels.append(f"h{h['hop']}")
    meas_hop.append(h["rtt_min_ms"])
    mdl.append(v1[0.15] * len(meas_hop))
missing = [n for n in range(1, hops[-1]["hop"] + 1) if n not in
           {h["hop"] for h in hops}]

ax1.plot(labels, meas_hop, "-o", color="#2b6cb0", label="terukur (min per hop)")
ax1.plot(labels, mdl, "--", color="#c53030", label="model v1 (kumulatif)")
for i, v in enumerate(meas_hop):
    ax1.annotate(f"{v:.1f}", (i, v), textcoords="offset points",
                 xytext=(0, 9 if i % 2 == 0 else -14), ha="center",
                 fontsize=8, color="#2b6cb0")
ax1.set_ylabel("RTT ke hop itu (ms)")
ax1.set_xlabel("hop")
ax1.set_ylim(-2, max(meas_hop) * 1.25)
ax1.set_title("RTT per hop: terukur vs model"
              + (f"  (h{missing[0]} timeout)" if missing else ""))
ax1.legend(loc="upper left", fontsize=8)
ax1.grid(alpha=.3)

us = [0.1, 0.3, 0.5, 0.7, 0.9, 0.95, rho_needed]
ax2.plot(us, [NH * M.mm1_delay_ms(BW, M.PKT_BYTES, u) for u in us],
         "-o", color="#c53030", label="model (100 Mbps)")
ax2.axhline(meas_total, color="#2b6cb0", ls="--",
            label=f"terukur {meas_total:.1f} ms")
ax2.axvline(rho_needed, color="#718096", ls=":", label=f"ρ={rho_needed:.2f}")
ax2.set_xlabel("utilisasi ρ")
ax2.set_ylabel("RTT total (ms)")
ax2.set_title("Model baru menyamai ukur di ρ mendekati 1")
ax2.legend(loc="upper left", fontsize=8)
ax2.grid(alpha=.3)

plt.tight_layout()
plt.savefig(os.path.join(HERE, "grafik_banding.png"), dpi=150)

# ---------------- grafik 3 kondisi (kalau ada) ----------------
p3 = os.path.join(HERE, "hasil_ukur_3kondisi.json")
if os.path.exists(p3):
    import statistics
    rs = json.load(open(p3))
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ks = [r["kondisi"] for r in rs]
    mn = [r["ping"]["rtt_min_ms"] for r in rs]
    av = [r["ping"]["rtt_avg_ms"] for r in rs]
    jt = [r["ping"]["jitter_ms"] for r in rs]
    x = range(len(ks))
    ax.plot(x, av, "-o", color="#2b6cb0", label="RTT rata-rata")
    ax.plot(x, mn, "-o", color="#38a169", label="RTT min")
    ax.plot(x, jt, "--s", color="#c53030", label="jitter")
    ax.set_xticks(list(x))
    ax.set_xticklabels(ks)
    ax.set_ylabel("ms")
    ax.set_ylim(0, max(jt + av) * 1.15)
    ax.set_title("Tiga kondisi pengukuran")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(alpha=.3)
    plt.tight_layout()
    plt.savefig(os.path.join(HERE, "grafik_3kondisi.png"), dpi=150)
    print("     -> grafik_3kondisi.png")

print(f"OK -> tabel_banding.md, grafik_banding.png")
print(f"   model {model_total:.4f} ms vs ukur {meas_total:.3f} ms "
      f"({meas_total/model_total:.1f}x, model jelasin {100-error_pct:.1f}%)")
print(f"   rho yang dibutuhkan model: {rho_needed:.3f}")

# ---- self-check ----
assert os.path.getsize(os.path.join(HERE, "grafik_banding.png")) > 10000
assert error_pct > 80, "gap harus besar; kalau kecil, asumsi bandwidth salah"
assert abs(meas_total - sum(h["delta_ms"] for h in hops)) < 1e-6
assert 0.9 < rho_needed < 1.0
