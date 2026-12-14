"""Hand-checked corporate-action factors in the clean price layer."""

import polars as pl
import pytest

from veyra.clean import prices


def test_manual_factors_give_sane_returns():
    f = {(r[0], r[1]): r[2] for r in prices.MANUAL_FACTORS}
    # DowDuPont: Dow spinoff (prev close 54.42, ex close 36.49) -> about +1.5%
    assert 36.49 * f[("DWDP@2017-09-01", "2019-04-02")] / 54.42 - 1 == pytest.approx(
        0.0151, abs=1e-3
    )
    # Corteva spinoff on top of Massive's 1:3 reverse split (prev 30.52, close 76.10)
    k = f[("DWDP@2017-09-01", "2019-06-03")] / 3
    assert 76.10 * k / 30.52 - 1 == pytest.approx(0.102, abs=2e-3)
    # Envision into AmSurg, 0.334 per share (prev 22.58, close 69.91): +3.4%, like AMSG's +3.2%
    assert 69.91 * f[("ASCA@2004-01-02", "2016-12-02")] / 22.58 - 1 == pytest.approx(
        0.034, abs=2e-3
    )


def test_manual_factors_frame():
    df = prices.manual_factors()
    assert df.columns == ["security_id", "bar_date", "k_derived"]
    assert df["bar_date"].dtype == pl.Date
    assert df["k_derived"].is_between(0.1, 10).all()
