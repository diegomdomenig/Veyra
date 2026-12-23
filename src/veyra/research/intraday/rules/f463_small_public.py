"""Round 6, F463: which way the small public leans, by three meters (RT-01, RT-04, RT-02; columns RT-03 and RT-07).

The meters are in ``_lean6``: odd lots ``o`` (2014-2017), the number of all retail tickets ``n`` and retail shares ``s`` (2012-2017), each the public's net side against the move
as a surprise over the name's habit in the same clock window. Retail tickets are 0.03-0.13% of volume by shares: the lean is a *mark* of who holds the other view,
not a force that absorbs. A lean beyond 0.06 counts ("leaned"), one beyond -0.06 is "along"; one cut for all meters, set from counts of flows
(results nights: 42/23% of the names by ``o``, 37/27% by ``n``, 39/29% by ``s``; rank correlation o/n 0.60, n/s 0.63, o/s 0.25; with the size of the move 0.0).

Written before any price was seen (counts of trades and flows only):

RT-01, results nights. *Story*: after results small holders sell what jumped and buy what fell, out of habit and not out of news, so the price at the close is short of
its mark and institutions finish the move overnight; where the public runs along, attention has already paid for it. *Rule*: LW-01's nights (F454: results or a call today, with
the day's move, 15:40 decision, closing auction to the next opening auction, sector ETF against it) and the group with results of the evening before. *Judged* on one
pooled slope, leaned less along, with cells of group x third of the move x third of the move after 14:00, errors clustered by session; shorts under
Rule 201 out. *Forecast*: +5 by ``n``, +6 by ``o``, -2 by ``s``. *Dead* if the slope by ``n`` is under 6 or its t under 2; odd lots alone (four years) can save it only
with 6 and t 2.5 while ``n`` has the same sign and at least 3. A negative slope refutes the story and is dead too, whatever its t. The sample can decide: about 10,000 leaned
and 7,200 along by ``n``, a standard error near 4, so a true 6 would often fail on t; that is accepted beforehand and counts as dead, not as open.

RT-04, one o'clock. *Story*: a stretch with the company's own word or a rating under it is news the public leans against too early (it goes on); one without any item is a
push the public rightly stands against (it comes back). *Rule*: PF23's trades at 13:00 (F200's score, 5% tails of the names without news, cheap list) and the names with news
that lie as far out; to the next open, own hedge. Cells: own word or rating / somebody else's story / none. Interaction = (leaned less along, followed) in the first less
the same in the third, cells of side x third of the move. *Forecast* +3 by ``n``. *Dead* if under 4, t under 1.7, both slopes of one sign, or the middle cell not
between them. About 35,000 names without and 8,400 with an own word: enough to decide. Only trade: the stretch without an item, faded where the public leans.

RT-02, the bell remembers. *Story*: plans that reinvest dividends buy in the opening auction of the pay date; where the auction swelled on the last pay dates it will again,
and the price is lifted overnight. *Rule*: at 15:40 before a regular pay date with a yield over 0.5%, bought into the opening auction, sector ETF against
it at the overnight beta; memory = mean surge on the last four pay dates (three at least), the bottom third under 1.25, the top over 1.65 (from counts). *Judged* on top
less bottom third with cells of yield (0.5-0.75-1%-) x half of the retail share. *Forecast* +8. *Dead* if under 5 or t under 1.7. About 1,600 nights in
each third. The pay day itself, sold from open to close, is a column.

Columns, no verdict: RT-03, ST-02's twenty deepest gaps by past lean and by the distance under the 250-day high; RT-07, CR-01's downgrades sold at 10:31 by the
lean of the first hour, inside thirds of that hour's move.

Seen in 2012-2017 (17 variants priced, no repair; the two nights "five sessions earlier" were added as a control after the first pricing; gross bp, t in brackets):

RT-01 dead, the sign is the other one: leaned less along -6.1 (-3.5) by ``n``, -8.4 (-3.1) by ``o``, -4.8 (-2.7) by ``s``; results or a call today -4.7 (-2.1), evening before
-8.9 (-3.2), both by ``n``. The nights go on more where the public runs along: 14.3 against 10.5 by ``n``, 16.4 against 7.8 by ``o``. By year
0.6, -10.9, -12.2, 2.0, -2.5, -14.0. Not a rule: the sign was found here, not forecast.
RT-04 dead: own less none -4.8 (-1.5) by ``n``, -4.3 by ``o``, -3.9 by ``s``; the lean says nothing without an item (-0.5).
RT-02 alive: top less bottom third 7.6 (4.0) inside yield x retail share, positive in every year from 2013. Main 10.4 (7.5) at a cost of 4.6, 1,664 nights, without the six best days 8.8;
bottom third 1.0; the top third's own nights five sessions earlier 0.1. Over 1% of yield 21.9 (439 nights, mostly the trades of the known pay-date night), 0.5-1% about 6.
Weak in ranks 501-1000 (2.7). Weakest year with a sample: 7.5 in 2017. The pay day sold, open to close: 8.7 (4.8) at 4.8, top less bottom 4.5 (1.0).
RT-03: the past lean sorts nothing by any meter; the gaps far under the high 31.0, the middle 9.6, the ones near it 17.5: no order.
RT-07: leaned less along -3.2 (-0.9) by ``n``: nothing.

Bar for 2018-2021, set after 2012-2017 had been seen, cuts of memory unchanged: the main at least 6 gross with t 2, and at least 4 above the bottom third and 4 above
its own nights five sessions earlier. RT-02 only."""

import numpy as np
import polars as pl

from . import Spec, Variant, extremes, partial, ratio, sector
from . import _calx as X
from . import _events as E
from . import _lean6 as LE
from . import _levels as L
from . import _more as M
from . import _r4dated as R4
from . import _r4night as N
from . import _r4score as S
from .f35_residual_reversion import own
from .f77_retail_theme import retail_share
from .f407_jumps_sold import own_fund
from .f454_last_word import night
from .f458_who_trades import deepest
from .f460_noon_and_analysts import legs

NOON, HOUR = 210, 60
CUT = {"o": 0.06, "n": 0.06, "s": 0.06}  # a lean beyond this counts as one
MEMORY = (1.25, 1.65)  # upper end of the bottom third, lower end of the top third
NONE, OTHER, OWN = range(3)


def _rows(D, x):
    pos = {s: i for i, s in enumerate(D.ids)}
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    return d, np.array([pos[s] for s in x["security_id"].to_list()], np.int64)


def _beside(x, cols):
    return x.with_columns(**{k: pl.Series(np.asarray(v, np.float64)) for k, v in cols.items()})


def _kept(x, meter, way):
    """The rows where the public leans (``way`` 1) or goes along (-1) by ``meter``; all with ``way`` 0."""
    return x if not way else x.filter((way * pl.col(f"k_{meter}")).fill_nan(-9.0) > CUT[meter])


def _place(D):
    return L.pct_rank(np.where(D.top(2000) & D.retail_ok, retail_share(D), np.nan))


def results(D, group="results", meter="n", way=0):
    """RT-01: F454's nights with the leans from the open to 15:40, the move after 14:00 (its own units, the day's way)."""
    x = night(D, group=group)
    d, j = _rows(D, x)
    g = x["side"].to_numpy()
    late = ratio(D.resid(D.ret(270, 370)), D.vol(270, 370, resid=True))[d, j] * g
    return _kept(
        _beside(x, {"k_late": late, "k_rs": _place(D)[d, j], **LE.leans(D, 370, d, j, g)}),
        meter,
        way,
    )


def cause(D, t):
    """(D, N) at minute ``t`` since the last close: ``OWN``, a word of the company, its results or a rating; ``OTHER``, any other
    story or stake; ``NONE``."""
    kinds = ("8-K", "offering", "release", "rating", "+buyback", "+div", "+contract", "+mgmt")
    ours = pl.col("kind").is_in(kinds) | pl.col("tag").is_in(["guidance", "offerings"])
    e = M.ev(D, "story", *kinds, q=ours & (pl.col("t") <= t))
    some = N.news(D, t) | E.mask(D, D.events("story", "13D").filter(pl.col("t") <= t))
    return np.where(E.mask(D, e), OWN, np.where(some, OTHER, NONE))


def noon(D, cell=None, meter="n", way=0):
    """RT-04: PF23's tails at 13:00 among names without news, and names with news whose score is as far out; against the move."""
    s, ok = S.score(D, NOON), S.cheap(D) & ~D.early[:, None]
    x = extremes(np.where(ok & ~N.news(D, NOON), s, np.nan), 0.05)
    hi = np.where(x > 0, s, np.inf).min(axis=1, keepdims=True)
    lo = np.where(x < 0, s, -np.inf).max(axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        up, dn = ok & (s >= hi), ok & (s <= lo)
    d, j = np.nonzero(up | dn)
    move, c = np.where(up[d, j], 1, -1), cause(D, NOON)[d, j]
    u = ratio(D.resid(D.ret(0, NOON)), D.vol(0, NOON, resid=True))[d, j]
    out = D.frame(d, j, NOON, -move, k_cause=c, k_move=u * move, k_rs=_place(D)[d, j], **LE.leans(D, NOON, d, j, move))  # fmt: skip
    return _kept(out if cell is None else out.filter(pl.col("k_cause") == cell), meter, way)


def payday(D, way=0, day=False, least=0.005, shift=0):
    """RT-02: at 15:40 before a pay date, names with a memory; ``way``: its top (1) or bottom (-1) third; ``day``: sold in the
    pay date's opening auction instead; ``shift``: the same names so many sessions earlier (a night like any other)."""
    d, j, y, m = LE.memory(D, shift=shift)
    with np.errstate(invalid="ignore"):
        k = D.top(1500)[d, j] & (D.pre["pc"][d, j] > 5) & (y >= least) & ~D.early[d]
    if way:
        k &= (m >= MEMORY[1]) if way > 0 else (m <= MEMORY[0])
    if day:
        k &= d + 1 < D.D
    d, j, y, m = d[k], j[k], y[k], m[k]
    rs = _place(D)[d, j]
    if day:
        return D.frame(d + 1, j, -5, -np.ones(d.size), k_y=y, k_mem=m, k_rs=rs)
    return D.frame(d, j, X.cut(D)[d], np.ones(d.size), k_y=y, k_mem=m, k_rs=rs)


def gaps(D):
    """RT-03: ST-02's twenty deepest gaps with the past leans and the distance under the 250-day high (closing prices)."""
    x = deepest(D, n=20)
    d, j = _rows(D, x)
    high = ratio(D.pre["pc"], L.past(D, "close", 250, "max")) - 1
    lean = {f"k_{m}": LE.habitual(D, m)[d, j] for m in LE.METERS}
    return _beside(x, {"k_high": high[d, j], "k_price": D.pre["pc"][d, j], **lean})


def downgraded(D):
    """RT-07: CR-01's downgrades of every crowd at 10:30, sold, with the leans of the first hour and its move (the rating's way)."""
    x = legs(D).filter(pl.col("s") < 0).unique(["d", "j"], keep="first", maintain_order=True)
    d, j = E.cols(x.sort("d", "j"), "d", "j")
    g = -np.ones(d.size)
    u = ratio(D.resid(D.ret(0, HOUR)), D.vol(0, HOUR, resid=True))[d, j] * g
    return D.frame(d, j, HOUR, g, k_hour=u, k_rs=_place(D)[d, j], **LE.leans(D, HOUR, d, j, g))


def _fund(D, fn):
    return own_fund(D, fn(D))


def P(hedge, fn, **kw):
    return partial(hedge, fn=partial(fn, **kw)) if hedge in (own, _fund) else hedge(partial(fn, **kw))  # fmt: skip


NIGHT = Spec(entry="moc", exit="open", days=1)
MORNING, MOO = Spec(delay=1, exit="open", days=1), Spec(entry="moo")
PRICED = [
    Variant("RT-01", "every night after results or a call today", P(sector, results), NIGHT),
    Variant("RT-01", "every night after results of the evening before", P(sector, results, group="evening"), NIGHT),
    Variant("RT-01", "main: the public leans, all tickets", P(sector, results, way=1), NIGHT),
    Variant("RT-01", "control: the public goes along, all tickets", P(sector, results, way=-1), NIGHT),
    Variant("RT-01", "the public leans, odd lots", P(sector, results, meter="o", way=1), NIGHT),
    Variant("RT-01", "control: the public goes along, odd lots", P(sector, results, meter="o", way=-1), NIGHT),
    Variant("RT-04", "every stretch at 13:00, against the move, next open", P(own, noon), MORNING),
    Variant("RT-04", "main: no item, the public leans, against the move", P(own, noon, cell=NONE, way=1), MORNING),
    Variant("RT-04", "control: no item, the public goes along, against the move", P(own, noon, cell=NONE, way=-1), MORNING),
    Variant("RT-02", "every pay-date night with a memory", P(R4.night, payday), NIGHT),
    Variant("RT-02", "main: top third by memory", P(R4.night, payday, way=1), NIGHT),
    Variant("RT-02", "control: bottom third by memory", P(R4.night, payday, way=-1), NIGHT),
    Variant("RT-02", "control: top third by memory, five sessions earlier", P(R4.night, payday, way=1, shift=5), NIGHT),
    Variant("RT-02", "control: bottom third by memory, five sessions earlier", P(R4.night, payday, way=-1, shift=5), NIGHT),
    Variant("RT-02", "column: the pay day sold, opening to closing auction", P(sector, payday, day=True), MOO),
    Variant("RT-03", "column: the twenty deepest gaps, sold", P(_fund, gaps), MOO),
    Variant("RT-07", "column: downgrades sold at 10:31", P(sector, downgraded), Spec(delay=1)),
]  # fmt: skip
JUDGED = ("RT-02 main", "RT-02 control")
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS = [
    ("RT-01 main: the public leans, all tickets", "RT-01 control: the public goes along, all tickets"),
    ("RT-01 the public leans, odd lots", "RT-01 control: the public goes along, odd lots"),
    ("RT-04 main: no item, the public leans, against the move", "RT-04 control: no item, the public goes along, against the move"),
    ("RT-02 main: top third by memory", "RT-02 control: bottom third by memory"),
    ("RT-02 main: top third by memory", "RT-02 control: top third by memory, five sessions earlier"),
]  # fmt: skip
