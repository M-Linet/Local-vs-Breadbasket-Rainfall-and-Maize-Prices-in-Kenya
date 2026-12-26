"""Why does rain appear to explain price changes that came before it? Checks set out in docs/analysis_plan.md."""
import numpy as np
import pandas as pd

from build_panel import cpi_monthly, panel, prices, prices_first_version
from config import RES
from local_projections import frame

RAIN = ["spi_local", "spi_basket"]
PRICE_LAGS = ["dl1", "dl2", "dl3"]
RAIN_LAGS = ["local_6", "basket_6", "local_12", "basket_12"]


def table(source, window=6, lags=(6, 12), cpi=cpi_monthly, weighted=False):
    d = frame(panel(window, source, cpi, weighted))
    rain = panel_rain(window, weighted)
    d["t"] = pd.PeriodIndex(d.t, freq="M")
    d["spi_local"] = [rain["local"].get((c, t), np.nan) for c, t in zip(d.market, d.t)]
    d["spi_basket"] = d.t.map(rain["basket"])
    for name, k in zip((6, 12), lags):
        d[f"local_{name}"] = [rain["local"].get((c, t - k), np.nan) for c, t in zip(d.market, d.t)]
        d[f"basket_{name}"] = (d.t - k).map(rain["basket"])
    g = d.groupby("market").lrp
    d["ypre"] = g.shift(7) - g.shift(13)
    return d[(d.group != "Breadbasket") & d.lrp.notna()]  # same months as the first version


def panel_rain(window=6, weighted=False):
    from build_panel import rainfall
    from config import MARKETS
    s, b = rainfall(window, weighted)
    local = {(m, t): v for m, (c, _, _) in MARKETS.items() for t, v in s[c].items()}
    return {"local": local, "basket": b}


def design(d, y, controls):
    cols = RAIN + controls
    u = d.dropna(subset=[y] + cols)
    X = u[cols] - u.groupby("cm")[cols].transform("mean")
    Y = u[y] - u.groupby("cm")[y].transform("mean")
    # local*a + basket*b = (local+basket)*a + basket*(b-a), so the last coefficient is the gap itself
    X.insert(0, "gap", X.spi_basket)
    X["spi_local"] = X.spi_local + X.spi_basket
    return X.drop(columns="spi_basket").to_numpy(), Y.to_numpy(), u.year.to_numpy().astype(int), u


def cluster_t(X, Y, g, j=0):
    A = np.linalg.inv(X.T @ X)
    b = A @ X.T @ Y
    e = Y - X @ b
    S = np.stack([X[g == c].T @ e[g == c] for c in np.unique(g)])
    G, n, k = len(S), *X.shape
    V = A @ S.T @ S @ A * G / (G - 1) * (n - 1) / (n - k)
    return b[j], np.sqrt(V[j, j])


def wild_bootstrap(X, Y, g, reps=4999, seed=11):
    """Wild cluster bootstrap by year with the null imposed and Rademacher weights."""
    b, se = cluster_t(X, Y, g)
    R = X[:, 1:]
    fit = R @ np.linalg.lstsq(R, Y, rcond=None)[0]
    e = Y - fit
    years, idx = np.unique(g, return_inverse=True)
    A = np.linalg.inv(X.T @ X)
    masks = [idx == c for c in range(len(years))]
    G, n, k = len(years), *X.shape
    adj = G / (G - 1) * (n - 1) / (n - k)
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(reps):
        Ys = fit + e * rng.choice([-1.0, 1.0], G)[idx]
        bs = A @ (X.T @ Ys)
        r = Ys - X @ bs
        S = np.stack([X[m].T @ r[m] for m in masks])
        ses = np.sqrt((A @ S.T @ S @ A)[0, 0] * adj)
        hits += abs(bs[0] / ses) >= abs(b / se)
    return 100 * b, 100 * se, (hits + 1) / (reps + 1)


def shuffle_years(d, y, controls, reps=1999, seed=11, weighted=False):
    """Move whole years of local and breadbasket rain together, keeping calendar months in place."""
    rng = np.random.default_rng(seed)
    X, Y, g, u = design(d, y, controls)
    obs = np.linalg.lstsq(X, Y, rcond=None)[0][0]
    rain = panel_rain(weighted=weighted)
    years = np.unique(g)
    month = u.t.dt.month.to_numpy()
    k = np.unique(month)
    look = {(m, a, q): rain["local"].get((m, pd.Period(year=a, month=q, freq="M")), np.nan)
            for m in u.market.unique() for a in years for q in k}
    bask = {(a, q): rain["basket"].get(pd.Period(year=a, month=q, freq="M"), np.nan) for a in years for q in k}
    hits = 0
    for _ in range(reps):
        mp = dict(zip(years, rng.permutation(years)))
        v = u.copy()
        v["spi_local"] = [look[m, mp[a], q] for m, a, q in zip(u.market, g, month)]
        v["spi_basket"] = [bask[mp[a], q] for a, q in zip(g, month)]
        Xs, Ys, _, _ = design(v, y, controls)
        hits += abs(np.linalg.lstsq(Xs, Ys, rcond=None)[0][0]) >= abs(obs)
    return (hits + 1) / (reps + 1)


def ordinary_p(X, Y, g):
    from scipy import stats
    b, se = cluster_t(X, Y, g)
    return 2 * stats.norm.sf(abs(b / se))


if __name__ == "__main__":
    b = panel_rain()["basket"]
    b = b[b.index.year >= 2006]
    print("Breadbasket rain index, correlation with itself k months earlier:")
    print({k: round(b.corr(b.shift(k)), 2) for k in (6, 12, 18, 24)})

    rows = []
    for name, src in [("first version prices", prices_first_version), ("corrected prices", prices)]:
        d = table(src)
        for ctl, controls in [("price lags", PRICE_LAGS), ("price and rain lags", PRICE_LAGS + RAIN_LAGS)]:
            for test, y in [("placebo", "ypre"), ("main", "yavg")]:
                X, Y, g, u = design(d, y, controls)
                gap, se, p = wild_bootstrap(X, Y, g)
                local, local_se = cluster_t(X, Y, g, 1)
                Z = X.copy(); Z[:, 1] = X[:, 1] - X[:, 0]          # back to separate local and breadbasket terms
                basket, basket_se = cluster_t(Z, Y, g, 0)
                rows.append(dict(prices=name, controls=ctl, test=test, local=100 * local, local_se=100 * local_se,
                                 basket=100 * basket, basket_se=100 * basket_se, gap=gap, se=se, p_clustered=ordinary_p(X, Y, g),
                                 p_bootstrap=p, p_shuffle=shuffle_years(d, y, controls), n=len(Y), years=len(np.unique(g))))
    out = pd.DataFrame(rows)
    RES.mkdir(exist_ok=True)
    out.to_csv(RES / "placebo_diagnosis.csv", index=False)
    print(out.round(3).to_string(index=False))

    d = table(prices)
    loo = []
    for yr in sorted(d.dropna(subset=["ypre"]).year.unique()):
        X, Y, g, _ = design(d[d.year != yr], "ypre", PRICE_LAGS + RAIN_LAGS)
        c, s = cluster_t(X, Y, g)
        loo.append(dict(year_dropped=int(yr), placebo_gap=100 * c, se=100 * s))
    loo = pd.DataFrame(loo)
    loo.to_csv(RES / "placebo_leave_one_year_out.csv", index=False)
    print(loo.round(2).to_string(index=False))
