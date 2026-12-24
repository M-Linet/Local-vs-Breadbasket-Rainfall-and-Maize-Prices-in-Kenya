import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from build_panel import prices
from check_data import rainfall_comparison
from build_rainfall import county_months
from config import BREADBASKET, MARKETS, RAINFALL


@pytest.fixture(scope="module")
def rain():
    if not RAINFALL.exists():
        RAINFALL.parent.mkdir(parents=True, exist_ok=True)
        county_months().round(4).to_csv(RAINFALL, index=False)
    return pd.read_csv(RAINFALL, parse_dates=["date"])


def test_one_price_per_market_month():
    p = prices()
    assert not p.duplicated(["market", "month"]).any()
    assert set(p.market) == set(MARKETS)
    assert p.kes_kg.between(5, 250).all()


def test_rainfall_is_complete(rain):
    months = pd.date_range(rain.date.min(), rain.date.max(), freq="MS")
    assert len(rain) == len(months) * 47
    assert not rain.duplicated(["date", "county"]).any()
    assert (rain.rainfall_mm >= 0).all()
    assert set(BREADBASKET) <= set(rain.county)


def test_rainfall_magnitude(rain):
    """Both extractions use CHIRPS, but with different county boundaries, so small gaps are expected."""
    ratio = rainfall_comparison().ratio
    assert abs(ratio.mean() - 1) < 0.05
    assert ratio.between(0.85, 1.15).all()
