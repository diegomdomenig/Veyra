"""F438 (round 6; TR-02, NW-05; EV3 with its sign turned): news arrives with the sign of a move that had none.

Story. A move without news is sold by every reversal desk. Then a fact is printed, on the side of the move. The desk holds the wrong side, and has
a rule to get out; it buys back for minutes to hours. It lasts because fading such moves pays on average, so the crowd is always there.

Rule (TR-02). Ranks 1-1000, 10:00-15:00. No item of the company's own since the last close (story on at most two tickers, 8-K,
results, rating, prospectus, 13D). Sector-relative move of the 30 minutes before the item over 3 units, less than half of
it in the last five (else the wire was earlier than our newsroom). The first item is a *hard* one: an 8-K, results, outlook, deal,
offering, drug agency, rating, contract, buyback, dividend, legal ruling or probe, departure; where the item has a sign of its own, it is not against
the move. Five minutes after it, with the move at market, out in the closing auction.
NW-05, the wider version: a sector-relative move of 1.25 daily deviations within an hour, a hard item at most two hours later, ranks 1-2000.

Editor's choices. Hard items only (truth critic): a newsroom also writes *because* a stock moved, and that note is the control. The reversal score is
dropped (practice critic: nearly the same variable as the move), so are the ten-minute hold condition (a coin toss) and the retail split; the move
since the item is a column (``k_after``).

Controls. The same with a soft item (a story with none of those subjects); the same move at the same minute of the same day in names without any item.
Forecast 8 at 7. Kills it: under its cost, or main less the moves without an item under 6. EV3's numbers (faded: -21.0, t -1.3) are known here.

Seen in 2012-2017 (five variants priced): main 20.8 at 7.9 on 201 trades, t 1.1, -10.2 without the six best days, median -3.0; soft items -8.4; no
item -0.4 (t -0.6 on 75,487: such moves neither go on nor come back); ranks 1001-2000 27.0, t 1.0; NW-05 11.2 at 10.3, t 1.4. The signs fit the
story, the sample can't show it. Undecided; no bar is set, and it is not to be judged on 2018-2021 as it stands."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calls6 as K
from . import _events as E
from . import _more as M

TAGS = ["guidance", "offerings", "earnings", "m&a", "fda"]
MORE = ("+contract", "+buyback", "+div", "+legal", "+mgmt", "+fda")
SIGNED = ("rating", "+fda", "+legal", "+div")


def _first(D, top, lo):
    """The first item of their own of members, 10:00-15:00: d, j, t0 (last mark before), t1 (decision), hard, side."""
    e = M.ev(D, *K.KINDS, *MORE)
    legal = (pl.col("kind") != "+legal") | pl.col("tag").is_in(["probe", "ruling"])
    hard = (pl.col("kind") != "story") | pl.col("tag").is_in(TAGS)
    s = pl.when(pl.col("kind").is_in(SIGNED)).then(pl.col("side").cast(pl.Float64)).otherwise(0.0)
    s = pl.when((pl.col("kind") == "+div") & (pl.col("tag") == "cut")).then(-1.0).otherwise(s)
    e = e.filter(legal).with_columns(hard=hard, s=s)
    # the item: everything on the name in the minute of the first one
    e = e.with_columns(first=pl.col("t").min().over("d", "j")).filter(
        pl.col("t") == pl.col("first")
    )
    e = (
        e.group_by("d", "j", "t")
        .agg(pl.col("hard").any(), pl.col("s").sum().sign())
        .sort("d", "t", "j")
    )
    e = e.filter(pl.col("t").is_between(31, 330))
    d, j, t, h, s = E.cols(e, "d", "j", "t", "hard", "s")
    d, j, t = (x.astype(np.int64) for x in (d, j, t))
    k = E.member(D, d, j, top, lo)
    d, j, t, h, s = (x[k] for x in (d, j, t, h, s))
    return d, j, (t - 1) // 5 * 5, -(-(t + 5) // 5) * 5, h, s


def _moved(D, d, j, t0, z):
    """Sign of the move of the 30 minutes to ``t0`` where it passes, else 0, and its size in units."""
    r, u, _ = E.move(D, d, j, t0 - 30, t0)
    last = E.move(D, d, j, np.maximum(t0 - 5, 0), t0)[0]
    s = np.sign(r)
    with np.errstate(invalid="ignore"):
        k = (np.abs(u) >= z) & (s * last < 0.5 * np.abs(r))
    return np.where(k, s, 0), np.abs(u)


def _wide(D, d, j, t0, z=1.25):
    """Sign of the latest one-hour move of ``z`` daily deviations in the two hours to ``t0``, else 0."""
    out = np.zeros(d.size)
    for back in range(0, 125, 5):
        e = t0 - back
        i = np.flatnonzero((out == 0) & (e >= 5))
        if i.size:
            u = E.move(D, d[i], j[i], np.maximum(e[i] - 60, 0), e[i], unit="day")[1]
            with np.errstate(invalid="ignore"):
                out[i] = np.where(np.abs(u) >= z, np.sign(u), 0)
    return out, np.full(d.size, np.nan)


def cause(D, hard=True, z=3.0, top=1000, lo=0, wide=False):
    d, j, t0, t1, h, own = _first(D, top, lo)
    s, u = _wide(D, d, j, t0) if wide else _moved(D, d, j, t0, z)
    k = (s != 0) & (h == hard) & (own * s >= 0)
    d, j, t0, t1, s, u = (x[k] for x in (d, j, t0, t1, s, u))
    after = s * E.move(D, d, j, t0, t1)[1]
    return D.frame(d, j, t1, s, k_z=u, k_after=after)


def silent(D, z=3.0, top=1000, lo=0):
    """Names without an item, with the same move at a minute when another name had one (first per name and day)."""
    d, _, t0, t1, _, _ = _first(D, top, lo)
    x = np.unique(np.column_stack([d, t0, t1]), axis=0)
    out = []
    mem = D.top(top, lo)
    for a, b, c in x:
        j = np.flatnonzero(mem[a])
        dd = np.full(j.size, a)
        s, u = _moved(D, dd, j, np.full(j.size, b), z)
        k = (s != 0) & ~E.own_news(D, dd, j, c, K.KINDS)
        if k.any():
            out.append(np.column_stack([dd[k], np.full(k.sum(), c), j[k], s[k], u[k]]))
    if not out:
        return D.frame([], [], 0, [], k_z=[])
    y = pl.DataFrame(np.concatenate(out), schema=["d", "t", "j", "s", "u"])
    y = y.sort("d", "t", "j").unique(["d", "j"], keep="first", maintain_order=True)
    d, t, j, s, u = E.cols(y, "d", "t", "j", "s", "u")
    return D.frame(d, j, t, s, k_z=u)


def P(fn=cause, **kw):
    return sector(partial(fn, **kw))


DAY = Spec()
VARIANTS = [
    Variant("TR-02", "main: a hard item on the side of a move without news", P(), DAY),
    Variant("TR-02", "control: a soft item, same move", P(hard=False), DAY),
    Variant("TR-02", "control: same move and minute, no item", P(silent), DAY),
    Variant("TR-02", "ranks 1001-2000", P(top=2000, lo=1000), DAY),
    Variant("NW-05", "a big hour, the cause within two hours", P(wide=True, top=2000), DAY),
]  # fmt: skip
DIFFS = [
    ("TR-02 main: a hard item on the side of a move without news", "TR-02 control: a soft item, same move"),
    ("TR-02 main: a hard item on the side of a move without news",
     "TR-02 control: same move and minute, no item"),
]  # fmt: skip
