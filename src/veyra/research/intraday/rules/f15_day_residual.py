"""F15: the day's residual, traded in the closing auction: reversal without news, continuation
with it. One decision time for every name, 15:40 (before each exchange's cut-off)."""

import numpy as np

from . import MAD, Spec, Variant, demean, extremes, partial

T = 370


def _liquid(D, lo, hi):
    return D.pre["member"] & (D.pre["rank"] >= lo) & (D.pre["rank"] < hi)


def _news(D, t):
    d, j = np.nonzero(D.pre["member"])
    out = np.zeros((D.D, D.N), bool)
    out[d, j] = D.news_count(d, j, None, t) > 0
    return out


def book(D, news, start=None, t=T, lo=0, hi=2000, by="industry", q=0.1):
    """Deciles of the return from ``start`` (None: previous close) to ``t`` relative to the
    industry (or beta x sector), over the name's volatility. Without news losers are bought and
    winners sold; with news the opposite."""
    r = D.ret(start, t)
    ok = _liquid(D, lo, hi) & (_news(D, t) == news)
    if by == "industry":
        e = demean(np.where(_liquid(D, 0, 2000), r, np.nan), D.pre["sic2"])
    else:
        e = D.resid(r)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.where(ok, e / D.pre["sigma"], np.nan)
    x = extremes(s, q) * (1 if news else -1)
    d, j = np.nonzero(x)
    return D.frame(d, j, t, x[d, j], z=s[d, j])


def shock(D, news, z=2.5 * MAD, top=1000):
    """One name at a time: residual return open to ``T`` beyond ``z`` normal volatilities, faded."""
    e = D.resid(D.ret(0, T), "SPY")
    with np.errstate(invalid="ignore", divide="ignore"):
        s = e / D.vol(0, T, resid=True)
        ok = (np.abs(s) > z) & _liquid(D, 0, top)
    ok &= _news(D, T) == news
    d, j = np.nonzero(ok)
    return D.frame(d, j, T, -np.sign(s[d, j]), z=s[d, j])


def strong_close(D, side=1):
    """A wide-range day on twice the volume that ends within 5% of its range from the high (or
    low, ``side`` -1): expected to go on overnight."""
    b, k = D.b, T // 5
    hi, lo = np.nanmax(b.high[:, :k], axis=1), np.nanmin(b.low[:, :k], axis=1)
    p, r = D.price(T), D.ret(None, T)
    with np.errstate(invalid="ignore", divide="ignore"):
        loc = (p - lo) / (hi - lo)
        ok = (loc > 0.95) & (r > 2 * D.pre["sigma"]) if side > 0 else (loc < 0.05) & (
            r < -2 * D.pre["sigma"])  # fmt: skip
        ok &= (D.rvol(0, T) > 2) & _liquid(D, 0, 2000)
    d, j = np.nonzero(ok)
    return D.frame(d, j, T, np.full(d.size, side))


O = Spec(entry="moc", exit="open", days=1)  # noqa: E741
C = Spec(entry="moc", exit="close", days=1)
M10 = Spec(entry="moc", exit="minute", at=30, days=1)
quiet, loud = partial(book, news=False), partial(book, news=True)
ev0 = partial(book, news=False, t=360, hi=1000, by="sector")
ev1 = partial(book, news=True, t=360, hi=1000, by="sector")

VARIANTS = [
    Variant("LL59", "main: no news, next close", quiet, C),
    Variant("LL59", "no news, next open", quiet, O),
    Variant("LL59", "news, next close", loud, C),
    Variant("LL59", "news, next open", loud, O),
    Variant("LL59", "no news, last 2 hours, next close", partial(book, news=False, start=250), C),
    Variant("LL59", "no news, last 2 hours, next open", partial(book, news=False, start=250), O),
    Variant("LL59", "no news, 1-1000, next open", partial(book, news=False, hi=1000), O),
    Variant("LL59", "no news, 1001-2000, next open", partial(book, news=False, lo=1000), O),
    Variant("TS90", "main: 2.5 units no news, next open", partial(shock, news=False), O),
    Variant("TS90", "next 10:00", partial(shock, news=False), M10),
    Variant("TS90", "next close", partial(shock, news=False), C),
    Variant("TS90", "news control, next open", partial(shock, news=True), O,
            "faded like the main rule: a loss means the news move goes on"),
    Variant("EV8", "main: 15:30 no news, next open", ev0, O),
    Variant("EV8", "15:30 news, next open", ev1, O),
    Variant("EV8", "15:30 no news, next close", ev0, C),
    Variant("EV8", "15:30 news, next close", ev1, C),
    Variant("EV8", "15:30 no news since the open, next open",
            partial(book, news=False, t=360, hi=1000, by="sector", start=0), O),
    Variant("TS91", "close at the high on volume, next open", strong_close, O),
    Variant("TS91", "close at the low on volume, next open", partial(strong_close, side=-1), O),
]  # fmt: skip
