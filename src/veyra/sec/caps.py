"""Which share count is credible: the one test every market cap passes.

Some share counts in filings are impossible: typed in thousands where units were meant, or in
units where thousands were meant (Carnival's cover of January 2021: 932,485,510,000 shares), a
digit short or over (BancorpSouth, May 2014: 9,603,307 for 96 million), a weighted average over a
year in which the company was private for half of it, or the count of one class only. A band on
turnover alone lets many of them through, and turns others on and off as the dollar volume moves.

``settle`` compares, for each line and each time a count becomes known, everything known on that
session: the cover-page count, the balance-sheet count, the weighted average, the sum over the
classes of the cover page (``veyra.sec.fsds.class_market_cap``) and the count last found credible,
all carried through splits by their ex-dates. Each count scores the number of the others within
``AGREE`` times of it, less the distance of its turnover from the usual one (``USUAL_TURNOVER``;
half the squared log ratio: 2.7 at 10 times, 24 at 1,000 times). A count is refused when another
scores more than ``MARGIN`` higher and is more than ``AGREE`` times away; within ``FAR`` times
turnover alone does not decide, the other must also have a count beside it. A count within
``AGREE`` times of the best is never refused, so ordinary mergers, offerings and buybacks pass on
the day they are reported; a real change of more than that passes at once when turnover speaks
for it, or when the price moved the other way as much (Wolfspeed's new shares of 2025), else once
a second count shows it.

A credible sum over the classes of the latest cover page is used before any other count. A count
equal to one class's on a cover page of the last two years is no count of the company if the
classes of the last page add up to more: it is left out before the comparison, whatever agrees
with it, unless it is nearer to that sum. So is a weighted average more than ``AGREE`` times below a credible sum over the classes,
or below the last such sum where the latest filing gives none: an average over the listed class, or
over a time before the flotation.

A cover-page or balance-sheet count over ``FALL`` times below the last credible one is refused while
the weighted average or the other of the two stays within ``STEADY`` of it, unless the price rose
for it (Wells Fargo, August 2023: 1,823 million for 3,659 million; Mobileye, whose reports give
Class A alone). Of the counts reported by members in 2009-2026, all 7 that fell to 0.2-0.55 times
were wrong. There is no such rule for a rise: of 348 counts 1.3 to 8 times the last with an
unchanged average, 335 were right (mergers and offerings after the quarter's end).

Counts are carried through splits by the ex-date, but not through spin-offs: the bars give a
spin-off's price factor in the same field as a split (``share_splits``). A count that had already
risen by the whole split when it was reported, weeks before the ex-date, is in the new shares and
is not carried through that split, unless all other counts of its report stayed (Holly's merger of
2011 doubled the count just before a 2:1 split). A cover count still in the old shares after the
split is carried through it, when the other counts of its report are in the new ones, or when the
report came within ``JUST_SPLIT`` days of the split (U-Haul, 2022-11-10).

Where every count of the latest reports is refused, the last credible one is used, for up to
``CARRY_DAYS`` after it became known, and only if the refused ones look mistyped against it
(``_mistyped``, ``_misprint``); else the reports are judged without it.

The verdict holds until the next count: nothing that is known later enters it.
"""

from __future__ import annotations

import bisect
import math
from typing import NamedTuple

import numpy as np

# 63-session mean dollar volume over market cap. Outside this band a figure is never used: tagged
# in thousands (Apple's balance-sheet count) or in another class's units (Berkshire's A-equivalent
# shares priced at BRK.B).
TURNOVER_OK = (2e-5, 0.5)
TURNOVER_WINDOW = 63
USUAL_TURNOVER = 0.008  # the median over universe members, 2009-2023 (quartiles 0.0053, 0.0125)
AGREE = 2.5
FAR = 5.0
MARGIN = 2.0
ONE_CLASS = 1.02
FALL, STEADY = 1.8, 1.1
SAME_CLASS = {0: 0.02, 1: 0.02, 2: 0.1, 4: 0.1}  # by kind: how near one class's count (log)
SPLIT_DAYS, SPLIT_TOL = 100, 0.05  # report and split at most this far apart, a match this close
JUST_SPLIT = 7  # a report this many days after a split has a cover count from before it
CARRY_DAYS = 300
CLASS_DAYS = 730  # a count equal to one class's on any cover page of this many days is one class's
CARRY_TURNOVER = 15.0  # a carried count's turnover is within this many times the usual one

COVER, SHEET, WEIGHTED, CLASSES, CARRIED = range(5)  # in order of preference


class Settled(NamedTuple):
    """Market caps (T, N) by where the count comes from; NaN where refused or unknown."""

    reported: np.ndarray  # the first credible one of cover, balance sheet, weighted average
    classes: np.ndarray  # the sum over classes
    carried: np.ndarray  # the last credible count, where all known ones are refused


def mean_dv(dv: np.ndarray, w: int = TURNOVER_WINDOW) -> np.ndarray:
    """Mean of ``dv`` over the last ``w`` sessions with a value."""
    x = np.where(np.isfinite(dv), dv, 0.0)
    n = np.isfinite(dv).astype(np.float64)
    cs = np.cumsum(np.vstack([np.zeros((1, x.shape[1])), x]), axis=0)
    cn = np.cumsum(np.vstack([np.zeros((1, x.shape[1])), n]), axis=0)
    lag = np.maximum(np.arange(1, x.shape[0] + 1) - w, 0)
    s, c = cs[1:] - cs[lag], cn[1:] - cn[lag]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(c > 0, s / c, np.nan)


# Where the ratio alone does not tell a change of the share count from a price factor: the shares
# held after the date for one before it. Each was found by setting every split factor of a member
# against the share counts reported before and after it (reviewed 2026-12-25).
SHARE_SPLITS: tuple[tuple[str, str, float, str], ...] = (
    # spin-offs and special dividends whose price factor happens to be a whole number
    ("STR@2004-01-02", "2010-07-01", 1.0, "Questar: QEP Resources spun off (factor 3)"),
    ("TYC@2004-01-02", "2012-10-01", 1.0, "Tyco: ADT and Pentair spun off (factor 2)"),
    ("DF@2004-01-02", "2013-05-24", 1.0, "Dean Foods: WhiteWave spun off (factor 2)"),
    ("ENZN@2004-01-02", "2013-06-05", 1.0, "Enzon: special dividend (factor 2)"),
    ("SNX@2004-01-02", "2020-12-01", 1.0, "Synnex: Concentrix spun off (factor 2)"),
    ("COMM@2013-10-25", "2026-04-28", 1.0, "CommScope: special dividend (factor 2)"),
    # dividends of a new class of stock: more shares, though the factor is the price ratio
    ("Z@2011-07-20", "2015-08-17", 3.0, "Zillow: two class C shares for each share"),
    ("NYLD@2013-07-17", "2015-05-15", 2.0, "NRG Yield: a class C share for each class A share"),
    # a reverse split and a spin-off on one date, in one factor
    ("VCG@2005-02-09", "2015-04-27", 1 / 6, "Windstream: 1:6 beside the CS&L spin-off"),
    ("DOW@2004-01-02", "2019-06-03", 1 / 3, "DowDuPont: 1:3 beside the Corteva spin-off"),
    ("CLBK@2018-04-20", "2026-07-21", 2.2, "Columbia Financial: 2.2 shares for one"),
    # share exchanges without a factor in the bars (``clean.prices.UNVALUED_ACTIONS``)
    ("VRX@2004-01-02", "2010-09-28", 1.7809, "Valeant into Biovail"),
    ("CFFN@2004-01-02", "2010-12-22", 2.2637, "Capitol Federal: second-step conversion"),
    ("ISBC@2005-10-12", "2014-05-08", 2.55, "Investors Bancorp: second-step conversion"),
    ("LMC.B@2004-01-02", "2014-07-24", 3.0, "Liberty Media: two class C shares for each share"),
    ("LMC.B@2004-01-02", "2016-04-18", 0.25, "Liberty Media: a quarter Media Group share"),
    ("LMCK@2014-07-24", "2016-04-18", 0.25, "Liberty Media: a quarter Media Group share"),
    ("IHS@2005-11-11", "2016-07-13", 3.5566, "IHS into Markit"),
    ("CADE@2017-04-13", "2021-10-29", 0.7, "Cadence into BancorpSouth"),
)  # fmt: skip


def share_splits(split: np.ndarray, dates: np.ndarray | None = None,
                 ids: list[str] | None = None) -> np.ndarray:  # fmt: skip
    """``split`` where it changes the number of shares, 1 where it is a spin-off's price factor.
    For share counts; prices of different days are compared through ``split`` itself.

    Splits are ratios of small whole numbers; spin-off factors (always over 1) are price ratios.
    Against the share counts of the next reports the two are told apart in 95% of the splits and
    spin-offs of members, 2009-2026; most of the rest are spin-offs worth 1 or 2 times the parent.
    With the sessions ``dates`` and the lines ``ids`` of the array those are put right
    (``SHARE_SPLITS``). ``panel.share_splits`` is this for a panel."""
    f = np.where(np.isfinite(split) & (split > 0), split, 1.0).astype(np.float64)
    whole = f <= 1.0
    for q, top in ((1, np.inf), (2, np.inf), (3, 2.0), (4, 1.5), (5, 1.5), (10, 1.3), (20, 1.3),
                   (100, 1.1)):  # fmt: skip
        whole |= (np.abs(f * q - np.round(f * q)) < 2e-4 * q) & (f <= top)
    f = np.where(whole, f, 1.0)
    if dates is not None and ids is not None:
        day = np.asarray(dates).astype("datetime64[D]")
        col = {s: j for j, s in enumerate(ids)}
        for sid, d, x, _ in SHARE_SPLITS:
            t = int(np.searchsorted(day, np.datetime64(d)))
            if sid in col and t < len(day) and day[t] == np.datetime64(d):
                f[t, col[sid]] = x
    return f


def in_band(cap: np.ndarray, dv: np.ndarray) -> np.ndarray:
    """Whether ``cap`` is possible against the mean dollar volume ``dv`` (``TURNOVER_OK``)."""
    with np.errstate(invalid="ignore", divide="ignore"):
        turn = dv / cap
    return np.isfinite(cap) & (turn >= TURNOVER_OK[0]) & (turn <= TURNOVER_OK[1])


def _mistyped(gap: float) -> bool:
    """Whether a log ratio between two counts looks like a slip and not like a real change:
    a power of ten, or 90 times and more."""
    n = round(gap / math.log(10))
    return gap >= math.log(90) or (n >= 1 and abs(gap - n * math.log(10)) <= 0.15)


def _misprint(now: list[float], before: list[float]) -> bool:
    """Whether a cover page has a mistyped class, against an earlier page: the sum is over ``FAR``
    times off, by one class while the others are as they were (Triple-S, March 2012: 432 million
    class B shares for 19 million), or by every class that changed being 90 times off and more
    (Casella, August 2019: all classes 1,000 times too high)."""
    if len(now) != len(before) or abs(math.log(sum(now) / sum(before))) <= math.log(FAR):
        return False
    old, left = sorted(math.log(x) for x in before), []
    for x in sorted(math.log(x) for x in now):
        y = min(old, key=lambda y: abs(x - y), default=math.inf)
        if abs(x - y) <= 0.05:
            old.remove(y)
        else:
            left.append(x)
    gaps = [abs(x - y) for x, y in zip(left, old, strict=True)]
    return bool(gaps) and (len(gaps) == 1 < len(now) or min(gaps) >= math.log(90))


def _good_pages(filed: dict[int, list[float]]) -> list[int]:
    """The rows of the cover pages without a mistyped class, each against the last good one
    before it; a second page in a row with the same counts shows that they are right."""
    good: list[int] = []
    prev = None
    for r in sorted(filed):
        bad = bool(good) and _misprint(filed[r], filed[good[-1]])
        if not bad or (prev != good[-1] and not _misprint(filed[r], filed[prev])):
            good.append(r)
        prev = r
    return good


def judge(counts: dict[int, float], turnover_base: float, single: list[float] | None = None,
          total: float = 0.0, last_is_total: bool = False,
          price_move: float = 0.0, slip: bool = False) -> set[int]:  # fmt: skip
    """The kinds (``COVER`` ... ``CARRIED``) among ``counts`` (log share counts known on one
    session) that are credible.

    ``turnover_base``: log of mean dollar volume over close, so minus a log count it is the log
    turnover. ``single``: the log counts of the classes on the cover pages of the last
    ``CLASS_DAYS``, ``total`` the sum on the last of them. ``last_is_total``: the carried count is a sum over
    classes. ``price_move``: log change of the price since the carried count, splits taken out.
    ``slip``: the last cover page has a mistyped class (``_misprint``)."""
    agree, far = math.log(AGREE), math.log(FAR)
    known = counts
    if single:
        counts = {k: x for k, x in counts.items()
                  if k == CLASSES or abs(total - x) <= math.log(ONE_CLASS)
                  or not any(abs(x - y) <= min(SAME_CLASS[k], abs(total - x)) for y in single)
                  }  # fmt: skip
    if not counts:
        return set()
    off = {k: turnover_base - x - math.log(USUAL_TURNOVER) for k, x in counts.items()}
    votes = {k: sum(o != k and abs(x - y) <= agree for o, y in counts.items())
             for k, x in counts.items()}  # fmt: skip
    score = {k: votes[k] - off[k] ** 2 / 2 for k in counts}
    best = max(score, key=lambda k: (score[k], -k))
    ok = set()
    for k, x in counts.items():
        gap = abs(x - counts[best])
        if gap <= agree or score[k] >= score[best] - MARGIN or (gap <= far and not votes[best]):
            ok.add(k)
    whole = CLASSES if CLASSES in counts else CARRIED if last_is_total else None
    if WEIGHTED in ok and whole in ok and counts[whole] - counts[WEIGHTED] > agree:
        ok.discard(WEIGHTED)
    if CARRIED in counts:
        last = counts[CARRIED]
        for k in (COVER, SHEET):  # a digit wrong, or one class: a company does not shrink so
            fell = k in counts and last - counts[k] > math.log(FALL)
            if fell and price_move < math.log(FALL) / 2 and any(
                o != k and o in counts and abs(counts[o] - last) <= math.log(STEADY)
                for o in (COVER, SHEET, WEIGHTED)
            ):  # fmt: skip
                ok.discard(k)
        # a new share for many old ones without a split on record: the cap goes on, the count jumps
        if COVER in counts and abs(price_move) > agree:
            change = counts[COVER] - last
            if abs(change) > agree and abs(change + price_move) <= agree:
                ok = {COVER}
        others = [k for k in known if k != CARRIED]
        gaps = [abs(counts[k] - last) for k in others if k in counts]
        if CARRIED in ok and (
            not others or abs(off[CARRIED]) > math.log(CARRY_TURNOVER)
            or not all(g <= agree or _mistyped(g) or (last_is_total and k == WEIGHTED)
                       or (slip and k == CLASSES)
                       for k, g in zip([k for k in others if k in counts], gaps, strict=True))
        ):  # fmt: skip
            ok.discard(CARRIED)
        if not ok and others:  # refused only for the old count, which is not to be used
            rest = {k: x for k, x in known.items() if k != CARRIED}
            return judge(rest, turnover_base, single, total)
    return ok


def settle(dates: np.ndarray, close: np.ndarray, dv: np.ndarray, split: np.ndarray,
           counts: list[tuple[np.ndarray, np.ndarray]],
           classes: tuple[np.ndarray, np.ndarray, list] | None = None) -> Settled:  # fmt: skip
    """Market caps of each line from the counts that are credible.

    ``dv``: mean dollar volume (``mean_dv``). ``split``: ``share_splits`` of the panel's factors. ``counts``:
    for the cover page, the balance sheet and the weighted average, the count known on each
    session as reported and the row since when (-1: none), as ``fundamentals.asof`` gives them.
    ``classes``: the market cap from the counts by class, the row since when, and for each line
    its filings as (row, counts of the classes)."""
    T, N = close.shape
    day = np.asarray(dates).astype("datetime64[D]").astype(np.int64)
    held = np.cumprod(split, axis=0)
    out = Settled(*(np.full((T, N), np.nan) for _ in range(3)))
    with np.errstate(invalid="ignore", divide="ignore"):
        x = [(np.log(np.where(v > 0, v, np.nan)), s) for v, s in counts]
        if classes is not None:
            x.append((np.log(classes[0] / close), classes[1]))
        base = np.log(np.where(dv > 0, dv, np.nan) / close)
        priced = np.isfinite(base)
        for j in np.flatnonzero(priced.any(axis=0)):
            _line(j, day, close[:, j], base[:, j], priced[:, j], held[:, j],
                  [v[:, j] for v, _ in counts],
                  [(v[:, j], np.maximum(s[:, j], 0)) for v, s in x], dv[:, j],
                  dict(classes[2][j]) if classes is not None else {}, out)  # fmt: skip
    return out


def _line(j, day, close, base, priced, held, counts, x, dv, filed, out: Settled) -> None:
    """One column of ``settle``. ``counts``: as reported; ``x``: their logs (and that of the sum
    over classes) and the row since when. ``held``: shares held today for one of the first day."""
    T = len(day)
    ls = np.log(held)
    new = np.zeros(T, bool)
    new[0] = True
    new[1:] = ls[1:] != ls[:-1]
    for v, s in x:  # a count became known, or grew too old
        has = np.isfinite(v)
        new[1:] |= (s[1:] != s[:-1]) | (has[1:] != has[:-1])
    rows = np.flatnonzero(new)
    covers, good = sorted(filed), _good_pages(filed)
    last: tuple[float, int, int] | None = None  # last credible: log count, row, kind
    seen: dict[int, int] = {}  # the row each kind's count is from
    before: dict[int, float] = {}  # the credible count when it was reported
    ahead = dict.fromkeys(range(4), 0.0)  # splits a count already had in it
    for r, e in zip(rows, [*rows[1:], T], strict=True):
        step = float(ls[r] - ls[r - 1]) if r else 0.0
        for k, (v, s) in enumerate(x[:3]):
            if not math.isfinite(v[r]):
                continue
            if seen.get(k) != s[r]:
                seen[k], ahead[k] = int(s[r]), 0.0
                before.pop(k, None)
                if last is not None:
                    before[k] = last[0] + float(ls[s[r]] - ls[last[1]])
            elif step and k in before and day[r] - day[s[r]] <= SPLIT_DAYS:
                was = float(v[r] + ls[r - 1] - ls[s[r]]) - ahead[k]
                rest = [w[r] for w, b in x[:3] if b[r] == s[r] and w is not v and np.isfinite(w[r])]
                near = min(SPLIT_TOL, abs(step) / 4)
                # its report's other counts too: a merger can double a count before a 2:1 split
                if abs(was - before[k] - step) <= near and (
                    not rest or any(abs(v[r] - y) <= abs(step) / 2 for y in rest)
                ):
                    ahead[k] += step
                    if last is not None and last[2] == k:
                        last = (last[0] - step, *last[1:])
        if not priced[r:e].any():
            continue
        t = r + int(np.argmax(priced[r:e]))
        known = {}
        for k, (v, s) in enumerate(x):
            if math.isfinite(v[t]):
                known[k] = float(v[t]) + (
                    float(ls[t] - ls[s[t]]) - ahead[k] if k != CLASSES else 0.0)  # fmt: skip
        if not known:
            continue
        if last is not None and day[t] - day[last[1]] <= CARRY_DAYS:
            known[CARRIED] = last[0] + float(ls[t] - ls[last[1]])
            if COVER in known:  # still in the shares of before a split its report has made?
                b = int(x[COVER][1][t])
                late = float(ls[b] - ls[int(np.searchsorted(day, day[b] - SPLIT_DAYS))])
                fixed = known[COVER] + late
                rest = [known[k] for k in (SHEET, WEIGHTED) if k in known and x[k][1][t] == b]
                just = float(ls[b] - ls[int(np.searchsorted(day, day[b] - JUST_SPLIT))])
                dated_before = abs(late - just) < 1e-9
                near = SPLIT_TOL * (2 if dated_before else 1)
                said = dated_before or (rest and all(abs(y - fixed) <= SPLIT_TOL for y in rest))
                if abs(late) > math.log(1.2) and abs(known[CARRIED] - fixed) <= near and said:
                    known[COVER] = fixed
        i = bisect.bisect_right(good, t)
        f = good[i - 1] if i else None  # a page with a mistyped class says nothing of the others
        slip = f is not None and covers[bisect.bisect_right(covers, t) - 1] != f
        single, total = [], 0.0
        if f is not None and day[t] - day[f] <= CARRY_DAYS:
            total = math.log(sum(filed[f])) + float(ls[t] - ls[f])
            # an old class count can stay in the balance sheet (Triple-S, March 2014)
            single = [math.log(c) + float(ls[t] - ls[g])
                      for g in good[:i] if day[t] - day[g] <= CLASS_DAYS for c in filed[g]]  # fmt: skip
            if CLASSES in known and x[CLASSES][1][t] == f:
                total = known[CLASSES]  # each class at its own price
        move = 0.0
        if CARRIED in known:
            move = math.log(close[t] / close[last[1]]) + float(ls[t] - ls[last[1]])
        whole = last is not None and last[2] == CLASSES
        ok = judge(known, float(base[t]), single, total, whole, move, slip)
        if CLASSES in ok:  # the whole count, unless a later cover gives another
            if COVER in ok and x[COVER][1][t] > x[CLASSES][1][t]:
                ok.discard(CLASSES)
            else:
                ok = {CLASSES}
        for k in sorted(ok, reverse=True):  # preferred counts overwrite
            if k == CLASSES:  # moves with the prices of all its lines
                cap = np.exp(x[k][0][r:e]) * close[r:e]
            else:
                own = counts[k][t] if k != CARRIED else math.exp(known[k])
                if k != CARRIED:
                    own *= held[t] / held[x[k][1][t]]
                    more = known[k] - x[k][0][t] - float(ls[t] - ls[x[k][1][t]])
                    if abs(more) > 1e-9:  # a split the count had in it, or had not
                        own *= math.exp(more)
                cap = own * close[r:e]  # no split within the stretch
            use = np.isfinite(cap) & priced[r:e]
            if k != CLASSES:  # that sum is tested where it is made, against its own class's volume
                use &= in_band(cap, dv[r:e])
            to = out.carried if k == CARRIED else out.classes if k == CLASSES else out.reported
            to[r:e, j] = np.where(use, cap, to[r:e, j])
        fresh = ok - {CARRIED}
        if fresh:
            last = (known[min(fresh)], t, min(fresh))


# Counts of each class or tracking stock on cover pages whose tagged data do not give them. The
# filers of tracking stocks tagged their cover counts only from May 2017 on (Liberty Interactive,
# Liberty Media), not while a stock tracked LiLAC (Liberty Global), or gave the sum of two stocks
# (Fidelity National Financial); some reports of Royalty Pharma and of KKR & Co. Inc. name
# class A alone on the cover and give class B or C (from 2020 Series II preferred) in the text. Read from the text of the filings (2026-12-25).
_QVC = (
    "QvcGroupCommonClass",
    "QvcGroupCommonClassB",
    "VenturesGroupCommonClass",
    "VenturesGroupCommonClassB",
)
_SIRIUS = (
    "LibertySiriusXmGroupCommonClass",
    "LibertySiriusXmGroupCommonClassB",
    "LibertySiriusXmGroupCommonClassC",
    "LibertyBravesGroupCommonClass",
    "LibertyBravesGroupCommonClassB",
    "LibertyBravesGroupCommonClassC",
    "LibertyFormulaOneGroupCommonClass",
    "LibertyFormulaOneGroupCommonClassB",
    "LibertyFormulaOneGroupCommonClassC",
)
_LILAC = (
    "LibertyGlobalGroupClassA",
    "LibertyGlobalGroupClassB",
    "LibertyGlobalGroupClassC",
    "LilacGroupClassA",
    "LilacGroupClassB",
    "LilacGroupClassC",
)
_FNF = (
    "FNFGroupSegment",
    "FNFVenturesSegment",
)
_A_B = (
    "CommonClassA",
    "CommonClassB",
)
_A_C = (
    "CommonClassA",
    "CommonClassC",
)

# (CIK, accession number, filed, names of the classes, their counts)
COVER_COUNTS: tuple[tuple[str, str, str, tuple[str, ...], tuple[int, ...]], ...] = (
    ("0001355096", "0001355096-12-000062", "2012-11-06", _QVC,
     (514_845_576, 28_945_353, 34_966_386, 1_448_416)),
    ("0001355096", "0001355096-13-000007", "2013-02-28", _QVC,
     (512_746_754, 28_921_353, 35_337_916, 1_444_308)),
    ("0001355096", "0001355096-13-000025", "2013-05-08", _QVC,
     (500_786_037, 28_911_353, 35_342_206, 1_442_689)),
    ("0001355096", "0001355096-13-000045", "2013-08-06", _QVC,
     (491_514_108, 28_901_353, 35_349_856, 1_442_689)),
    ("0001355096", "0001355096-13-000063", "2013-11-05", _QVC,
     (479_504_070, 28_891_103, 35_351_097, 1_442_689)),
    ("0001355096", "0001355096-14-000015", "2014-02-28", _QVC,
     (469_105_835, 28_884_103, 35_381_940, 1_442_689)),
    ("0001355096", "0001355096-14-000036", "2014-05-08", _QVC,
     (461_939_684, 28_880_870, 70_799_973, 2_885_538)),
    ("0001355096", "0001355096-14-000052", "2014-08-05", _QVC,
     (452_664_871, 28_880_770, 70_799_569, 2_885_370)),
    ("0001355096", "0001355096-14-000081", "2014-11-05", _QVC,
     (447_102_241, 28_879_268, 134_362_961, 6_991_129)),
    ("0001355096", "0001558370-15-000204", "2015-02-27", _QVC,
     (445_514_269, 28_877_554, 134_527_932, 6_991_142)),
    ("0001355096", "0001558370-15-000837", "2015-05-08", _QVC,
     (443_321_805, 29_263_775, 134_623_906, 7_092_111)),
    ("0001355096", "0001558370-15-001408", "2015-08-05", _QVC,
     (431_719_984, 29_252_683, 134_701_104, 7_092_111)),
    ("0001355096", "0001558370-15-002274", "2015-11-05", _QVC,
     (467_611_468, 29_223_910, 134_782_953, 7_092_111)),
    ("0001355096", "0001558370-16-003621", "2016-02-26", _QVC,
     (458_219_342, 29_218_527, 135_023_356, 7_092_111)),
    ("0001355096", "0001558370-16-005655", "2016-05-09", _QVC,
     (451_545_725, 29_361_638, 135_061_972, 7_103_609)),
    ("0001355096", "0001558370-16-007515", "2016-08-05", _QVC,
     (446_645_121, 29_358_638, 135_222_884, 7_119_929)),
    ("0001355096", "0001558370-16-009662", "2016-11-08", _QVC,
     (437_590_257, 29_358_638, 135_244_365, 7_119_929)),
    ("0001355096", "0001558370-17-001150", "2017-02-28", _QVC,
     (425_210_801, 29_358_638, 81_150_662, 4_271_867)),
    ("0001560385", "0001558370-16-005688", "2016-05-09", _SIRIUS,
     (102_276_938, 9_870_966, 222_735_331,
      10_227_693, 987_096, 22_273_533,
      25_569_429, 2_467_741, 55_684_235)),
    ("0001560385", "0001558370-16-007519", "2016-08-05", _SIRIUS,
     (102_328_903, 9_870_956, 222_776_438,
      10_230_989, 986_828, 38_214_044,
      25_570_920, 2_466_821, 55_687_219)),
    ("0001560385", "0001558370-16-009655", "2016-11-08", _SIRIUS,
     (102_343_920, 9_870_856, 222_794_159,
      10_231_328, 986_828, 38_215_519,
      25_584_175, 2_466_778, 55_706_745)),
    ("0001560385", "0001558370-17-001148", "2017-02-28", _SIRIUS,
     (102_480_722, 9_870_856, 223_072_103,
      10_236_525, 986_791, 38_226_152,
      25_606_701, 2_466_778, 173_748_673)),
    ("0001570585", "0001570585-15-000159", "2015-08-04", _LILAC,
     (252_508_015, 10_472_517, 611_655_865,
      12_625_362, 523_626, 30_776_883)),
    ("0001570585", "0001570585-15-000210", "2015-11-05", _LILAC,
     (252_695_253, 10_472_517, 597_179_863,
      12_630_532, 523_423, 30_772_736)),
    ("0001570585", "0001570585-16-000395", "2016-02-16", _LILAC,
     (252_805_601, 10_472_517, 581_034_556,
      12_630_744, 523_423, 30_773_233)),
    ("0001570585", "0001570585-16-000637", "2016-05-09", _LILAC,
     (253_233_390, 10_805_850, 577_324_169,
      12_657_509, 540_089, 30_795_947)),
    ("0001570585", "0001570585-16-000761", "2016-08-04", _LILAC,
     (264_369_238, 10_805_850, 644_760_940,
      51_008_927, 1_888_323, 121_161_693)),
    ("0001570585", "0001570585-16-000860", "2016-11-03", _LILAC,
     (256_854_989, 10_805_850, 638_673_677,
      51_037_232, 1_888_323, 121_221_345)),
    ("0001570585", "0001570585-17-000034", "2017-02-16", _LILAC,
     (253_429_669, 10_805_850, 630_706_163,
      50_199_758, 1_888_323, 120_649_072)),
    ("0001570585", "0001570585-17-000155", "2017-05-08", _LILAC,
     (237_159_433, 11_139_184, 609_043_649,
      49_599_951, 1_946_579, 120_698_676)),
    ("0001570585", "0001570585-17-000256", "2017-08-07", _LILAC,
     (225_487_900, 11_139_184, 595_562_538,
      48_662_604, 1_946_579, 120_772_146)),
    ("0001570585", "0001570585-17-000363", "2017-11-01", _LILAC,
     (221_090_644, 11_102_619, 588_313_516,
      48_416_945, 1_940_193, 120_819_385)),
    ("0001331875", "0001331875-14-000032", "2014-08-01", _FNF,
     (277_474_875, 91_711_237)),
    ("0001331875", "0001331875-14-000041", "2014-11-10", _FNF,
     (277_907_550, 92_944_570)),
    ("0001331875", "0001331875-15-000009", "2015-03-02", _FNF,
     (279_934_287, 92_405_120)),
    ("0001404912", "0001404912-18-000016", "2018-08-03", _A_C,
     (524_765_893, 304_107_762)),
    ("0001404912", "0001404912-18-000021", "2018-11-02", _A_C,
     (529_181_096, 303_106_993)),
    ("0001404912", "0001404912-21-000008", "2021-02-19", _A_C,
     (576_611_174, 275_626_493)),
    ("0001404912", "0001404912-22-000004", "2022-02-28", _A_C,
     (591_145_410, 258_726_163)),
    ("0001404912", "0001404912-22-000009", "2022-05-06", _A_C,
     (592_607_251, 258_726_163)),
    ("0001802768", "0001802768-20-000005", "2020-08-12", _A_B,
     (365_899_235, 241_207_425)),
)  # fmt: skip
