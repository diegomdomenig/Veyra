"""F151: high-yield ETFs and equities: which one is late?"""

import numpy as np

from . import Spec, Variant, demean, extremes, hold, partial, ratio, sides
from . import _cross as X
from ._macro import HEADLINE, TEN, fomc, release_day


def leads(D, z=3.0, y="HYG", xs=("SPY", "TLT"), side=0, back=False, follow="IWM"):
    """``y``'s 30-minute return less its slopes on ``xs`` beyond ``z``: ``follow`` the same way against SPY, once a session. ``side``:
    only weak (-1) credit. ``back``: ``y`` itself back towards what the others imply."""
    f = X.fit(D, y, xs)
    with np.errstate(invalid="ignore"):
        on = np.abs(f.s) >= z if not side else side * f.s >= z
    d, k = np.nonzero(X.spaced(on, 390))
    s = np.sign(f.e[d, k])
    if back:
        return X.etf(D, y, d, 5 * (k + 1), -s, hedge=X.tag(d.size, xs[0]), beta=f.b[d, 0])
    return X.etf(D, follow, d, 5 * (k + 1), s, hedge=X.tag(d.size, "SPY"))


def stocks_first(D, z=3.0):
    """IWM's 30-minute return less slope x SPY's beyond ``z``: HYG the same way (the reverse test)."""
    f = X.fit(D, "IWM", ("SPY",))
    with np.errstate(invalid="ignore"):
        d, k = np.nonzero(X.spaced(np.abs(f.s) >= z, 390))
    b = X.fit(D, "HYG", ("SPY",)).b
    return X.etf(
        D, "HYG", d, 5 * (k + 1), np.sign(f.e[d, k]), hedge=X.tag(d.size, "SPY"), beta=b[d, 0]
    )


def late(D, z=2.0, name="IWM"):
    """HYG's residual (on SPY and TLT) from 14:15 to 15:40 beyond ``z``: ``name`` the same way overnight."""
    f = X.fit(D, "HYG", ("SPY", "TLT"), h=17)
    s = f.s[:, 73]
    with np.errstate(invalid="ignore"):
        return X.signal(D, name, np.where(np.abs(s) >= z, s, 0), 370)


def _credit(ret, h, q):
    return ret[:, h] - ret[:, q]


def sort(D, t=370, z=2.0, by="beta", widen=False, q=0.1, reversal=False):
    """HYG less LQD since the previous close beyond ``z`` of the last 60 sessions: non-financials by slope on that series (daily, 120
    sessions; ``lever``: net debt over EBITDA instead) x the move, less what they have done against their sector:
    top against bottom tenth. ``widen``: only when high yield falls. ``reversal``: by minus their
    own move alone, same days (control)."""
    h, l_ = D.etf["HYG"], D.etf["LQD"]
    r = D.ret(None, t)
    m = r[:, h] - r[:, l_]
    s = X.zpast(m)
    with np.errstate(invalid="ignore"):
        on = (s <= -z) if widen else np.abs(s) >= z
    ok = D.top(1000) & ~X.sic_in(D, (6000, 6799))
    e = D.resid(r)
    if by == "beta":
        x = X.daily_beta(D, partial(_credit, h=h, q=l_)) * m[:, None] - e
    else:
        debt = (
            X.statement(D, "lt_debt")
            + np.nan_to_num(X.statement(D, "debt_current"))
            - X.statement(D, "cash")
        )
        ebitda = X.statement(D, "op_income_ttm") + np.nan_to_num(X.statement(D, "dna_ttm"))
        lev = np.where(ebitda > 0, ratio(debt, ebitda), np.where(debt > 0, 99.0, np.nan))
        x = demean(np.where(ok, np.clip(lev, -5, 20), np.nan), D.sector) * np.sign(m)[:, None]
    if reversal:
        x = -e
    x = extremes(np.where(ok, x, np.nan), q)
    return sides(D, x * on[:, None], t)


def digest(D, names=("HYG", "LQD"), t=90, z=1.0, down=False, agree=False):
    """At 11:00: these ETFs' return since the previous close beyond ``z``: followed. ``down``: falls only. ``agree``: SPY has moved the
    same way."""
    r = D.ret(None, t)
    s = ratio(r, D.vol(None, t))
    out = []
    for q in names:
        x = s[:, D.etf[q]]
        with np.errstate(invalid="ignore"):
            on = (x < -z) if down else np.abs(x) > z
            if agree:
                on &= r[:, D.etf["SPY"]] * x > 0
        out.append(X.signal(D, q, np.where(on, x, 0), t))
    return X.join(D, out)


def shortfall(D, y="HYG", xs=("SPY", "TLT"), least=5e-4, when="data"):
    """Five minutes after an 08:30 (from 09:30), 10:00 or 14:00 FOMC release: ``y`` has made less than its slopes x the moves of
    ``xs`` by ``least`` or more, either way: the gap closes. ``when`` ``other``: 09:35 and 10:05 on days without any (control)."""
    f = X.fit(D, y, xs, h=1)
    a, b, c = release_day(D, HEADLINE), release_day(D, TEN), fomc(D) == 270
    if when == "other":
        a = b = ~(a | b | c)
        c = np.zeros(D.D, bool)
    elif when == "fomc":
        a = b = np.zeros(D.D, bool)
    out = []
    for on, t in ((a, 5), (b, 35), (c, 275)):
        r = D.ret(t - 5, t)
        gap = sum(f.b[:, i] * r[:, D.etf[q]] for i, q in enumerate(xs)) - r[:, D.etf[y]]
        with np.errstate(invalid="ignore"):
            out.append(
                X.signal(D, y, np.where(on & (np.abs(gap) >= least), gap, 0), t, xs[0], f.b[:, 0])
            )
    return X.join(D, out)


NC = Spec(exit="close", days=1)
N = {"hedge": None}
night = Spec(entry="moc", exit="open", days=1, **N)
moc = Spec(entry="moc", exit="close", days=1, **N)
VARIANTS = [
    Variant("LL87", "main: HYG leads IWM against SPY, next close", leads, NC),
    Variant("LL87", "same close", leads, Spec()),
    Variant("LL87", "60 minutes", leads, hold(60)),
    Variant("LL87", "weak credit only, next close", partial(leads, side=-1), NC),
    Variant("LL87", "LQD against TLT leads, next close", partial(leads, y="LQD", xs=("TLT",)), NC),
    Variant("LL87", "the reverse: IWM leads HYG, 60 minutes", stocks_first, hold(60)),
    Variant("LL87", "the reverse: IWM leads HYG, next close", stocks_first, NC),
    Variant("LL87", "HYG itself comes back, 60 minutes", partial(leads, back=True), hold(60)),
    Variant("LL88", "main: IWM, close to open", late, night),
    Variant("LL88", "SPY, close to open", partial(late, name="SPY"), night),
    Variant("LL88", "IWM, to the next close", late, moc),
    Variant("LL89", "main: credit beta, at the close, next close", sort, moc),
    Variant("LL89", "12:00, next close", partial(sort, t=150), Spec(exit="close", days=1, **N)),
    Variant("LL89", "widening only", partial(sort, widen=True), moc),
    Variant("LL89", "net debt over EBITDA", partial(sort, by="lever"), moc),
    Variant(
        "LL89",
        "their own day's move reversed, same days (control)",
        partial(sort, reversal=True),
        moc,
    ),
    Variant("TS17", "main: HYG and LQD, 11:00 to the close", digest, Spec(**N)),
    Variant("TS17", "to the next open", digest, Spec(exit="open", days=1, **N)),
    Variant("TS17", "to the next close", digest, Spec(exit="close", days=1, **N)),
    Variant("TS17", "TLT, to the close (control)", partial(digest, names=("TLT",)), Spec(**N)),
    Variant(
        "TS17",
        "falls only, to the next open",
        partial(digest, down=True),
        Spec(exit="open", days=1, **N),
    ),
    Variant("TS17", "SPY moved the same way, to the close", partial(digest, agree=True), Spec(**N)),
    Variant("EV146", "main: HYG after releases, 60 minutes", shortfall, hold(60)),
    Variant("EV146", "30 minutes", shortfall, hold(30)),
    Variant("EV146", "to the close", shortfall, Spec()),
    Variant(
        "EV146", "LQD against TLT, 60 minutes", partial(shortfall, y="LQD", xs=("TLT",)), hold(60)
    ),
    Variant("EV146", "FOMC only, 60 minutes", partial(shortfall, when="fomc"), hold(60)),
    Variant(
        "EV146", "ordinary days, 60 minutes (control)", partial(shortfall, when="other"), hold(60)
    ),
]
