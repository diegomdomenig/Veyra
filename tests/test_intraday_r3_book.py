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
