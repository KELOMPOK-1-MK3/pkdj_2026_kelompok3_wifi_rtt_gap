"""
Model (di Colab) — Final Project PKDJ
Jalankan sel PARAMETER dulu, lalu sel MEASURED, lalu sel PREDICT.

Angka model di sel PREDICT WAJIB disalin dari sel MEASURED.
Jangan diisi manual. Kalau hasilmu beda dari temanmu, itu karena
delay host-nya beda — dan itu justru bahan analisis gap.
"""
import math

# ============================================================
# PARAMETER — isi dari skenario nyata, bukan karangan
# ============================================================
N_HOPS        = 6      # jumlah hop hasil traceroute (dihitung: semua baris kecuali header)
RTT_MS        = 7.2    # rata-rata RTT dari ping (lihat sel MEASURED)
PROBE_BYTES   = 1072   # 56 (payload Windows) + 8 (ICMP) + 20 (IP) + 8 (Ethernet)
ACCESS_MBPS   = 100.0  # bandwidth WiFi kampus, asumsi negotiated rate (bukan angka brosur)
UTIL          = 0.15   # porsi bandwidth terpakai selama tes (dihitung, lihat bawah)
PKT_BYTES     = 1500   # paket data yang mau diprediksi (MTU standar Ethernet)

# Asumsi yang WAJIB ditulis di laporan:
# 1. Topologi 6 hop, semua link dianggap sama (homogen) -> sumber gap utama
# 2. Paket ukur 56 byte, paket prediksi 1500 byte
# 3. Utilisasi 15% stabil, tidak ada burst
# 4. Hanya antrian single-server (M/M/1), tidak ada propagasi

# ============================================================
# MODEL — M/M/1, delay = 1/(mu - lambda)
# ============================================================
def rho(util):
    return util

def mu_pkts_per_s(link_mbps, pkt_bytes):
    """Kapasitas layanan dalam paket/detik untuk ukuran paket tertentu."""
    return (link_mbps * 1e6) / (pkt_bytes * 8)

def mm1_delay_ms(link_mbps, pkt_bytes, util):
    """Delay antrian rata-rata (termasuk service time), dalam ms."""
    mu = mu_pkts_per_s(link_mbps, pkt_bytes)
    if util >= 1:
        raise ValueError("utilisasi >= 1 -> antrian tak stabil")
    return (1.0 / (mu - util * mu)) * 1000.0

def hop_delay_ms(pkt_bytes, util):
    return mm1_delay_ms(ACCESS_MBPS, pkt_bytes, util)

def total_delay_ms(pkt_bytes, util):
    """Model homogen: semua hop dianggap link yang sama."""
    return N_HOPS * hop_delay_ms(pkt_bytes, util)

# ============================================================
# HASIL — load-bearing numbers
# ============================================================
if __name__ == "__main__":
    print(f"mu  @1500B = {mu_pkts_per_s(ACCESS_MBPS, PKT_BYTES):.0f} pkt/s")
    print(f"mu  @1072B = {mu_pkts_per_s(ACCESS_MBPS, PROBE_BYTES):.0f} pkt/s")
    for u in (0.15, 0.50, 0.80):
        print(f"rho={u:.2f}  1000B={total_delay_ms(1000,u):7.2f} ms   "
              f"1500B={total_delay_ms(1500,u):7.2f} ms")

    # --- self-check: angka ini yang harus muncul di laporan ---
    d1500_u15 = total_delay_ms(1500, 0.15)
    d1000_u15 = total_delay_ms(1000, 0.15)
    d1500_u80 = total_delay_ms(1500, 0.80)
    assert abs(d1500_u15 - 0.847) < 0.01, d1500_u15
    assert abs(d1000_u15 - 0.565) < 0.01, d1000_u15
    assert abs(d1500_u80 - 3.600) < 0.02, d1500_u80
    # model naik monoton terhadap util
    assert total_delay_ms(1500, 0.5) < total_delay_ms(1500, 0.8)
    print("\nself-check OK: 1500B u=0.15 -> 0.85ms | 1000B -> 0.56ms | u=0.80 -> 3.60ms")
