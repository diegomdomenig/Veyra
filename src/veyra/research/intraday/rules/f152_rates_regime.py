"""F152: what a bond move means for styles depends on gold and on whether stocks and bonds move together.

The duration score is low earnings yield, low book-to-market and a low dividend yield within sector (sales growth is
left out). "Has not moved yet" is judged by the pair's own usual hour, not by a 250-session beta."""

import numpy as np

from . import Spec, Variant, demean, extremes, hold, partial, ratio, sides
from . import _cross as X


def _z(D, name, t, w=60):
    return ratio(D.ret(t - w, t), D.vol(t - w, t))[:, D.etf[name]]


def duration(D):
    """(D, N) +1: the longest-duration fifth of ranks 1-1,000 within sector, -1: the shortest."""
    if "_duration" not in D.__dict__:
        ok, cap, s = D.top(1000), D.pre["mcap"], 0
        for item in ("net_income_ttm", "equity", "dividends_paid_ttm"):
            v = X.statement(D, item)
            v = ratio(np.nan_to_num(v) if item.startswith("div") else v, cap)
            v = demean(np.where(ok, v, np.nan), D.sector)
            r = np.argsort(np.argsort(np.where(np.isfinite(v), v, np.inf), axis=1), axis=1).astype(
                float
            )
            s = s - np.where(np.isfinite(v), r, np.nan)
        D.__dict__["_duration"] = extremes(s, 0.2)
    return D.__dict__["_duration"]


def real_rate(D, times=range(60, 301, 60), z=1.5, gold=True, calm=1.5, pool="etf", lag=0.5):
    """Hourly 10:30-14:30: TLT and GLD both beyond ``z`` over the last hour the same way (``gold`` False: TLT alone) with SPY under ``calm``;
    QQQ against XLF (``stocks``: long against short duration) has made under ``lag`` of its usual hour that way:
    it follows, once a session."""
    out, done = [], np.zeros(D.D, bool)
    x = duration(D) if pool == "stocks" else None
    for t in times:
        a, g, m = _z(D, "TLT", t), _z(D, "GLD", t), _z(D, "SPY", t)
        with np.errstate(invalid="ignore"):
            on = (np.abs(a) >= z) & (np.abs(m) < calm) & ~done & ~D.early
            if gold:
                on &= (np.abs(g) >= z) & (a * g > 0)
        r = D.ret(t - 60, t)
        y = X.spread(x, r) if x is not None else r[:, D.etf["QQQ"]] - r[:, D.etf["XLF"]]
        with np.errstate(invalid="ignore"):
            on &= X.zpast(y) * np.sign(a) < lag
        done |= on
        s = np.where(on, np.sign(a), 0)
        out.append(X.signal(D, "QQQ", s, t, "XLF") if x is None else sides(D, x * s[:, None], t))
    return X.join(D, out)


def comove(D, w=20):
    """(D,) correlation of SPY's and TLT's 5-minute returns over the previous ``w`` sessions."""
    c = [D.etf["SPY"], D.etf["TLT"]]
    p = X.fwd(
        np.concatenate([X.RD._tail(D.year, "close", 60)[:, :, c], np.asarray(D.b.close[:, :, c])])
    )
    r = np.nan_to_num(p[:, 1:] / p[:, :-1] - 1)
    q = [np.concatenate([[0], np.cumsum(v)]) for v in
         ((r[:, :, 0] * r[:, :, 1]).sum(axis=1), (r[:, :, 0] ** 2).sum(axis=1), (r[:, :, 1] ** 2).sum(axis=1))]  # fmt: skip
    i = np.arange(60, 60 + D.D)
    xy, xx, yy = (v[i] - v[i - w] for v in q)
    return ratio(xy, np.sqrt(xx * yy))


SAFE, CYC = ("XLU", "XLRE", "XLP"), ("SMH", "XLY", "KRE")
LONG, BANKS = ("QQQ", "ITB", "XHB"), ("KRE", "KBE", "XLF")


def regime(D, w=20, z=1.5, only=0, blind=False, morning=False, t=150):
    """At 12:00, TLT beyond ``z`` since the previous close. Stocks and bonds have moved apart lately: TLT up means defensives over
    cyclicals. Together: TLT up means growth and builders over banks. ``only``: one of the two regimes (-1, 1). ``blind``:
    the first trade in the second regime (control). ``morning``: the regime from today's returns."""
    a = ratio(D.ret(None, t), D.vol(None, t))[:, D.etf["TLT"]]
    if morning:
        p = D.px[:, : t // 5][:, :, [D.etf["SPY"], D.etf["TLT"]]].astype(float)
        r = np.nan_to_num(p[:, 1:] / p[:, :-1] - 1)
        rho = ratio((r[:, :, 0] * r[:, :, 1]).sum(axis=1), np.sqrt((r**2).sum(axis=1).prod(axis=1)))
    else:
        rho = comove(D, w)
    with np.errstate(invalid="ignore"):
        s = np.where((np.abs(a) >= z) & np.isfinite(rho), np.sign(a), 0)
    apart, together = s * (rho < 0), s * (rho >= 0)
    if blind:
        return X.group(D, together, t, SAFE, CYC)
    out = []
    if only <= 0:
        out.append(X.group(D, apart, t, SAFE, CYC))
    if only >= 0:
        out.append(X.group(D, together, t, LONG, BANKS))
    return X.join(D, out)


N = Spec(hedge=None)
VARIANTS = [
    Variant(
        "LL94",
        "main: TLT and GLD, long against short duration stocks, close",
        partial(real_rate, pool="stocks"),
        N,
    ),
    Variant("LL94", "QQQ against XLF, close", real_rate, Spec()),
    Variant("LL94", "TLT alone, QQQ against XLF, close", partial(real_rate, gold=False), Spec()),
    Variant("LL94", "TLT alone, stocks, close", partial(real_rate, gold=False, pool="stocks"), N),
    Variant("LL94", "stocks, 60 minutes", partial(real_rate, pool="stocks"), hold(60, hedge=None)),
    Variant(
        "LL94",
        "stocks, next close",
        partial(real_rate, pool="stocks"),
        Spec(exit="close", days=1, hedge=None),
    ),
    Variant("LL101", "main: 20 sessions, both regimes, close", regime, N),
    Variant("LL101", "5 sessions", partial(regime, w=5), N),
    Variant("LL101", "60 sessions", partial(regime, w=60), N),
    Variant("LL101", "this morning's co-movement", partial(regime, morning=True), N),
    Variant("LL101", "moving apart only", partial(regime, only=-1), N),
    Variant("LL101", "moving together only", partial(regime, only=1), N),
    Variant(
        "LL101", "moving together, traded as if apart (control)", partial(regime, blind=True), N
    ),
]
