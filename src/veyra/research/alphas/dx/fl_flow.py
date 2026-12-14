"""Daily-idea alphas from flows, tick data and macro lead-lag (docs/daily_ideas/
market_relations.md, themes M, F, R).

M5 ``retail_herding_split``: two kinds of retail buying, from the sub-penny retail volume
known at 15:30 (``*_1530`` columns of the tick-trade summary, cached by the ix group):

- the herding half (retail-share z x positive imbalance x up move, negated) was built by the
  px group as ``dx_retail_herding_split`` (dx/px_intraday.py), so it is not repeated here;
- ``retail_liqsupply``: retail imbalance on days with a below-normal retail share (z < 0)
  and a down move by 15:30; signal = plus its w-session sum.

R1 ``macro_shock_diffusion``: for five macro factors from daily ETF total returns (TLT rates,
USO oil, HYG minus IEF credit, UUP dollar, GLD gold), each stock's 252-session beta of its
SIC2-relative return on the factor (known at t-1) times the factor's w-session return; each
factor's signal z-scored across the universe, then averaged with equal weights.
"""

from __future__ import annotations

import warnings

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research import panel as P
from veyra.research.alphas.dx import _fl_data as D

GRIDS: dict[str, dict] = {}


def _zown(x, w=63):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = ops.delay(ops.ts_mean(x, w, w // 2), 1)
        sd = ops.delay(ops.ts_std(x, w, w // 2), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(sd > 0, (x - mu) / sd, np.nan)


def _retail_parts(p, c):
    """(retail share z, retail imbalance, return to 15:30), all known at close t."""

    def f():
        b = D.trades(p, "retail_buy_volume_1530")
        s = D.trades(p, "retail_sell_volume_1530")
        v = D.trades(p, "volume_1530")
        with np.errstate(invalid="ignore", divide="ignore"):
            share = np.where(v > 0, (b + s) / v, np.nan)
            oib = np.where(b + s > 0, (b - s) / (b + s), np.nan)
        last = D.trades(p, "last_1530")
        prev = ops.delay(p.close.astype(np.float64), 1)
        split = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0)
        div = np.where(np.isfinite(p.div), p.div, 0.0)
        ref = prev / split - div
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where((ref > 0) & (last > 0), np.log(last / ref), np.nan)
        return np.stack([_zown(share, 63), oib, r])

    return c.get("fl_retail_parts", f)


def _liq(p, c, w):
    def score():
        z, oib, r = _retail_parts(p, c)
        sc = oib * ((z < 0) & (r < 0))
        return np.where(np.isfinite(z) & np.isfinite(oib) & np.isfinite(r), sc, np.nan)

    sc = c.get("fl_liq_score", score)
    return ops.ts_sum(sc, w, max(1, (2 * w) // 3))


GRIDS["retail_liqsupply"] = D.grid(
    "retail_liqsupply", "M5",
    lambda w: f"The {w}-session sum of retail imbalance on days with a below-normal retail "
    "share and a down move by 15:30 (liquidity-supplying retail buying)",
    _liq, (3, 5, 10), 5, "w", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- R1

R1_ETFS = ("TLT", "USO", "HYG", "IEF", "UUP", "GLD", "TIP", "SPY", "XLI", "XLP")


def etf_returns(p) -> dict[str, np.ndarray]:
    """{ticker: (T,) daily total return on the panel's sessions} from the clean daily bars
    (NaN where the ETF has no bar)."""
    years = sorted({int(str(d)[:4]) for d in p.dates[[0, -1]]})
    files = [str(config.DATA_DIR / "clean" / "bars" / str(y) / "*.parquet")
             for y in range(years[0], years[-1] + 1)]  # fmt: skip
    d = (
        pl.scan_parquet(files)
        .filter(pl.col("ticker").is_in(list(R1_ETFS)))
        .select("ticker", "date", "ret")
        .collect()
    )
    dates = p.dates.astype("datetime64[D]")
    out = {}
    for tk in R1_ETFS:
        x = d.filter(pl.col("ticker") == tk).sort("date")
        r = np.full(p.T, np.nan)
        dd = x["date"].to_numpy().astype("datetime64[D]")
        i = np.searchsorted(dates, dd)
        ok = (i < p.T) & (dates[np.minimum(i, p.T - 1)] == dd)
        r[i[ok]] = x["ret"].to_numpy()[ok]
        out[tk] = r
    return out


def _factors(p) -> dict[str, np.ndarray]:
    e = etf_returns(p)
    lg = {k: np.log1p(v) for k, v in e.items()}
    return {"rates": lg["TLT"], "oil": lg["USO"], "credit": lg["HYG"] - lg["IEF"],
            "dollar": lg["UUP"], "gold": lg["GLD"]}  # fmt: skip


def _r1(p, c, w):
    def betas():
        f = _factors(p)
        y = c.rel_lr
        return np.stack([ops.delay(ops.ts_beta(y, v, 252, 120), 1) for v in f.values()])

    B = c.get("fl_r1_betas", lambda: D.cached(p, "r1_betas", betas).reshape(5, p.T, p.N))
    f = _factors(p)
    acc = np.zeros((p.T, p.N))
    n = np.zeros((p.T, p.N))
    for k, (_name, v) in enumerate(f.items()):
        shock = ops.ts_sum(v[:, None], w, w)[:, 0]
        sig = ops.cs_zscore(B[k] * shock[:, None], c.univ, clip=3.0)
        ok = np.isfinite(sig)
        acc += np.where(ok, sig, 0.0)
        n += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n > 0, acc / n, np.nan)


GRIDS["macro_shock_diffusion"] = D.grid(
    "macro_shock_diffusion", "R1",
    lambda w: f"Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, "
    f"credit, dollar and gold ETF returns x the factor's {w}-session return, z-scored and "
    "averaged",
    _r1, (1, 3, 6), 3, "w", horizon="2-10d")  # fmt: skip


# --------------------------------------------------------------------------- F3


def rebalance_rows(p) -> np.ndarray:
    """Row of each quarterly index rebalance: the third Friday of March, June, September and
    December, or the last session before it when it is a holiday."""
    import datetime as dt

    dates = p.dates.astype("datetime64[D]")
    y0, y1 = int(str(dates[0])[:4]), int(str(dates[-1])[:4])
    rows = []
    for y in range(y0, y1 + 1):
        for m in (3, 6, 9, 12):
            d = dt.date(y, m, 1)
            first_fri = d + dt.timedelta(days=(4 - d.weekday()) % 7)
            third = np.datetime64(first_fri + dt.timedelta(days=14), "D")
            r = int(np.searchsorted(dates, third, side="right")) - 1
            if 0 <= r < p.T and dates[r] >= third - np.timedelta64(4, "D"):
                rows.append(r)
    return np.array(rows, dtype=np.int64)


def passive_share(p) -> np.ndarray:
    """(T, N) share of market cap held by 13F filers with more than 1,000 positions (the
    index-like managers), latest quarter public at t."""

    def f():
        from veyra.links import ownership
        from veyra.research.alphas.dx import _fl_own as O
        from veyra.research.alphas.rx import _own_build as b

        pos, fil = b.load()
        pas = fil.filter(pl.col("npos") > b.PASSIVE_MIN_POS).select(
            "filer_cik", "period", pl.lit(True).alias("pas")
        )
        x = pos.join(pas, on=["filer_cik", "period"], how="left").with_columns(
            pl.col("pas").fill_null(False)
        )
        agg = x.group_by("security_id", "period").agg(
            pl.col("value").filter(pl.col("pas")).sum().alias("pv"),
            pl.col("value").sum().alias("inst"))  # fmt: skip
        agg = O.with_mcap_q(agg, ownership.quarter_mcaps())
        agg = agg.with_columns((pl.col("pv") / pl.col("mcap")).clip(0.0, 1.0).alias("ps"))
        return O.lay_quarters(p, agg, "ps")

    return D.cached(p, "passive_share", f)


def _f3_trade(p, c) -> np.ndarray:
    """(T, N) expected index trade at the next rebalance, in days of volume: change in log
    shares (company market cap / close) since the previous rebalance session, clipped to
    +-0.5, x passive ownership share x market cap / 21-session dollar volume; NaN outside
    the rows of a rebalance's window."""

    def f():
        mc = c.fund("mcap")
        with np.errstate(invalid="ignore", divide="ignore"):
            lsh = np.log(np.where((mc > 0) & (p.close > 0), mc / p.close, np.nan))
        ps = passive_share(p)
        dv = c.dv_mean(21)
        rr = rebalance_rows(p)
        out = np.full((p.T, p.N), np.nan)
        for k in range(1, len(rr)):
            r_prev, r = rr[k - 1], rr[k]
            lo = max(r - 30, r_prev + 1)
            ref = lsh[r_prev]
            for t in range(lo, min(r + 30, p.T)):
                src = min(t, r - 1)  # share counts known before the rebalance session
                dl = np.clip(lsh[src] - ref, -0.5, 0.5)
                with np.errstate(invalid="ignore", divide="ignore"):
                    out[t] = dl * ps[src] * mc[src] / dv[src]
        return out

    return c.get("fl_f3_trade", lambda: D.cached(p, "f3_trade", f))


def _f3(p, c, k):
    tr = _f3_trade(p, c)
    out = np.where(c.univ, 0.0, np.nan)
    for r in rebalance_rows(p):
        out[max(r - k, 0) : r] = tr[max(r - k, 0) : r]
        out[r : r + k] = -tr[r : r + k]
    return np.where(np.isfinite(out), out, np.where(c.univ, 0.0, np.nan))


GRIDS["index_share_rebal"] = D.grid(
    "index_share_rebal", "F3",
    lambda k: "Quarterly index share-count rebalance: expected passive trade (share change "
    "since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long "
    f"over the {k} sessions before the third Friday of Mar/Jun/Sep/Dec, short the {k} after",
    _f3, (5, 10, 20), 10, "k", horizon="1-3w")  # fmt: skip


# --------------------------------------------------------------------------- L1


_L1: dict = {}


def _l1_graph(p, c):
    """The co-action graph (kept per process; a Graph is not an array for ``Ctx``)."""
    if "g" not in _L1:
        from veyra.research import relations
        from veyra.research.alphas.dx import _fl_l1 as L

        _L1["g"] = relations.from_edges(p, L.edges(), "fl_l1_coaction", k=10,
                                        max_age_days=45)  # fmt: skip
    return _L1["g"]


def _l1(p, c, w):
    def f():
        from veyra.research import relations

        G = _l1_graph(p, c)
        x = relations.peer_mean(G, ops.ts_sum(c.lr, w))
        xs = [ops.ts_sum(c.lr, w), ops.ts_sum(c.ind_lr, w)]
        return relations.cs_resid(x, xs, c.univ)

    return c.get(f"fl_l1_{w}", lambda: D.cached(p, f"l1_peer_orth_{w}", f))


GRIDS["analyst_coaction_graph"] = D.grid(
    "analyst_coaction_graph", "L1",
    lambda w: "Analyst co-action graph (same broker acting on both names the same session, "
    f"Benzinga rating items, trailing 24 months, top 10): peers' {w}-session return, "
    "orthogonalised to own and SIC2 returns",
    _l1, (10, 21, 42), 21, "w", horizon="1m")  # fmt: skip


# --------------------------------------------------------------------------- L3

STAKES = config.DATA_DIR / "clean" / "sec" / "stakes_filings.parquet"


def stake_holder_edges(p, max_stakes: int = 20) -> pl.DataFrame:
    """Month-end edges holder -> held company (``relations.from_edges`` format) for 5% stakes
    (13D/13G) filed by companies that are themselves panel securities (filer CIK = the
    security's CIK): a stake is live if its latest filing known by the month end reports at
    least 5% and is at most 400 days old; filers with more than ``max_stakes`` live stakes
    (asset managers) are left out. Weight = percent / 100. Known the session after m."""
    from veyra.links import common

    cik2sid: dict[str, list[str]] = {}
    for j, ck in enumerate(p.cik):
        if ck:
            cik2sid.setdefault(ck.lstrip("0"), []).append(p.ids[j])
    s = (pl.read_parquet(STAKES, columns=["security_id", "known", "filer_cik", "percent",
                                          "below5"])
         .filter(pl.col("security_id").is_not_null() & pl.col("filer_cik").is_not_null()
                 & pl.col("known").is_not_null())
         .with_columns(pl.col("filer_cik").str.strip_chars_start("0").alias("fc"))
         .filter(pl.col("fc").is_in(list(cik2sid))).sort("known"))  # fmt: skip
    ends = sorted({common.month_end(d) for d in p.dates.astype("datetime64[D]").astype(object)})
    out = []
    from datetime import date, timedelta

    for m in ends:
        if m > P.LAST_MONTH_END or m < date(2005, 1, 31):
            continue
        last = (s.filter(pl.col("known") <= m).group_by("fc", "security_id")
                .agg(pl.all().sort_by("known").last())
                .filter((pl.col("known") >= m - timedelta(days=400))
                        & ~pl.col("below5").fill_null(False)
                        & (pl.col("percent").fill_null(5.0) >= 5.0)))  # fmt: skip
        n = last.group_by("fc").len()
        last = last.join(n.filter(pl.col("len") <= max_stakes), on="fc")
        rows = []
        for r in last.iter_rows(named=True):
            for hid in cik2sid[r["fc"]]:
                if hid != r["security_id"]:
                    rows.append((hid, r["security_id"], min(r["percent"] or 5.0, 100.0) / 100))
        if rows:
            e = pl.DataFrame(rows, schema=["src_id", "dst_id", "weight"], orient="row")
            out.append(e.with_columns(pl.lit(m).alias("period"),
                                      pl.lit(common.session_after(m)).alias("known")))  # fmt: skip
    return pl.concat(out)


_L3: dict = {}


def _l3(p, c, w):
    def f():
        from veyra.research import relations as R

        if "g" not in _L3:
            _L3["g"] = R.from_edges(p, stake_holder_edges(p), "fl_l3_stakes", k=None,
                                    max_age_days=45)  # fmt: skip
        G = _L3["g"]
        mc = c.fund("mcap")
        res = c.lr - c.beta * np.log1p(c.mkt)[:, None]
        rw = ops.ts_sum(res, w)
        # stake value contribution: sum_j pct_ij x mcap_j / mcap_i x r_j
        num = R.peer_mean(G, rw * mc, normalize=False)
        with np.errstate(invalid="ignore", divide="ignore"):
            x = num / mc
            share = R.peer_mean(G, mc, normalize=False) / mc
        x = np.where(share >= 0.05, x, np.nan)
        y = R.cs_resid(x, [rw, ops.ts_sum(c.lr, 5)], c.univ)
        return np.where(c.univ, np.nan_to_num(y), np.nan)

    return c.get(f"fl_l3_{w}", lambda: D.cached(p, f"l3_{w}", f))


# L3 is not registered: in our universe almost no holder's live 5% stakes in other panel
# members reach 5% of its own market cap (the smoke build was zero everywhere: the filers that
# match panel CIKs are mostly banks and brokers filing 13Gs), so the signal is empty.


# --------------------------------------------------------------------------- L9


def credit_resid(p) -> np.ndarray:
    """(T,) credit return beyond the market: HYG minus IEF log return, residual on SPY over
    the trailing 252 sessions (beta through t-1)."""
    lg = {k: np.log1p(v) for k, v in etf_returns(p).items()}
    credit = lg["HYG"] - lg["IEF"]
    bm = ops.delay(ops.ts_beta(credit[:, None], lg["SPY"], 252, 120), 1)[:, 0]
    return credit - bm * lg["SPY"]


def _l9(p, c, w):
    cres = c.get("fl_l9_cres", lambda: credit_resid(p))
    b = c.get(
        "fl_l9_beta",
        lambda: D.cached(p, "l9_beta", lambda: ops.delay(ops.ts_beta(c.rel_lr, cres, 252, 120), 1)),
    )
    shock = ops.ts_sum(cres[:, None], w, w)[:, 0]
    lev = c.fund("liabilities") / c.fund("assets")
    lr = c.rank(lev) + 0.5  # 0..1, high = levered; missing leverage counts as the median
    return b * shock[:, None] * np.where(np.isfinite(lr), lr, 0.5)


GRIDS["credit_to_equity"] = D.grid(
    "credit_to_equity", "L9",
    lambda w: "Credit to equity: beta of the SIC2-relative return on the credit return "
    "(HYG minus IEF, residual on SPY) x that credit return over the last "
    f"{w} sessions x leverage rank (liabilities/assets)",
    _l9, (1, 3, 5), 3, "w", horizon="1-5d")  # fmt: skip
