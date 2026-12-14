"""Pseudo-holdout ports of the group-B books (N10, N1+N2, N3, N4, N9): the PH path needs
``allow_ph``, nothing reaches 2022, PH caches live apart from the in-sample ones, and (where the
in-sample caches exist) N10 reproduces its in-sample headline."""

from __future__ import annotations

from datetime import date

import pytest

from veyra.research import ph
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_earnings as RE
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.research.intraday.alphas import r2_sharpen as RS


@pytest.mark.parametrize(
    "call",
    [
        lambda: X.Ctx(window="ph"),
        lambda: N.n10("ph"),
        lambda: N.n1("ph"),
        lambda: N.n2("ph"),
        lambda: N.n3("ph"),
        lambda: N.jb_0935("ph"),
        lambda: N.n4("ph"),
        lambda: N.n9("ph"),
        lambda: N.view("ph"),
    ],
)
def test_ph_books_need_allow_ph(call):
    with pytest.raises(PermissionError):
        call()


def test_unknown_window_is_refused():
    with pytest.raises(ValueError):
        X.panel_for("holdout")
    with pytest.raises(ValueError):
        X._sessions(None, "holdout")


def test_2022_is_refused():
    with pytest.raises(PermissionError):
        X.eightk_units((2021, 2022), members_only=False)
    with pytest.raises(PermissionError):
        X.offering_events(date(2021, 12, 1), date(2022, 1, 3))
    with pytest.raises(PermissionError):
        RS.build_premarket(years=[2021, 2022], root=ph.cache_root(RS.ROOT, "ph"), ad=object())


def test_ph_never_writes_in_sample_roots():
    with pytest.raises(PermissionError):
        RS.build_premarket(years=[2020], root=RS.ROOT, ad=object())
    with pytest.raises(PermissionError):
        RE.build_paths([2020, 2021], root=RE.ROOT)


def test_ph_cache_roots_are_apart():
    assert ph.cache_root(X.OUT, "ph") == ph.root() / "r2_edgar"
    assert ph.cache_root(X.JEV_CACHE, "ph") == ph.root() / "news_jev" / "r2_edgar"
    assert ph.cache_root(RS.ROOT, "ph") == ph.root() / "r2_sharpen"
    assert N.earn_root("ph") == ph.root() / "r2_earnings"
    assert N.earn_root("is") == RE.ROOT


def test_report_row_years():
    class R:
        summary = {k: 1.0 for k in ("trades_per_day", "gross_bps", "t_gross", "cost_bps",
                                    "net_bps", "hit_rate", "sharpe_gross", "sharpe_net",
                                    "capped_share", "top5pct_days_share")} | {"n_trades": 16}
        name = "x"

        class by_year:  # noqa: N801
            height = 0

    assert X.report_row(R())["per_year"] == 2
    assert X.report_row(R(), n_years=2)["per_year"] == 8


@pytest.mark.skipif(not (X.OUT / "i14.json").exists() or not (X.OUT / "offer_events.parquet").exists(),
                    reason="in-sample r2_edgar caches not present")  # fmt: skip
def test_n10_reproduces_in_sample():
    r = N.n10("is")
    s = N.stats(r["I14 all convertibles short MOO->MOC"])
    assert s["n"] == 400
    assert s["gross_bps"] == pytest.approx(51.11183611639512, abs=1e-9)
    assert s["t"] == pytest.approx(3.231678533832958, abs=1e-9)
    s = N.stats(r["I14 size>=3% no buyback short MOO->MOC"])
    assert s["n"] == 166 and s["gross_bps"] == pytest.approx(55.253080947641735, abs=1e-9)
