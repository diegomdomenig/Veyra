"""F459 (round 6, second wave; NI-11, NI-03, CR-02, NI-02): the night after the word, and the late fall in a public name.

The first three ask the nights of LW-01 (``f454.night``: results or a call today, sector-relative move of a daily deviation by
15:40, closing auction to the next opening auction, sector ETF). They are *one family*: with three slopes and two cuts a t under 2.6
says nothing. LW-01 itself was seen on these years (12.0 at 3.7); the splits below weren't.

**NI-11, are the notes the cause? (a test, no trade.)** Story to refute: the night pays because analysts write their notes in it.
Sort by what is known at 15:40: names without a parsed broker note for 24 months against names with ten or more in the past year (a note is one
broker, name and day). Matched on size tier, class third (``retail_share``, rank in the top 2000; untrusted marks are a cell of their own), size of
the move (under 1.5, to 3, over 3 deviations) and year. Read the difference, not a ratio. Beside it, with knowledge of the future: nights with
and without a note, by the note's direction.
Forecast: without notes 11, with ten 10, matched difference 1 (error 3): not the notes. Kill line: at 8 or more in the uncovered names the notes
are dead as *the* cause. Weak side: "no note in the feed" isn't "no analyst".

**NI-03, the crowded day.** Story: when many companies of an industry speak on one day everybody's evening is short, and the word is worked
off a day later. One slope of the night, and one of day two (next open to next close), on the log number of companies of the same two-digit
industry (ranks 1-2000, results first known since 23:30, himself included), inside industries, over all nights; names without an industry
code left out. Beside it: the count since yesterday 16:00, results in *other* industries, ranks 1-1000 and beyond.
Forecast: night -1.5 per unit of log (t -1), day two 0: no exit rule. An exit rule only if the night falls *and* day two rises, both beyond t 2.

**CR-02, the last sixteen minutes.** Story: what the end of the day adds knows nothing of the news and is given back. LW-01's trades cut into thirds
by the sector-relative move from the average price of minute 15:43 to the last price of 15:59, and by the print (that price to the auction), in units of the name (its
normal sector-relative move 15:45-16:00), signed with the trade. The print stands in both the cut and the night, with opposite signs: noise alone makes
that slope negative, so the *minutes* decide. Forecast: furthest third 9, others 13. Only if the furthest third by the minutes earns under 4: a second unit by
limit-on-close at the 15:43 price, judged alone (10 gross, and 4 above the same order in names without an item). LW-01's own unit stays at the market.

**NI-02, the late fall in a public name.** Story: between 15:40 and the auction a private owner sells who won't sleep with a loss; he is alone, and by the next
opening others have found the fall. Buys only. At 15:40, ranks 1-1000, retail share of *volume* over the last 20 sessions 12% or more, trusted marks, price
under the open, no article, filing or rating since the last close (``f454.words``: nobody), net private selling not over twice its normal size (WC-02's surge):
limit-on-close 2.5 median 15:40-to-close moves under the 15:40 price, out in the next opening auction, sector ETF.
Controls: the same names bought at the close on *every* such day, cut afterwards into ordinary nights (late move under one unit) and nights when the late move was
up 2.5 units; the same order in every class (two by two with today's retail share); names up on the day; the ordinary night by class (a fifth
of the days, drawn by hash), which may be the real finding: a critic reads 60% of the seen slope as a night drift of the class.
Forecast 9 at 3.8, ordinary night of the same names 3; some 150-200 fills a year. Dead if the fills aren't 5 above the ordinary night of the same names
(paired by name). The parent's slope by the *day's* share was seen on these years (10.9 at 12-20%): they can't confirm it.

Written before any result of this module was seen (2026-12-23). Counted before pricing: only 511 nights (85 a year) in names without a note, against
7,265 with ten: the error of that mean is near 5, so the line at 8 is blunt, and the slope on the log number of notes over all nights is read
beside it. NI-02 has 839 fills on 402 days, 140 a year, out of 25,095 orders. The look-ahead test passes for every variant; it can't see the table
of notes, whose code was read twice (each note counts from two minutes after its stamp).

NI-02's one repair, foreseen by its thesis ("if the slope holds for today's share but not for the class, who came today matters; rewritten once, with
that"). First pricing: 8.1 at 4.8 (t 1.0), -1.9 without the six best days. In the two by two the fills with a share of 12% *today* make 15 / 10 / 14 in the
three classes, those of the public class without the public today -6 and -1. Repaired rule: retail share of today's signed volume to 15:40 of 12% or more, any
class, the rest unchanged. Its fills are known from the cut (about 12 at 5, 1,220), so only the control is new: the same names on ordinary nights, forecast 3. Dead if
the fills aren't 5 above it with t 2 (paired by name), or are under their cost without the six best days.

Seen in 2012-2017 (11 variants priced, one repair), gross and cost in bp.
NI-11: without a note for 24 months 9.5 at 4.9 (t 2.3, 450 trades, 3.8 without the six best days), ten notes or more 8.9 at 4.1 (6,405), names between 13.9.
Matched difference -3.4, error 6.0; slope on the log number of notes 1.8, error 1.25. The line at 8 is met, so notes aren't *the* cause, but 450 trades say it
softly. With knowledge of the future: a fifth of the nights hold a parsed note and make 20.3 (a third of all the money), the others 9.9.
NI-03 is dead: night 1.4 per unit of log (error 1.5), day two -1.9 (error 3.5). No exit rule.
CR-02: against / middle / furthest third by the minutes 13.8 / 13.8 / 8.3 (furthest less the rest -5.5, t -3.1; ranks 1-500 1.0). The direction is
as told, but 8.3 is over 4: no second unit was priced.
NI-02 as written: 8.1 at 4.8 (t 1.0, 839 fills), -1.9 without the six best days; 7.1 above ordinary nights of the same names, error 8.3. Failed. Class adds nothing: the
ordinary night makes 0.8 / 1.6 / 1.1 by class, so the critic's night drift isn't there either.
NI-02 repaired: 12.5 at 4.9 (t 2.2, 1,221 fills on 490 days, 5.6 without the six best days, median 6.7; 2012 0.6, 2016 -0.9). The same names at the close every
such day 1.9, on ordinary nights 0.9; paired by name 12.8 above those (t 2.1). The same order in every class 3.5. Alive, barely: all of it in ranks
501-1000 (21.1; ranks 1-500 4.4, under cost), and the slope by today's share was known from these years before the repair was written.

Bar for later years, set after 2012-2017 had been seen, for the repaired rule alone: at least 8 gross, at least 6 more than the same names at the close
every such day and 4 more than the same order in every class, and over its cost without the six best days."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import MAD, Spec, Variant, partial, ratio, sector
from . import _calls6 as K
from . import f454_last_word as LW
from .f77_retail_theme import retail_share

T, EVE = LW.T, LW.EVE
MIN = 1_440


@lru_cache(maxsize=1)
def _notes() -> pl.DataFrame:
    """Parsed broker notes, one per broker, name and day: name and the minute (since 1970, New York) it is known."""
    f = config.DATA_DIR / "research" / "intraday" / "r2_earnings" / "analyst_articles.parquet"
    a = (
        pl.scan_parquet(f)
        .select("security_id", "ny", "broker")
        .filter(pl.col("ny") < pl.datetime(2022, 1, 1))
    )
    a = a.with_columns(day=pl.col("ny").dt.date()).sort("ny").collect()
    a = a.unique(["security_id", "broker", "day"], keep="first", maintain_order=True)
    return a.select("security_id", t=pl.col("ny").dt.epoch("s") // 60 + 2)


def notes(D, d, j, days):
    """Notes on names ``j`` known in the ``days`` calendar days up to 15:40 of sessions ``d``."""
    if "_f459_notes" not in D.__dict__:
        pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
        x = _notes().join(pos, on="security_id")
        D.__dict__["_f459_notes"] = np.sort(x["j"].to_numpy() * 10**9 + x["t"].to_numpy())
    k = D.__dict__["_f459_notes"]
    now = D.dates.astype("datetime64[D]").astype(np.int64)[d] * MIN + 570 + T
    at = np.asarray(j, np.int64) * 10**9 + now
    return np.searchsorted(k, at, side="right") - np.searchsorted(k, at - days * MIN, side="right")


def reporters(D, lo):
    """(D, N) names of the same two-digit industry, and names of all others, whose results were first known from
    minute ``lo`` to 15:40; ranks 1-2000. 0 without a code."""
    key = f"_f459_rep_{lo}"
    if key not in D.__dict__:
        seen = K.first_seen(D, *np.indices((D.D, D.N)))
        sic = D.pre["sic2"].astype(np.int64)
        new = D.top(2000) & (seen >= lo) & (seen <= T)
        n = np.zeros((D.D, 100), np.int64)
        d, j = np.nonzero(new & (sic >= 0))
        np.add.at(n, (d, sic[d, j]), 1)
        own = np.where(sic >= 0, np.take_along_axis(n, np.maximum(sic, 0), axis=1), 0)
        D.__dict__[key] = own, new.sum(axis=1)[:, None] - own
    return D.__dict__[key]


def share(D):
    """(D, N) retail share of the signed volume of the last 20 sessions, NaN without trusted marks."""
    return np.where(D.retail_ok, retail_share(D), np.nan)


def _third(D):
    """(D, N) third of the class in the top 2000 (0, 1, 2); -1 without trusted marks."""
    x = np.where(D.top(2000), share(D), np.nan)
    ok = np.isfinite(x)
    r = np.argsort(np.argsort(np.where(ok, x, np.inf), axis=1, kind="stable"), axis=1)
    return np.where(ok, np.minimum(3 * r // np.maximum(ok.sum(axis=1, keepdims=True), 1), 2), -1)


def word_night(D, notes_are=""):
    """LW-01's trades with the columns of the three questions. ``notes_are``: ``none`` (24 months) or ``ten`` (a year)."""
    x = LW.night(D, "results")
    pos = {s: i for i, s in enumerate(D.ids)}
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    j = np.array([pos[s] for s in x["security_id"].to_list()], np.int64)
    n12, n24 = notes(D, d, j, 365), notes(D, d, j, 730)
    (own, rest), (wide, _) = reporters(D, EVE), reporters(D, -9_998)
    x = x.with_columns(
        k_n12=n12, k_n24=n24, k_own=own[d, j], k_rest=rest[d, j], k_wide=wide[d, j],
        k_sic=D.pre["sic2"][d, j].astype(np.int64), k_third=_third(D)[d, j], k_unit=D.vol(375, 390, resid=True)[d, j],
    )  # fmt: skip
    keep = {"": n24 >= 0, "none": n24 == 0, "ten": n12 >= 10}[notes_are]
    return x.filter(np.asarray(keep))


def late_fall(D, least=0.12, order=True, up=False, draw=1, came=0.0):
    """NI-02. ``least``: the class; ``order``: limit-on-close, else at the market; ``up``: names above their open instead;
    ``draw``: one in so many name-days, by hash; ``came``: least retail share of today's volume to 15:40."""
    p, r, s = D.price(T), D.ret(0, T), share(D)
    unit = MAD * D.vol(T, 390)
    k = T // 5
    a, b, c, e = (
        np.nansum(np.asarray(D.flow[f][:, :k]), axis=1, dtype=np.float64)
        for f in ("rbuy", "rsell", "buy", "sell")
    )
    today = ratio(a + b, c + e)
    with np.errstate(invalid="ignore"):
        net = LW._private(D)
        ok = (D.top(1000) & ~D.early[:, None] & np.isfinite(p) & (unit > 0) & (s >= least) & (net <= 2.0)
              & ((r > 0) if up else (r < 0)) & (LW.words(D)[0] == LW.GROUPS.index("nobody")))  # fmt: skip
        if came > 0:
            ok &= today >= came
    d, j = np.nonzero(ok)
    if draw > 1:
        day = D.dates.astype("datetime64[D]").astype(np.int64)
        h = np.array([sum(map(ord, i)) for i in D.ids], np.int64)
        q = (day[d] * 7_919 + h[j] * 31_337) % 1_000_003 % draw == 0
        d, j = d[q], j[q]
    v = unit[d, j]
    more = {
        "k_class": s[d, j],
        "k_today": today[d, j],
        "k_net": net[d, j],
        "k_day": r[d, j],
        "k_unit": v,
        "k_p": p[d, j],
    }
    if order:
        more["limit"] = p[d, j] * (1 - 2.5 * v)
    return D.frame(d, j, T, np.ones(d.size), **more)


def W(**kw):
    return sector(partial(word_night, **kw))


def F(**kw):
    return sector(partial(late_fall, **kw))


OPEN, NEXT = Spec(entry="moc", exit="open", days=1), Spec(entry="moc", exit="close", days=1)
LOC = Spec(entry="loc", exit="open", days=1)
PRICED = [
    Variant("LW-01", "all nights after a word of today, to the open", W(), OPEN),
    Variant("LW-01", "all nights after a word of today, to the next close", W(), NEXT),
    Variant("NI-11", "main: no parsed note for 24 months", W(notes_are="none"), OPEN),
    Variant("NI-11", "control: ten notes or more in the past year", W(notes_are="ten"), OPEN),
    Variant("NI-02", "main: public name, late fall bought by limit-on-close", F(), LOC),
    Variant("NI-02", "control: the same names at the close, every such day", F(order=False), OPEN),
    Variant("NI-02", "control: the same order, names up on the day", F(up=True), LOC),
    Variant("NI-02", "control: the same order in every class", F(least=0.0), LOC),
    Variant("NI-02", "control: every class at the close, a fifth of the days", F(least=0.0, order=False, draw=5), OPEN),
    Variant("NI-02", "repair: the public came today, late fall bought by limit-on-close", F(least=0.0, came=0.12), LOC),
    Variant("NI-02", "repair, control: the same names at the close, every such day", F(least=0.0, came=0.12, order=False), OPEN),
]  # fmt: skip
JUDGED = ("repair", "control: the same order in every class")
VARIANTS = [v for v in PRICED if v.thesis == "NI-02" and v.name.startswith(JUDGED)]
_R = "NI-02 repair: the public came today, late fall bought by limit-on-close"
DIFFS = [
    (_R, "NI-02 repair, control: the same names at the close, every such day"),
    (_R, "NI-02 control: the same order in every class"),
]
