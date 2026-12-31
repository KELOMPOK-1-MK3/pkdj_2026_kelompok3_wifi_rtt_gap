
"""Figures for the PKDJ final report (built from the 1 Jan 2027 raw data)."""
import json, os, re, statistics as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fig"); os.makedirs(OUT, exist_ok=True)
ACCENT = "#1F4E79"; ORANGE = "#C2410C"; GREY = "#6B7280"; GREEN = "#2F6B3F"

def ping(f):
    t = open(os.path.join(HERE, "raw", f)).read()
    r = [float(x) for x in re.findall(r"time[=<]([0-9.]+)", t)]
    m = re.search(r"(\d+) packets transmitted, (\d+) (?:packets )?received", t)
    return {"n": int(m.group(1)), "recv": int(m.group(2)), "min": min(r),
            "avg": sum(r)/len(r), "max": max(r), "sd": st.stdev(r),
            "jit": max(r)-min(r), "loss": 100*(int(m.group(1))-int(m.group(2)))/int(m.group(1))}

A  = ping("ping_a-idle.txt");  CL = ping("ping_c-beban.txt");  HV = ping("ping_heavy.txt")
GA = ping("ping_gw_a-idle.txt"); GC = ping("ping_gw_c-beban.txt"); GH = ping("ping_gw_heavy.txt")
res = json.load(open(os.path.join(HERE, "hasil_ukur_3kondisi.json")))
sim = json.load(open(os.path.join(HERE, "sim_hasil.json")))
MODEL = 1.1294

# ---- Fig 2: model, simulation, measurement (log) ----
names = ["Model\nM/M/1", "Simulation\n8-hop tandem", "A · Idle", "C · Load\n16 streams", "Heavy\n64 streams"]
vals  = [MODEL, sim[0]["mean_ms"], A["avg"], CL["avg"], HV["avg"]]
cols  = [ACCENT, GREEN, ORANGE, ORANGE, ORANGE]
fig, ax = plt.subplots(figsize=(7.2, 3.6), dpi=220)
bars = ax.bar(range(5), vals, color=cols, width=.62)
ax.set_yscale("log"); ax.set_ylim(0.5, 100)
ax.set_xticks(range(5)); ax.set_xticklabels(names, fontsize=8.5)
ax.set_ylabel("RTT (ms, log scale)", fontsize=9)
for b, v in zip(bars, vals):
    ax.text(b.get_x()+b.get_width()/2, v*1.18, f"{v:.2f}", ha="center", fontsize=8.5, fontweight="bold")
for i, v in enumerate(vals[2:]):
    ax.text(i+2, 0.62, f"{v/MODEL:.1f}x", ha="center", fontsize=9, color="white", fontweight="bold")
ax.grid(axis="y", which="major", alpha=.25); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_model_vs_reality.png"), facecolor="white")
plt.close(fig)

# ---- Fig 3: per-hop RTT (min) ----
hops = res[0]["hops"]
xs = [h["hop"] for h in hops]; ys = [h["rtt_min_ms"] for h in hops]
fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=220)
ax.plot(xs, ys, "-o", color=ACCENT, lw=1.6, ms=5, label="measured RTT to hop (min of 10 probes)")
ax.plot(xs, [MODEL/len(xs)*i for i in xs], "--", color=GREY, lw=1.2, label="model (homogeneous hops)")
for h in hops:
    ax.annotate(f"{h['delta_ms']:+.1f}", (h["hop"], h["rtt_min_ms"]),
                textcoords="offset points", xytext=(0, 9 if h["hop"] % 2 else -15),
                ha="center", fontsize=7.5, color=ACCENT if h["delta_ms"] > 5 else GREY)
ax.axhline(A["avg"], color=ORANGE, ls=":", lw=1.0)
ax.text(1.05, A["avg"]*1.02, f"ping avg {A['avg']:.1f} ms", fontsize=7.5, color=ORANGE)
ax.set_xticks(xs); ax.set_xticklabels([f"h{h}" for h in xs])
ax.set_xlabel("traceroute hop", fontsize=9); ax.set_ylabel("RTT (ms)", fontsize=9)
ax.set_ylim(0, 34); ax.grid(alpha=.25); ax.set_axisbelow(True)
ax.legend(loc="upper left", fontsize=7.5, frameon=False)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_hop_rtt.png"), facecolor="white")
plt.close(fig)

# ---- Fig 4: gateway spread under load ----
labels = ["idle", "16 streams", "64 streams"]
sd = [GA["sd"], GC["sd"], GH["sd"]]; jt = [GA["jit"], GC["jit"], GH["jit"]]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0), dpi=220)
for ax, v, t, c in ((a1, sd, "Std. dev. of gateway RTT (ms)", ACCENT), (a2, jt, "Gateway range, max - min (ms)", ORANGE)):
    b = ax.bar(range(3), v, color=c, width=.55)
    for bb, vv in zip(b, v): ax.text(bb.get_x()+bb.get_width()/2, vv+0.15, f"{vv:.2f}", ha="center", fontsize=8)
    ax.set_xticks(range(3)); ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylim(0, max(v) * 1.22)
    ax.set_title(t, fontsize=9, loc="left"); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
    for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig4_gateway_load.png"), facecolor="white")
plt.close(fig)

# ---- chart for slides (replaces the old 69/80/110 numbers) ----
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.2, 4.9), dpi=200)
names2 = ["Model", "Simulation", "A · Idle", "C · Load", "Heavy"]
v2 = [MODEL, sim[0]["mean_ms"], A["avg"], CL["avg"], HV["avg"]]
b = a1.bar(range(5), v2, color=[ACCENT, GREEN, ORANGE, ORANGE, ORANGE], width=.6)
a1.set_yscale("log"); a1.set_ylim(0.5, 100)
a1.set_xticks(range(5)); a1.set_xticklabels(names2, fontsize=10)
a1.set_ylabel("RTT (ms, log scale)", fontsize=10)
a1.set_title("Predicted vs simulated vs measured RTT", fontsize=12, loc="left", fontweight="bold")
for bb, vv in zip(b, v2): a1.text(bb.get_x()+bb.get_width()/2, vv*1.18, f"{vv:.2f} ms", ha="center", fontsize=9, fontweight="bold")
for i, vv in enumerate(v2[2:]): a1.text(i+2, 0.62, f"{vv/MODEL:.1f}x", ha="center", fontsize=10.5, color="white", fontweight="bold")
a1.grid(axis="y", alpha=.25); a1.set_axisbelow(True)
for s in ("top","right"): a1.spines[s].set_visible(False)
x = range(3)
a2.plot(x, [GA["avg"], GC["avg"], GH["avg"]], "-o", color=ACCENT, label="mean RTT")
a2.plot(x, [GA["max"], GC["max"], GH["max"]], "--s", color=ORANGE, label="max RTT")
a2.set_xticks(list(x)); a2.set_xticklabels(labels, fontsize=10)
a2.set_ylabel("Gateway RTT (ms)", fontsize=10); a2.set_ylim(0, 13)
a2.set_title("Load changes the spread, not the floor", fontsize=12, loc="left", fontweight="bold")
a2.legend(fontsize=9, frameon=False, loc="upper left")
a2.grid(alpha=.25); a2.set_axisbelow(True)
for s in ("top","right"): a2.spines[s].set_visible(False)
fig.tight_layout(pad=1.6)
fig.savefig(os.path.join(HERE, "chart-deck-baru.png"), transparent=True)
plt.close(fig)

json.dump({"A": A, "C_load": CL, "Heavy": HV, "gw_idle": GA, "gw_load16": GC, "gw_load64": GH},
          open(os.path.join(HERE, "ringkas_angka.json"), "w"), indent=2)
print(json.dumps({"A": A, "CL": CL, "HV": HV, "GA": GA, "GC": GC, "GH": GH}, indent=1))
print("figs ok")
