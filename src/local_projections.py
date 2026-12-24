"""Panel local projections: whose rain moves each market's maize price?"""
import numpy as np, pandas as pd, sys
import statsmodels.api as sm
from config import *
from build_panel import panel, prices_first_version

GROUPS = ["Breadbasket", "Urban deficit", "Semi-arid", "Arid and remote"]

def frame(p):
    out = []
    for m, g in p.groupby("market"):
        s = g.set_index("month").sort_index()
        idx = pd.period_range(s.index.min(), s.index.max(), freq="M")
        s = s.reindex(idx); s[["market", "group"]] = s[["market", "group"]].ffill()
        s["spi_local"] = s.spi_local; s["l0"] = s.lrp
        s["base"] = s.lrp.shift(1)
        for h in HORIZONS: s[f"y{h}"] = s.lrp.shift(-h) - s.base
        s["yavg"] = s[[f"y{h}" for h in range(3, 10)]].mean(axis=1, skipna=False)
        for k in (1, 2, 3): s[f"dl{k}"] = (s.lrp - s.lrp.shift(1)).shift(k)
        s["cm"] = s.market + "_" + s.index.month.astype(str)
        s["year"] = s.index.year; s["t"] = s.index.astype(str)
        out.append(s)
    return pd.concat(out)

def fit(d, y, shocks, group=None):
    """Within-transform market x calendar month, OLS, cluster by calendar year."""
    use = d if group is None else d[d.group == group]
    c = list(shocks)+["dl1", "dl2", "dl3"]
    u = use.dropna(subset=[y]+c)[[y, "cm", "year"]+c].copy()
    X = u[c]-u.groupby("cm")[c].transform("mean"); Y = u[y]-u.groupby("cm")[y].transform("mean")
    r = sm.OLS(Y, X).fit(cov_type="cluster", cov_kwds={"groups": u.year})
    return r, len(u), u.year.nunique()

def permute(d, group, y="yavg", n=2000, seed=11, local=True):
    """Randomisation inference: reassign whole basket-rain years. Returns p-value for spi_basket."""
    rng = np.random.default_rng(seed)
    obs = fit(d, y, (["spi_local"] if local else [])+["spi_basket"], group)[0].params["spi_basket"]
    yrs = sorted(d.year.dropna().unique().astype(int)); series = d.groupby("t").spi_basket.first()
    u = d[d.group == group].dropna(subset=[y, "spi_local", "spi_basket", "dl1", "dl2", "dl3"]).copy()
    mon = u.t.str[5:]; rest = (["spi_local"] if local else [])+["dl1", "dl2", "dl3"]
    Xr = (u[rest]-u.groupby("cm")[rest].transform("mean")).values
    Y = (u[y]-u.groupby("cm")[y].transform("mean")).values
    hit = 0; yr = u.year.astype(int).values
    for _ in range(n):
        mp = dict(zip(yrs, rng.permutation(yrs)))
        k = [f"{mp[a]}-{b}" for a, b in zip(yr, mon)]
        z = series.reindex(k).values
        ok = ~np.isnan(z); zz = pd.Series(z[ok]); g = u.cm.values[ok]
        zz = (zz-zz.groupby(g).transform("mean")).values
        A = np.column_stack([zz, Xr[ok]]); b = np.linalg.lstsq(A, Y[ok], rcond=None)[0][0]
        hit += abs(b) >= abs(obs)
    return (hit+1)/(n+1)

def summary(d, label):
    rows = []
    for g in GROUPS:
        for spec, shocks in [("horse race", ["spi_local", "spi_basket"]), ("local only", ["spi_local"]), ("basket only", ["spi_basket"])]:
            r, n, c = fit(d, "yavg", shocks, g)
            for s in shocks:
                rows.append(dict(sample=label, group=g, spec=spec, shock=s, pct_per_sd=100*r.params[s], se=100*r.bse[s], p=r.pvalues[s], n=n, years=c))
    return pd.DataFrame(rows)

if __name__ == "__main__":
    p = panel(source=prices_first_version); d = frame(p); RES.mkdir(exist_ok=True)
    s = summary(d, "main"); s.to_csv(RES/"main.csv", index=False)
    print(s[s.spec == "horse race"].round(3).to_string())
    irf = []
    for g in GROUPS:
        for h in HORIZONS:
            # Breadbasket local and basket rain are near-identical (r about 0.97), so no horse race there.
            shocks = ["spi_basket"] if g == "Breadbasket" else ["spi_local", "spi_basket"]
            r, n, _ = fit(d, f"y{h}", shocks, g)
            for v in shocks:
                irf.append(dict(group=g, h=h, shock=v, b=100*r.params[v], se=100*r.bse[v], n=n))
    pd.DataFrame(irf).to_csv(RES/"irf.csv", index=False)
    print(pd.DataFrame(irf).pivot_table(index="h", columns=["group", "shock"], values="b").round(1).to_string())
    ri = {g: permute(d, g, local=g != "Breadbasket") for g in GROUPS}   # basket-only where rains are collinear
    pd.Series(ri, name="randomisation_p").to_csv(RES/"randomisation_groups.csv"); print("RI p:", {k: round(float(v), 4) for k, v in ri.items()})
