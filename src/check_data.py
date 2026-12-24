"""Data checks that run before any modelling. Looks at inputs only, never at regression results."""
import sqlite3

import pandas as pd

from build_panel import prices_first_version
from config import RAINFALL, ROOT

SEASON_DAYS = 184  # March to August


def query(name):
    """Load the market-month prices into an in-memory database and run one file from sql/."""
    p = prices_first_version()
    p["month"] = p.month.astype(str)
    with sqlite3.connect(":memory:") as db:
        p.to_sql("prices", db, index=False)
        return pd.read_sql((ROOT / "sql" / f"{name}.sql").read_text(), db)


def rainfall_comparison():
    """County table against an independent CHIRPS extraction for Machakos (Google Earth Engine)."""
    r = pd.read_csv(RAINFALL, parse_dates=["date"])
    r = r[(r.county == "Machakos") & r.date.dt.month.between(3, 8)]
    table = (r.groupby(r.date.dt.year.rename("year")).rainfall_mm.sum() / SEASON_DAYS).rename("county_table")
    ref = pd.read_csv(ROOT / "data/reference/machakos_chirps_check.csv").set_index("year").mm_per_day
    out = pd.concat([ref.rename("reference"), table], axis=1, join="inner")
    out["ratio"] = out.county_table / out.reference
    return out


if __name__ == "__main__":
    pd.set_option("display.width", 160)
    print("Coverage\n", query("market_coverage").to_string(index=False))
    print("\nSeries switches\n", query("series_switches").to_string(index=False))
    rain = rainfall_comparison()
    print("\nMachakos rainfall, mm per day\n", rain.round(2).to_string())
    print("correlation:", round(rain.reference.corr(rain.county_table), 3))
