"""F439: the last half hour of cheap funds, left at the market instead of in the closing auction (CO-03, TR-12, AF-03).

**The repair.** TS1, TS2, FL1 and FL4 were charged 1.2 bp for the closing auction in funds whose half-spread is 0.25-0.6 bp. Here the
same trades leave at the market in minutes 15:58 and 15:59 (the ``TAPE`` exit); every one is priced with both exits on the same entry
(two minutes from 15:30), so the difference of the *gross* says what the last minutes and the auction print are worth, and the
difference of the *cost* what the auction costs. The engine doesn't hedge these trades and charges the fund its own measured half-spread
(the year's median), impact and 0.2 of fees per side.

**CO-03 / TR-12.** *Story:* funds with leverage must trade with the day's move before 16:00, dealers short of options too; the amount is known
at 15:30. *Rule:* SPY, QQQ, IWM at 15:30, move since the last close over 1 daily sigma, followed, equal weights, out at the tape. Editor's
choices: the critics are right that sector funds save nothing by the tape and that the doubling at a VIX over 20 rests on two episodes, so
both are out of the main; weight by the move is a variant. *Controls:* the same funds after a move of 0.5-1 sigma (the pressure is a
half to a quarter); the same rule at 13:30 for half an hour (nobody has to trade then). Gap-only days are 18 a year: no control.
*Forecast:* 2.8 at 0.9. *Dead* under 2 gross at the tape exit, or if 13:30 makes as much.

**AF-03.** *Story:* a 3x fund must trade assets x L(L - 1) x return before the close; in a small pond that isn't a drop. *Rule:* GDX, XBI, XLF, SMH,
IWM, XLE at 15:30, move over 1.5%, pressure = (6 x bull + 12 x bear dollar volume) / the fund's own (21 sessions, to yesterday) x |move| over
LINE, the three largest a day, followed into the closing auction (both critics: half a spread there is dearer than 1.2). LINE is
0.5% times the eight that the weights add to the ratio. *Control, the dose:* moves over 1 sigma on days when
the ratio is above the median of the fund's own earlier sessions, against days when it is below: same funds, moves equal in sigmas.
*Forecast:* 6 at 3.5. *Dead* if high less low is under 3, or if GDX is all of it.

**Result 2012-2017** (gross / t / cost; 24 variants priced, 12 of them the old rules with two exits). The tape saves 0.3-0.5 in cheap funds (it costs 0.7
more in TS2's ten) and loses 0.2-0.4 of gross in every pair; SPY alone does better in the auction: the repair is worth 0-0.3 a trade. CO-03 3.3 / 3.7 / 1.4 on 585 days, 2.4 without the six best;
controls 0.5 and 0.4. AF-03 8.5 / 5.2 / 3.9 on 769 days, GDX 8.4, the others 8.6; high ratio 8.2, low 3.6 (4.6, t 2.8; 4.2 inside the
funds, 3.1 without XBI). XLF contradicts (6.7 at a falling ratio), XLE shows nothing.

**Bar for 2018-2021, set after 2012-2017 had been seen.** CO-03 main: at least 2.0 gross at t 2, above its cost, and at least 1.5 above the control of
0.5-1 sigma. AF-03 main: at least 6 gross at t 2 and above cost without the six best days; the funds without GDX above their cost; high less low at least
3. If only the last fails, it is TS2 in volatile funds and no idea of its own.
"""

import numpy as np

from . import Variant, hold, partial, ratio
from . import _cross as X
from . import _funds6 as F
from .f20_first_last import etf as first_last
from .f21_letf import LEV
from .f21_letf import etf as followed

INDEX = ("SPY", "QQQ", "IWM", "DIA", "MDY")
LINE = 0.04  # weighted pressure: the weights raise the ratio about eightfold, so 0.04 stands for the thesis's 0.5%


def trend(D, names=F.TRIO, lo=1.0, hi=np.inf, t=360, sized=False):
    """These funds at ``t`` after a move since the last close between ``lo`` and ``hi`` daily sigmas: followed. ``sized``: by the move, up
    to 2 sigmas."""
    s = ratio(D.ret(None, t), D.pre["sigma"])
    out = []
    for q in names:
        x = s[:, D.etf[q]]
        with np.errstate(invalid="ignore"):
            on = (np.abs(x) > lo) & (np.abs(x) <= hi)
        out.append(F.fund(D, q, np.where(on, x, 0), t, np.minimum(np.abs(np.nan_to_num(x)), 2.0) if sized else None))  # fmt: skip
    return X.join(D, out)


def pressed(D, names=tuple(F.LEVERED), most=3, line=LINE, t=360):
    """AF-03: funds with a move over 1.5% and a pressure over ``line``, the ``most`` largest a day."""
    r = np.stack([D.ret(None, t)[:, D.etf[q]] for q in names], axis=1)
    p = np.stack([F.pond(D, q) for q in names], axis=1) * np.abs(r)
    with np.errstate(invalid="ignore"):
        p = np.where((np.abs(r) > 0.015) & (p > line), p, 0.0)
    place = np.argsort(np.argsort(-p, axis=1, kind="stable"), axis=1)
    on = (p > 0) & (place < most)
    return X.join(D, [F.fund(D, q, np.where(on[:, i], r[:, i], 0), t) for i, q in enumerate(names)])


def dose(D, high=True, names=tuple(F.LEVERED), t=360):
    """Moves over 1 sigma in funds whose ratio is above (below) the median of its own earlier sessions."""
    s = ratio(D.ret(None, t), D.pre["sigma"])
    out = []
    for q in names:
        x, a, b = s[:, D.etf[q]], F.pond(D, q), F.pond(D, q, "past")
        with np.errstate(invalid="ignore"):
            on = (np.abs(x) > 1) & ((a > b) if high else (a <= b))
        out.append(F.fund(D, q, np.where(on, x, 0), t))
    return X.join(D, out)


OLD = {
    "TS1 index funds, first half hour": partial(first_last, names=INDEX, z=0.25),
    "TS1 index funds, day to 15:30": partial(first_last, names=INDEX, z=0.25, signal="day"),
    "FL4 cheap funds, first half hour": partial(first_last, names=F.CHEAP),
    "FL4 cheap funds, day to 15:30": partial(first_last, names=F.CHEAP, signal="day"),
    "FL1 three index funds, over 0.5 sigma": partial(followed, z=0.5),
    "TS2 its own ten funds, over 1 sigma": partial(followed, names=LEV),
}  # fmt: skip
REPRICED = [
    Variant(k[:3], f"{k[4:]}, {e}", fn, s)
    for k, fn in OLD.items() for e, s in (("tape", F.TAPE), ("auction", F.BELL))
]  # fmt: skip
VARIANTS = [
    Variant("CO-03", "main: SPY QQQ IWM over 1 sigma, tape", trend, F.TAPE),
    Variant("CO-03", "the same, closing auction (FL1)", trend, F.BELL),
    Variant("CO-03", "control: moves of 0.5-1 sigma, tape", partial(trend, lo=0.5, hi=1.0), F.TAPE),
    Variant("CO-03", "control: at 13:30 for half an hour", partial(trend, t=240), hold(30, width=2, hedge=None)),
    Variant("CO-03", "sized by the move up to 2 sigma, tape", partial(trend, sized=True), F.TAPE),
    Variant("CO-03", "eleven cheap funds, tape", partial(trend, names=F.CHEAP), F.TAPE),
    Variant("CO-03", "eleven cheap funds, closing auction", partial(trend, names=F.CHEAP), F.BELL),
    *REPRICED,
    Variant("AF-03", "main: pressure over the line, auction", pressed, F.BELL),
    Variant("AF-03", "GDX alone", partial(pressed, names=("GDX",)), F.BELL),
    Variant("AF-03", "without GDX", partial(pressed, names=("XBI", "XLF", "SMH", "IWM", "XLE")), F.BELL),
    Variant("AF-03", "high ratio for the fund, over 1 sigma", dose, F.BELL),
    Variant("AF-03", "control: low ratio for the fund, over 1 sigma", partial(dose, high=False), F.BELL),
]  # fmt: skip
DIFFS = [
    ("CO-03 main: SPY QQQ IWM over 1 sigma, tape", "CO-03 the same, closing auction (FL1)"),
    ("CO-03 main: SPY QQQ IWM over 1 sigma, tape", "CO-03 control: moves of 0.5-1 sigma, tape"),
    ("CO-03 main: SPY QQQ IWM over 1 sigma, tape", "CO-03 control: at 13:30 for half an hour"),
    ("CO-03 eleven cheap funds, tape", "CO-03 eleven cheap funds, closing auction"),
    *[
        (f"{a.thesis} {a.name}", f"{b.thesis} {b.name}")
        for a, b in zip(REPRICED[::2], REPRICED[1::2], strict=True)
    ],  # fmt: skip
    (
        "AF-03 high ratio for the fund, over 1 sigma",
        "AF-03 control: low ratio for the fund, over 1 sigma",
    ),  # fmt: skip
]
