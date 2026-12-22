"""F140: when insiders of many companies of an industry buy in the same week the news is about the industry,
and the companies whose insiders did not buy share it."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_events_more as RM

from . import Spec, Variant, partial, sides
from . import _events as E
from . import _more as M

T = 360
ETF = {60: "KRE", 28: "XBI", 13: "XOP", 36: "SMH", 15: "ITB"}


def bought(D, w=5):
    """(2 years + D, N) names with an insider purchase filed in the last ``w`` sessions up to 15:30; the
    years before from the file (all of it past)."""
    if "_bought" not in D.__dict__:
        cal = M.r3.calendar()["date"].to_numpy().astype("datetime64[D]")
        s0 = int(np.searchsorted(cal, D.dates[0]))
        n = min(504, s0)
        if "buy" not in M._TABLES:
            M._TABLES["buy"] = (
                pl.scan_parquet(RM.OUT)
                .filter(pl.col("kind") == "+buy")
                .select("security_id", "session", "t")
                .collect()
            )
        old = M._TABLES["buy"].filter(
            pl.col("session").is_between(cal[s0 - n].astype(object), cal[s0 - 1].astype(object))
        )
        old = old.join(
            pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
        )
        x = np.zeros((n + D.D, D.N), bool)

        def put(d, j, t):  # after 15:30 it counts for the next session
            d = d + (t > T)
            k = d < len(x)
            x[d[k], j[k]] = True

        put(
            np.searchsorted(cal, old["session"].to_numpy().astype("datetime64[D]")) - s0 + n,
            *E.cols(old, "j", "t"),
        )
        d, j, t = E.cols(M.ev(D, "+buy"), "d", "j", "t")
        put(d + n, j, t)
        c = np.concatenate([np.zeros((1, D.N)), np.cumsum(x, axis=0)])
        i = np.arange(len(x)) + 1
        D.__dict__["_bought"] = c[i] - c[np.maximum(i - w, 0)] > 0, n
    return D.__dict__["_bought"]


def _high(y, n, q=0.95):
    """Sessions of the year on which ``y`` is above the ``q`` quantile of the 504 sessions before and was not on
    the 5 before that."""
    up = np.zeros(len(y), bool)
    for d in range(n, len(y)):
        h = y[max(d - 504, 0) : d]
        up[d] = h.size >= 250 and y[d] > np.quantile(h, q) and y[d] > 0
    first = up.copy()
    for k in range(1, 6):
        first[k:] &= ~up[:-k]
    return first[n:]


def cluster(D, etf=False, least=15):
    """At 15:30, industries (2-digit code, ``least`` members) whose share of companies with an insider purchase
    in five sessions passes the 95th percentile of its last two years: their members without one, or
    the industry's ETF (``etf``)."""
    x, n = bought(D)
    top, sic = D.top(2000), D.pre["sic2"]
    out, w = np.zeros((D.D, D.N)), np.ones((D.D, D.N))
    for s in np.unique(sic[sic > 0]):
        m = (sic == s) & top
        if m.sum(axis=1).max() < least:
            continue
        cols = m[0] if m[0].any() else m.any(axis=0)
        up = _high(x[:, cols].mean(axis=1), n) & (m.sum(axis=1) >= least)
        for d in np.flatnonzero(up):
            if etf:
                c = D.sector[d, m[d]]
                c = (
                    D.etf[ETF[s]]
                    if ETF.get(int(s)) in D.etf
                    else (np.bincount(c[c >= 0]).argmax() if (c >= 0).any() else -1)
                )
                if c >= 0:
                    out[d, c] = 1
            else:
                rest = m[d] & ~x[n + d]
                out[d, rest], w[d, rest] = 1, 1 / rest.sum()
    d, j = np.nonzero(out)
    return D.frame(d, j, 360, out[d, j], weight=w[d, j])


def market(D, names=("SPY", "IWM")):
    x, n = bought(D)
    up = _high(x[:, D.top(2000)[0]].mean(axis=1), n)
    out = np.zeros((D.D, D.N))
    out[np.ix_(up, D.etfs(*names))] = 1
    return sides(D, out, 360)


def moc(n, **kw):
    return Spec(entry="moc", exit="close", days=n, **kw)


VARIANTS = [
    Variant("EV120", "main: members without purchases, 10 sessions", cluster, moc(10)),
    Variant("EV120", "5 sessions", cluster, moc(5)),
    Variant("EV120", "20 sessions", cluster, moc(20)),
    Variant("EV120", "the industry's ETF, 10 sessions", partial(cluster, etf=True), moc(10)),
    Variant("EV120", "the industry's ETF, 20 sessions", partial(cluster, etf=True), moc(20)),
    Variant("EV120", "the whole market: SPY and IWM, 10 sessions", market, moc(10, hedge=None)),
]  # fmt: skip
