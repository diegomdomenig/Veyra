"""Round 4, F201 and F202: the parts of the two auction books, each a signal per name and session with the
sign its story gives it, and how they are added up. Nothing is fitted."""

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD

from . import MAD, demean, extremes, ratio
from . import _events as E
from . import _flow_more as F
from . import _levels as L
from . import _more as M
from . import _r4night as N
from .f04_attention import attention
from .f186_dividend_control import _marks
from .f200_reversal_state import styled

T = N.T
CAP = 3.0


def z(D, x, ok):
    """``x`` less its sector's mean over the session's names ``ok``, in deviations, cut at 3; NaN elsewhere."""
    y = demean(np.where(ok, x, np.nan), D.sector)
    return np.clip(ratio(y, np.nanstd(y, axis=1, keepdims=True)), -CAP, CAP)


def add(parts):
    """The sum of parts (NaN counts as 0) where at least one speaks."""
    x = np.stack(parts)
    return np.where(np.isfinite(x).any(axis=0), np.nansum(x, axis=0), np.nan)


def shuffled(D, s):
    """``s`` handed to other names of the same sector, the same way every time."""
    out = s.copy()
    for d in range(D.D):
        rng = np.random.default_rng(int(D.dates[d].astype("datetime64[D]").astype(int)))
        for g in np.unique(D.sector[d]):
            j = np.flatnonzero((D.sector[d] == g) & np.isfinite(s[d]))
            out[d, j] = s[d, rng.permutation(j)]
    return out


# --------------------------------------------------------------------------- 15:40, for the night

NIGHT = ("news", "habit", "style", "lag", "retail", "vol", "crowd")
GROUPS = (("habit", "vol"), ("news",), ("retail", "crowd"), ("lag", "style"))


def night(D, name, top=1500):
    """(D, N) one overnight signal: high is expected to gain."""
    key = f"_r4n_{name}_{top}"
    if key in D.__dict__:
        return D.__dict__[key]
    ok = D.top(top) & ~D.early[:, None]
    r = D.ret(None, T)
    if name == "news":  # today's move with a reason goes on
        x = z(D, np.clip(ratio(r, D.pre["sigma"]), -5, 5), ok & N.news(D, T))
    elif name == "habit":  # who gained overnight in the last 63 sessions
        x = z(D, D.trailing("r_on", 63), ok)
    elif name == "style":  # today's styles run on
        x = z(D, styled(D, T)[0], ok)
    elif name == "lag":  # its industry moved, it did not yet
        e = np.where(D.top(2000), D.resid(r, "SPY"), np.nan)
        m = e - demean(e, D.pre["sic2"], least=10)
        x = z(D, np.where(np.sign(m) * (m - e) > 0, m, 0), ok & np.isfinite(m))
    elif name == "retail":  # retail bids again at the open
        b, s = (
            np.asarray(D.flow[k][:, : T // 5]).sum(axis=1, dtype=np.float64)
            for k in ("rbuy", "rsell")
        )
        x = z(D, np.clip(ratio((b - s) * D.price(T), D.pre["adv"]), -0.05, 0.05), ok)
    elif name == "vol":  # volatile names are paid for the night
        x = z(D, np.log(D.pre["sigma"]), ok)
    elif name == "crowd":  # crowded and down: sinks on
        with np.errstate(invalid="ignore"):
            hit = L.crowded(D, top=top, w=5) & (ratio(D.ret(0, T), D.pre["sigma"]) < -1)
        x = np.where(ok & hit, -2.0, np.nan)
    else:  # "big": a large move without news goes on (F203)
        s = ratio(D.resid(D.ret(0, T), "SPY"), D.vol(0, T, resid=True))
        with np.errstate(invalid="ignore"):
            hit = (np.abs(s) > 2.5 * MAD) & ~N.news(D, T)
        x = np.where(ok & hit, 2 * np.sign(s), np.nan)
    D.__dict__[key] = x
    return x


# --------------------------------------------------------------------------- 09:25, for the day

DAY = ("habit", "risk", "gap", "dividend")


def recent(D, kinds, side=None, days=5):
    """(D, N) the signed events of these kinds up to 09:25, those of a session counting half as much one
    session later and nothing after five."""
    e = M.ev(D, *kinds).filter(pl.col("side") != 0 if side is None else pl.lit(True))
    d, j, t = E.cols(e, "d", "j", "t")
    s = E.cols(e, "side")[0].astype(float) if side is None else np.full(d.size, float(side))
    d = d + (t > -5)  # known during a session: from the next morning on
    k = d < D.D
    x = np.zeros((D.D, D.N))
    np.add.at(x, (d[k], j[k]), s[k])
    x, out = np.sign(x), np.zeros((D.D, D.N))
    for i in range(days):
        out[i:] += 0.5**i * x[: D.D - i]
    return np.where(out != 0, np.clip(out, -1, 1), np.nan)


def day(D, name, top=1500):
    """(D, N) one daytime signal: high is expected to gain from the opening to the closing auction."""
    key = f"_r4d_{name}_{top}"
    if key in D.__dict__:
        return D.__dict__[key]
    ok = D.top(top) & ~D.early[:, None]
    if name == "habit":  # who gained by day in the last 63 sessions
        x = z(D, D.trailing("ret", 63) - D.trailing("r_on", 63), ok)
    elif name == "risk":  # overnight beta and volatility sag by day
        x = -(z(D, N.beta_on(D), ok) + z(D, np.log(D.pre["sigma"]), ok)) / 2
    elif name in ("gap", "results", "news"):
        s = np.clip(E.gap_seen(D)[1], -CAP, CAP)
        rel, any_ = E.mask(D, E.releases(D)), N.news(D, -5)
        with np.errstate(invalid="ignore"):
            use = ok & (np.abs(s) > 0.5) & {"gap": ~any_, "results": rel, "news": any_ & ~rel}[name]
        x = np.where(use, -s if name == "gap" else s, np.nan)
    elif name == "dividend":  # ex-date or pay date of a payer of over 0.75%
        y, ago, _ = _marks(D)
        x = np.where(ok & _dividend_day(D, y, ago), -2.0, np.nan)
    elif name == "insiders":
        x = np.where(ok, recent(D, ("insider", "13D", "+buy", "+sale")), np.nan)
    elif name == "analysts":
        x = np.where(ok, recent(D, ("rating",)), np.nan)
    elif name == "company":  # typed news whose sign is in its kind
        k = (
            "+buyback",
            "+div",
            "+contract",
            "+mgmt",
            "+fda",
            "+legal",
            "+pros",
            "+nt",
            "+amend",
            "+short",
            "+opt",
        )
        x = np.where(ok, recent(D, k), np.nan)
    elif name == "links":  # the text peers' gaps, the name has none of its own yet
        s = np.where(D.top(2000), np.clip(E.gap_seen(D)[1], -CAP, CAP), np.nan)
        m = N.group_mean(D, s, ok=ok)
        with np.errstate(invalid="ignore"):
            x = np.where(ok & (np.abs(m) > 0.5) & ~(np.sign(m) * s > np.abs(m) / 2), m, np.nan)
    elif name == "attention":  # yesterday's most noticed open too high
        x = np.where(ok & (extremes(attention(D, top), 0.05) > 0), -1.0, np.nan)
    elif name == "shorting":  # the most crowded shorts
        x = np.where(ok & L.crowded(D, top=top), -1.0, np.nan)
    D.__dict__[key] = x
    return x


def _dividend_day(D, y, ago, lo=0.0075):
    from .f177_pay_date import _paid
    from .f186_dividend_control import X

    pos, pay = X.ids(D), np.zeros((D.D, D.N), bool)
    p = _paid().filter(~pl.col("special"), pl.col("security_id").is_in(list(pos)))
    day_ = p["pay_date"].to_numpy().astype(D.dates.dtype)
    d = np.searchsorted(D.dates, day_)
    j = np.array([pos[i] for i in p["security_id"]], np.int64)
    use = (d < D.D) & (day_ >= D.dates[0])
    pay[d[use], j[use]] = True
    with np.errstate(invalid="ignore"):
        return (y >= lo) & ((ago == 0) | (pay & (ago > 0)))


CLUSTERS = ("results", "news", "company", "analysts", "insiders", "links", "gap", "habit", "attention",
            "shorting", "dividend")  # fmt: skip


def equal(D, names=CLUSTERS, top=1500):
    """Design 2a of features.md: every cluster between -1 and 1, all counting the same."""
    big = {"results": CAP, "news": CAP, "links": CAP, "gap": CAP, "habit": CAP, "dividend": 2.0}
    return add([day(D, k, top) / big.get(k, 1.0) for k in names])


def flow3(D, days=3, retail=False):
    """(D, N) +1 (-1) where signed flow over volume was in the session's top (bottom) third on each of the last
    ``days`` sessions, without retail and odd lots (``retail``: retail's own), as known before the open.

    Fault (2026-12-22): all flow is signed by the tick rule, retail by the sub-penny digit. The two disagree
    on part of the same prints, so "all less retail" leans against retail by arithmetic. A clean version
    needs retail prints signed by the tick rule: another pass over the trade files."""
    f = [
        np.asarray(D.flow[k]).sum(axis=1, dtype=np.float64)
        for k in ("buy", "sell", "rbuy", "rsell", "odd_b", "odd_s")
    ]
    b, s = (f[2], f[3]) if retail else (f[0] - f[2] - f[4], f[1] - f[3] - f[5])
    e = extremes(
        np.where(D.top(1000), ratio(b - s, np.nansum(np.asarray(D.b.volume), axis=1)), np.nan),
        1 / 3,
    )
    x = np.zeros((D.D, D.N))
    for d in range(days, D.D):
        c = e[d - days : d].astype(int).sum(axis=0)
        x[d] = np.where(np.abs(c) == days, np.sign(c), 0)
    return x


def fails(D):
    """(D, N) the last published settlement fails over shares outstanding."""
    if "fails" not in _TAB:
        q = pl.scan_parquet(RD.config.DATA_DIR / "clean" / "sec" / "ftd.parquet").filter(
            pl.col("security_id").is_not_null(),
            pl.col("known").is_between(pl.date(2011, 6, 1), config.RESEARCH_END),
        )
        _TAB["fails"] = (q.group_by("security_id", "known", "settlement_date").agg(pl.col("quantity").sum())
                         .group_by("security_id", "known").agg(value=pl.col("quantity").mean())
                         .rename({"known": "day"}).sort("day").collect())  # fmt: skip
    return ratio(M.asof(D, _TAB["fails"], 45) * D.pre["pc"], D.pre["mcap"])


_TAB: dict = {}


def crowding(D, top=2000):
    """(D, N) average rank of short interest (from 2018), short share of off-exchange volume and fails."""
    ok = D.top(top)
    v = [
        L.pct_rank(np.where(ok, x, np.nan))
        for x in (L.short_interest(D), L.short_volume(D, 20)[0], fails(D))
    ]
    n = np.isfinite(np.stack(v)).sum(axis=0)
    return L.pct_rank(np.where(n >= 2, ratio(np.nansum(np.stack(v), axis=0), n), np.nan))


def short_beyond_retail(D, raw=False):
    """(D, N) yesterday's short share of off-exchange volume against its own 60 sessions, less what
    yesterday's retail share against its own explains across names."""
    s = L.short_volume(D, 1)
    if raw:
        return s[0]
    w, t = 60, 390
    v = F.window(D, "rbuy", 0, t, w) + F.window(D, "rsell", 0, t, w)
    q = F.zscore(ratio(v, F.bars(D, "volume", 0, t, w)), w)
    q = np.concatenate([np.full((1, D.N), np.nan), q[:-1]])
    y, ok = s[1], np.isfinite(s[1]) & np.isfinite(q) & D.top(2000)
    y, q = np.where(ok, np.clip(y, -4, 4), np.nan), np.where(ok, np.clip(q, -4, 4), np.nan)
    y, q = (a - np.nanmean(a, axis=1, keepdims=True) for a in (y, q))
    return (
        y
        - ratio(np.nansum(y * q, axis=1, keepdims=True), np.nansum(q * q, axis=1, keepdims=True))
        * q
    )


def spread_est(D, a, b, w=0):
    """(w + D, N) Abdi-Ranaldo half-spread estimate from the 5-minute bars of minutes [a, b)."""
    k = slice(a // 5, b // 5)
    h, lo, c = (
        (D.back(f, w) if w else np.asarray(D.b.data[f]))[:, k].astype(np.float64)
        for f in ("high", "low", "close")
    )
    with np.errstate(invalid="ignore", divide="ignore"):
        m, c = (np.log(h) + np.log(lo)) / 2, np.log(c)
        x = (c[:, :-1] - m[:, :-1]) * (c[:, :-1] - m[:, 1:])
        n = np.isfinite(x).sum(axis=1)
        return np.where(n >= 6, np.sqrt(np.maximum(ratio(np.nansum(x, axis=1), n), 0)), np.nan)
