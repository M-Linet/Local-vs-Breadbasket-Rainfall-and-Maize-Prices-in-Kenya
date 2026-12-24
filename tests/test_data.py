import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from build_panel import prices
from check_data import rainfall_comparison
from config import BREADBASKET, MARKETS, RAW


@pytest.fixture(scope="module")
def rain():
    return pd.read_csv(RAW / "chirps_monthly_county.csv", parse_dates=["date"])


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


@pytest.mark.xfail(strict=True, reason="County table holds about half the expected rainfall; replace with original CHIRPS")
def test_rainfall_magnitude():
    assert rainfall_comparison().ratio.between(0.9, 1.1).all()
