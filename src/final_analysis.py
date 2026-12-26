"""Final run set out in docs/analysis_plan.md. Gap = breadbasket effect minus local effect."""
import numpy as np
import pandas as pd

from build_panel import cpi_chained, prices
from config import RES
from diagnose_placebo import PRICE_LAGS, RAIN_LAGS, cluster_t, design, shuffle_years, table, wild_bootstrap

CONTROLS = PRICE_LAGS + RAIN_LAGS


def flat():
    return (cpi_chained()*0 + 100).rename("cpi")


def estimate(d, y, name, shuffle=None):
    X, Y, g, _ = design(d, y, CONTROLS)
    gap, se, p = wild_bootstrap(X, Y, g)
    local, local_se = cluster_t(X, Y, g, 1)
    Z = X.copy(); Z[:, 1] = X[:, 1] - X[:, 0]
    basket, basket_se = cluster_t(Z, Y, g, 0)
    row = dict(variant=name, test="placebo" if y == "ypre" else "main", local=100*local, local_se=100*local_se,
               basket=100*basket, basket_se=100*basket_se, gap=gap, gap_se=se, p_bootstrap=p, n=len(Y), years=len(np.unique(g)))
    if shuffle is not None: row["p_shuffle"] = shuffle_years(d, y, CONTROLS, weighted=shuffle)
    return row


if __name__ == "__main__":
    final = dict(source=prices, cpi=cpi_chained, weighted=True)
    d = table(**final)
    rows = [estimate(d, y, "final", shuffle=True) for y in ("yavg", "ypre")]
    variants = {
        "nominal prices": dict(final, cpi=flat),
        "unweighted breadbasket": dict(final, weighted=False),
        "3 month rain": dict(final, window=3),
        "9 month rain": dict(final, window=9, lags=(9, 18)),
    }
    for name, kw in variants.items():
        v = table(**kw)
        rows += [estimate(v, y, name) for y in ("yavg", "ypre")]
    out = pd.DataFrame(rows)
    out.to_csv(RES/"final.csv", index=False)
    print(out.round(3).to_string(index=False))

    loo = []
    for yr in sorted(d.dropna(subset=["yavg"]).year.unique()):
        X, Y, g, _ = design(d[d.year != yr], "yavg", CONTROLS)
        gap, se = cluster_t(X, Y, g)
        loo.append(dict(year_dropped=int(yr), gap=100*gap, gap_se=100*se))
    loo = pd.DataFrame(loo)
    loo.to_csv(RES/"final_leave_one_year_out.csv", index=False)
    print(loo.round(2).to_string(index=False))
    placebo = out[(out.variant == "final") & (out.test == "placebo")].p_bootstrap.iloc[0]
    print("Placebo", "FAILS: describe patterns only" if placebo < 0.10 else "passes the planned rule", round(placebo, 3))
