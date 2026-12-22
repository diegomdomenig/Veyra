"""F35: a stock's cumulated residual against its sector, or against statistical factors, reverts
within hours.

LL54's exit at a small s-score is taken within the session (then the close, or the next close for the
two-session version): the engine has one exit rule per trade. The night and the first five
minutes are one step."""

import numpy as np

from . import Spec, Variant, demean, extremes, hold, partial, ratio
from . import _levels as L

TIMES = range(60, 361, 30)


def _steps(D):
    """(D, 78, N) 5-minute returns; the first of a session is from the previous close."""
    p = D.px.astype(np.float64)
    r = np.empty_like(p)
    r[:, 1:] = ratio(p[:, 1:], p[:, :-1]) - 1
    r[:, 0] = D.ret(None, 5)
    return r


def scores(D, days=3, top=300):
    """(D, times, N) the s-score of each name (Avellaneda-Lee): the residual of its returns on the
    sector ETF's over the last ``days`` sessions, cumulated, as an AR(1); NaN with a half-life
    over a session."""
    key = f"_ss_{days}_{top}"
    if key in D.__dict__:
        return D.__dict__[key]
    r = _steps(D)
    flat = np.nan_to_num(r.reshape(-1, D.N))
    bad = np.cumsum(~np.isfinite(r).any(axis=1), axis=0)  # sessions without a trade
    out = np.full((D.D, len(TIMES), D.N), np.nan)
    n = 78 * days
    for d in range(days, D.D):
        c = np.flatnonzero(
            D.top(top)[d] & (D.sector[d] >= 0) & (bad[d] == bad[max(d - days - 1, 0)])
        )
        if D.early[d] or not c.size:
            continue
        for q, t in enumerate(TIMES):
            e = 78 * d + t // 5
            y, x = flat[e - n : e, c], flat[e - n : e, D.sector[d, c]]
            y, x = y - y.mean(axis=0), x - x.mean(axis=0)
            u = np.cumsum(y - x * ratio((x * y).sum(axis=0), (x * x).sum(axis=0)), axis=0)
            a, b = u[:-1], u[1:]
            am, bm = a.mean(axis=0), b.mean(axis=0)
            f = ratio(((a - am) * (b - bm)).sum(axis=0), ((a - am) ** 2).sum(axis=0))
            z = b - bm - f * (a - am)
            with np.errstate(invalid="ignore", divide="ignore"):
                m = (bm - f * am) / (1 - f)
                s = (u[-1] - m) / np.sqrt((z * z).mean(axis=0) / (1 - f * f))
                ok = (f > 0) & (f < 1) & (-np.log(2) / np.log(f) < 78)
            out[d, q, c] = np.where(ok, s, np.nan)
    D.__dict__[key] = out
    return out


def ou(D, enter=2.0, leave=0.5, days=3, top=300, news=False, stay=True):
    """Every half hour: against an s-score beyond ``enter``, out at the first later half hour with
    one within ``leave`` (``exit_t``); one position a name at a time."""
    s = scores(D, days, top)
    out, busy = [], np.zeros((D.D, D.N))
    for q, t in enumerate(TIMES):
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero((np.abs(s[:, q]) >= enter) & (busy <= t))
        k = L.split_news(D, d, j, t, news)
        d, j = d[k], j[k]
        x = np.sign(s[d, q, j])
        e = np.full(d.size, 390)
        for i in range(len(TIMES) - 1, q, -1):
            with np.errstate(invalid="ignore"):
                e = np.where(x * s[d, i, j] <= leave, TIMES[i], e)
        busy[d, j] = e if stay else 999
        out.append(D.frame(d, j, t, -x, **({"exit_t": e} if stay else {})))
    return L.concat(D, out)


def _loadings(D, w, m=30):
    """Per session: the liquid names, their 5-minute volatilities and the first ``m`` principal
    components of the last ``w`` sessions' 5-minute returns."""
    key = f"_pca_{w}"
    if key not in D.__dict__:
        c = D.back("close", w)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.clip(c[:, 1:] / c[:, :-1] - 1, -0.05, 0.05)
        del c
        out = []
        for d in range(D.D):
            j = np.flatnonzero(D.top(1000)[d])
            y = r[d : d + w][:, :, j]
            y = y[np.isfinite(y).mean(axis=(1, 2)) > 0.5]  # early closes have half a day
            y = y.reshape(-1, j.size)
            ok = np.isfinite(y).mean(axis=0) > 0.8
            j, y = j[ok], np.nan_to_num(y[:, ok])
            sd = y.std(axis=0) + 1e-9
            z = ((y - y.mean(axis=0)) / sd).astype(np.float32)
            lam, u = np.linalg.eigh(z @ z.T)
            v = (z.T @ u[:, -m:]) / np.sqrt(np.maximum(lam[-m:], 1e-6))
            out.append((j, sd, v[:, ::-1]))
        D.__dict__[key] = out
    return D.__dict__[key]


def pca(D, factors=15, w=10, back=None, times=(90, 210, 300), q=0.1, sector=False):
    """At 11:00, 13:00 and 14:30: deciles of the residual to ``factors`` components, since the open or
    over the last ``back`` minutes, over its normal size, without news: faded to the next time or
    the close. ``sector``: the residual to the sector ETF instead (control)."""
    r = _steps(D)
    r[:, 0] = np.nan_to_num(ratio(D.px[:, 0].astype(np.float64), D.opening("open", 5)) - 1)
    out = []
    for i, t in enumerate(times):
        a = 0 if back is None else (t - back) // 5
        s = np.full((D.D, D.N), np.nan)
        if sector:
            s = ratio(D.resid(D.ret(5 * a, t)), D.vol(5 * a, t, resid=True))
            s = np.where(D.top(1000), s, np.nan)
        else:
            for d, (j, sd, v) in enumerate(_loadings(D, w)):
                if D.early[d]:
                    continue
                z = np.nan_to_num(r[d, a : t // 5][:, j] / sd)
                e = z - (z @ v[:, :factors]) @ v[:, :factors].T
                s[d, j] = e.sum(axis=0)
        s = demean(s, np.zeros(s.shape, np.int64))
        d, j = np.nonzero(np.isfinite(s))
        k = ~L.quiet(D, d, j, t)
        s[d[k], j[k]] = np.nan
        x = -extremes(s, q)
        d, j = np.nonzero(x)
        e = times[i + 1] if i + 1 < len(times) else 390
        out.append(D.frame(d, j, t, x[d, j], exit_t=np.full(d.size, e)))
    return L.concat(D, out)


SEC = Spec(exit="minute", at=390, width=2)
BOOK = Spec(exit="minute", at=390, width=2, hedge=None)


def own(D, fn):
    """The rule's trades hedged with each name's sector ETF at its beta."""
    x = fn(D)
    if not x.height:
        return x
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    b = np.where(np.isfinite(D.pre["beta_sec"][d, j]), D.pre["beta_sec"][d, j], 1.0)
    return x.with_columns(L.pl.Series("hedge", D.sector_names(d, j)), L.pl.Series("beta", b))


VARIANTS = [
    Variant("LL54", "main: s-score 2, 3 sessions, out at 0.5 or the close", partial(own, fn=ou), SEC),
    Variant("LL54", "1 session", partial(own, fn=partial(ou, days=1)), SEC),
    Variant("LL54", "10 sessions", partial(own, fn=partial(ou, days=10)), SEC),
    Variant("LL54", "s-score 1.5", partial(own, fn=partial(ou, enter=1.5)), SEC),
    Variant("LL54", "s-score 2.5", partial(own, fn=partial(ou, enter=2.5)), SEC),
    Variant("LL54", "first signal, held to the next close", partial(own, fn=partial(ou, stay=False)),
            Spec(exit="close", days=1, width=2)),
    Variant("LL54", "with news too", partial(own, fn=partial(ou, news=None)), SEC),
    Variant("LL55", "main: 15 components, since the open", pca, BOOK),
    Variant("LL55", "15 components, last 60 minutes", partial(pca, back=60), BOOK),
    Variant("LL55", "5 components, last 60 minutes", partial(pca, back=60, factors=5), BOOK),
    Variant("LL55", "30 components, last 60 minutes", partial(pca, back=60, factors=30), BOOK),
    Variant("LL55", "sector residual, last 60 minutes (control)", partial(pca, back=60, sector=True), BOOK),
    Variant("LL55", "15 components, last 60 minutes, held 60", partial(pca, back=60), hold(60, hedge=None, width=2)),
]  # fmt: skip
