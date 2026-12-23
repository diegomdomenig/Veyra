"""The combined round-3 book: sizes under the cap, repeated signals, daily statistics."""

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import r3_book as B

D1, D2, D3 = date(2015, 3, 2), date(2015, 3, 3), date(2015, 3, 4)


def trades(rows):
    """(trade, name, session, x_session, side, t, x_t, frac)"""
    c = ["trade", "security_id", "session", "x_session", "side", "t", "x_t", "frac"]
    x = pl.DataFrame(rows, schema=c, orient="row").with_columns(
        weight=pl.lit(1.0), sigma=pl.lit(0.04)
    )
    return x.sort("session", "t", maintain_order=True).with_row_index("i")


def test_orders_of_one_time_shrink_to_the_room_left():
    rows = [("LL25", f"N{k}", D1, D1, 1, -5, 390, 1.0) for k in range(50)]
    z = B.sizes(trades(rows), B.Rules())
    assert z["usd"].sum() == pytest.approx(B.CAPITAL)
    assert z["usd"].n_unique() == 1


def test_room_is_what_was_filled_and_frees_after_the_exit():
    rows = [("LL58", f"A{k}", D1, D1, 1, 5, 60, 1.0) for k in range(40)]
    rows += [("EV12", "B", D1, D1, 1, 15, 390, 1.0), ("EV110", "C", D1, D1, 1, 61, 390, 1.0)]
    z = B.sizes(trades(rows), B.Rules())
    assert z.filter(pl.col("trade") == "EV12")["usd"].item() == 0  # the book is full
    assert z.filter(pl.col("trade") == "EV110")["usd"].item() == 12_500  # half a unit, room again


def test_positions_held_overnight_keep_their_room():
    rows = [("EV39", f"A{k}", D1, D2, 1, -5, 390, 1.0) for k in range(40)]
    rows += [("EV111", "B", D2, D2, 1, -5, 390, 1.0), ("EV111", "B", D3, D3, 1, -5, 390, 1.0)]
    z = B.sizes(trades(rows), B.Rules()).filter(pl.col("trade") == "EV111")
    assert z["usd"].to_list() == [0, 25_000]


def test_repeated_signals_and_partial_fills():
    rows = [("LL25", "A", D1, D1, 1, -5, 390, 0.4), ("LL21", "A", D1, D1, 1, -5, 390, 0.4),
            ("LL21", "A", D1, D1, -1, -5, 390, 1.0)]  # fmt: skip
    rows += [(k, "C", D2, D2, 1, -5, 390, 1.0) for k in ("EV111", "EV122", "EV39")]
    z = B.sizes(trades(rows), B.Rules())
    assert z["usd"].to_list()[:3] == [10_000, 0, 25_000]  # same side counts once
    assert z["usd"].to_list()[3:] == pytest.approx([50_000 / 3] * 3)  # one name's limit


def test_equal_risk_never_exceeds_the_unit():
    z = B.sizes(trades([("EV111", "A", D1, D1, 1, -5, 390, 1.0)]), B.Rules(risk=True))
    assert z["usd"].item() == pytest.approx(12_500)


def test_stats():
    v = np.array([1000.0, -3000.0, 1000.0, 5000.0] * 63)
    s = B.stats(v)
    assert s["ret"] == pytest.approx(0.252)
    assert s["dd"] == pytest.approx(0.003)


def test_a_night_trade_earns_nothing_before_the_night(monkeypatch):
    """From the closing auction to the next open: the fund's move after that open is not in the trade, so neither
    session may show it."""
    days = pl.DataFrame({
        "security_id": ["A", "A", "A", "F", "F", "F"], "date": [D1, D2, D3] * 2,
        "close": [100.0, 104.0, 103.0, 50.0, 60.0, 57.0], "tr": [1.0, 1.04, 1.03, 1.0, 1.2, 1.14],
    })  # fmt: skip
    cal = pl.DataFrame({"date": [D1, D2, D3], "early": [False] * 3})
    monkeypatch.setattr(B.r3, "days", lambda y: days)
    monkeypatch.setattr(B.r3, "calendar", lambda: cal)
    monkeypatch.setattr(B.r3, "_etf_ids", lambda y: {"SPY": ("F", 0)})
    # the fund opened 2% up on D2 and rose to 20% by its close
    night = {
        "i": 0,
        "x_session": D2,
        "x_kind": B.r3.OPEN,
        "e_t": 390,
        "hedge_ret": 0.02,
        "gross": 0.01,
    }
    two = {
        "i": 1,
        "x_session": D3,
        "x_kind": B.r3.CLOSE,
        "e_t": 390,
        "hedge_ret": 0.14,
        "gross": -0.11,
    }
    day = {
        "i": 2,
        "x_session": D2,
        "x_kind": B.r3.CLOSE,
        "e_t": 0,
        "hedge_ret": 0.25,
        "gross": -0.21,
    }
    x = pl.DataFrame([r | {"security_id": "A", "session": D1, "side": 1, "beta": 1.0, "px_e": 100.0, "hedge": "SPY"}
                      for r in (night, two, day)])  # fmt: skip
    m = {
        i: q["g"].to_list()
        for (i,), q in B.marks(x).sort("i", "date").group_by("i", maintain_order=True)
    }
    assert m[0] == pytest.approx([0.0, 0.01], abs=1e-12)
    assert m[1] == pytest.approx([0.0, 0.04 - 0.20, -0.11 + 0.16])
    assert m[2] == pytest.approx(
        [-(1.25 / 1.2 - 1), -0.21 + (1.25 / 1.2 - 1)]
    )  # in before the close: marked back

    early = cal.with_columns(early=pl.col("date") == D1)
    monkeypatch.setattr(B.r3, "calendar", lambda: early)
    e = B.marks(x.filter(pl.col("i") == 0).with_columns(e_t=pl.lit(210))).sort("date")
    assert e["g"].to_list() == pytest.approx([0.0, 0.01], abs=1e-12)  # a 13:00 close is a close
