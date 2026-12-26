"""Build the market-month panel of real maize prices and rainfall shocks."""
import numpy as np, pandas as pd
from scipy import stats
from config import *

def maize_quotes():
    """Every maize quote for the study markets, in shillings per kg."""
    d = pd.read_csv(RAW/"wfp_food_prices_ken.csv", low_memory=False)
    d = d[d.date.astype(str).str.match(r"\d{4}-")].copy()
    d["price"] = d.price.astype(float)
    d = d[d.commodity.isin(["Maize", "Maize (white)", "Maize (white, dry)"]) & d.market.isin(MARKETS)]
    d = d[~d.priceflag.str.contains("forecast", na=False)]
    d["want"] = d.market.map(lambda m: MARKETS[m][2])
    d = d[d.pricetype == d.want]
    d["kes_kg"] = np.where(d.unit == "90 KG", d.price/90, d.price)
    d["month"] = pd.to_datetime(d.date).dt.to_period("M")
    return d

def prices_first_version():
    """White maize where it exists, other maize where it does not. Kept to reproduce the first results."""
    d = maize_quotes()
    d["rank"] = d.commodity.map({"Maize (white)":0, "Maize (white, dry)":1, "Maize":2})
    d = d.sort_values("rank").groupby(["market", "month"], as_index=False).first()
    return d[["market", "month", "commodity", "kes_kg"]]

def prices():
    """One main series per market. Others fill its missing months only after rescaling over a 12 month overlap."""
    out = []
    for market, g in maize_quotes().groupby("market"):
        w = g.pivot_table(index="month", columns="commodity", values="kes_kg", aggfunc="first")
        order = w.count().sort_values(ascending=False).index
        s = w[order[0]].dropna().to_frame("kes_kg"); s["commodity"] = order[0]
        main = s.kes_kg.copy()
        for other in order[1:]:
            x = w[other].dropna(); both = main.index.intersection(x.index)
            if len(both) < MIN_OVERLAP: continue
            add = x[~x.index.isin(s.index)]*(main[both]/x[both]).median()
            s = pd.concat([s, add.to_frame("kes_kg").assign(commodity=other)])
        s["market"] = market; out.append(s.rename_axis("month").reset_index())
    return pd.concat(out).sort_values(["market", "month"])[["market", "month", "commodity", "kes_kg"]].reset_index(drop=True)

def cpi_monthly():
    """Chain World Bank annual inflation (via FRED) into an index, 2010 = 100, anchored mid-year."""
    f = pd.read_csv(RAW/"kenya_cpi_inflation_fred.csv").set_index("year").inflation_pct
    lvl = {2006: 1.0}
    for y, g in f.items(): lvl[y] = lvl[y-1]*(1+g/100)
    a = pd.Series(lvl)/lvl[2010]*100
    a.index = pd.PeriodIndex([f"{y}-07" for y in a.index], freq="M")
    idx = pd.period_range("2006-07", "2024-07", freq="M")   # no extrapolation past the anchors
    return np.exp(np.log(a).reindex(idx).interpolate()).rename("cpi")

def cbk_inflation():
    """Monthly 12-month inflation from the Central Bank of Kenya, with one published error corrected."""
    d = pd.read_csv(RAW/"cbk_inflation_rates.csv")
    d["month"] = pd.PeriodIndex(d.month, freq="M")
    d = d.set_index("month")
    # CBK lists June 2024 with its two columns swapped: inflation that month was 4.64%, not 6.22%
    j = pd.Period("2024-06", freq="M")
    d.loc[j] = d.loc[j, ["twelve_month_inflation", "annual_average_inflation"]].to_numpy()
    return d

def cpi_chained():
    """Monthly price index built by chaining 12-month inflation from a flat 2004.

    The flat start shifts each calendar month by a constant. Market by calendar month effects
    remove constants like that, so the choice of start does not affect the estimates.
    """
    rate = cbk_inflation().twelve_month_inflation
    level = {pd.Period(year=2004, month=m, freq="M"): 1.0 for m in range(1, 13)}
    for t, g in rate.items(): level[t] = level[t-12]*(1+g/100)
    return (100*pd.Series(level)).rename("cpi")

def basket_weights():
    """Average county maize output, 2020 to 2024, as shares."""
    w = pd.read_csv(RAW/"knbs_maize_production_tonnes.csv").set_index("county").mean(axis=1)
    return (w/w.sum())[BREADBASKET]

def spi(rain, window):
    """Gamma-fitted SPI by calendar month, with a point mass at zero, on the fixed baseline."""
    tot = rain.rolling(window).sum()
    out = pd.Series(np.nan, index=rain.index)
    for m in range(1, 13):
        x = tot[tot.index.month == m].dropna()
        base = x[(x.index.year >= BASELINE[0]) & (x.index.year <= BASELINE[1])]
        q0 = (base <= 0).mean(); pos = base[base > 0]
        a, _, sc = stats.gamma.fit(pos, floc=0)
        p = q0 + (1-q0)*stats.gamma.cdf(x.clip(lower=0), a, loc=0, scale=sc)
        out[x.index] = stats.norm.ppf(np.clip(p, 1e-4, 1-1e-4))
    return out

def rainfall(window=SPI_WINDOW, weighted=False):
    r = pd.read_csv(RAINFALL, parse_dates=["date"])
    w = r.pivot(index="date", columns="county", values="rainfall_mm").sort_index()
    s = {c: spi(w[c], window) for c in {v[0] for v in MARKETS.values()}}
    s = pd.DataFrame(s); s.index = s.index.to_period("M")
    b = (w[BREADBASKET]*basket_weights()).sum(axis=1) if weighted else w[BREADBASKET].mean(axis=1); bs = spi(b, window); bs.index = bs.index.to_period("M")
    return s, bs.rename("spi_basket")

def panel(window=SPI_WINDOW, source=prices, cpi=cpi_monthly, weighted=False):
    p = source()
    p = p.merge(cpi(), left_on="month", right_index=True)
    p["lrp"] = np.log(p.kes_kg/p.cpi*100)
    # drop isolated bad prints: >60% away from the market's 13-month centred median
    p = p.sort_values(["market", "month"])
    med = p.groupby("market").lrp.transform(lambda x: x.rolling(13, center=True, min_periods=5).median())
    bad = (p.lrp-med).abs() > np.log(1.6); print("outliers dropped:", int(bad.sum()))
    p = p[~bad]
    n = p.groupby("market").month.transform("count"); p = p[n >= MIN_MONTHS]
    s, bs = rainfall(window, weighted)
    p["county"] = p.market.map(lambda m: MARKETS[m][0]); p["group"] = p.market.map(lambda m: MARKETS[m][1])
    s = s.reindex(pd.period_range(s.index.min(), max(s.index.max(), p.month.max()), freq="M"))  # prices can run past final rainfall
    p["spi_local"] = [s.at[m, c] for m, c in zip(p.month, p.county)]
    p["spi_basket"] = p.month.map(bs)
    return p

if __name__ == "__main__":
    p = panel(); PROC.mkdir(exist_ok=True, parents=True); p.astype({"month": str}).to_csv(PROC/"panel.csv", index=False)
    print(p.groupby(["group", "market"]).agg(n=("month", "count"), first=("month", "min"), last=("month", "max"), med=("kes_kg", "median")))
    print("corr(local, basket) by market:\n", p.groupby("market")[["spi_local", "spi_basket"]].corr().iloc[0::2, 1].round(2).droplevel(1))
