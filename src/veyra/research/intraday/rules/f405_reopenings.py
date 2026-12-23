"""F405 (round 6, family "locks": FA-03 with NW-04): the jump of a stock that was stopped, faded.

Story. While a stock is stopped orders pile up and execute at one price that nobody could rehearse. The jump
overshoots, whatever the reason for the stop, and comes back within the half hour.

Rule. A stop is a reopening print (09:35-15:20) with at least one empty minute before it, or four empty minutes in
a name that trades 50 times in five minutes (EV28's way). The jump is the volume-weighted price of the first two
minutes after it against the last price before it, the sector ETF's move over the stop taken off at the name's beta.
3% or more: against it, over five minutes from the decision (spreads are widest there: a five-minute price), out
over five minutes half an hour later. Ranks 1-2000, over $5, first such stop of a name-day, no takeover story of
the day (an agreed price doesn't come back), sector ETF at the name's beta. No short where Rule 201 is on (engine).
22 August 2013 (all of Nasdaq shut for a fault) is left out. Falls bought (long) and rises sold (short) are shown apart.

Editor's choices. The two theses are one trade: the print finds the stop, minute bars give the time. News is no
filter (EV28 with news 120, TS61's follower with news -155: they come back too). The printed reason (NW-04) needs
headlines read; ``news`` and ``deal`` from the event table stand in for it.

Control. The same jump of 3% made in five minutes of continuous trading by names without a stop that day, faded
the same way. If it earns as much, the stop is not the reason.

Forecast before pricing: 70 gross at a modelled cost of 25 (40 with what a reopening's spread adds), 30-40 trades a
year, two thirds of them shorts. Dead under 45 gross, or not 25 above continuous trading. EV28 (120.1 at 14.0, 56
trades) and its looser version (143.7, 115 trades) are largely the same events, so not independent evidence.

Our reopening prints are counted by five-minute bucket, so the decision waits for the end of the bucket (two to
five minutes after the first print; a desk that sees the print live could act in the third minute). A first run
that acted in the third minute failed the look-ahead test for that reason; its numbers were seen and are reported.
``_locks6.reopenings`` was read twice: i1's minute is complete at i1 + 1, its bucket at 5(i1 // 5 + 1).

Bar for 2018-2021, set after 2012-2017 had been seen (main 104.1 at 24.2, t 2.1, 160 trades, 27.8 without the six best
days, 78.9 without 24 August 2015, 10.6 and 44.4 in ranks 501-1000 and 1-500; control 11.4 at 38.1): main at least 45
gross, at least 25 above the control, and above zero without its six best days. The cost to beat is 40, not the
modelled 24: none of our quoted sessions covers enough reopenings to measure it. With some 30 trades a year the error
is about 50, so a pass is weak evidence and a miss under zero a strong one."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio
from . import _levels as L
from . import _locks6 as K
from .f35_residual_reversion import own


def sector_move(D, d, j, a, b):
    """Rows: beta x the sector ETF's move between the ends of minutes ``a`` and ``b`` (0 without a sector)."""
    s = np.maximum(D.sector[d, j], 0)
    p = K.carried(K.rows(D, "px", d, s))
    r = np.arange(d.size)
    m = np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0) * (ratio(p[r, b], p[r, a]) - 1)
    return np.where(D.sector[d, j] >= 0, np.nan_to_num(m), 0)


def stops(D, least=0.03, news=None, fault=False):
    """``news``: with or without an item of the day before the stop began."""
    d, j, i0, i1, seen = K.reopenings(D)
    t = np.maximum(i1 + 2, i1 // 5 * 5 + 5)  # the print is known when its bucket ends
    q = (t < 352) & (D.pre["pc"][d, j] > 5) & ~D.early[d] & (i0 >= 1)
    q &= (D.dates[d].astype("datetime64[D]") == K.FAULT) == fault
    d, j, i0, i1, seen, t = (x[q] for x in (d, j, i0, i1, seen, t))
    if not d.size:
        return D.frame([], [], 0, [])
    r = np.arange(d.size)
    px, v = K.rows(D, "px", d, j), np.nan_to_num(K.rows(D, "volume", d, j))
    a = np.stack([v[r, i1], v[r, i1 + 1]])
    p = np.stack([px[r, i1], np.nan_to_num(px[r, i1 + 1])])
    p1 = (a * p).sum(axis=0) / a.sum(axis=0)
    jump = p1 / px[r, i0] - 1 - sector_move(D, d, j, i0, i1 + 1)
    has = D.news_count(d, j, None, i0 + 1) > 0
    with np.errstate(invalid="ignore"):
        q = np.abs(jump) >= least
    q &= ~K.deal(D, d, j, t)
    if news is not None:
        q &= has == news
    cell = d * D.N + j
    first = np.unique(cell[q], return_index=True)[1]
    q = np.flatnonzero(q)[first]
    return D.frame(d[q], j[q], t[q], -np.sign(jump[q]), jump=jump[q], empty=(i1 - i0 - 1)[q],
                   printed=seen[q], own_news=has[q].astype(int), i1=i1[q], p1=p1[q])  # fmt: skip


def rushes(D, least=0.03):
    """Control: five minutes of trading that move a name by ``least`` against its sector, without a stop of the
    name up to then: against the move two minutes later. The first of a name-day."""
    p = D.px.astype(np.float64)
    out = []
    d0, j0, _, i1, _ = K.reopenings(D)
    stop = np.full((D.D, D.N), 10_000)
    np.minimum.at(stop, (d0, j0), i1)
    done = np.zeros((D.D, D.N), bool)
    ok = D.top(2000) & (D.pre["pc"] > 5) & ~D.early[:, None]
    s = np.maximum(D.sector, 0)
    b = np.where(D.sector >= 0, np.nan_to_num(D.pre["beta_sec"], nan=1.0), 0)
    for k in range(1, 70):
        x = ratio(p[:, k], p[:, k - 1]) - 1
        x = x - b * np.nan_to_num(np.take_along_axis(x, s, axis=1))
        full = np.nan_to_num(np.asarray(D.b.trades[:, k - 1 : k + 1])).min(axis=1) >= 5
        with np.errstate(invalid="ignore"):
            q = ok & ~done & full & (np.abs(x) >= least) & (stop > 5 * k + 6)
        d, j = np.nonzero(q)
        done[d, j] = True
        t = 5 * k + 6
        v = K.rows(D, "volume", d, j)[:, 5 * k : 5 * k + 5] > 0
        w = v.all(axis=1) & ~K.deal(D, d, j, np.full(d.size, t))
        out.append(D.frame(d[w], j[w], t, -np.sign(x[d, j][w]), jump=x[d, j][w]))
    return L.concat(D, out)


HALF = hold(30, width=5)


def V(thesis, name, fn, spec=HALF, **kw):
    return Variant(thesis, name, partial(own, fn=partial(fn, **kw)), spec, minutes=True)


MAIN = "main: jump of 3% after a stop, faded, out after 30 minutes"
CTL = "control: 3% in five minutes of trading, faded"
VARIANTS = [
    V("FA-03", MAIN, stops),
    V("FA-03", CTL, rushes),
    V("FA-03", "jump of 6%", stops, least=0.06),
    V("NW-04", "to the close", stops, Spec(width=5)),
    V("NW-04", "no item of the day before the stop", stops, news=False),
]  # fmt: skip
DIFFS = [(f"FA-03 {MAIN}", f"FA-03 {CTL}")]
