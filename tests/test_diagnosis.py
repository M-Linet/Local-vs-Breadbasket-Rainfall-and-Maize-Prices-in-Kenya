import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from build_panel import prices, prices_first_version
from diagnose_placebo import PRICE_LAGS, cluster_t, design, table


@pytest.mark.parametrize("y, variant", [("yavg", "main (SPI-6, real prices)"), ("ypre", "placebo: earlier price change")])
def test_diagnosis_starts_from_the_first_version(y, variant):
    first = pd.read_csv(ROOT / "results/robustness.csv").set_index("variant").loc[variant]
    X, Y, g, _ = design(table(prices_first_version), y, PRICE_LAGS)
    gap, _ = cluster_t(X, Y, g)
    assert len(Y) == first.n
    assert 100 * gap == pytest.approx(first.gap, abs=1e-6)


def test_series_rule():
    p = prices().set_index(["market", "month"]).sort_index()
    ends = p.reset_index().groupby("market").month.max().astype(str)
    assert ends["Garissa"] == ends["Mandera"] == ends["Marsabit"] == "2020-12"
    assert p.index.is_unique
