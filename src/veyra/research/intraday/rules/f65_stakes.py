"""F65: a listed company and the listed company it owns a fifth or more of.

Pairs: 13D / 13G filers that are themselves in the universe with a last reported stake of at least 20%
(for at most three years), and the closest pairs of different companies by daily returns (correlation
over 0.9 in 60 sessions, at most 100 pairs). The hedge ratio is a regression, not the stake's value."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, ratio
from . import _cross as X
from .f63_stat_pairs import capped, same_company


@lru_cache(maxsize=1)
def owners() -> pl.DataFrame:
    """held, owner, from, to: when a stake of 20% or more was the last one known."""
    s = (
        pl.scan_parquet(X.SEC / "stakes_filings.parquet").filter(pl.col("known") < X.END)
        .select("security_id", "filer_cik", "percent", "below5", "known").collect()
        .join(X.ciks().rename({"security_id": "owner"}), left_on="filer_cik", right_on="cik")
        .filter(pl.col("known").is_between("first", "last") & (pl.col("owner") != pl.col("security_id")))
        .sort("security_id", "owner", "known").unique(["security_id", "owner", "known"], keep="last", maintain_order=True)
    )  # fmt: skip
    nxt = pl.col("known").shift(-1).over("security_id", "owner")
    s = s.with_columns(
        to=pl.min_horizontal(nxt.fill_null(X.END), pl.col("known") + pl.duration(days=1100))
    )
    return s.filter(pl.col("percent") >= 20).select("security_id", "owner", "known", "to")


def tied(D, source="stake"):
    """Lists of (session range, held or smaller name, the other)."""
    pos, twin, out = {s: i for i, s in enumerate(D.ids)}, same_company(), []
    ok, adv = D.top(2000), np.nan_to_num(D.pre["adv"])
    for d0 in range(0, D.D, 21):
        ds = np.arange(d0, min(d0 + 21, D.D))
        if source == "stake":
            day = D.dates[d0].astype("datetime64[D]").astype(object)
            o = owners().filter((pl.col("known") < day) & (pl.col("to") >= day))
            best = {}
            for a, b in o.select("security_id", "owner").iter_rows():
                if (
                    a in pos
                    and b in pos
                    and (a, b) not in twin
                    and ok[d0, pos[a]]
                    and ok[d0, pos[b]]
                ):
                    k = pos[a]
                    if k not in best or adv[d0, pos[b]] > adv[d0, best[k]]:
                        best[k] = pos[b]
            a, b = np.array(list(best), np.int64), np.array(list(best.values()), np.int64)
        else:
            H = X.RD._history(D.year)
            s = int(np.searchsorted(H["dates"], D.dates[d0]))
            r = H["ret"][max(s - 60, 0) : s].astype(np.float64)
            c = np.flatnonzero(ok[d0] & (np.isfinite(r).sum(axis=0) >= 55))
            with np.errstate(invalid="ignore", divide="ignore"):
                Q = np.corrcoef(np.nan_to_num(r[:, c]), rowvar=False)
            i, j = np.nonzero(np.triu(np.nan_to_num(Q), 1) > 0.9)
            k = np.array(
                [(D.ids[c[u]], D.ids[c[v]]) not in twin for u, v in zip(i, j, strict=True)], bool
            )
            i, j = i[k], j[k]
            if not i.size:
                continue
            k = capped(i, j, Q[i, j], 2)
            k = k[np.argsort(-Q[i[k], j[k]], kind="stable")[:100]]
            a, b = c[i[k]], c[j[k]]
        if a.size:
            thin = adv[d0, a] <= adv[d0, b]
            out.append((ds, np.where(thin, a, b), np.where(thin, b, a)))
    return out


def slope(D, d, j, i, w=60):
    y, x = D.history(d, j, w, "ret"), D.history(d, i, w, "ret")
    ok = np.isfinite(x) & np.isfinite(y)
    b = ratio(np.where(ok, x * y, 0).sum(axis=1), np.where(ok, x * x, 0).sum(axis=1))
    return np.where((ok.sum(axis=1) >= w // 2) & (b > 0.1) & (b < 5), b, np.nan)


def stub(D, source="stake", w=5, z=2.5, news=False, side=-1, back=False):
    """The less liquid name's log price less slope x the other's (total returns), beyond ``z`` deviations of
    the previous ``w`` sessions' 5-minute values: both legs back together, once a session. ``news``: with
    news on either instead. ``back``: with an exit once within 0.5 deviations, same session."""
    H = X.RD._history(D.year)
    cum = np.log1p(np.clip(np.nan_to_num(H["ret"].astype(np.float64)), -0.9, None))
    cum = np.vstack([np.zeros(cum.shape[1]), np.cumsum(cum, axis=0)])
    s = np.searchsorted(H["dates"], D.dates)
    parts = []
    for ds, a, b in tied(D, source):
        lo = max(ds[0] - w, 0)
        rows = np.arange(lo, ds[-1] + 1)

        def level(c, rows=rows):
            p = D.px[rows][:, :, c].astype(np.float64)
            dps = D.pre["dps"][rows][:, c]
            g = np.log(ratio(p + dps[:, None], (D.pre["pc"][rows][:, c] + dps)[:, None]))
            return g + cum[s[rows]][:, c][:, None]

        la, lb = level(a), level(b)
        for q in range(a.size):
            beta = slope(D, ds, np.full(ds.size, a[q]), np.full(ds.size, b[q]))
            for n, d in enumerate(ds):
                if d - w < 0 or D.early[d] or not np.isfinite(beta[n]):
                    continue
                i = d - lo
                e = la[i - w : i + 1, :, q] - beta[n] * lb[i - w : i + 1, :, q]
                past = e[:-1][np.isfinite(e[:-1])]
                if past.size < 40 * w:
                    continue
                m, sd = past.mean(), max(past.std(), 5e-4)
                v = (e[-1] - m) / sd
                with np.errstate(invalid="ignore"):
                    k = np.flatnonzero(np.abs(v[5:69]) >= z) + 5
                if not k.size:
                    continue
                k = k[0]
                t = 5 * (k + 1)
                has = (D.news_count([d, d], [a[q], b[q]], None, t) > 0).any()
                if has != news:
                    continue
                g = side * np.sign(v[k])
                with np.errstate(invalid="ignore"):
                    h = np.flatnonzero((np.sign(v[k]) * v <= 0.5) & (np.arange(78) > k))
                x = 5.0 * (h[0] + 1) if h.size and back else 390.0
                parts += [(d, a[q], t, g, 1.0, x), (d, b[q], t, -g, beta[n], x)]
    if not parts:
        return X.none(D)
    d, j, t, g, wt, x = np.array(parts, float).T
    c = {"exit_t": x} if back else {}
    return D.frame(d.astype(int), j.astype(int), t.astype(int), g, weight=wt, **c)


def lag(D, source="stake", z=3.0, share=0.5):
    """The liquid name moves beyond ``z`` in 15 minutes (less beta x SPY); the other has made less than
    ``share`` of slope x that: it follows, the liquid one against it."""
    parts = []
    for ds, a, b in tied(D, source):
        beta = np.stack(
            [
                slope(D, ds, np.full(ds.size, u), np.full(ds.size, v))
                for u, v in zip(a, b, strict=True)
            ],
            axis=1,
        )
        free = np.zeros(beta.shape, np.int64)
        for t in range(30, 331, 5):
            r = D.resid(D.ret(t - 15, t), "SPY")[ds]
            v = D.vol(t - 15, t, resid=True)[ds]
            want = beta * r[:, b]
            with np.errstate(invalid="ignore"):
                on = (np.abs(r[:, b]) >= z * v[:, b]) & (
                    r[:, a] * np.sign(want) < share * np.abs(want)
                )
            on &= free <= t
            free[on] = t + 60
            i, n = np.nonzero(on)
            g = np.sign(want[i, n])
            parts.append(D.frame(np.r_[ds[i], ds[i]], np.r_[a[n], b[n]], t, np.r_[g, -g],
                                 weight=np.r_[np.ones(i.size), beta[i, n]]))  # fmt: skip
    return X.join(D, parts)


N = {"hedge": None}
two = Spec(exit="close", days=2, **N)
VARIANTS = [
    Variant("LL46", "main: stakes, 5-session spread beyond 2.5, 2 sessions", stub, two, "each leg counts as a trade"),
    Variant("LL46", "stakes, back within 0.5 or the close", partial(stub, back=True), Spec(exit="minute", at=390, **N)),
    Variant("LL46", "stakes, 20-session spread", partial(stub, w=20), two),
    Variant("LL46", "stakes, with news, followed", partial(stub, news=True, side=1), two),
    Variant("LL46", "stakes, liquid one moved, the other follows, 60 minutes", lag, hold(60, **N)),
    Variant("LL46", "correlated over 0.9, 2 sessions", partial(stub, source="corr"), two),
    Variant("LL46", "correlated over 0.9, back within 0.5 or the close", partial(stub, source="corr", back=True), Spec(exit="minute", at=390, **N)),
    Variant("LL46", "correlated over 0.9, liquid one moved, 60 minutes", partial(lag, source="corr"), hold(60, **N)),
]  # fmt: skip
