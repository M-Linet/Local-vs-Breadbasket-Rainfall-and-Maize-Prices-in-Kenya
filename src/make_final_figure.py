"""Estimated price response to breadbasket and local rain, first version against final run."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

from config import FIG, RES

INK, MUTED, GRID, OLD, NEW = "#0b0b0b", "#52514e", "#e1e0d9", "#898781", "#2a78d6"

first = pd.read_csv(RES/"robustness.csv").set_index("variant").loc["main (SPI-6, real prices)"]
final = pd.read_csv(RES/"final.csv").query("variant == 'final' and test == 'main'").iloc[0]
t = stats.t.ppf(0.975, int(final.years) - 1)

fig, ax = plt.subplots(figsize=(8, 3.6), dpi=200)
fig.patch.set_facecolor("white")
for y0, key, label in [(1, "basket", "Rain in the\nbreadbasket"), (0, "local", "Rain in the\nmarket's county")]:
    for dy, row, colour, name in [(0.16, first, OLD, "First version"), (-0.16, final, NEW, "Final run")]:
        est, half = row[key], t*row[f"{key}_se"]
        ax.plot([est - half, est + half], [y0 + dy]*2, color=colour, lw=2, solid_capstyle="round")
        ax.plot(est, y0 + dy, "o", ms=9, color=colour, mec="white", mew=1.5)
        ax.annotate(f"{name}: {est + 0:.1f}%".replace("-0.0", "0.0"), (est + half, y0 + dy), xytext=(8, 0), textcoords="offset points",
                    va="center", fontsize=9, color=INK if colour == NEW else MUTED)
ax.axvline(0, color=MUTED, lw=1)
ax.set_yticks([1, 0], ["Rain in the\nbreadbasket", "Rain in the\nmarket's county"], fontsize=10, color=INK)
ax.set_ylim(-0.55, 1.5)
ax.set_xlim(-11.5, 10)
ax.set_xlabel("Change in maize price, 3 to 9 months after wetter rain (%)", fontsize=9, color=MUTED)
ax.xaxis.grid(True, color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.tick_params(length=0, colors=MUTED)
ax.tick_params(axis="y", colors=INK)
for s in ax.spines.values():
    s.set_visible(False)
fig.suptitle("The early lead for breadbasket rain did not last", x=0.02, ha="left", fontsize=13, fontweight="bold", color=INK)
fig.text(0.02, 0.875, "11 markets outside the breadbasket. Lines show 95% intervals; all four include zero.", fontsize=9, color=MUTED)
fig.tight_layout(rect=(0, 0, 1, 0.88))
fig.savefig(FIG/"final_result.png")
print({k: (round(r[k] - t*r[f'{k}_se'], 2), round(r[k] + t*r[f'{k}_se'], 2)) for r in (first, final) for k in ("basket", "local")}, first.basket + t*first.basket_se)
