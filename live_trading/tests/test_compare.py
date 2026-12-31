"""Our own system against the paper account: every part by hand, and the sum to the cent."""

import math
import random
import sqlite3
from datetime import date, datetime, timedelta
from datetime import time as clock

import polars as pl
import pytest
from veyra_live import alerts, compare, prices
from veyra_live import run as R
from veyra_live.compare import CLOSED, NONE, OPEN, UNKNOWN, Auction, Compare, Missing, Tape
from veyra_live.journal import CROSS, FIX, HEDGE, SPLIT, STOCK
from veyra_live.model import Exit
from veyra_live.settings import NY
from world import DAYS, PX, World, ny, trade

SUMMARY = compare.summary  # ``conftest`` takes it away from the other tests
MON, TUE, WED, THU, FRI = (date(2026, 12, d) for d in (7, 8, 9, 10, 11))
XMAS = date(2026, 12, 24)  # closes at 13:00


class Fake(Tape):
    """A tape without a network. What is not in it did not happen: no auction, no trade."""

    def __init__(self, at=None, **kw):
        super().__init__(**kw)
        self.at = at or datetime.combine(FRI, clock(18), tzinfo=NY)
        self.opens, self.closes, self.bars, self.acts, self.down, self.asked = {}, {}, {}, {}, set(), []

    def _ask(self, what, *key):
        self.asked.append((what, *key))
        if key[0] in self.down:
            raise ConnectionError("down")

    def ask_opening(self, t, day):
        self._ask("opening", t, day)
        x = self.opens.get((t, day), math.nan)
        return x if isinstance(x, Auction) else Auction(x, 1e6 if x == x else math.nan)

    def ask_closing(self, t, day):
        self._ask("closing", t, day)
        return self.closes.get((t, day), math.nan)

    def ask_minutes(self, t, day):
        self._ask("minutes", t, day)
        return self.bars.get((t, day), {})

    def ask_day(self, t, day):
        self._ask("day", t, day)
        m = self.bars.get((t, day), {})
        return (m[min(m)][0], m[max(m)][0]) if m else (math.nan, math.nan)

    def ask_actions(self, day):
        return self.acts.get(day, {})

    def ask_names(self, day):
        return {s: {"ticker": s, "rank": 200, "sigma": 0.02, "adv": 1e8} for s in ("AAA", "BBB")}


class Book:
    """A journal written line by line."""

    def __init__(self, path):
        from veyra_live.journal import Journal

        self.path, self.n = path, 0
        self.db = Journal(path).db

    def lot(self, symbol, want, entry="open", exits=MON, at=None, side=1, day=MON, hedge="XLF", ratio=1.0, lim=None, t=-5, trade="T",
            label=None, price=None, inputs="{}"):  # fmt: skip
        """``price``: of the hedge, as it is written down with its first order."""
        d = f"{day:%Y%m%d}-{trade}-{symbol}"
        self.db.execute("insert or ignore into decisions values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                        (d, trade, symbol, symbol, str(day), side, t, entry, hedge, inputs, ny(day, 9, 25).isoformat(), "traded", "", "{}"))  # fmt: skip
        k = f"{d}/{label or trade}"
        self.db.execute("insert into lots values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,null)", (
            k, d, label or trade, symbol, side, hedge, ratio, str(exits), at, want, entry, ny(day, 9, 35).isoformat(), lim, 1.0))  # fmt: skip
        if price:
            self.db.execute("insert into hedges values(?,?,?,?)", (k, hedge, price, ny(day, 9, 31).isoformat()))
        return k

    def fill(self, at, symbol, qty, price, parts=None, purpose=STOCK, filled=None, kind="market"):
        """``qty`` signed; ``parts``: shares by lot."""
        self.n += 1
        k, day = f"o{self.n:04}", at.date()
        self.db.execute("insert into orders(id, session, purpose, symbol, side, qty, kind, ref_price, made_at, status, filled, price, filled_at)"
                        " values(?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            k, str(day), purpose, symbol, 1 if qty > 0 else -1, abs(qty), kind, price, at.isoformat(), "filled",
            abs(qty) if filled is None else filled, price, at.isoformat()))  # fmt: skip
        for lot, q in ({parts: abs(qty)} if isinstance(parts, str) else parts or {}).items():
            self.db.execute("insert into parts values(?,?,?)", (k, lot, q))

    def no(self, trade, symbol, status, why, day=MON, inputs="{}"):
        self.db.execute("insert into decisions values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            f"{day:%Y%m%d}-{trade}-{symbol}", trade, symbol, symbol, str(day), 1, -5, "open", "XLF", inputs, ny(day, 9, 26).isoformat(), status, why, "{}"))  # fmt: skip


@pytest.fixture
def b(tmp_path):
    return Book(tmp_path / "journal.sqlite")


@pytest.fixture
def x():
    """Two stocks and a fund over a week. AAA opens at 100 and closes at 102 on Monday, XLF at 50 and 51."""
    t = Fake()
    for i, d in enumerate((MON, TUE, WED, THU, FRI)):
        t.opens |= {("AAA", d): 100.0 + i, ("BBB", d): 20.0 + i, ("XLF", d): 50.0 + i}
        t.closes |= {("AAA", d): 102.0 + i, ("BBB", d): 21.0 + i, ("XLF", d): 51.0 + i}
        for s, p in (("AAA", 101.0), ("BBB", 20.5), ("XLF", 50.5)):
            t.bars[s, d] = {m: (p + i, 1e5) for m in range(390)}
    return t


def run(b, x, session=MON, since=None):
    r = compare.compare(compare.read(b.path), x, session, since)
    for q in r.lots.filter(pl.col("difference").is_not_null()).iter_rows(named=True):
        assert q["difference"] == pytest.approx(q["paper"] - q["model"], abs=1e-9)
        assert sum(q[k] for k in compare.PARTS) == pytest.approx(q["difference"], abs=1e-9)
    if r.account is not None and r.explained is not None:
        assert r.account == pytest.approx(r.explained, abs=1e-7)
    return r


def one(b, x, session=MON):
    r = run(b, x, session)
    assert r.lots.height == 1
    return r.lots.row(0, named=True)


# --------------------------------------------------------------------------- by hand


def test_every_part_of_a_simple_trade(b, x):
    k = b.lot("AAA", 10, price=50.2)
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.5, k)
    b.fill(ny(MON, 9, 31), "XLF", -20, 50.3, purpose=HEDGE)
    b.fill(ny(MON, 15, 57), "XLF", 20, 50.8, purpose=HEDGE)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 101.8, k, kind="close")
    r = run(b, x)
    q = r.lots.row(0, named=True)
    assert (q["state"], q["closed"], q["filled"], q["model_shares"], q["value"]) == (CLOSED, MON, 10, 10, 1000.0)
    assert q["model_stock"] == pytest.approx(20.0) and q["model_hedge"] == pytest.approx(-1000 * (51 / 50 - 1))
    assert q["paper_stock"] == pytest.approx(13.0)
    assert q["paper_hedge"] == pytest.approx(-1005 * (50.8 / 50.2 - 1))
    assert (q["entry"], q["exit"], q["shares"]) == (pytest.approx(-5.0), pytest.approx(-2.0), 0.0)
    assert q["hedge"] == pytest.approx(-1005 * (50.8 / 50.2 - 1) + 20)
    # the orders in the fund lost 20 x 0.5; what the trade's own hedge does not explain of it is the remainder
    assert r.days == [{"session": MON, "remainder": pytest.approx(-10.0 - q["paper_hedge"]), "stray": 0.0}]
    assert r.account == pytest.approx(13.0 - 10.0)


def test_a_short_without_a_hedge(b, x):
    k = b.lot("AAA", 10, side=-1, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", -10, 99.0, k)
    b.fill(ny(MON, 16, 0, 5), "AAA", 10, 103.0, k)
    q = one(b, x)
    assert (q["model"], q["paper"], q["entry"], q["exit"]) == (-20.0, -40.0, -10.0, -10.0)
    assert q["model_hedge"] == q["paper_hedge"] == q["hedge"] == 0.0


def test_what_was_not_filled_counts_with_its_hedge(b, x):
    b.lot("AAA", 10)
    q = one(b, x)
    assert (q["state"], q["filled"], q["paper"]) == (CLOSED, 0, 0.0)
    assert q["shares"] == q["difference"] == pytest.approx(-(20.0 - 20.0))
    b.lot("BBB", 10, hedge="", trade="U")
    r = run(b, x)
    assert r.lots.filter(pl.col("symbol") == "BBB")["shares"].item() == pytest.approx(-10.0)


def test_a_partial_fill_that_a_second_order_finishes(b, x):
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, k, filled=4, kind="open")
    b.fill(ny(MON, 9, 32), "AAA", 6, 102.0, k, filled=4)
    b.fill(ny(MON, 16, 0, 5), "AAA", -8, 102.0, k)
    q = one(b, x)
    assert (q["filled"], q["paper_entry"]) == (8, 101.0)
    assert (q["entry"], q["exit"], q["shares"]) == (-8.0, 0.0, -4.0)


def test_a_limit_is_reached_by_the_real_auction_or_not_at_all(b, x):
    b.lot("AAA", 10, lim=99.0)  # the auction was at 100
    q = one(b, x)
    assert (q["state"], q["model"], q["paper"], q["difference"]) == (NONE, 0.0, 0.0, 0.0)
    assert not [a for a in x.asked if a[0] != "opening"]  # no other price is asked for
    b.lot("BBB", 10, lim=20.0, trade="U")  # exactly at it is not better
    assert run(b, x).lots["state"].to_list() == [NONE, NONE]


def test_the_paper_account_fills_what_our_system_would_not_have(b, x):
    k = b.lot("AAA", 10, lim=99.0, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 98.5, k)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 101.0, k)
    q = one(b, x)
    assert (q["model"], q["paper"]) == (0.0, 25.0)
    assert (q["entry"], q["exit"], q["shares"]) == (15.0, -10.0, 20.0)
    assert "limit" in q["why"]


def test_the_hedge_of_a_limit_order_trades_in_the_minute_after_the_auction(b, x):
    x.opens["AAA", MON] = Auction(100.0, 1e6, 3)
    x.bars["XLF", MON] = {1: (60.0, 1e5), 7: (50.0, 1e5)}  # none in minute 3: the next that has one
    b.lot("AAA", 10, lim=101.0)
    assert one(b, x)["model_hedge"] == pytest.approx(-1000 * (51 / 50 - 1))


def test_a_stock_without_an_opening_auction_is_not_traded_by_research(b, x):
    del x.opens["AAA", MON]
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 31), "AAA", 10, 100.0, k)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 103.0, k)
    q = one(b, x)
    assert (q["state"], q["model"], q["shares"], q["difference"]) == (CLOSED, 0.0, 30.0, 30.0)
    assert q["why"] == "no opening auction"


def test_an_entry_in_the_session_takes_three_minutes_and_two_exits(b, x):
    x.bars["AAA", MON] |= {60: (100.0, 100.0), 61: (103.0, 200.0), 62: (106.0, 0.0), 63: (500.0, 1.0)}
    x.bars["XLF", MON] = {64: (50.0, 1.0)}  # the hedge in the next minute that has a trade
    b.lot("AAA", 5, "market", t=60, trade="EV110", label="EV110")
    b.lot("AAA", 5, "market", t=60, trade="EV110", label="EV110 3d", exits=THU)
    r = run(b, x, FRI)
    day, later = r.lots.sort("exit_session").iter_rows(named=True)
    assert day["model_entry"] == pytest.approx(102.0) == later["model_entry"]
    assert day["model_stock"] == pytest.approx(0.0) and later["model_stock"] == pytest.approx(5 * 3.0)
    assert later["model_hedge"] == pytest.approx(-5 * 102 * (54 / 50 - 1))
    assert [q["closed"] for q in (day, later)] == [MON, THU]


def test_an_entry_before_the_bell_at_the_market_begins_at_the_bell(b, x):
    x.bars["AAA", MON] |= {0: (90.0, 1.0), 1: (90.0, 1.0), 2: (90.0, 1.0)}
    b.lot("AAA", 5, "market", t=-5, hedge="")
    assert one(b, x)["model_entry"] == 90.0


def test_an_exit_by_event(b, x):
    x.bars["AAA", MON] |= {m: (80.0, 1.0) for m in (200, 201, 202)}
    k = b.lot("AAA", 10, "market", t=60, side=-1, at=200, price=50.5)
    b.fill(ny(MON, 10, 31), "AAA", -10, 101.0, k)
    b.fill(ny(MON, 12, 50), "AAA", 10, 81.0, k)
    q = one(b, x)
    assert (q["model_exit"], q["model_stock"], q["exit"]) == (80.0, 210.0, -10.0)
    assert q["paper_hedge"] == pytest.approx(0.0)  # no order in the fund: its price of that minute


def test_from_the_closing_auction_to_the_next_opening(b, x):
    k = b.lot("AAA", 10, "close", exits=TUE, at=-5, t=370, price=51.0)
    b.fill(ny(MON, 16, 0, 5), "AAA", 10, 102.0, k)
    b.fill(ny(TUE, 9, 30, 5), "AAA", -10, 101.0, k)
    q = one(b, x, TUE)
    assert (q["model_entry"], q["model_exit"], q["difference"] - q["hedge"]) == (102.0, 101.0, 0.0)
    assert q["model_hedge"] == pytest.approx(0.0)
    del x.opens["AAA", TUE]  # a position is held: research takes the first trade then
    x.kept.clear(), x._memo.clear()
    assert one(b, x, TUE)["model_exit"] == 102.0


def test_shares_that_change_hands_inside_our_book(b, x):
    old = b.lot("AAA", 10, hedge="", trade="OLD")
    new = b.lot("AAA", 6, hedge="", trade="NEW", side=-1)
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, old)
    b.fill(ny(MON, 10, 0), "AAA", -6, 101.0, {old: 6}, CROSS)  # sold by one trade
    b.fill(ny(MON, 10, 0), "AAA", 6, 101.0, {old: 6}, CROSS)
    b.fill(ny(MON, 10, 1), "AAA", -6, 101.0, {new: 6}, CROSS)
    b.fill(ny(MON, 16, 0, 5), "AAA", 6, 102.0, {new: 6}, CROSS)  # and by one order for both
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 102.0, {old: 10}, CROSS)
    r = run(b, x)
    assert r.lots["state"].to_list() == [CLOSED, CLOSED]
    assert r.account == pytest.approx(r.lots["paper"].sum())


def test_one_order_for_a_lot_that_leaves_and_one_that_enters(b, x):
    a, c = b.lot("AAA", 5, hedge="", trade="A"), b.lot("AAA", 5, hedge="", trade="C", side=-1, exits=TUE)
    b.fill(ny(MON, 9, 30, 5), "AAA", 5, 100.0, a)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 102.0, {a: 5, c: 5}, filled=7)
    b.fill(ny(MON, 16, 5), "AAA", -1, 101.0, a)
    b.fill(ny(TUE, 16, 0, 5), "AAA", 3, 103.0, c)
    r = run(b, x, TUE)
    assert r.lots["filled"].to_list() == [5, 3]
    assert r.lots["state"].to_list() == [CLOSED, CLOSED]


# --------------------------------------------------------------------------- nights


def test_a_split_and_a_dividend_during_the_hold(b, x):
    x.acts = {TUE: {"AAA": (2.0, 0.0)}, WED: {"AAA": (1.0, 0.5), "XLF": (1.0, 0.25)}}
    x.closes |= {("AAA", d): 51.0 for d in (TUE, WED, THU)}
    k = b.lot("AAA", 10, exits=THU, price=50.0)
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, k)
    b.fill(ny(TUE, 9, 0), "AAA", 10, None, k, SPLIT)
    b.fill(ny(THU, 15, 57), "XLF", 1, 54.0, purpose=HEDGE)
    b.fill(ny(THU, 16, 0, 5), "AAA", -20, 51.0, k)
    q = one(b, x, FRI)
    assert q["model_exit"] == pytest.approx(103.0) == q["paper_exit"]  # two shares at 51, and twice 0.50
    assert q["model_stock"] == pytest.approx(30.0) == q["paper_stock"]
    assert q["model_hedge"] == pytest.approx(-1000 * (54.25 / 50 - 1)) == q["paper_hedge"]
    assert q["difference"] == pytest.approx(0.0)


def test_a_split_of_the_fund_also_changes_what_was_written_down_before(b, x):
    k = b.lot("AAA", 10, price=50.0)
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, k)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 102.0, k)
    before = one(b, x, TUE)
    x.acts = {WED: {"XLF": (2.0, 0.0)}}
    b.fill(ny(WED, 9, 0), "XLF", -1, None, purpose=SPLIT)
    b.db.execute("update hedges set price=price/2")  # as ``Journal.split`` does
    assert run(b, x, TUE).lots["paper_hedge"].item() == pytest.approx(before["paper_hedge"])


def test_what_is_still_held_is_open_at_the_last_close_in_both(b, x):
    k = b.lot("AAA", 10, exits=THU, price=50.0)
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.5, k)
    b.fill(ny(MON, 9, 31), "XLF", -20, 50.0, purpose=HEDGE)
    r = run(b, x, TUE)
    q = r.lots.row(0, named=True)
    assert (q["state"], q["closed"], q["model_exit"], q["paper_exit"]) == (OPEN, None, 103.0, 103.0)
    assert (q["entry"], q["exit"], q["shares"]) == (-5.0, 0.0, 0.0)
    assert "still open, at the last price" in compare.page(r) and "| finished since 2026-12-07 | 0 |" in compare.page(r)
    assert compare.phone(r).endswith("; 1 still open")


def test_a_lot_that_is_stuck_stays_open_until_we_are_out(b, x):
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, k)
    assert one(b, x, TUE)["state"] == OPEN
    b.fill(ny(WED, 9, 32), "AAA", -10, 90.0, k)
    q = one(b, x, FRI)
    assert (q["state"], q["closed"], q["exit"]) == (CLOSED, WED, -120.0)


def test_a_day_that_closes_early(b, x):
    x.at = datetime.combine(XMAS, clock(13, 20), tzinfo=NY)
    wed = date(2026, 12, 23)
    x.opens |= {("AAA", wed): 100.0}
    x.closes |= {("AAA", XMAS): 105.0, ("AAA", wed): 101.0}
    k = b.lot("AAA", 10, day=wed, exits=XMAS, hedge="")
    b.fill(ny(wed, 9, 30, 5), "AAA", 10, 100.0, k)
    b.fill(ny(XMAS, 12, 50), "AAA", -10, 104.0, k)
    q = one(b, x, XMAS)
    assert (q["state"], q["model_exit"], q["exit"]) == (CLOSED, 105.0, -10.0)
    assert x.length(XMAS) == 210


def test_the_middle_of_a_session(b, x):
    """What was entered is valued at the last minute; what enters at the close has not begun."""
    x.at = ny(MON, 11, 0)
    x.bars["AAA", MON] = {m: (101.5, 1e5) for m in range(89)}
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.2, k)
    b.lot("BBB", 10, "close", exits=TUE, at=-5, hedge="", trade="LW-01")
    b.lot("BBB", 10, lim=19.0, hedge="", trade="UD-03")
    r = run(b, x)
    got = {q["trade"]: q for q in r.lots.iter_rows(named=True)}
    assert (got["T"]["state"], got["T"]["model"], got["T"]["paper"]) == (OPEN, pytest.approx(15.0), pytest.approx(13.0))
    assert (got["LW-01"]["state"], got["LW-01"]["model"]) == (OPEN, None)
    assert got["UD-03"]["state"] == NONE
    assert not x.kept or all(k[2] < MON for k in x.kept)  # a price of today is not final


# --------------------------------------------------------------------------- what is not known


def test_a_price_that_is_missing_makes_the_lot_unknown(b, x):
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, k)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 102.5, k)
    b.lot("BBB", 10, hedge="", trade="U")
    x.down = {"AAA"}
    r = run(b, x)
    q = r.lots.filter(pl.col("symbol") == "AAA").row(0, named=True)
    assert (q["state"], q["model"], q["difference"], q["paper"]) == (UNKNOWN, None, None, 25.0)
    assert "no answer for AAA" in q["why"]
    assert compare.totals(r.lots.filter(pl.col("state") == CLOSED))["n"] == 1
    p = compare.page(r)
    assert "a price is missing: **1**" in p and "## Unknown" in p
    assert "1 without a price" in compare.phone(r)
    assert r.account == pytest.approx(25.0)  # the fills alone need no price


def test_shares_closed_by_hand_have_no_known_price(b, x):
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.0, k)
    b.fill(ny(MON, 11, 0), "AAA", -10, None, k, FIX)
    r = run(b, x)
    q = r.lots.row(0, named=True)
    assert q["state"] == UNKNOWN and "without an order of ours" in q["why"]
    assert r.account == pytest.approx(10.0)  # at the market's price of that minute


def test_a_fill_without_a_price_is_never_zero(b, x):
    k = b.lot("AAA", 10, hedge="")
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, None, k)
    r = run(b, x)
    assert (r.lots["state"].item(), r.lots["paper"].item(), r.account) == (UNKNOWN, None, None)
    assert "**not possible**" in compare.page(r)


def test_stray_shares_of_a_fund_have_a_line_of_their_own(b, x):
    b.fill(ny(MON, 9, 9), "XLF", 1, None, purpose=FIX)
    b.fill(ny(MON, 9, 31), "XLF", -1, 50.4, purpose=HEDGE)  # the engine sells it again
    r = run(b, x)
    assert r.days == [{"session": MON, "remainder": pytest.approx(50.4 - 51), "stray": pytest.approx(1.0)}]
    assert r.account == pytest.approx(0.4)


def test_what_was_not_traded_is_counted_by_reason(b, x):
    b.no("L-04", "AAA", "missed", "seen 14 minutes late")
    b.no("L-04", "BBB", "missed", "seen 9 minutes late")
    b.no("ST-02", "AAA", "skipped", "Rule 201: it fell 10%")
    b.no("EV39", "AAA", "missed", "too late for the opening auction", inputs='{"late": true}')
    b.no("EV39", "BBB", "skipped", "no room, no volume or less than a share ($12, 0 shares)", TUE)
    r = run(b, x, TUE)
    got = compare.refusals(r)
    assert got[0] == [2, "missed", "seen some minutes late", "L-04 2", "yes"]
    assert [2 if g[4] == "yes" else 1 for g in got] == [2, 2, 1, 1]
    assert len(compare.refusals(run(b, x, TUE, since=TUE))) == 1


# --------------------------------------------------------------------------- sums, page, message


def test_days_add_up_to_the_whole(b, x):
    for i, d in enumerate((MON, TUE, WED)):
        k = b.lot("AAA", 10, day=d, exits=d + timedelta(days=1), price=50.0 + i)
        b.fill(ny(d, 9, 30, 5), "AAA", 10, 100.3 + i, k)
        b.fill(ny(d, 9, 31), "XLF", -20, 50.1 + i, purpose=HEDGE)
        b.fill(ny(d + timedelta(days=1), 15, 57), "XLF", 20, 51.5 + i, purpose=HEDGE)
        b.fill(ny(d + timedelta(days=1), 16, 0, 5), "AAA", -10, 102.7 + i, k)
    r = run(b, x, FRI)
    assert r.lots["closed"].to_list() == [TUE, WED, THU]
    assert [d["session"] for d in r.days] == [MON, TUE, WED, THU, FRI]
    assert r.account == pytest.approx(r.lots["paper"].sum() + sum(d["remainder"] + d["stray"] for d in r.days))
    assert "**they agree**" in compare.page(r)
    late = run(b, x, FRI, since=TUE)
    assert late.lots.height == 2 and late.account == pytest.approx(r.account)


def test_the_message_holds_no_dollars_and_no_shares(b, x):
    k = b.lot("AAA", 10, price=50.0)
    b.fill(ny(MON, 9, 30, 5), "AAA", 10, 100.5, k)
    b.fill(ny(MON, 16, 0, 5), "AAA", -10, 102.0, k)
    line = compare.phone(run(b, x))
    assert line.startswith("2026-12-07, paper against our own system, 1 finished trades: our system +0 bp")
    assert "$" not in line and "\n" not in line and alerts.public(line) == line


def test_costs_are_those_of_research(b, x):
    b.lot("AAA", 10, hedge="")
    assert one(b, x)["cost"] == pytest.approx(1000 * 2.4e-4)  # two auctions
    b.lot("BBB", 100, "market", t=60, side=-1, exits=TUE, trade="U")
    got = run(b, x, TUE).lots.filter(pl.col("symbol") == "BBB").row(0, named=True)
    impact = 1e4 * 0.5 * 0.02 * (25_000 / 1e8) ** 0.5
    bp = (1.9 + impact + 0.2) + 1.2 + (1.3 + 0.2) + 1.2 + 1e4 * 0.005 / 365
    assert got["cost"] == pytest.approx(got["value"] * bp / 1e4)


def test_hedges_of_one_moment_pay_for_their_net_amount(b, x):
    b.lot("AAA", 10, trade="A")
    b.lot("BBB", 50, trade="B", side=-1)  # as many dollars the other way
    assert run(b, x).lots["cost"].to_list() == pytest.approx([0.24, 0.24])


# --------------------------------------------------------------------------- files and requests


def test_nothing_is_written_to_the_journal(b, x, tmp_path):
    b.lot("AAA", 10, hedge="")
    b.db.execute("pragma wal_checkpoint(truncate)")
    before = b.path.read_bytes()
    p, line = compare.make(b.path, tmp_path / "out", MON, tape=x)
    assert b.path.read_bytes() == before
    assert p.name == "2026-12-07.md" and pl.read_parquet(tmp_path / "out" / "lots.parquet").height == 1
    with pytest.raises(sqlite3.OperationalError):
        compare.read(tmp_path / "none.sqlite")
    assert not (tmp_path / "none.sqlite").exists()


def test_final_prices_are_kept_and_missing_ones_asked_for_again(b, x, tmp_path):
    b.lot("AAA", 10, hedge="")
    b.lot("BBB", 10, hedge="", trade="U")
    x.path, x.down = tmp_path / "prices.parquet", {"BBB"}
    run(b, x)
    x.save()
    y = Fake(folder=tmp_path)
    y.opens, y.closes = x.opens, x.closes
    assert run(b, y).lots["state"].to_list() == [CLOSED, CLOSED]
    assert {a[1] for a in y.asked} == {"BBB"}


def test_after_its_time_it_asks_no_more(b, x):
    x.end = -1.0
    b.lot("AAA", 10, hedge="")
    q = one(b, x)
    assert q["state"] == UNKNOWN and "no time left" in q["why"]


def test_what_massive_says(monkeypatch):
    t, bell = Tape(), int(ny(MON, 9, 30).timestamp())
    shut = int(ny(MON, 16, 0).timestamp()) * 10**9
    row = lambda p, n, c, e: {"price": p, "size": n, "conditions": c, "exchange": e, "sip_timestamp": shut}  # noqa: E731
    say = {}
    monkeypatch.setattr(prices, "get", lambda path, *a, **k: {"results": say[path.split("/")[2]]})
    monkeypatch.setattr(prices, "_venue", lambda s: 12)
    say["trades"] = [row(17.01, 1800, [15], 11), row(17.0, 5, [8], 12), row(17.2, 900, [8, 9], 12), row(17.3, 900, [15], 12)]
    assert t.ask_closing("A", MON) == 17.2
    say["trades"] = [row(17.01, 1800, [15], 11), row(17.3, 900, [15], 12)]
    assert t.ask_closing("A", MON) == 17.3
    say["trades"] = []
    assert math.isnan(t.ask_closing("A", MON))
    bar = {"o": 1, "h": 3.0, "l": 1.0, "c": 2.0, "v": 10}
    say["aggs"] = [bar | {"t": bell * 1000, "vw": 2.5}, bar | {"t": (bell + 120) * 1000, "vw": 9.0}]
    assert t.ask_minutes("A", MON) == {0: (2.5, 10.0), 2: (2.0, 10.0)}  # an average outside the bar is no price
    monkeypatch.setattr(prices, "_opening", lambda *a: prices.Opening(5.0, 100.0, ny(MON, 9, 31, 5)))
    assert t.ask_opening("A", MON) == Auction(5.0, 100.0, 2)
    monkeypatch.setattr(prices, "_venue", lambda s: 0)
    with pytest.raises(Missing):
        t.ask_opening("A", MON)


# --------------------------------------------------------------------------- with the real engine


@pytest.mark.parametrize("seed", range(4))
def test_whole_days_of_the_engine_add_up(monkeypatch, tmp_path, seed):
    """Random trades, prices that move, hedges that are netted: the sum of the parts is what the fills say."""
    rng, w = random.Random(seed), World(monkeypatch, tmp_path)
    days, names = DAYS[1:5], ["AAA", "BBB", "CCC", "DDD"]
    for d in days:
        for i in range(5):
            s, entry = rng.choice(names), rng.choice(["open", "open", "market", "close"])
            exits = (Exit("X", 1.0, rng.choice([1, 2])),) if entry == "close" else (Exit("X", 0.5, 0), Exit("Y", 0.5, 1))
            t = {"open": -5, "market": 5, "close": 370}[entry]
            lim = w.px[s] * rng.choice([0.99, 1.01]) if entry == "open" and rng.random() < 0.3 else None
            w.trades.append(trade(s, rng.choice([1, -1]), t, entry, exits, f"T{i}", d, rng.choice(["XLF", "XLE", ""]), limit=lim, ratio=rng.choice([1.0, 0.7])))
    x = Fake(at=ny(days[-1], 18, 0))
    x.ask_names = lambda day: {}
    for d in days:
        w.day(d)
        for s in PX:
            x.opens[s, d] = w.px[s] * rng.uniform(0.99, 1.01)
            x.closes[s, d] = w.px[s] * rng.uniform(0.99, 1.01)
            x.bars[s, d] = {m: (w.px[s] * rng.uniform(0.99, 1.01), 1e5) for m in range(0, 390, 3)}
            w.px[s] *= rng.uniform(0.97, 1.03)
    j = compare.read(w.path)
    assert len(j.orders) > 20 and any(o["purpose"] == HEDGE for o in j.orders)
    r = run(type("B", (), {"path": w.path}), x, days[-1])
    assert r.explained is not None and r.account == pytest.approx(r.explained, abs=1e-6)
    assert not r.lots.filter(pl.col("state") == UNKNOWN).height
    held = {k.id: k.left for k in w.journal.lots()}
    own = Compare(j, x)
    assert {k: n for k in j.lots if (n := own._sum(j.lots[k], days[-1])["left"])} == {k: n for k, n in held.items() if n}
    assert "**they agree**" in compare.page(r)


def test_the_end_of_a_session(monkeypatch, b, x, tmp_path):
    b.lot("AAA", 10, hedge="")
    monkeypatch.setattr(compare, "Tape", lambda *a: x)
    line = SUMMARY(MON, tmp_path)
    assert "1 finished trades" in line and (tmp_path / "compare" / "2026-12-07.md").exists()


def test_a_comparison_that_fails_disturbs_nothing(monkeypatch, tmp_path):
    told = []
    s = object.__new__(R.Session)
    s.today, s.shadow, s.where, s.save = MON, False, tmp_path, lambda: told.append("saved")
    s.j = type("J", (), {"lots": lambda self: []})()
    e = type("E", (), {"odd": {}, "b": None})()
    monkeypatch.setattr(R, "tell", lambda text, critical=False: told.append(text))
    monkeypatch.setattr(R, "page", lambda *a: tmp_path)
    monkeypatch.setattr(compare, "summary", lambda *a, **k: 1 / 0)
    s._end(e)
    assert told == ["2026-12-07: done. Nothing left over.", "saved"]
    monkeypatch.setattr(compare, "summary", lambda *a, **k: "the line")
    s._end(e)
    assert told[-1] == "the line"
