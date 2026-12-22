"""F30: a price far from the day's VWAP without news returns to it; a stock that never comes back to
its VWAP goes on (TS48).

LL63 and FL82 measure the distance against the industry (SIC3) or the sector ETF's members; TS47 in
volume-weighted deviations around the VWAP."""

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import MAD, Spec, Variant, at, demean, extremes, partial, ratio
from . import _levels as L


def _gaps(D, t, anchor, w):
    """(w + D, N) last price before ``t`` over the day's VWAP (or first price) less 1."""
    k = t // 5
    p = D.back("close", w)[:, k - 1].astype(np.float64)
    if anchor == "open":
        a = D.back("open", w)[:, 0].astype(np.float64)
    else:
        q, v = D.back("vwap", w)[:, :k], D.back("volume", w)[:, :k]
        a = ratio(np.nansum(q * v, axis=1, dtype=np.float64),
                  np.sum(v, axis=1, where=np.isfinite(q), dtype=np.float64))  # fmt: skip
    return ratio(p, a) - 1


def peers(
    D, t=300, anchor="vwap", news=False, unit="own", by="sic3", vol=(0.0, np.inf), side=-1, q=0.1
):
    """Deciles of the gap to VWAP relative to the industry, over the name's own past deviation of it
    (``own``), its normal volatility (``vol``) or as it is (``raw``): the far ones sold."""
    w = 60
    ok = D.top(1000)
    group = D.pre["sic"] // 10 if by == "sic3" else D.sector
    g = _gaps(D, t, anchor, w if unit == "own" else 1)
    if unit == "own":
        # past sessions are compared with the same group: today's codes, known today
        G = np.concatenate([np.repeat(group[:1], w, axis=0), group])
        e = demean(g, G, least=4)
        s = ratio(e[w:], RD._past_moments(e, w)[1][w:])
    else:
        s = demean(np.where(ok, g[1:], np.nan), group, least=4)
        if unit == "vol":
            s = ratio(s, D.vol(0, t, resid=True))
    v = D.rvol(0, t)
    d, j = np.nonzero(ok)
    keep = np.zeros(ok.shape, bool)
    keep[d, j] = L.split_news(D, d, j, t, news)
    with np.errstate(invalid="ignore"):
        x = extremes(np.where(keep & (v >= vol[0]) & (v < vol[1]), s, np.nan), q) * side
    d, j = np.nonzero(x)
    return D.frame(d, j, t, x[d, j])


def stretched(D, band=2.5, far=4.0, flat=False, stop=True, etf=False):
    """11:00-14:30, the first time the price is ``band`` volume-weighted deviations from the VWAP,
    volume under 1.5x and no news: towards it, target the VWAP, stop at ``far``. ``flat``: the VWAP moved
    under a quarter of a deviation in the last hour."""
    ok = np.isin(np.arange(D.N), D.etfs())[None] & ~D.early[:, None] if etf else D.top(300)
    seen, out, s2, cv, old = np.zeros((D.D, D.N), bool), [], 0.0, 0.0, []
    for b in L.walk(D, 0, 59):
        on = np.isfinite(b.p) & (b.v > 0)
        s2, cv = s2 + np.where(on, b.v * np.where(on, b.p, 0) ** 2, 0), cv + np.where(on, b.v, 0)
        old = [*old[-12:], b.vwap]
        if b.t < 90:
            continue
        with np.errstate(invalid="ignore"):
            sd = np.sqrt(np.maximum(ratio(s2, cv) - b.vwap**2, 0))
            z = ratio(b.c - b.vwap, sd)
            x = ok & ~seen & (np.abs(z) > band) & (np.abs(z) < far) & (b.rv0 < 1.5)
            if flat:
                x &= np.abs(b.vwap - old[-13]) < 0.25 * sd
        d, j = np.nonzero(x)
        q = L.quiet(D, d, j, b.t)
        d, j = d[q], j[q]
        seen[d, j] = True
        s = np.sign(z[d, j])
        c = {"target": b.vwap[d, j]}
        if stop:
            c["stop"] = (b.vwap + np.sign(z) * far * sd)[d, j]
        out.append(D.frame(d, j, b.t, -s, **c))
    return L.concat(D, out)


def one_sided(D, t=120, touches=0, stay=True, etf=False):
    """At ``t``: every 5-minute close since 09:45 (but ``touches``) on one side of the VWAP, the VWAP moving
    that way for 30 minutes, volume over 1.2x and a move from the open beyond one unit: with it,
    until a 5-minute close crosses the VWAP (``stay``)."""
    ok = np.isin(np.arange(D.N), D.etfs())[None] & ~D.early[:, None] if etf else D.top(1000)
    up, dn, n, vw = 0, 0, 0, {}
    for b in L.walk(D, 0, t // 5 - 1):
        vw[b.k] = b.vwap
        if 3 <= b.k < t // 5:
            up, dn, n = up + (b.c > b.vwap), dn + (b.c < b.vwap), n + 1
    k = t // 5 - 1
    z = ratio(D.ret(0, t), MAD * D.vol(0, t))
    with np.errstate(invalid="ignore"):
        s = np.where(up >= n - touches, 1, np.where(dn >= n - touches, -1, 0))
        x = s * ok * (s * (vw[k] - vw[k - 6]) > 0) * (D.rvol(0, t) > 1.2) * (s * z > 1)
    d, j = np.nonzero(x)
    if not stay:
        return D.frame(d, j, t, x[d, j])
    out = np.full(d.size, 390)
    for b in L.walk(D, k + 1, 76):
        with np.errstate(invalid="ignore"):
            out = np.where((out == 390) & ((b.c - b.vwap)[d, j] * x[d, j] < 0), b.t, out)
    return D.frame(d, j, t, x[d, j], exit_t=out)


fl = partial(peers, t=270, by="sector", unit="raw", vol=(0.7, 1.5))
CROSS = Spec(exit="minute", at=390)
VARIANTS = [
    Variant("LL63", "main: 14:30, against peers, to the close", peers, Spec()),
    Variant("LL63", "13:00", partial(peers, t=210), Spec()),
    Variant("LL63", "15:30", partial(peers, t=360), Spec()),
    Variant("LL63", "distance from the open instead", partial(peers, anchor="open"), Spec()),
    Variant("LL63", "with news, faded (control)", partial(peers, news=True), Spec()),
    Variant("LL63", "next open", peers, Spec(exit="open", days=1)),
    Variant("FL82", "main: 14:00, normal volume, to the close", fl, Spec()),
    Variant("FL82", "volume under 0.7x", partial(fl, vol=(0.0, 0.7)), Spec()),
    Variant("FL82", "volume over 1.5x, faded", partial(fl, vol=(1.5, np.inf)), Spec()),
    Variant("FL82", "over its volatility", partial(fl, unit="vol"), Spec()),
    Variant("FL82", "15:00", partial(fl, t=330), Spec()),
    Variant("FL82", "with news, faded (control)", partial(fl, news=True), Spec()),
    Variant("TS47", "main: 2.5 deviations, ranks 1-300, to the VWAP or 15:30", stretched, at(360)),
    Variant("TS47", "2 deviations", partial(stretched, band=2.0), at(360)),
    Variant("TS47", "3 deviations", partial(stretched, band=3.0), at(360)),
    Variant("TS47", "flat VWAP", partial(stretched, flat=True), at(360)),
    Variant("TS47", "no stop", partial(stretched, stop=False), at(360)),
    Variant("TS47", "ETFs", partial(stretched, etf=True), at(360, hedge=None)),
    Variant("TS48", "main: 11:30, out on a close across the VWAP", one_sided, CROSS),
    Variant("TS48", "no exit rule, to the close", partial(one_sided, stay=False), Spec()),
    Variant("TS48", "11:00", partial(one_sided, t=90), CROSS),
    Variant("TS48", "12:30", partial(one_sided, t=180), CROSS),
    Variant("TS48", "one touch allowed", partial(one_sided, touches=1), CROSS),
    Variant("TS48", "ETFs", partial(one_sided, etf=True), Spec(exit="minute", at=390, hedge=None)),
]  # fmt: skip
