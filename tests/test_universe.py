from datetime import date

import polars as pl

from veyra import universe as U


def _stats(rows):
    """rows: (formation_date, security_id, ticker, close, adv, adv_bars, history_bars, suspect)"""
    return pl.DataFrame(
        rows,
        schema={
            "formation_date": pl.Date,
            "security_id": pl.String,
            "ticker": pl.String,
            "close": pl.Float64,
            "adv": pl.Float64,
            "adv_bars": pl.Int32,
            "history_bars": pl.Int32,
            "suspect_recent": pl.Boolean,
        },
        orient="row",
    )


def _row(f, sid, adv, close=20.0, ticker=None, adv_bars=60, hist=252, suspect=False):
    return (f, sid, ticker or sid, close, adv, adv_bars, hist, suspect)


F1, F2, F3 = date(2020, 1, 31), date(2020, 2, 28), date(2020, 3, 31)


def test_exclusion_rules_and_rank():
    r = U.rank(
        _stats(
            [
                _row(F1, "A", 9e6),
                _row(F1, "B", 8e6),
                _row(F1, "PENNY", 99e6, close=4.99),
                _row(F1, "NEW", 99e6, hist=239),
                _row(F1, "THIN", 99e6, adv_bars=49),
                _row(F1, "SUS", 99e6, suspect=True),
                _row(F1, "BRKa", 99e6, ticker="BRKpA"),
                _row(F1, "VALEP", 99e6, ticker="VALE.P"),
                _row(F1, "BRKB", 1e6, ticker="BRK.B"),
            ]
        )
    )
    got = dict(r.select("security_id", "reason").rows())
    assert got == {
        "A": None,
        "B": None,
        "PENNY": "price",
        "NEW": "history",
        "THIN": "thin_trading",
        "SUS": "suspect_return",
        "BRKa": "ticker_suffix",
        "VALEP": "ticker_suffix",
        "BRKB": None,
    }
    assert dict(r.filter("eligible").select("security_id", "rank").rows()) == {
        "A": 1,
        "B": 2,
        "BRKB": 3,
    }


def test_buffer_keeps_incumbents_and_fills_to_size():
    ranked = U.rank(
        _stats(
            [
                # month 1: A, B in
                _row(F1, "A", 30.0), _row(F1, "B", 20.0), _row(F1, "C", 10.0),
                # month 2: C, D overtake; A (rank 3) stays inside the buffer, B (rank 4) leaves
                _row(F2, "C", 40.0), _row(F2, "D", 35.0), _row(F2, "A", 30.0), _row(F2, "B", 20.0),
                # month 3: A turns ineligible, so it leaves even though it is liquid
                _row(F3, "A", 99.0, close=1.0), _row(F3, "C", 40.0), _row(F3, "D", 35.0),
            ]
        )
    )  # fmt: skip
    sel = U.select_members(ranked, size=2, buffer=3).filter("member")

    def members(f):
        return dict(
            sel.filter(pl.col("formation_date") == f).select("security_id", "new_member").rows()
        )

    assert members(F1) == {"A": True, "B": True}
    assert members(F2) == {"A": False, "C": True}
    assert members(F3) == {"C": False, "D": True}


def test_trailing_windows_count_sessions_not_rows():
    bars = pl.DataFrame(
        {
            "security_id": ["X"] * 4,
            "di": [0, 1, 2, 10],
            "dollar_volume": [1.0, 2.0, 3.0, 100.0],
            "ret_suspect": [True, False, False, False],
        },
        schema_overrides={"di": pl.UInt32},
    )
    out = U.trailing_stats(bars.lazy()).collect()
    # With 60-session windows everything is in range; the suspect bar at di 0 is seen at di 10.
    assert out["adv_bars"].to_list() == [1, 2, 3, 4]
    assert out["adv"].to_list()[-1] == 2.5
    assert out["suspect_recent"].to_list() == [True, True, True, True]
    late = bars.with_columns(pl.col("di") + pl.Series([0, 0, 0, 60], dtype=pl.UInt32))
    out = U.trailing_stats(late.lazy()).collect()
    assert out["adv_bars"].to_list()[-1] == 1  # di 70: the window (10, 70] holds one bar
    assert out["suspect_recent"].to_list()[-1] is False


def test_formation_dates_skip_unfinished_month():
    days = [
        date(2024, 3, 27),
        date(2024, 3, 28),
        date(2024, 4, 1),
        date(2024, 4, 30),
        date(2024, 5, 1),
    ]
    cal = pl.DataFrame({"date": days}).with_row_index("di")
    f = U.formation_dates(cal)
    assert f["formation_date"].to_list() == [date(2024, 3, 28), date(2024, 4, 30)]
    assert f["effective_start"].to_list() == [date(2024, 4, 1), date(2024, 5, 1)]
    assert f["effective_end"].to_list() == [date(2024, 4, 30), date(2024, 5, 31)]
    # Data ending on a month's last session completes that month.
    f = U.formation_dates(cal.head(4))
    assert f["formation_date"].to_list()[-1] == date(2024, 4, 30)
