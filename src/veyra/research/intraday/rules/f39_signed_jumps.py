"""F39: returns made of positive intraday jumps draw attention and are given back."""

import numpy as np

from . import Spec, Variant, demean, extremes, partial, ratio
from . import _levels as L

T = 370


def _measure(D, how, n, news):
    """(D, N) mean over ``n`` sessions, today's to 15:30, of the session's: ``rsj`` signed jump variation
    (gains' squares less losses' over all), ``skew`` realised skewness, ``jumps`` the first with only
    returns beyond 4 normal ones, ``max`` the largest 5-minute return (the largest of all)."""
    c = np.concatenate([L.RD._tail(D.year, "close", 6), D.px])[-(D.D + n - 1) :]
    c = c[:, 5:].astype(np.float32)  # from 10:00: opening bounces aside
    r = np.empty((len(c), c.shape[1] - 1, D.N), np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        r[:] = c[:, 1:] / c[:, :-1] - 1
    del c
    x = np.full((len(r), D.N), np.nan)
    y = np.full((D.D, D.N), np.nan)

    def one(q):
        q = np.nan_to_num(q)
        if how == "max":
            return q.max(axis=1)
        s = (q * q).sum(axis=1)
        if how == "skew":
            return ratio((q**3).sum(axis=1) * np.sqrt(q.shape[1]), s**1.5)
        if how == "jumps":
            sd = np.sqrt(s / q.shape[1])
            q = np.where(np.abs(q) > 4 * sd[:, None], q, 0)
        return np.where(
            s > 0, ratio((np.sign(q) * q * q).sum(axis=1), np.where(s > 0, s, 1)), np.nan
        )

    dead = ~np.isfinite(r).any(axis=1)
    x = np.where(dead, np.nan, one(r))
    y = np.where(dead[n - 1 :], np.nan, one(r[n - 1 :, : 72 - 6]))  # today: to 15:30
    tot, cnt = np.zeros((D.D, D.N)), np.zeros((D.D, D.N))
    for i in range(n):
        z = y if i == 0 else x[n - 1 - i : len(x) - i]
        tot = np.fmax(tot, z) if how == "max" else tot + np.nan_to_num(z)
        cnt += np.isfinite(z)
    s = np.where(
        (cnt >= (n + 1) // 2) & np.isfinite(y), tot if how == "max" else ratio(tot, cnt), np.nan
    )
    if news is not None:
        d, j = np.nonzero(D.top(2000))
        k = L.split_news(D, d, j, T, news)
        s[d[~k], j[~k]] = np.nan
    return s


def jumpy(D, how="rsj", n=5, top=2000, lo=0, news=None):
    """At 15:40: deciles within the session, against the industry's mean: high ones sold, low bought."""
    s = demean(np.where(D.top(top, lo), _measure(D, how, n, news), np.nan), D.pre["sic2"])
    x = -extremes(s, 0.1)
    d, j = np.nonzero(x)
    return D.frame(d, j, T, x[d, j])


def C(n):
    return Spec(entry="moc", exit="close", days=n, hedge=None)


VARIANTS = [
    Variant("TS99", "main: signed jump variation of 5 sessions, held 5", jumpy, C(5),
            "returns from 10:00, so that the opening's bounces do not count"),
    Variant("TS99", "today's only, held 1", partial(jumpy, n=1), C(1)),
    Variant("TS99", "today's only, next open", partial(jumpy, n=1), Spec(entry="moc", exit="open", days=1, hedge=None)),
    Variant("TS99", "realised skewness", partial(jumpy, how="skew"), C(5)),
    Variant("TS99", "jumps over 4 deviations only", partial(jumpy, how="jumps"), C(5)),
    Variant("TS99", "largest 5-minute return", partial(jumpy, how="max"), C(5)),
    Variant("TS99", "names without news today", partial(jumpy, n=1, news=False), C(5)),
    Variant("TS99", "names with news today", partial(jumpy, n=1, news=True), C(5)),
    Variant("TS99", "ranks 1-1000", partial(jumpy, top=1000), C(5)),
]  # fmt: skip
