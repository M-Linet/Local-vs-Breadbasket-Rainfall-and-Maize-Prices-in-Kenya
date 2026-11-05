"""Impulse responses by market group."""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from config import *
r = pd.read_csv(RES/"irf.csv")
C = {"spi_basket": "#2a78d6", "spi_local": "#eb6834"}; L = {"spi_basket": "Breadbasket rain", "spi_local": "Local rain"}
T = {"Breadbasket": "Breadbasket markets (2)", "Urban deficit": "Urban deficit markets (3)", "Semi-arid": "Semi-arid markets (3)", "Arid and remote": "Arid and remote markets (6)"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": "#0b0b0b", "axes.labelcolor": "#52514e", "xtick.color": "#52514e", "ytick.color": "#52514e"})
f, ax = plt.subplots(2, 2, figsize=(10, 6.6), sharex=True, sharey=True, facecolor="#fcfcfb")
for a, (g, t) in zip(ax.flat, T.items()):
    a.set_facecolor("#fcfcfb"); a.axhline(0, color="#a3a29c", lw=1)
    for s in ["spi_basket", "spi_local"]:
        x = r[(r.group == g) & (r.shock == s)].sort_values("h")
        if x.empty: continue
        a.fill_between(x.h, x.b-1.645*x.se, x.b+1.645*x.se, color=C[s], alpha=.13, lw=0)
        a.plot(x.h, x.b, color=C[s], lw=2, label=L[s], solid_capstyle="round")
    a.set_title(t, loc="left", fontsize=11, fontweight="bold"); a.grid(axis="y", color="#e8e7e2", lw=.8); a.set_axisbelow(True)
    for k in ("top", "right", "left"): a.spines[k].set_visible(False)
    a.spines["bottom"].set_color("#c9c8c2"); a.tick_params(length=0); a.set_xticks(range(0, 13, 3))
for a in ax[1]: a.set_xlabel("Months after the rainfall shock")
for a in ax[:, 0]: a.set_ylabel("% change in real maize price")
h, l = ax[0, 1].get_legend_handles_labels()
f.legend(h, l, loc="upper right", ncol=2, frameon=False, bbox_to_anchor=(.985, .925))
f.suptitle("Maize price response to rain one standard deviation above normal", x=.012, y=.985, ha="left", fontsize=14, fontweight="bold")
f.text(.012, .925, "Shaded bands are 90% confidence intervals", fontsize=10, color="#52514e")
f.tight_layout(rect=(0, 0, 1, .91)); FIG.mkdir(exist_ok=True); f.savefig(FIG/"impulse_responses.png", dpi=180, facecolor=f.get_facecolor())
