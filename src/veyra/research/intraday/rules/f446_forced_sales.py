"""F446 (round 6; AF-04): with the forced seller on the last afternoon, never with the announced buyer.

Story: on the last afternoon before an index change arbitrageurs have bought what the funds must buy, and unload it. What the
funds must *sell* fewer have sold ahead. So the announced buyer comes late and the forced seller is alone. The truth critic: for
the largest list (the quarter's winners of the S&P 500) borrow is easy, so the story may fail there; then both sides pay alike.

Rule, book 1 (lists that follow from public rules and prices to the evening before), 14:00 to the closing auction, one trade per name,
sector ETF at the name's beta: short the sold side of the S&P 500 equal-weight rebalance (FL46: a tenth of the members, third Friday of the
quarter) and of the momentum index (FL47: last close of May and November). Main: that sold side. Controls: the bought side of the same
lists, bought; the sold names on the next ordinary expiry (12 to 40 sessions later, same calendar year only, so December's
list has none). ``src`` keeps the list. Share counts cut by 1-5% since the last quarterly update (FL45's count, ranks 1-1000, all of them and
not a tenth) are a line of their own, sold and bought side: the count, before any price, showed 2,934 of 4,957 sales from them, so they
would have drowned the two lists (the truth critic wanted them as a report line for another reason).
Rule, book 2 (single dates): S&P 500 leavers (not taken over) and additions, both sold at 14:00 of the last session before the change,
only changes whose announcement is cited. We hold 127 deletions and 128 additions of 2012-2017 with such a date (20 more without);
after takeovers, and names off the grid, far fewer trade: counted in the results. The S&P 400 and 600 are left out: the date of their changes in our data was found
on the tape afterwards (practice critic). The filter "shares due over a tenth of the usual auction" is dropped: we hold no fund assets.

Forecast: sold side 8-10 at 5, bought side 4-5. The story is dead if sold less bought is under 5, whatever both make; the trade (both sides,
the truth critic's main) is dead under 6. 24 large dates in six years: errors by session. Additions sold: seen 30.2 from 13:00 (FL40,
86 trades), leavers 42.6 (40 trades), so 2012-2017 proves nothing new for book 2.

Written before any result of this module was seen (2026-12-23).

Results of 2012-2017 (after 2012-2017 had been seen). The story is refuted, with the opposite sign: sold side -2.1, bought side 7.7 (difference -9.7,
t -2.8); share counts cut -8.0, grown 11.5. Both sides together 2.5 at 5.8, under the line of 6. FL46's 11.1 had no hedge: with each name's
sector ETF the equal-weight list makes -1.7 sold and 10.0 bought. Additions sold make 26.0 (87 trades, t 2.8; 11.8 without the six best days), leavers 6.8 (40): the
additions were seen before, in FL40.
Bar for 2018-2021: none for the main rule, it is dead. If the module is judged all the same, only two lines may be read: additions sold,
alive at 12 or more at a cost of 7; and the difference sold less bought, which the story needs at +5 and which should stay below 0."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _calx as X
from . import _close6 as C
from . import _r4night as N
from .f158_sp500_changes import _rows
from .f161_share_updates import change
from .f162_equal_weight import rebalance
from .f163_rule_based import changes

T = 270  # 14:00


def _shares(D, lo=0.01, hi=0.05):
    """The quarterly share update: +1 counts that grew by ``lo`` to ``hi``, -1 counts that were cut."""
    u, i = X.until(D, "quad"), X.where(D)

    def pick(d):
        c = change(D, int(i[d]), 5, "quad")
        with np.errstate(invalid="ignore"):
            ok = D.top(1000)[d] & (np.abs(c) >= lo) & (np.abs(c) <= hi)
        return np.where(ok, np.sign(c), 0)

    return X.place(D, X.by_day(D, u == 0, pick), T)


def lists(D) -> pl.DataFrame:
    """All trades of the three lists, one per name and session: ``d``, ``j``, ``side``, ``src``."""
    if "_c6_lists" not in D.__dict__:
        out = []
        for src, x in (("equal weight", rebalance(D, what="sp500", ahead=0, t=T)),
                       ("momentum", changes(D, index="MTUM", ahead=0, t=T)), ("shares", _shares(D))):  # fmt: skip
            d, j = C.index(D, x)
            out.append(pl.DataFrame({"d": d, "j": j, "side": x["side"].cast(pl.Int64), "src": [src] * x.height},
                                    schema={"d": pl.Int64, "j": pl.Int64, "side": pl.Int64, "src": pl.String}))  # fmt: skip
        x = pl.concat(out)
        # a name bought by one list and sold by another has no side
        net = pl.col("side").sum().over("d", "j")
        x = x.filter(net * pl.col("side") > 0).unique(["d", "j"], keep="first", maintain_order=True)
        D.__dict__["_c6_lists"] = x.sort("d", "j")
    return D.__dict__["_c6_lists"]


def _frame(D, d, j, side, src):
    s = D.sector[d, j]
    b = np.where(
        s >= 0, np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 4), N.beta_day(D)[d, j]
    )
    return D.frame(d, j, T, side, beta=b, hedge=D.sector_names(d, j), src=src)


def ledger(D, side=-1, later=False, shares=False):
    """Book 1: one side of the two lists (0: both), or of the share counts (``shares``). ``later``: the same names
    on the next ordinary expiry."""
    x = lists(D).filter((pl.col("src") == "shares") == shares)
    if side:
        x = x.filter(pl.col("side") == side)
    d, j, s = (x[c].to_numpy() for c in ("d", "j", "side"))
    src = x["src"].to_numpy()
    if later:
        o = X.flagged("opex")
        o = np.setdiff1d(o, X.flagged("quad")) - int(X.where(D)[0])
        k = np.searchsorted(o, d, side="right")
        d = np.where(k < o.size, o[np.minimum(k, o.size - 1)], D.D)
        ok = d < D.D
        ok[ok] &= D.pre["member"][d[ok], j[ok]]
        d, j, s, src = d[ok], j[ok], s[ok], src[ok]
    return _frame(D, d, j, s, src.astype(str))


def named(D, only=0):
    """Book 2: announced S&P 500 changes, sold on the last afternoon."""
    _, b, _, j, s = _rows(D, only)
    ok = (b >= 0) & (b < D.D)
    d, j, s = b[ok], j[ok], s[ok]
    return _frame(D, d, j, np.full(d.size, -1), np.where(s > 0, "added", "left"))


DAY = Spec()
VARIANTS = [
    Variant("AF-04", "main: sold side of the two lists, 14:00 to the close", ledger, DAY),
    Variant("AF-04", "control: bought side of the same lists", partial(ledger, side=1), DAY),
    Variant("AF-04", "control: the sold names on the next ordinary expiry", partial(ledger, later=True), DAY),
    Variant("AF-04", "both sides together", partial(ledger, side=0), DAY),
    Variant("AF-04", "share counts cut, sold", partial(ledger, shares=True), DAY),
    Variant("AF-04", "control: share counts grown, bought", partial(ledger, side=1, shares=True), DAY),
    Variant("AF-04", "S&P 500 leavers and additions, both sold", named, DAY),
]  # fmt: skip

DIFFS = [
    ("AF-04 share counts cut, sold", "AF-04 control: share counts grown, bought"),
    ("AF-04 main: sold side of the two lists, 14:00 to the close", "AF-04 control: bought side of the same lists"),
    ("AF-04 main: sold side of the two lists, 14:00 to the close", "AF-04 control: the sold names on the next ordinary expiry"),
]  # fmt: skip
