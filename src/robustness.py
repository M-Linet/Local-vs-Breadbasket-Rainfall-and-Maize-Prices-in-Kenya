"""Core test on pooled non-breadbasket markets, sensitivity checks, and a placebo. Written after the pilot; exploratory."""
import numpy as np, pandas as pd
from config import *
from build_panel import panel, prices_first_version
from local_projections import frame, fit, permute

def pooled(d, y="yavg"):
    u = d[d.group != "Breadbasket"].copy(); u["group"] = "pool"
    r, n, c = fit(u, y, ["spi_local", "spi_basket"], "pool")
    t = r.t_test("spi_basket - spi_local")
    return u, dict(local=100*r.params["spi_local"], local_se=100*r.bse["spi_local"], basket=100*r.params["spi_basket"],
                   basket_se=100*r.bse["spi_basket"], p_basket=r.pvalues["spi_basket"], gap=100*float(t.effect[0]),
                   gap_se=100*float(np.ravel(t.sd)[0]), p_gap=float(np.ravel(t.pvalue)[0]), n=n, years=c)

rows = []
def run(name, d):
    u, s = pooled(d); s["variant"] = name; rows.append(s)
    return u

base = panel(source=prices_first_version); d = frame(base)
u = run("main (SPI-6, real prices)", d)
ri = permute(u, "pool")
for w in (3, 9): run(f"SPI-{w}", frame(panel(w, prices_first_version)))
n = base.copy(); n["lrp"] = np.log(n.kes_kg); run("nominal prices", frame(n))
run("drop 2008", d[d.year != 2008])
run("drop 2020 onward", d[d.year < 2020])
run("long-series markets only", d[d.market.isin(["Nairobi", "Mombasa", "Kisumu", "Mandera", "Marsabit", "Lodwar (Turkana)", "Kitui"])])
run("drop Rift-adjacent Marigat, Lodwar", d[~d.market.isin(["Marigat (Baringo)", "Lodwar (Turkana)"])])
e = d.copy(); e["spi_local"] = e.spi_local.clip(upper=0); e["spi_basket"] = e.spi_basket.clip(upper=0); run("dry shocks only", e)
# placebo: rain now should not explain price moves 7-13 months earlier
pl = d.copy(); pl["ypre"] = pl.groupby("market").lrp.shift(7) - pl.groupby("market").lrp.shift(13)
u2, s2 = pooled(pl, "ypre"); s2["variant"] = "placebo: earlier price change"; rows.append(s2)
out = pd.DataFrame(rows).set_index("variant"); out.to_csv(RES/"robustness.csv")
print(out.round(3).to_string()); print("randomisation p, basket coefficient, pooled:", round(ri, 4))
pd.Series({"randomisation_p_basket_pooled": ri}).to_csv(RES/"randomisation.csv", header=False)
