"""F451 (round 6; NW-02, FI-07, CO-10, FI-13, FI-06): filings and facts that nobody has traded on yet, taken in an auction.

Rules and forecasts written before any price was looked at. All hedged with the sector ETF.

**NW-02, the quiet fact.** Story: a dividend raised by 10% or an outlook above or below the estimate comes in the session; price
and volume don't answer; the evening's readers act the next day. Rule: such facts from 09:30 to 15:34 without results; quiet = residual
since the fact within one normal move and volume under 1.5 times normal; at 15:40 into the closing auction on the fact's side, out in the
next (variant: third). The wake-up exit is dropped, as both critics asked. Purchases of insiders are FI-02's: its
name-days are taken out, and shown apart, split in quiet and not. Control: facts that had moved the stock. Forecast 12 at 5,
50 a year; killed under 12, or if quiet isn't better.

**FI-07, large sales nobody reads.** Story: an officer sells $5m or more outside a plan; the form starts no trade, so there is no race and
no need to pay the spread EV117 paid (11-14 at 10). Rule: ranks 1-1000, sale over 4% of a day's volume, no prospectus in seven
sessions; forms known by 09:25 short in the opening auction, forms of the session in the closing auction; three sessions; one position a
name. Ten-percent owners are out (CF7: 1.2). Control: sales under a plan. Forecast 11 at 5.5, 200 a year; killed if
not 8 above the control.

**CO-10, the seller with more than half left.** The reverse of CF8's control (-38.8 for the buyer, 2012-2017), so that look is
spent and these years can't confirm it; only the repairs are new: one trade a name in 20 sessions, no underwritten
sales. Rule: an owner of 10%, no officer, sales on two dates in 85 days, over half left; short from the next opening auction to the
fifth close. Control: the same names 60 to 100 sessions later without another report. Forecast 15 at 6.5; killed if under 15
above the control.

**FI-13, the missing table, late.** Story: the release had no cash flow statement; the 10-Q brings it over ten days later, in the
session, unwatched. Rule: C (operating cash flow less net income of the quarter, less the same a year before, over
assets) in the worst fifth of the last 250 reports: short in that day's closing auction, three sessions. It is R-01's later 10-Q with
another entry. Control: the same fifth where the release had the table; the best fifth, long, stands apart.
Forecast 15 at 5.4; killed if the control pays as much.

**FI-06, a broken deal sells the others.** Counted, not priced: of 9 to 19 pinned targets a day three broke by over 8% in
2012-2017, and only on six days (27 names) were four of them over 40 bp down at 15:30 without news. It can't be tested.

Seen in 2012-2017 (18 variants priced, the last four of FI-13 after the first 14 had been seen; no rule was changed):

- NW-02: dead. 5.9 (t 0.7) at 5.0, -5.1 without the six best days; third close -0.5. Facts that had moved the stock earned
  29.2 (t 2.2), so quiet is the wrong half. The same in FI-02's purchases: quiet 13.4 (t 2.0), the others 29.5 (t 4.4).
- FI-07: alive. 15.4 (t 2.8) at 5.2, 10.8 without the six best days, no year under 0; sales under a plan 0.8, difference 14.6
  (t 1.4). Session forms 11.3 (t 1.4), plan -13.7. A second officer makes no difference; without options exercised 29.9
  (n 404), with 10.0. It is EV117 with a cheap entry, not a new edge.
- CO-10: undecided, not sent on. 36.8 (t 1.9) at 5.6, control -44.0: it passes its own limit, but most of that is the control's
  loss. Ranks 1-1000 earn 14.7 (t 0.7); beyond them 90.4 with a fifth of the order filled. 14 of 961 trades are near one of FI-07.
- FI-13: alive, the best of the file. Short 46.2 (t 3.4), long 77.8 (t 3.3); both 61.4 (t 5.0) at 5.2, 44.0 without the six best
  days, every year over 20. With the table in the release 14.5 (t 1.2); middle fifths 4.0. 117 trades in 2012, 46 in 2017.

Bar for 2018-2021, set after 2012-2017 had been seen. FI-13: both fifths together at least 20 gross, each side above 0, and
at least 10 above the releases with a table. FI-07: evening forms at least 10 gross and at least 8 above sales under a plan; the
session forms are only reported."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _filings6b as B  # noqa: F401 - adds sale6, late6 and _filings6's events and states
from . import _more as M
from .f215_handed_out import more

T = 370  # 15:40
C = pl.col


def facts(D, buys=False, quiet=True):
    """NW-02: the session's first fact, and whether price and volume had answered by 15:40."""
    if buys:
        e = D.events("buy6").select("d", "j", "t", one=pl.lit(1.0), what=pl.lit("purchase"))
    else:
        a = M.ev(D, "+div", q=(C("tag") == "raise") & (C("value") >= 0.10))
        a = a.select("d", "j", "t", one=pl.lit(1.0), what=pl.lit("dividend"))
        b = M.ev(D, "+n_geps", "+n_grev", q=(C("tag") == "est") & (C("side") != 0))
        b = b.select("d", "j", "t", one=C("side").cast(pl.Float64), what=pl.lit("outlook"))
        e = pl.concat([a, b])
    e = E.once(e.sort("d", "t", "j", "what").filter(C("t").is_between(1, T - 5)))
    d, j, t, s, what = E.cols(e, "d", "j", "t", "one", "what")
    k = E.member(D, d, j) & ~D.early[d]
    if not buys:
        mine = E.mask(D, D.events("buy6").filter(C("t").is_between(1, T - 5)))  # FI-02's names
        k &= ~mine[d, j] & ~M.results(D, d, j, T, 1)
        k &= (what != "outlook") | ~M.results(D, d, j, T, 5)
    d, j, t, s, what = (x[k] for x in (d, j, t, s, what))
    if not d.size:
        return D.frame([], [], 0, [], k_z=[], k_v=[], k_what=[])
    _, z, v = E.move(D, d, j, (t - 1) // 5 * 5, T)
    with np.errstate(invalid="ignore"):
        k = ((np.abs(z) < 1) & (v < 1.5)) == quiet
    k &= np.isfinite(z)
    return D.frame(d[k], j[k], T, s[k], k_z=(z * s)[k], k_v=v[k], k_what=what[k])


def offered(D, n=7):
    """(D, N) a prospectus in the last ``n`` sessions or before 09:25."""
    x = D.events("+pros")
    return E.lately(E.mask(D, x), n) | E.mask(D, x.filter(C("t") <= -5))


def spaced(d, j, gap):
    """The rows at least ``gap`` sessions after the last one kept of the same name (``d`` ascending)."""
    last, keep = {}, np.zeros(d.size, bool)
    for i in np.argsort(d, kind="stable"):
        if d[i] - last.get(j[i], -999) >= gap:
            keep[i], last[j[i]] = True, d[i]
    return keep


def sold(D, tag="free", when="night", top=1000):
    """FI-07: an officer's sale of $5m and 4% of a day's volume, on file: short in the next auction."""
    q = C("t") <= -5 if when == "night" else C("t").is_between(1, T - 5)
    e = E.once(D.events("sale6").filter(q & (C("tag") == tag)))
    d, j, usd, n, ex = E.cols(e, "d", "j", "value", "x", "flag")
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top) & (usd >= 0.04 * D.pre["adv"][d, j]) & ~offered(D)[d, j]
    if when == "day":
        k &= ~D.early[d]
    d, j, usd, n, ex = (x[k] for x in (d, j, usd, n, ex))
    k = spaced(d, j, 3)
    d, j, usd, n, ex = (x[k] for x in (d, j, usd, n, ex))
    return D.frame(d, j, -5 if when == "night" else T, -np.ones(d.size),
                   k_part=usd / D.pre["adv"][d, j], k_two=n > 0, k_ex=ex)  # fmt: skip


def at_it(D):
    """(D, N) an owner of 10% with over half left has reported by 09:25 sales on two dates (CF8's control)."""
    x = more(D)
    pos = {s: i for i, s in enumerate(D.ids)}
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    on = np.zeros((D.D, D.N), bool)
    on[d, [pos[s] for s in x["security_id"]]] = True
    return on


def owner(D, after=0, top=2000):
    """CO-10: such a report, no paper of the company about it, one a name in 20 sessions; ``after``: the same names that many
    sessions later if there was no other in between (control)."""
    on = at_it(D)
    free = on & ~offered(D)
    if after:
        late = np.zeros_like(on)
        for a in after:
            late[a:] |= free[:-a] & ~E.lately(on, 40)[a:]
        free = late & ~on
    d, j = np.nonzero(free & D.top(top))
    k = spaced(d, j, 20)
    d, j = d[k], j[k]
    officer = E.lately(E.mask(D, D.events("sale6").filter(C("tag") == "free")), 5)
    return D.frame(d, j, -5, -np.ones(d.size), k_fi07=officer[d, j], k_rank=D.pre["rank"][d, j])


def late(D, table=False, part="low"):
    """FI-13: C in a report of the session that comes over ten days after the release: the worst fifth short, the best long,
    ``both``, or the ``middle`` long (control)."""
    e = E.once(D.events("late6").filter(C("t").is_between(1, T - 5)))
    low, high = C("x") <= 0.2, C("x") >= 0.8
    q = {"low": low, "high": high, "both": low | high, "middle": ~low & ~high}[part]
    d, j, x, y = E.cols(e.filter(q & (C("flag") == table)), "d", "j", "x", "y")
    k = E.member(D, d, j) & ~D.early[d]
    d, j, x, y = d[k], j[k], x[k], y[k]
    return D.frame(d, j, T, np.where(x <= 0.2, -1.0, 1.0), k_x=x, k_y=y)


def P(fn, **kw):
    return sector(partial(fn, **kw))


NEXT, THIRD = Spec(entry="moc", days=1), Spec(entry="moc", days=3)
MOO3, MOO5 = Spec(entry="moo", days=2), Spec(entry="moo", days=4)
PRICED = [
    Variant("NW-02", "main: quiet dividend or outlook, next close", P(facts), NEXT),
    Variant("NW-02", "control: the fact had moved the stock, next close", P(facts, quiet=False), NEXT),
    Variant("NW-02", "quiet, third close", P(facts), THIRD),
    Variant("NW-02", "FI-02's purchases, quiet, next close", P(facts, buys=True), NEXT),
    Variant("NW-02", "FI-02's purchases, not quiet, next close", P(facts, buys=True, quiet=False), NEXT),
    Variant("FI-07", "main: evening form, no plan, from the open, 3 sessions", P(sold), MOO3),
    Variant("FI-07", "control: evening form, plan", P(sold, tag="plan"), MOO3),
    Variant("FI-07", "session form, no plan, from the close, 3 sessions", P(sold, when="day"), THIRD),
    Variant("FI-07", "control: session form, plan", P(sold, tag="plan", when="day"), THIRD),
    Variant("CO-10", "main: owner with over half left, 5 sessions", P(owner), MOO5),
    Variant("CO-10", "control: the same names 60 to 100 sessions later", P(owner, after=(60, 80, 100)), MOO5),
    Variant("FI-13", "main: worst fifth, no table in the release, short 3 sessions", P(late), THIRD),
    Variant("FI-13", "control: worst fifth, table in the release", P(late, table=True), THIRD),
    Variant("FI-13", "best fifth, no table in the release, long", P(late, part="high"), THIRD),
    # the next four were added after the first run had been seen
    Variant("FI-13", "control: best fifth, table in the release, long", P(late, table=True, part="high"), THIRD),
    Variant("FI-13", "control: middle three fifths, no table, long", P(late, part="middle"), THIRD),
    Variant("FI-13", "both fifths, no table in the release", P(late, part="both"), THIRD),
    Variant("FI-13", "control: both fifths, table in the release", P(late, table=True, part="both"), THIRD),
]  # fmt: skip
# only these go on to 2018-2021
JUDGED = ("FI-07", "FI-13 both", "FI-13 control: both", "FI-13 main", "FI-13 best")
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS_ALL = [
    ("NW-02 main: quiet dividend or outlook, next close", "NW-02 control: the fact had moved the stock, next close"),
    ("NW-02 FI-02's purchases, quiet, next close", "NW-02 FI-02's purchases, not quiet, next close"),
    ("FI-07 main: evening form, no plan, from the open, 3 sessions", "FI-07 control: evening form, plan"),
    ("FI-07 session form, no plan, from the close, 3 sessions", "FI-07 control: session form, plan"),
    ("CO-10 main: owner with over half left, 5 sessions", "CO-10 control: the same names 60 to 100 sessions later"),
    ("FI-13 main: worst fifth, no table in the release, short 3 sessions", "FI-13 control: worst fifth, table in the release"),
    ("FI-13 best fifth, no table in the release, long", "FI-13 control: best fifth, table in the release, long"),
    ("FI-13 both fifths, no table in the release", "FI-13 control: both fifths, table in the release"),
]  # fmt: skip
_OUT = {f"{v.thesis} {v.name}" for v in VARIANTS}
DIFFS = [x for x in DIFFS_ALL if set(x) <= _OUT]
