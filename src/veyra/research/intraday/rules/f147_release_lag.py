"""F147: a 10:00 release moves the index and rates at once; the stocks it speaks to finish later.

No ISM or existing-home-sales dates are stored: the 10:00 releases are consumer sentiment, job openings,
construction spending, new home sales and (EV143) factory orders. The first reading is at 10:05, not 10:03. Release
betas are slopes on all days, not on past releases."""

import numpy as np

from . import Spec, Variant, at, extremes, hold, partial, ratio, sides
from . import _cross as X
from ._macro import TEN, fomc, release_day


def finish(D, z=3.0, when="ten", sectors=True, etfs=False, q=0.1):
    """Five minutes after the release, if TLT or SPY has moved beyond ``z``: each stock's slopes on TLT and on its sector ETF
    (5-minute returns less beta x SPY, four lags) x their moves, less what it has done since: top against
    bottom tenth. ``when``: ``ten``, ``fomc``, or ``none`` (10:00 on days without one, control)."""
    ten = release_day(D, TEN)
    if when == "fomc":
        on, t = fomc(D) == 270, 275
    else:
        on, t = (ten if when == "ten" else ~ten), 35
    r = D.ret(t - 5, t)
    s = ratio(r, D.vol(t - 5, t))
    tlt, spy = D.etf["TLT"], D.etf["SPY"]
    with np.errstate(invalid="ignore"):
        on = on & ((np.abs(s[:, tlt]) >= z) | (np.abs(s[:, spy]) >= z))
    e = D.resid(r, "SPY")
    want = np.nansum(D.lag_betas("TLT"), axis=0) * e[:, [tlt]]
    if sectors and not etfs:
        b = np.nansum(D.lag_betas("sector"), axis=0)
        want = want + np.where(
            D.sector >= 0, b * np.take_along_axis(e, np.maximum(D.sector, 0), axis=1), 0
        )
    ok = D.top(1000)
    if etfs:
        ok = np.zeros(ok.shape, bool)
        ok[
            :,
            D.etfs(
                "XLB",
                "XLE",
                "XLF",
                "XLI",
                "XLK",
                "XLP",
                "XLU",
                "XLV",
                "XLY",
                "KRE",
                "ITB",
                "XRT",
                "SMH",
            ),
        ] = True
        q = 0.2
    gap = np.where(ok & (want != 0), want - e, np.nan)
    return sides(D, extremes(gap, q, 10) * on[:, None], t)


BUILD, SHOPS = ((1520, 1531), (2430, 2439), 2452, 5211), ((5200, 5799), (5900, 5990))
MATCH = {97: ("ITB", BUILD), 229: ("ITB", BUILD), 91: ("XRT", SHOPS), 95: ("XLI", None)}
EARLY = {27: ("ITB", BUILD), 9: ("XRT", SHOPS)}  # 08:30: housing starts, retail sales


def matched(D, z=2.5, share=1 / 3, itself=False, early=False):
    """The release's own industry ETF has moved beyond ``z`` (less beta x SPY) from 10:00 to 10:05 (``early``: an 08:30 release, from
    the previous close to 09:35): names of the industry that have made under ``share`` of slope x that follow,
    against the ETF. ``itself``: the ETF against SPY."""
    t0, t = (None, 5) if early else (30, 35)
    e = D.resid(D.ret(t0, t), "SPY")
    v = ratio(e, D.vol(t0, t, resid=True))
    out = []
    for i, (q, codes) in (EARLY if early else MATCH).items():
        c = D.etf[q]
        with np.errstate(invalid="ignore"):
            on = release_day(D, (i,)) & (np.abs(v[:, c]) >= z)
        if itself:
            out.append(X.signal(D, q, np.where(on, e[:, c], 0), t, "SPY", D.pre["beta"][:, c]))
            continue
        ok = D.top(2000) & (D.sector == c if codes is None else X.sic_in(D, *codes))
        b = X.daily_beta(D, partial(_own, c=c, spy=D.etf["SPY"]))
        want = b * e[:, [c]]
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero(
                ok & on[:, None] & (b > 0) & (e * np.sign(want) < share * np.abs(want))
            )
        out.append(D.frame(d, j, t, np.sign(want[d, j]), hedge=X.tag(d.size, q)))
    return X.join(D, out).unique(["session", "security_id"], keep="first", maintain_order=True)


def _own(ret, c, spy):
    return ret[:, c] - ret[:, spy]


N = {"hedge": None}
VARIANTS = [
    Variant("LL18", "main: 10:05 to 10:45, tenths by the gap", finish, at(75, **N)),
    Variant("LL18", "to 10:20", finish, at(50, **N)),
    Variant("LL18", "to 12:00", finish, at(150, **N)),
    Variant("LL18", "to the close", finish, Spec(**N)),
    Variant("LL18", "TLT alone", partial(finish, sectors=False), at(75, **N)),
    Variant("LL18", "sector ETFs only", partial(finish, etfs=True), at(75, **N)),
    Variant("LL18", "days without a release (control)", partial(finish, when="none"), at(75, **N)),
    Variant(
        "LL18", "FOMC statements, 14:05, 40 minutes", partial(finish, when="fomc"), hold(40, **N)
    ),
    Variant("EV143", "main: industry names behind their ETF, to 11:00", matched, at(90)),
    Variant("EV143", "to the close", matched, Spec()),
    Variant("EV143", "the ETF itself, to the close", partial(matched, itself=True), Spec()),
    Variant("EV143", "08:30 releases, 09:35 to 11:00", partial(matched, early=True), at(90)),
    Variant(
        "EV143",
        "08:30 releases, the ETF itself, to the close",
        partial(matched, early=True, itself=True),
        Spec(),
    ),
]
