"""County rainfall by month, built from WFP's CHIRPS file on HDX.

The source reports about 70 older districts, not the 47 counties. Each district code starts with
the code of the county that contains it, so districts are averaged up, weighted by pixel count.
"""
import pandas as pd

from config import RAINFALL, RAW

SOURCE = RAW / "ken_rainfall_subnat_full.csv.gz"
COUNTIES = """Mombasa,Kwale,Kilifi,Tana River,Lamu,Taita Taveta,Garissa,Wajir,Mandera,Marsabit,Isiolo,Meru,
Tharaka-Nithi,Embu,Kitui,Machakos,Makueni,Nyandarua,Nyeri,Kirinyaga,Murang'a,Kiambu,Turkana,West Pokot,Samburu,
Trans Nzoia,Uasin Gishu,Elgeyo-Marakwet,Nandi,Baringo,Laikipia,Nakuru,Narok,Kajiado,Kericho,Bomet,Kakamega,Vihiga,
Bungoma,Busia,Siaya,Kisumu,Homa Bay,Migori,Kisii,Nyamira,Nairobi""".replace("\n", "").split(",")


def county_months():
    d = pd.read_csv(SOURCE, parse_dates=["date"])
    d = d[(d.adm_level == 2) & (d.version == "final")]
    d["county"] = d.PCODE.str[2:5].astype(int).map(dict(enumerate(COUNTIES, start=1)))
    d["weighted"] = d.rfh * d.n_pixels
    ten_day = d.groupby(["county", "date"], as_index=False)[["weighted", "n_pixels"]].sum()
    ten_day["rainfall_mm"] = ten_day.weighted / ten_day.n_pixels
    ten_day["month"] = ten_day.date.dt.to_period("M").dt.to_timestamp()
    m = ten_day.groupby(["month", "county"]).rainfall_mm.agg(["sum", "size"]).reset_index()
    m = m[m["size"] == 3]  # complete months only
    return m.rename(columns={"month": "date", "sum": "rainfall_mm"})[["date", "county", "rainfall_mm"]]


if __name__ == "__main__":
    out = county_months()
    RAINFALL.parent.mkdir(parents=True, exist_ok=True)
    out.round(4).to_csv(RAINFALL, index=False)
    print(out.date.min().date(), out.date.max().date(), out.county.nunique(), "counties", len(out), "rows")
