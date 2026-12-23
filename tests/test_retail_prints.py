"""Retail details of off-exchange prints on hand-built trades."""

import polars as pl
import pytest
from test_trade_buckets import D, frame, ns

from veyra.intraday import retail_prints as R
from veyra.intraday import trades_features as TF

S = TF.Session.of(D, early=False)


def test_signs_improvement_and_auction_prints():
    rows = [
        (ns(9, 30, 0.5), 10.00, 5000, 12, "17"),  # Nasdaq's opening auction
        (ns(9, 30, 1), 10.00, 300, 4, None),  # overnight order at the opening price
        (ns(9, 30, 2), 10.00, 20_000, 4, None),  # an institution's guaranteed open
        (ns(9, 31), 10.01, 200, 4, None),  # one cent off
        (ns(9, 36), 10.00, 400, 4, None),  # too late for the receipt
        (ns(9, 36, 5), 10.05, 100, 12, None),
        (ns(9, 36, 6), 10.0490, 200, 4, None),  # sub-penny buy (0.1 cent improvement), down-tick
        (ns(9, 36, 7), 10.0480, 50, 4, "37"),  # odd-lot buy, 0.2 cent, down against the last trade
        (ns(9, 36, 8), 10.0510, 3000, 4, None),  # sub-penny sell, 0.1 cent, up-tick, large
        (ns(9, 36, 9), 10.0550, 100, 4, None),  # the middle: not retail
        (ns(9, 36, 10), 10.0610, 100, 12, None),  # on exchange: not retail
        (ns(16, 0, 1), 11.00, 9000, 12, "8"),  # closing auction
        (ns(16, 4), 11.00, 150, 4, "12"),
        (ns(16, 40), 11.00, 150, 4, "12"),
    ]
    x = R.print_features(frame(rows), S)
    assert x["bucket"].to_list() == [0, 1, 78]
    a, b, c = x.iter_rows(named=True)
    assert (a["op_n"], a["op_vol"], a["op1_n"], a["op_big_vol"]) == (1, 300, 1, 20_000)
    assert (b["tick_buy_vol"], b["tick_sell_vol"]) == (3000, 200)  # the odd lot apart
    assert (b["tick_odd_buy_vol"], b["tick_odd_sell_vol"]) == (0, 50)
    assert (b["nn_bb"], b["nn_bs"], b["nn_sb"], b["nn_ss"]) == (0, 2, 1, 0)
    assert b["imp_buy"] == pytest.approx(200 * 1 + 50 * 2)
    assert b["imp_sell"] == pytest.approx(3000 * 1)
    assert (b["mid_n"], b["mid_vol"], b["odd_buy_n"], b["large_sell_n"]) == (1, 100, 1, 1)
    assert (c["cl_n"], c["cl_vol"], c["op_n"]) == (1, 150, 0)
    assert x.schema == pl.Schema(R.SCHEMA)


def test_no_trades():
    assert R.print_features(frame([]), S).is_empty()
