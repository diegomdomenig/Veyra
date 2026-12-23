"""F443: refiners aren't producers for five minutes (MX-02).

*Story:* when crude jumps, energy baskets are bought and refiners go along, though crude is what they pay for. Whoever trades the basket
doesn't care; those who know refiners come later in the day. At the weekly petroleum report (Wednesday 10:30) a basket slope of about 1.3 on XLE stands
against 0.7 over a day.

*Rule, repaired as both critics ask:* no second line of the report as a gate (its file isn't in our data, and it would leave 65 days). Main:
every report Wednesday, XLE less beta x SPY in the 10:30-10:35 bar beyond 1.5 normal bars (``D.vol``, a root mean square: about 2 of the pair's
mean absolute units), the refiners' mean move the same way: against it in each refiner, one minute after the bar, sized by the bar (up to twice),
hedged with XLE at the slope of 252 *days* (``beta_sec``), out in the closing auction. Refiners: SIC 2911 in ranks 1-1000 less the integrated
companies (over $60bn, and those of ``OTHER``): about six names a day.
*Large sample for the same law* (truth critic): every such bar of XLE beyond 3.5 normal bars between 10:00 and 15:00 that isn't the report's,
first of the day. If those don't come back the slope argument is dead.
*Controls:* producers (SIC 1311, ranks 1-1000) on the same report bars: about zero; the Wednesdays whose report comes on Thursday are too few to
price (about 29). *Variants:* out at 12:30 at the market; hedged at the slope of the bar (1.3 x), where nothing should be left if only the hedge pays.
*Forecast:* 7 at 5.5, one bet a day, error about 7. *Dead* under 6, or if the large sample is under 2, or if producers do the same.

**Result 2012-2017** (5 variants priced): **failed**. -6.6 at t -0.6 on 108 days (to 12:30: 2.0), the large sample 3.4 at t 0.6 and a cost of 6.6, -1.9
without its six best days. The bar's slope isn't handed back; the report's second line needn't be bought. No bar.
"""

import numpy as np

from . import Spec, Variant, at, partial, ratio
from . import _cross as X
from . import _funds6 as F

#: filed under refining, but producers since their refineries were spun off or sold (COP, MRO, MUR, Hess: AHC), or majority-held (ALJ, CVI)
OTHER = ("COP", "MRO", "MUR", "AHC", "ALJ", "CVI")


def group(D, who):
    if who == "producers":
        return D.top(1000) & X.sic_in(D, 1311)
    other = np.array([str(q).split("@")[0] in OTHER for q in D.ids])
    return D.top(1000) & X.sic_in(D, 2911) & (D.pre["mcap"] < 60e9) & ~other


def drag(D, when="report", who="refiners", z=1.5, slope=1.0):
    """The group's names against a bar of XLE beyond ``z`` that their mean has followed."""
    c, g = D.etf["XLE"], group(D, who)
    on, late = F.report_days(D)
    beta = np.nan_to_num(D.pre["beta_sec"], nan=1.0) * slope
    out, done = [], np.zeros(D.D, bool)
    for t in (65,) if when == "report" else range(35, 331, 5):
        r = D.ret(t - 5, t)
        e = D.resid(r, "SPY")[:, c]
        s = ratio(e, D.vol(t - 5, t, resid=True)[:, c])
        ok = g & np.isfinite(r)
        m = ratio(np.where(ok, r, 0).sum(axis=1), ok.sum(axis=1))
        with np.errstate(invalid="ignore"):
            q = (np.abs(s) > z) & (m * s > 0) & ~done
        if when == "report":
            q &= on
        elif t == 65:
            q &= ~on
        done |= q
        d, j = np.nonzero(ok & q[:, None])
        if d.size:
            w = np.minimum(np.abs(s[d]) / z, 2.0)
            out.append(
                D.frame(
                    d, j, t, -np.sign(s[d]), weight=w, hedge=X.tag(d.size, "XLE"), beta=beta[d, j]
                )
            )
    return X.join(D, out)


C = Spec(delay=1)
VARIANTS = [
    Variant("MX-02", "main: report bar, refiners against it, to the close", drag, C),
    Variant("MX-02", "out at 12:30", drag, at(180, delay=1)),
    Variant("MX-02", "large sample: other bars of XLE over 3.5", partial(drag, when="other", z=3.5), C),
    Variant("MX-02", "control: producers at the report", partial(drag, who="producers"), C),
    Variant("MX-02", "hedged at 1.3 times the slope", partial(drag, slope=1.3), C),
]  # fmt: skip
DIFFS = [
    (
        "MX-02 main: report bar, refiners against it, to the close",
        "MX-02 control: producers at the report",
    )
]
