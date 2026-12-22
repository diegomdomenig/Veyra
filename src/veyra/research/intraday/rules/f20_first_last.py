"""F20: the first half hour (from the previous close) predicts the last."""

import numpy as np

from . import MAD, Spec, Variant, demean, extremes, partial

T = 360  # 15:30
INDEX = ("SPY", "QQQ", "IWM", "DIA", "MDY")


def etf(D, names=None, signal="first", z=0.0, agree=False):
    """ETFs at 15:30, in the direction of the return from the previous close to 10:00 (``first``)
    or to 15:30 (``day``), when it is beyond ``z`` median moves, sized by it up to 2; ``agree``: and the
    15:00-15:30 return has its sign."""
    t1 = 30 if signal == "first" else T
    r = D.ret(None, t1)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = r / (MAD * D.vol(None, t1))
        ok = (np.abs(s) > z) & (r != 0)
        if agree:
            ok &= np.sign(D.ret(330, T)) == np.sign(r)
    use = np.zeros(D.N, bool)
    use[[j for k, j in D.etf.items() if names is None or k in names]] = True
    d, j = np.nonzero(ok & use)
    return D.frame(d, j, T, np.sign(r[d, j]), z=s[d, j], weight=np.minimum(np.abs(s[d, j]), 2.0))


def stocks(D, rule="decile", start=None, news=None, held=None):
    """Stocks 1-1000 at 15:30: deciles of the first half hour's return less the industry's, or
    (``rule`` a number) the residual to SPY beyond that many volatilities. ``held``: the
    10:00-15:30 residual has the same sign (True) or is small (False)."""
    ok = D.pre["member"] & (D.pre["rank"] >= 0) & (D.pre["rank"] < 1000)
    r = D.ret(start, 30)
    if rule == "decile":
        x = extremes(np.where(ok, demean(np.where(ok, r, np.nan), D.pre["sic2"]), np.nan))
    else:
        e = D.resid(r, "SPY")
        with np.errstate(invalid="ignore", divide="ignore"):
            x = np.where(ok & (np.abs(e / D.vol(start, 30, resid=True)) > rule), np.sign(e), 0)
            if held is not None:
                q = D.resid(D.ret(30, T), "SPY") / D.vol(30, T, resid=True) * np.sign(e)
                x = np.where(q > 0.5 if held else np.abs(q) < 0.5, x, 0)
    d, j = np.nonzero(x)
    if news is not None:
        has = D.news_count(d, j, None, 30) > 0
        d, j = d[has == news], j[has == news]
    return D.frame(d, j, T, x[d, j])


own = Spec(hedge=None)
idx = partial(etf, names=INDEX)
VARIANTS = [
    Variant("FL4", "main: 33 ETFs, first half hour", etf, own),
    Variant("FL4", "33 ETFs, day to 15:30", partial(etf, signal="day"), own),
    Variant("FL4", "33 ETFs, over 1 unit", partial(etf, z=1.0), own),
    Variant("FL4", "33 ETFs, first and last-but-one agree", partial(etf, agree=True), own),
    Variant("TS1", "main: 5 index ETFs, over 0.25 units", partial(etf, names=INDEX, z=0.25), own),
    Variant("TS1", "index ETFs, agree", partial(etf, names=INDEX, z=0.25, agree=True), own),
    Variant("TS1", "index ETFs, over 1 unit", partial(etf, names=INDEX, z=1.0), own),
    Variant("TS1", "index ETFs, day to 15:30", partial(etf, names=INDEX, z=0.25, signal="day"), own),
    Variant("TS1", "SPY alone", partial(etf, names=("SPY",), z=0.25), own),
    Variant("LL60", "main: stock deciles within industry", stocks, Spec()),
    Variant("LL60", "from the open", partial(stocks, start=0), Spec()),
    Variant("TS41", "main: 1.5 units", partial(stocks, rule=1.5 * MAD), Spec()),
    Variant("TS41", "news days", partial(stocks, rule=1.5 * MAD, news=True), Spec()),
    Variant("TS41", "no-news days", partial(stocks, rule=1.5 * MAD, news=False), Spec()),
    Variant("TS41", "the move held", partial(stocks, rule=1.5 * MAD, held=True), Spec()),
    Variant("TS41", "not extended", partial(stocks, rule=1.5 * MAD, held=False), Spec()),
]  # fmt: skip
