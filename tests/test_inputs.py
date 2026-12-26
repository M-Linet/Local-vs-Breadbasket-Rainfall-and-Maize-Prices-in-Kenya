import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from build_panel import basket_weights, cbk_inflation, cpi_chained


def test_inflation_table_agrees_with_its_own_averages():
    """The mean of 12 monthly rates should sit close to the published annual average."""
    d = cbk_inflation()
    assert len(d) == len(pd.period_range(d.index.min(), d.index.max(), freq="M"))
    gap = (d.twelve_month_inflation.rolling(12).mean() - d.annual_average_inflation).dropna().abs()
    assert gap.max() < 0.7


def test_index_reproduces_published_inflation():
    cpi = cpi_chained()
    assert 100*(cpi["2024-06"]/cpi["2023-06"] - 1) == pytest.approx(4.64)


def test_weights():
    w = basket_weights()
    assert w.sum() == pytest.approx(1)
    assert w.idxmax() == "Uasin Gishu"
