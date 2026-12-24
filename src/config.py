"""Pre-specified choices. Set before looking at any regression output."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RAW, PROC, RES, FIG = ROOT/"data/raw", ROOT/"data/processed", ROOT/"results", ROOT/"figures"
RAINFALL = PROC/"rainfall_monthly_county.csv"   # written by build_rainfall.py
BREADBASKET = ["Trans Nzoia", "Uasin Gishu", "Nakuru", "Narok", "Bungoma"]
BASELINE = (1991, 2020)      # rainfall climatology
SPI_WINDOW = 6               # months: spans the main maize growing season
HORIZONS = range(0, 13)
MIN_OVERLAP = 12              # months two price series must share before one can extend the other
MIN_MONTHS = 60              # minimum observed months for a market to enter
# market name -> (county, group, price type)
MARKETS = {
 "Eldoret town (Uasin Gishu)": ("Uasin Gishu", "Breadbasket", "Wholesale"),
 "Nakuru":   ("Nakuru",  "Breadbasket", "Wholesale"),
 "Nairobi":  ("Nairobi", "Urban deficit", "Wholesale"),
 "Mombasa":  ("Mombasa", "Urban deficit", "Wholesale"),
 "Kisumu":   ("Kisumu",  "Urban deficit", "Wholesale"),
 "Mandera":  ("Mandera", "Arid and remote", "Retail"),
 "Marsabit": ("Marsabit", "Arid and remote", "Retail"),
 "Lodwar (Turkana)": ("Turkana", "Arid and remote", "Retail"),
 "Garissa":  ("Garissa", "Arid and remote", "Retail"),
 "Hola (Tana River)": ("Tana River", "Arid and remote", "Retail"),
 "Marigat (Baringo)": ("Baringo", "Arid and remote", "Retail"),
 "Kitui":    ("Kitui", "Semi-arid", "Retail"),
 "Kilifi":   ("Kilifi", "Semi-arid", "Retail"),
 "Kajiado":  ("Kajiado", "Semi-arid", "Retail"),
}
