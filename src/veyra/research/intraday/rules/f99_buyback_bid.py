"""F99: a company that is buying back stock leans against weakness between the open and 15:50, except
in its blackout before results. Repurchases come from the last filed quarter; the blackout is
estimated from the fiscal quarter's end and the results already out."""

import numpy as np

from . import Spec, Variant, at, partial, sector, sides
from . import _more as M


def active(D):
    """(D, N) repurchases of the last filed quarter over market value (0: none reported in the last
    filed cash-flow statement), and whether the session is in the blackout: from two weeks before
    the end of a fiscal quarter to two sessions after its results."""
    if "_buyback" not in D.__dict__:
        with np.errstate(invalid="ignore", divide="ignore"):
            q = M.asof(D, M.fundamental("buyback_q", file="fundamentals_ext"), 130) / D.pre["mcap"]
        filed = np.isfinite(M.asof(D, M.fundamental("cfo_q"), 130))
        q = np.where(np.isfinite(q), q, np.where(filed, 0.0, np.nan))
        end = M.asof(D, M.fundamental("cfo_q", "end_day"), 200)
        day = D.dates.astype(int)[:, None]
        with np.errstate(invalid="ignore"):
            n = np.ceil((day - end) / 91.31)
            ahead = end + n * 91.31 - day  # days to the end of the running quarter
        cal = M.r3.calendar()["date"].to_numpy().astype("datetime64[D]").astype(int)
        last = M.last_results(D, 2)  # its results have been out for two sessions
        since = np.where(last >= 0, cal[np.maximum(last, 0)], -(10**6))
        with np.errstate(invalid="ignore"):
            black = (ahead <= 14) | (since < day + ahead - 91.31)
        D.__dict__["_buyback"] = q, np.where(np.isfinite(end), black, True)
    return D.__dict__["_buyback"]


def group(D, least, who):
    q, black = active(D)
    with np.errstate(invalid="ignore"):
        if who == "none":
            return q <= 1e-5
        return (q >= least) & (black == (who == "blackout"))


def lean(D, t=90, z=1.5, least=0.005, who="open", weak=False, top=1000):
    """At minute ``t``: repurchasers (``least`` of market value a quarter) outside the blackout, without
    news, down more than ``z`` against their sector since the previous close: long. ``who``:
    ``blackout`` or ``none`` (no repurchases) are the controls. ``weak``: only when SPY is down."""
    s = D.resid(D.ret(None, t)) / D.vol(None, t, resid=True)
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & group(D, least, who) & (s < -z)
    if weak:
        ok &= D.ret(None, t)[:, [D.etf["SPY"]]] < 0
    d, j = np.nonzero(ok)
    ok[d, j] = D.news_count(d, j, None, t) == 0
    return sides(D, 1.0 * ok, t, z=s)


def gap(D, t=370, z=1.0, least=0.005, who="open", top=1000, lo=0):
    """At 15:40: the same companies down more than ``z`` daily volatilities against their sector."""
    s = D.resid(D.ret(None, t)) / D.pre["sigma"]
    with np.errstate(invalid="ignore"):
        ok = D.top(top, lo) & group(D, least, who) & (s < -z)
    return sides(D, 1.0 * ok, t, z=s)


def P(fn, **kw):
    return sector(partial(fn, **kw))


OUT = at(375)
MORN = Spec(entry="moc", exit="minute", at=60, days=1)
VARIANTS = [
    Variant("FL62", "main: 11:00, 1.5 sigma, to 15:45", P(lean), OUT),
    Variant("FL62", "in the blackout (control)", P(lean, who="blackout"), OUT),
    Variant("FL62", "no repurchases (control)", P(lean, who="none"), OUT),
    Variant("FL62", "at 10:30", P(lean, t=60), OUT),
    Variant("FL62", "at 13:00", P(lean, t=210), OUT),
    Variant("FL62", "over 1% a quarter", P(lean, least=0.01), OUT),
    Variant("FL62", "over 2% a quarter", P(lean, least=0.02), OUT),
    Variant("FL62", "to the close", P(lean), Spec()),
    Variant("FL62", "market down", P(lean, weak=True), OUT),
    Variant("FL63", "main: closing auction, to 10:30", P(gap), MORN),
    Variant("FL63", "to the next open", P(gap), Spec(entry="moc", exit="open", days=1)),
    Variant("FL63", "in the blackout (control)", P(gap, who="blackout"), MORN),
    Variant("FL63", "no repurchases (control)", P(gap, who="none"), MORN),
    Variant("FL63", "over 2% a quarter", P(gap, least=0.02), MORN),
    Variant("FL63", "ranks 1001-2000", P(gap, top=2000, lo=1000), MORN, "stands for the names with the 30-minute limit"),
]  # fmt: skip
