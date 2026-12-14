"""Intraday information diffusion across stocks (family ``leadlag``; ideas J4, J11 and the
family-B relationship graphs at intraday speed). Report: ``reports/intraday/leadlag.md``.

**Year context** (:class:`Ctx`, :func:`context`). One year of 5-minute bars turned into:

- ``lr``: 5-minute log returns of the bucket closes (bucket 0 from the official open; for
  ETFs from their first trade), ``on``: the previous close -> open log return (stocks:
  ``panel.r_on``; ETFs: previous last trade -> first trade);
- **ETF residuals** ``res = lr - beta * lr[etf]``: each stock's ETF is the one (SPY, QQQ, IWM,
  sector SPDRs, industry ETFs) whose 30-minute returns explain most of the stock's over the
  **previous calendar year**, and beta is the 30-minute regression slope there (30-minute
  returns keep the Epps / stale-price bias of 5-minute betas small). Stocks without a
  previous year: SPY, beta 1. Point in time: nothing from the current year is used;
- ``lvl`` x ``shape``: a time-of-day scale for residual returns, the stock's RMS 5-minute
  residual over the previous 60 sessions times the cross-sectional median shape of each
  bucket (sessions before d only), so ``z = res / (lvl * shape)``;
- ``fresh``: the bucket has trades (its close is not a carried-forward stale price).

**Graphs.** :func:`graph_mats` lays a daily-panel graph (``veyra.research.relations``) on the
year's bar columns as sparse matrices (one per graph segment), ``W[j, i]`` = weight of j's
peer i.

**Driver.** :func:`run_many` is ``events.run`` for several signals at once that share the
year's context (it calls ``events.simulate`` / ``events.summarise`` the same way).

**Signals** (decision at the end of bucket k, entry at bucket k+1's VWAP):

- :func:`earnings_peer` (J11): on a session with pre-open earnings releases, the peers of the
  reporting firms (graph neighbours with no release of their own) are bought / sold in the
  direction of the reporters' residual move from the previous close to bucket k, when that
  move is large and the peer has not yet followed;
- :func:`etf_gap` (J4): gap = beta * ETF return over the last L buckets - the stock's return,
  traded when large in time-of-day units, with trades in both end buckets;
- :func:`shock_peer`: a large residual move of a firm (any time of day) propagated to its
  graph peers that have not moved;
- :func:`leader_follower`: large-cap industry peers' residual return over the last L buckets
  minus the small firm's own.
"""

from __future__ import annotations

import logging
import pickle
import warnings
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from datetime import time as dtime

import numpy as np
import polars as pl
from scipy import sparse

from veyra import config
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E

log = logging.getLogger(__name__)

FAMILY = "leadlag"
ETF_CANDIDATES = ("SPY", "QQQ", "IWM", "MDY", "XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU",
                  "XLV", "XLY", "XLRE", "IYR", "IBB", "XBI", "SMH", "KBE", "KRE", "OIH", "XOP",
                  "ITB", "XHB", "XRT")  # fmt: skip
EARNINGS = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
CACHE = config.DATA_DIR / "research" / "intraday" / "leadlag_cache"
LEVEL_WINDOW = 60


# --------------------------------------------------------------------------- year context


def _logc(b: B.Bars) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.log(np.asarray(b.close, dtype=np.float64))


def _last_bucket(b: B.Bars) -> np.ndarray:
    return np.where(b.early, B.NB_EARLY, B.NB) - 1


def log_returns(b: B.Bars, p: P.Panel) -> tuple[np.ndarray, np.ndarray]:
    """(D, 78, N) 5-minute log returns and (D, N) previous close -> open log return.
    Stocks: bucket 0 from the official open, overnight from ``panel.r_on``. ETFs: bucket 0
    from the bucket's first trade, overnight from the previous session's last trade."""
    c = _logc(b)
    r = np.full(c.shape, np.nan)
    r[:, 1:] = c[:, 1:] - c[:, :-1]
    with np.errstate(invalid="ignore", divide="ignore"):
        o = np.log(b.daily(p, p.open))
        on = np.log1p(b.daily(p, p.r_on))
        e = np.array(list(b.etf.values()))
        oe = np.log(np.asarray(b.open[:, 0, :], dtype=np.float64)[:, e])
    o[:, e] = oe
    r[:, 0] = c[:, 0] - o
    last = c[np.arange(b.D), _last_bucket(b)]  # (D, N)
    on[1:, e] = oe[1:] - last[:-1, e]
    on[0, e] = np.nan
    r[b.early, B.NB_EARLY :] = np.nan
    return r, on


def _half_hour(b: B.Bars) -> np.ndarray:
    """(D, 12, N) log returns between the closes of buckets 5, 11, ..., 77 (30 minutes)."""
    c = _logc(b)[:, 5::6]
    r = c[:, 1:] - c[:, :-1]
    r[b.early] = np.nan
    return r


def assign_etf(prev: B.Bars, ids: list[str], candidates=ETF_CANDIDATES
               ) -> dict[str, tuple[str, float, float]]:  # fmt: skip
    """For each id with bars in ``prev``: (ETF ticker, beta, R²) of the single ETF whose
    30-minute returns explain the most of the stock's over ``prev``'s year."""
    r = _half_hour(prev).reshape(-1, prev.N)
    cands = [t for t in candidates if t in prev.etf]
    E_ = r[:, [prev.etf[t] for t in cands]]
    okr = np.isfinite(E_).all(axis=1)
    r, E_ = r[okr], E_[okr]
    pos = {s: i for i, s in enumerate(prev.ids)}
    out = {}
    stock_cols = [(s, pos[s]) for s in ids if s in pos and s not in prev.etf]
    cols = np.array([c for _, c in stock_cols])
    X = r[:, cols]
    m = np.isfinite(X)
    n = m.sum(axis=0)
    Xf = np.where(m, X, 0.0)
    for q, t in enumerate(cands):
        e = E_[:, q : q + 1]
        me = (e * m).sum(0) / np.maximum(n, 1)
        mx = Xf.sum(0) / np.maximum(n, 1)
        ec = np.where(m, e - me, 0.0)
        xc = np.where(m, Xf - mx, 0.0)
        cov = (ec * xc).sum(0)
        ve = (ec * ec).sum(0)
        vx = (xc * xc).sum(0)
        with np.errstate(invalid="ignore", divide="ignore"):
            beta = cov / ve
            r2 = cov * cov / (ve * vx)
        for i, (s, _) in enumerate(stock_cols):
            if n[i] < 500 or not np.isfinite(r2[i]):
                continue
            if s not in out or r2[i] > out[s][2]:
                out[s] = (t, float(beta[i]), float(r2[i]))
    return out


@dataclass
class Ctx:
    b: B.Bars
    p: P.Panel
    rows: np.ndarray  # (D,) panel rows
    mem: np.ndarray  # (D, N) member and not suspect
    lr: np.ndarray  # (D, 78, N) log returns
    on: np.ndarray  # (D, N) overnight log return
    etf_col: np.ndarray  # (N,) bar column of the stock's ETF (-1: ETF column)
    etf_name: np.ndarray  # (N,) ticker
    beta: np.ndarray  # (N,)
    res: np.ndarray  # (D, 78, N) residual 5-minute log returns (NaN for ETFs)
    res_on: np.ndarray  # (D, N) residual overnight return
    lvl: np.ndarray  # (D, N) RMS 5-minute residual, previous 60 sessions
    shape: np.ndarray  # (D, 78) time-of-day shape of the residual scale
    fresh: np.ndarray  # (D, 78, N) bucket has trades
    sd_day: np.ndarray  # (D, N) daily return vol (63 sessions through d-1)
    adv: np.ndarray  # (D, N) ADV in dollars (21 sessions through d-1)
    cache: dict = field(default_factory=dict)

    @property
    def D(self) -> int:  # noqa: N802
        return self.b.D

    @property
    def N(self) -> int:  # noqa: N802
        return self.b.N

    def scale(self, k0: int, k1: int) -> np.ndarray:
        """(D, N) time-of-day scale of the residual return summed over buckets k0..k1."""
        s2 = (self.shape[:, k0 : k1 + 1] ** 2).sum(axis=1)
        return self.lvl * np.sqrt(s2)[:, None]

    def cum_res(self) -> np.ndarray:
        """(D, 79, N) cumulative residual log return from the official open: [:, k+1] is the
        open -> end of bucket k residual (NaN buckets count as 0)."""
        if "cum" not in self.cache:
            c = np.zeros((self.D, B.NB + 1, self.N), np.float32)
            np.cumsum(np.nan_to_num(self.res), axis=1, out=c[:, 1:])
            self.cache["cum"] = c
        return self.cache["cum"]

    def lvwap(self) -> np.ndarray:
        """(D, 78, N) log VWAP of each bucket (the last price where it had no trade)."""
        if "lvw" not in self.cache:
            v = np.asarray(self.b.vwap, dtype=np.float64)
            c = np.asarray(self.b.close, dtype=np.float64)
            with np.errstate(invalid="ignore", divide="ignore"):
                self.cache["lvw"] = np.log(np.where(np.isfinite(v), v, c)).astype(np.float32)
        return self.cache["lvw"]

    def fwd(self, h: int | str) -> np.ndarray:
        """(D, 78, N) forward ETF-hedged log return of a signal at the end of bucket k:
        entry at bucket k+1's VWAP, exit at bucket k+1+h's VWAP (``h="close"``: the official
        close for the stock, the last 5-minute close for the ETF). NaN where the exit is past
        the session or the entry bucket has no trade."""
        key = f"fwd{h}"
        if key in self.cache:
            return self.cache[key]
        lv = self.lvwap()
        e = self.etf_col
        ent = np.full(lv.shape, np.nan, np.float32)
        ent[:, :-1] = lv[:, 1:]
        if h == "close":
            with np.errstate(invalid="ignore", divide="ignore"):
                cl = np.log(self.b.daily(self.p, self.p.close)).astype(np.float32)
            lc = _logc(self.b)[np.arange(self.D), _last_bucket(self.b)].astype(np.float32)
            cl[:, list(self.b.etf.values())] = lc[:, list(self.b.etf.values())]
            ex = np.broadcast_to(cl[:, None, :], lv.shape)
        else:
            ex = np.full(lv.shape, np.nan, np.float32)
            ex[:, : B.NB - 1 - h] = lv[:, 1 + h :]
        r = ex - ent
        hr = np.zeros_like(r)
        ok = e >= 0
        hr[:, :, ok] = r[:, :, e[ok]] * self.beta[ok]
        out = r - hr
        tr = np.zeros(lv.shape, bool)
        tr[:, :-1] = np.asarray(self.b.trades[:, 1:]) > 0
        out = np.where(tr, out, np.nan)
        last = B.NB_EARLY - 1 if h == "close" else B.NB_EARLY - 1 - h  # first bad k
        out[self.b.early, max(last, 0) :] = np.nan
        self.cache[key] = out
        return out


def _prev(year: int) -> B.Bars | None:
    return B.load_year(year - 1) if year - 1 in B.years_built() else None


def context(b: B.Bars, p: P.Panel, prev: B.Bars | None = None) -> Ctx:
    prev = prev if prev is not None else _prev(b.year)
    lr, on = log_returns(b, p)
    etf_col = np.full(b.N, b.etf["SPY"], np.int64)
    etf_name = np.array(["SPY"] * b.N, dtype=object)
    beta = np.ones(b.N)
    if prev is not None:
        asg = assign_etf(prev, b.ids)
        for j, s in enumerate(b.ids):
            if s in asg and asg[s][0] in b.etf:
                etf_name[j], beta[j] = asg[s][0], asg[s][1]
                etf_col[j] = b.etf[asg[s][0]]
    ecols = np.array(list(b.etf.values()))
    etf_col[ecols] = -1
    etf_name[ecols] = ""
    beta = np.clip(beta, 0.0, 3.0)
    beta[ecols] = 0.0
    lrs = np.where(etf_col >= 0, etf_col, 0)
    res = (lr - beta * lr[:, :, lrs]).astype(np.float32)
    res[:, :, ecols] = np.nan
    res_on = on - beta * on[:, lrs]
    res_on[:, ecols] = np.nan
    # residual scale from the previous LEVEL_WINDOW sessions (with the previous year's tail)
    sq = res.astype(np.float64) ** 2
    lead = 0
    if prev is not None:
        k = min(LEVEL_WINDOW + 5, prev.D)
        pos = {s: i for i, s in enumerate(prev.ids)}
        take = np.array([pos.get(s, -1) for s in b.ids])
        rp = log_returns(prev, p)[0][-k:]
        okp = take >= 0
        rr = np.full((k, B.NB, b.N), np.nan)
        rr[:, :, okp] = rp[:, :, take[okp]]
        er = np.full((k, B.NB, b.N), np.nan)
        er[:, :, okp] = rr[:, :, okp] - beta[okp] * rp[:, :, np.array([
            prev.etf.get(t, prev.etf["SPY"]) if t else 0 for t in etf_name[okp]])]  # fmt: skip
        er[:, :, ecols] = np.nan
        sq = np.concatenate([er**2, sq])
        lead = k
    from veyra.research.intraday.features import _past_mean

    slot = _past_mean(sq, LEVEL_WINDOW, LEVEL_WINDOW // 2)  # (D', 78, N) mean square per slot
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        body = np.nanmean(sq[:, 1:], axis=1)
    lvl = np.sqrt(_past_mean(body, LEVEL_WINDOW, LEVEL_WINDOW // 2))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        shp = np.nanmedian(np.sqrt(slot) / lvl[:, None, :], axis=2)
    lvl, shp = lvl[lead:], shp[lead:]
    shp = np.where(np.isfinite(shp), shp, 1.0)
    sig_d, adv = C.daily_risk(p)
    return Ctx(
        b=b, p=p, rows=b.rows_in(p),
        mem=b.daily(p, p.member, False) & ~b.daily(p, p.suspect, True),
        lr=lr.astype(np.float32), on=on, etf_col=etf_col, etf_name=etf_name, beta=beta,
        res=res, res_on=res_on, lvl=lvl, shape=shp,
        fresh=np.asarray(b.trades) > 0, sd_day=b.daily(p, sig_d), adv=b.daily(p, adv),
    )  # fmt: skip


# --------------------------------------------------------------------------- graphs


def graph_mats(G, b: B.Bars, p: P.Panel, binary: bool = False
               ) -> list[tuple[int, int, sparse.csr_matrix]]:  # fmt: skip
    """Segments of a panel graph on the year's sessions as (d0, d1, W): sessions [d0, d1)
    of the year use the (N, N) sparse matrix W in bar columns, W[j, i] = weight of j's peer
    i (``binary``: 1)."""
    rows = b.rows_in(p)
    inv = np.full(p.N, -1, np.int64)
    ok = b.col >= 0
    inv[b.col[ok]] = np.flatnonzero(ok)
    out = []
    for s in G.segments:
        d0 = int(np.searchsorted(rows, s.row0, side="left"))
        d1 = int(np.searchsorted(rows, s.row1, side="left"))
        if d1 <= d0 or s.src.size == 0:
            continue
        a, c = inv[s.src], inv[s.dst]
        m = (a >= 0) & (c >= 0)
        w = np.ones(m.sum()) if binary else s.w[m]
        W = sparse.csr_matrix((w, (a[m], c[m])), shape=(b.N, b.N))
        out.append((d0, d1, W))
    return out


def peer_avg(mats, X: np.ndarray, active: np.ndarray | None = None
             ) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Weighted mean over each name's peers of X ((D, N) or (D, K, N)), over the peers where
    X is finite (and ``active``, same shape as X, is True). Returns (mean, weight sum)."""
    shp = X.shape
    D = shp[0]
    X3 = X.reshape(D, -1, shp[-1])
    A3 = None if active is None else active.reshape(D, -1, shp[-1])
    num = np.full(X3.shape, np.nan, np.float32)
    den = np.zeros(X3.shape, np.float32)
    for d0, d1, W in mats:
        for d in range(d0, d1):
            x = X3[d]
            ok = np.isfinite(x)
            if A3 is not None:
                ok &= A3[d]
            xf = np.where(ok, x, 0.0)
            n_ = (W @ xf.T).T
            dd = (W @ ok.T.astype(np.float64)).T
            with np.errstate(invalid="ignore", divide="ignore"):
                num[d] = np.where(dd > 0, n_ / dd, np.nan)
            den[d] = dd
    return num.reshape(shp), den.reshape(shp)


def cached_graph(name: str, build: Callable[[], object]):
    """A panel graph pickled under ``CACHE`` (graphs take minutes to build)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"graph_{name}.pkl"
    if f.exists():
        return pickle.loads(f.read_bytes())
    G = build()
    f.write_bytes(pickle.dumps(G))
    return G


def get_graph(p: P.Panel, name: str):
    """Named graphs: ``tnic3``, ``news_bz``, ``sic`` (``relations.from_links``, top 10),
    ``txt5``/``txt10`` (10-K business-text peers), ``comp`` (10-K named competitors, both
    directions), ``supply`` (10-K/10-Q supplier-customer links, both directions), ``corr`` (top-10
    daily residual-return correlation, 252 sessions, monthly)."""
    from veyra.research import relations as R

    def build():
        if name in ("tnic3", "news_bz", "sic"):
            return R.from_links(p, name, k=10)
        if name in ("txt5", "txt10"):
            from veyra.research.alphas.rx import _sim_build as SB

            return SB.text_graph(p, "bus", k=int(name[3:]))
        if name == "comp":
            from veyra.research.alphas.rx import _comp_build as CB

            g = R.from_edges(p, CB.snapshots(CB.edges("comp")), "comp", k=None, max_age_days=10)
            return R.topk_graph(g.symmetric("comp_sym"), 10)
        if name == "supply":  # family-B text-built supplier -> customer snapshots
            from veyra.research.alphas.rx import _supply_build as SU

            e = pl.read_parquet(SU.OUT / "snap_sc.parquet")
            g = R.from_edges(p, e, "sc", k=None, max_age_days=60)
            return R.topk_graph(g.symmetric("supply"), 10)
        if name == "corr":
            mkt = P.market_return(p)
            with np.errstate(invalid="ignore"):
                x = np.log1p(p.ret) - np.log1p(mkt)[:, None]
            return R.corr_graph(p, x, 252, 10, 21, start_row=int(np.searchsorted(
                p.dates, np.datetime64("2010-06-01"))))  # fmt: skip
        raise ValueError(name)

    return cached_graph(name, build)


# --------------------------------------------------------------------------- earnings


def earnings_sessions(b: B.Bars, mode: str = "preopen") -> np.ndarray:
    """(D, N) bool: the security has an earnings release usable at session d's open
    (``known_best == d`` and, where the time is known, released before 09:30 or after the
    previous session's close). ``mode="any"``: any release with ``known_best == d``."""
    e = (
        pl.scan_parquet(EARNINGS)
        .filter(pl.col("security_id").is_in(b.ids)
                & pl.col("known_best").is_between(b.dates[0].astype(object),
                                                  b.dates[-1].astype(object)))
        .select("security_id", "known_best", "date", "time", "time_known")
        .collect()
    )  # fmt: skip
    if mode == "preopen":
        pre = (pl.col("date") < pl.col("known_best")) | (pl.col("time") < dtime(9, 30))
        e = e.filter(~pl.col("time_known") | pre)
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in e["security_id"].to_list()], dtype=np.int64)
    d = np.searchsorted(b.dates, e["known_best"].to_numpy().astype("datetime64[D]"))
    ok = (d < b.D) & (b.dates[np.minimum(d, b.D - 1)] == e["known_best"].to_numpy().astype(
        "datetime64[D]"))  # fmt: skip
    out = np.zeros((b.D, b.N), bool)
    out[d[ok], j[ok]] = True
    return out


def earnings_any_near(b: B.Bars, before: int = 1, after: int = 1) -> np.ndarray:
    """(D, N) bool: a release (any time) with ``known_best`` within [d - before, d + after]
    sessions (to exclude peers with their own news). The ``after`` side uses only the
    scheduled date, which is announced in advance."""
    ev = earnings_sessions(b, "any")
    out = ev.copy()
    for s in range(1, before + 1):
        out[s:] |= ev[:-s]
    for s in range(1, after + 1):
        out[:-s] |= ev[s:]
    return out


def next_report_gap(b: B.Bars) -> np.ndarray:
    """(D, N) sessions until the security's next release (``known_best`` > d) in the year,
    a large number when none (the scheduled date is public in advance)."""
    ev = earnings_sessions(b, "any")
    out = np.full((b.D, b.N), 10_000, np.int32)
    nxt = np.full(b.N, 10_000, np.int64)
    for d in range(b.D - 1, -1, -1):
        out[d] = np.where(nxt < 10_000, nxt - d, 10_000)
        nxt = np.where(ev[d], d, nxt)
    return out


# --------------------------------------------------------------------------- signals


def cum_from_close(c: Ctx, k: int) -> np.ndarray:
    """(D, N) residual log return from the previous close to the end of bucket k."""
    return np.nan_to_num(c.res_on) + c.cum_res()[:, k + 1]


def earnings_peer(G: str | tuple[str, ...], at: int = 5, z_lead: float = 2.0, max_follow: float = 0.5,
                  laggard: bool = True, min_adv_ratio: float = 0.0, later_only: bool = False
                  ) -> Callable[[Ctx], np.ndarray]:  # fmt: skip
    """J11 on earnings days. At the end of bucket ``at``: for each name j without a release
    of its own within a session, the mean (graph weights) over its peers that reported
    before the open of the reporters' residual move since the previous close, in units of
    their daily vol (``lead``). Trade sign(lead) when |lead| > ``z_lead`` and (``laggard``)
    j's own move since the previous close in the lead's direction is below ``max_follow``
    times the lead (in vol units). ``min_adv_ratio``: only reporters with ADV at least that
    multiple of j's (leaders). ``later_only``: only j whose own release is due within 30
    sessions (followers that report later). Several graphs: ``lead`` is the mean of each
    graph's lead over the graphs where j has reporting peers."""
    gs = (G,) if isinstance(G, str) else tuple(G)

    def fn(c: Ctx) -> np.ndarray:
        if "earn" not in c.cache:
            c.cache["earn"] = (earnings_sessions(c.b), earnings_any_near(c.b))
        ev, near = c.cache["earn"]
        mats = []
        for g in gs:
            if ("mats", g) not in c.cache:
                c.cache[("mats", g)] = graph_mats(get_graph(c.p, g), c.b, c.p)
            mats.append(c.cache[("mats", g)])
        mv = cum_from_close(c, at) / c.sd_day
        act = ev & c.mem & np.isfinite(mv)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            lead = np.nanmean(np.stack([peer_avg(m, np.where(act, mv, np.nan))[0]
                                        for m in mats]), axis=0)  # fmt: skip
        own = mv
        sig = np.zeros((c.D, B.NB, c.N), np.int8)
        ok = c.mem & ~near & np.isfinite(lead) & np.isfinite(own) & (np.abs(lead) > z_lead)
        ok &= c.fresh[:, at]
        if laggard:
            ok &= np.sign(lead) * own < max_follow * np.abs(lead)
        if min_adv_ratio > 0:
            big = np.where(act, c.adv, np.nan)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                ladv = np.nanmean(np.stack([peer_avg(m, big)[0] for m in mats]), axis=0)
            ok &= ladv >= min_adv_ratio * c.adv
        if later_only:
            ok &= next_report_gap(c.b) <= 30
        sig[:, at] = np.where(ok, np.sign(lead), 0).astype(np.int8)
        return sig

    return fn


def etf_gap(L: int = 3, z: float = 3.0, k_lo: int = 0, k_hi: int = 70, z_etf: float = 0.0,
            follow_max: float | None = None) -> Callable[[Ctx], np.ndarray]:  # fmt: skip
    """J4: at the end of bucket k in [k_lo, k_hi], gap = beta * ETF log return over buckets
    k-L+1..k minus the stock's, over the residual scale of those buckets. Buy when gap > z,
    sell when < -z; trades required in buckets k and k-L (fresh prices at both ends; for
    k < L the window starts at the official open). ``z_etf``: also require the ETF's move to
    exceed that many of the stock's residual scales (an ETF-driven gap); the trade then
    follows the ETF's direction. ``follow_max``: and the stock's own raw move to be below
    that fraction of beta times the ETF's (a laggard)."""

    def fn(c: Ctx) -> np.ndarray:
        cr = c.cum_res()
        sig = np.zeros((c.D, B.NB, c.N), np.int8)
        lrs = np.where(c.etf_col >= 0, c.etf_col, 0)
        cl = np.zeros((c.D, B.NB + 1, c.N), np.float32)
        np.cumsum(np.nan_to_num(c.lr), axis=1, out=cl[:, 1:])
        for k in range(max(k_lo, 0), k_hi + 1):
            k0 = max(k - L + 1, 0)
            gap = -(cr[:, k + 1] - cr[:, k0])  # = beta * r_E - r_i
            sc = c.scale(k0, k)
            with np.errstate(invalid="ignore", divide="ignore"):
                g = gap / sc
            ok = c.mem & c.fresh[:, k] & np.isfinite(g)
            if k0 > 0:
                ok &= c.fresh[:, k0 - 1]
            ok &= ~c.b.early[:, None] | (k < B.NB_EARLY - 1)
            if z_etf > 0 or follow_max is not None:
                re = (cl[:, k + 1] - cl[:, k0])[:, lrs] * c.beta
                with np.errstate(invalid="ignore", divide="ignore"):
                    ze = re / sc
                if z_etf > 0:
                    ok &= np.abs(ze) > z_etf
                if follow_max is not None:
                    ro = cl[:, k + 1] - cl[:, k0]
                    ok &= np.sign(re) * ro < follow_max * np.abs(re)
            sig[:, k] = np.where(ok & (g > z), 1, np.where(ok & (g < -z), -1, 0))
        return sig

    return fn


def window_z(c: Ctx, w: int) -> tuple[np.ndarray, np.ndarray]:
    """(D, 78, N) residual return over buckets k-w+1..k in time-of-day units, and whether
    it is usable (member, trades in bucket k and in the bucket before the window)."""
    key = ("wz", w)
    if key in c.cache:
        return c.cache[key]
    cr = c.cum_res()
    Z = np.full((c.D, B.NB, c.N), np.nan, np.float32)
    ok = np.zeros(Z.shape, bool)
    for k in range(B.NB):
        a0 = max(k - w + 1, 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            Z[:, k] = (cr[:, k + 1] - cr[:, a0]) / c.scale(a0, k)
        f = c.fresh[:, k] & c.mem
        if a0 > 0:
            f &= c.fresh[:, a0 - 1]
        ok[:, k] = f & np.isfinite(Z[:, k])
    ok[c.b.early, B.NB_EARLY - 1 :] = False
    c.cache[key] = (Z, ok)
    return Z, ok


def _first_per_day(cond: np.ndarray, k_lo: int, k_hi: int) -> np.ndarray:
    """(D, 78, N) bool: the first bucket in [k_lo, k_hi] where ``cond`` holds, per day and
    name."""
    c = cond.copy()
    c[:, :k_lo] = False
    c[:, k_hi + 1 :] = False
    first = np.cumsum(c, axis=1) == 1
    return c & first


def shock_peer(G: str, z: float = 3.0, own_max: float = 0.5, k_lo: int = 3, k_hi: int = 70
               ) -> Callable[[Ctx], np.ndarray]:  # fmt: skip
    """A peer's abnormal 15-minute residual move (|z| > ``z``, trades at both ends) is
    followed by its graph peers that have not moved (|own 15-minute z| < ``own_max``): the
    first such trigger of the day per name, in the direction of the peers' mean move."""

    def fn(c: Ctx) -> np.ndarray:
        if ("mats", G) not in c.cache:
            c.cache[("mats", G)] = graph_mats(get_graph(c.p, G), c.b, c.p)
        Z, ok = window_z(c, 3)
        act = ok & (np.abs(Z) > z)
        S, _ = peer_avg(c.cache[("mats", G)], np.where(act, Z, np.nan))
        cond = ok & ~act & np.isfinite(S) & (np.abs(Z) < own_max)
        trig = _first_per_day(cond, k_lo, k_hi)
        return np.where(trig, np.sign(S), 0).astype(np.int8)

    return fn


def leader_follower(G: str, w: int = 3, z_lead: float = 2.0, own_max: float = 1.0,
                    adv_ratio: float = 3.0, k_lo: int = 3, k_hi: int = 70
                    ) -> Callable[[Ctx], np.ndarray]:  # fmt: skip
    """Large -> small within a graph: the mean w-bucket residual z of j's peers with ADV at
    least ``adv_ratio`` times j's (at the graph segment's first session) beyond ``z_lead``
    while j's own is below ``own_max``: follow the leaders (first trigger per day)."""

    def fn(c: Ctx) -> np.ndarray:
        key = ("bigmats", G, adv_ratio)
        if key not in c.cache:
            mb = []
            for d0, d1, W in graph_mats(get_graph(c.p, G), c.b, c.p):
                Wc = W.tocoo()
                a = np.nan_to_num(c.adv[d0])
                m = a[Wc.col] >= adv_ratio * np.where(a[Wc.row] > 0, a[Wc.row], np.inf)
                mb.append((d0, d1, sparse.csr_matrix((Wc.data[m], (Wc.row[m], Wc.col[m])),
                                                     shape=W.shape)))  # fmt: skip
            c.cache[key] = mb
        Z, ok = window_z(c, w)
        lead, _ = peer_avg(c.cache[key], np.where(ok, Z, np.nan))
        cond = ok & np.isfinite(lead) & (np.abs(lead) > z_lead) & (np.abs(Z) < own_max)
        trig = _first_per_day(cond, k_lo, k_hi)
        return np.where(trig, np.sign(lead), 0).astype(np.int8)

    return fn


# --------------------------------------------------------------------------- driver


def _simulate(c: Ctx, sig: np.ndarray, spec: E.Spec, hs, risk, d0, d1, nxt
              ) -> tuple[pl.DataFrame, int]:  # fmt: skip
    """``events.simulate``; ``spec.hedge == "own"`` hedges each trade with its own ETF
    (``Ctx.etf_name``) at its beta (one simulate call per ETF)."""
    if spec.hedge != "own":
        return E.simulate(c.b, c.p, sig, spec, hs, risk, d0, d1, None, nxt)
    beta = np.ones((c.p.T, c.p.N), np.float32)
    st = c.b.col >= 0
    beta[np.ix_(c.rows, c.b.col[st])] = c.beta[st]
    dfs, dr = [], 0
    for t in sorted(set(c.etf_name[st])):
        m = c.etf_name == t
        if not sig[:, :, m].any():
            continue
        s2 = np.where(m[None, None, :], sig, 0).astype(np.int8)
        df, d_ = E.simulate(c.b, c.p, s2, replace(spec, hedge=t), hs, risk, d0, d1, beta, nxt)
        dfs.append(df.with_columns(pl.lit(t).alias("etf")))
        dr += d_
    return (pl.concat(dfs) if dfs else pl.DataFrame()), dr


def run_many(variants: list[tuple[str, Callable[[Ctx], np.ndarray], E.Spec]],
             window: str = "is", p: P.Panel | None = None, years: list[int] | None = None,
             log_family: str | None = FAMILY, params: dict | None = None,
             clean_vwap: bool = True) -> dict[str, E.Result]:  # fmt: skip
    """``events.run`` for several (name, fn(ctx), spec) variants sharing each year's
    context. Every variant is logged with ``events.log_run`` (``log_family``).
    ``clean_vwap``: bucket VWAPs outside the bucket's [low, high] (off-price prints in
    Massive's minute VWAP) are replaced by (h + l + c) / 3 (``eod.robust_vwap``), for
    entries, exits, hedges and the context, until bars5 is rebuilt with clean VWAPs."""
    if clean_vwap:
        from veyra.research.intraday.alphas import eod

        with eod.robust_vwap():
            return run_many(variants, window, p, years, log_family,
                            {**(params or {}), "vwap": "clean"}, clean_vwap=False)  # fmt: skip
    p = p or P.cached()
    d0, d1, yrs = E._window_years(window)
    yrs = years or yrs
    risk = C.daily_risk(p)
    logs = {n: [] for n, _, _ in variants}
    dropped = dict.fromkeys(logs, 0)
    sessions = []
    prev = _prev(yrs[0])
    for y in yrs:
        b = B.load_year(y)
        nxt = B.load_year(y + 1) if y + 1 <= B.LAST_YEAR and y + 1 in B.years_built() else None
        tables = {
            m: C.spread_table(b, prev, p, m) for m in {s.cost.spread_model for _, _, s in variants}
        }
        c = context(b, p, prev)
        for name, fn, spec in variants:
            sig = np.asarray(fn(c), dtype=np.int8)
            df, dr = _simulate(c, sig, spec, tables[spec.cost.spread_model], risk, d0, d1, nxt)
            logs[name].append(df)
            dropped[name] += dr
            log.info("%s %d: %d trades", name, y, df.height)
        sessions.append(b.dates[(b.dates >= d0) & (b.dates <= d1)])
        prev = b
        del c
    ss = np.concatenate(sessions)
    out = {}
    for name, _, spec in variants:
        parts = [x for x in logs[name] if x.height]
        tr = pl.concat(parts, how="diagonal_relaxed") if parts else pl.DataFrame()
        r = E.summarise(name, spec, tr, ss, dropped[name])
        out[name] = r
        if log_family:
            E.log_run(r, log_family, name, {**(params or {}), "years": yrs})
    return out


def liquidity_group(p: P.Panel, trades: pl.DataFrame) -> pl.DataFrame:
    """Add ``liq`` (daily dollar-volume rank group of the previous session: top100,
    100-300, 300-600, 600+) and ``tod`` (time-of-day group) to a trade log."""
    _, adv = C.daily_risk(p)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        rk = np.argsort(np.argsort(-np.where(p.member, np.nan_to_num(adv, nan=-1), -2), axis=1),
                        axis=1)  # fmt: skip
    rows = np.searchsorted(p.dates, trades["session"].to_numpy().astype("datetime64[D]"))
    r = rk[rows, trades["col"].to_numpy()]
    liq = np.select([r < 100, r < 300, r < 600], ["1:top100", "2:100-300", "3:300-600"],
                    "4:600+")  # fmt: skip
    k = trades["bucket"].to_numpy()
    tod = np.select([k <= 5, k <= 23, k <= 59], ["a:09:30-10:00", "b:10:00-11:30",
                                                  "c:11:30-14:30"], "d:14:30-16:00")  # fmt: skip
    return trades.with_columns(pl.Series("liq", liq), pl.Series("tod", tod))


def breakdown(r: E.Result, p: P.Panel, by: str) -> pl.DataFrame:
    """Per group: trades, gross / cost / net bp, day-clustered t of gross."""
    t = liquidity_group(p, r.trades) if by in ("liq", "tod") else r.trades
    g = (
        t.group_by(by, "session").agg(pl.col("gross").mean().alias("gm"), pl.len().alias("n"),
                                      pl.col("gross").sum().alias("gs"),
                                      pl.col("cost").sum().alias("cs"))  # fmt: skip
        .group_by(by)
        .agg(pl.col("n").sum(), (pl.col("gs").sum() / pl.col("n").sum() * 1e4).alias("gross_bp"),
             (pl.col("cs").sum() / pl.col("n").sum() * 1e4).alias("cost_bp"),
             (pl.col("gm").mean() / pl.col("gm").std() * pl.len().sqrt()).alias("t"))
        .with_columns((pl.col("gross_bp") - pl.col("cost_bp")).alias("net_bp"))
        .sort(by)
    )  # fmt: skip
    return g
