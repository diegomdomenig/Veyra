"""13F builders for the FL ownership ideas (dx/fl_own.py): holder-pressure cuts (O2),
hedge-fund ownership from Form ADV (O1), disclosed options (O4).

Everything is read through ``rx/_own_build`` (read only): its positions cache
(``_own_build.POS_PATH``, under ``rx.cache_dir("rx_own", ...)``: share rows, options and suspect
rows out) and quarter windows. A quarter's holdings apply from ``ownership.snapshot_date(q)`` (the second
session after the 45-day filing deadline) until the next quarter's, at most 130 sessions:
nothing is used before every regular report for the quarter was due and public.

**Holder pressure, generalised.** The parent ``rx_own_press_peer21`` is, for stock i,

    sum_f Own_fi (S_f - W_fi x_i) / sum_f Own_fi (D_f - W_fi ok_i)

with Own_fi = V_fi / MC_i (share of i that filer f owns), W_fj = V_fj / AUM_f (portfolio
weight), S_f = sum_j W_fj x_j and D_f = sum_j W_fj over names with data: each holder's
leave-one-out portfolio return, weighted by how much of i it owns. :func:`press_cuts` adds
holder weights g(t, f) and pair weights h(f, i) to that formula, computing the four
pre-registered O2 cuts in one pass.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _fl_data as D
from veyra.research.panel import LOOKBACK_SESSIONS

CUTS = ("neg", "fastconc", "liqbook", "all")


def _pct(v: np.ndarray) -> np.ndarray:
    """Percentile rank in (0, 1] of the finite values (NaN stays NaN)."""
    out = np.full(v.shape, np.nan)
    ok = np.isfinite(v)
    if ok.sum() == 0:
        return out
    r = np.argsort(np.argsort(v[ok]))
    out[ok] = (r + 1) / ok.sum()
    return out


def _book_liq_pct(V, dv: np.ndarray) -> np.ndarray:
    """Sparse-like dense (filers, names) array: for each filer, each held name's percentile
    of dollar volume among the filer's held names (1 = most liquid), 0 where not held."""
    V = V.tocsr()
    out = np.zeros(V.shape)
    for f in range(V.shape[0]):
        a, b = V.indptr[f], V.indptr[f + 1]
        if b <= a:
            continue
        cols = V.indices[a:b]
        d = dv[cols]
        d = np.where(np.isfinite(d), d, 0.0)
        r = np.argsort(np.argsort(d))
        out[f, cols] = (r + 1) / (b - a)
    return out


def press_cuts(p, c, ws: tuple[int, ...]) -> dict[tuple[str, int], np.ndarray]:
    """{(cut, w): (T, N) pressure} for every cut in ``CUTS`` and lookback in ``ws``, over the
    active filers (<= 500 positions), as the parent.

    - ``all``: the parent formula (all active holders).
    - ``neg``: only holders whose whole-portfolio w-session return is negative in the
      numerator, every holder in the denominator (the negative part of the pressure).
    - ``fastconc``: holder weight = percentile of portfolio Herfindahl x percentile of
      quarter-on-quarter turnover among active filers (filers without a turnover are out).
    - ``liqbook``: pair weight = the stock's weight in the holder's book x its dollar-volume
      percentile within the book (63-session mean before the quarter's first session).
    """
    from veyra.research import ops
    from veyra.research.alphas.rx import _own_build as b

    _, fil = b.load()
    xs = {w: ops.ts_sum(c.lr, w) for w in ws}
    outs = {(k, w): np.full((p.T, p.N), np.nan, dtype=np.float32) for k in CUTS for w in ws}
    dv63 = c.dv_mean(63)
    form = np.flatnonzero(p.formation)
    import logging
    import time

    log = logging.getLogger(__name__)
    t0 = time.time()
    for r0, r1, Q in b.quarters(p):
        log.info("press_cuts: rows %d-%d, %.0fs", r0, r1, time.time() - t0)
        rows = Q._rows_of("active")
        if rows.size == 0:
            continue
        V = Q.V[rows]
        aum = Q.aum[rows]
        fq = fil.filter(pl.col("period") == _period_of(Q, fil, r0, p))
        st = dict(zip(fq["filer_cik"].to_list(), zip(fq["hhi"].to_list(),
                                                     fq["turnover"].to_list(), strict=True),
                      strict=True))  # fmt: skip
        hh = np.array([st.get(int(f), (np.nan, np.nan))[0] for f in Q.filers[rows]], float)
        to = np.array([st.get(int(f), (np.nan, np.nan))[1] for f in Q.filers[rows]], float)
        to = np.where(to == to, to, np.nan)
        gfc = np.nan_to_num(_pct(hh) * _pct(to))
        liq_all = _book_liq_pct(V, dv63[max(r0 - 1, 0)][Q.cols])
        mc = np.where(np.isfinite(Q.mc), Q.mc, np.inf)
        cuts = [r0] + [int(f) + 1 for f in form if r0 <= f < r1 - 1] + [r1]
        for a, bb in zip(cuts[:-1], cuts[1:], strict=True):
            if bb <= a:
                continue
            sel = np.flatnonzero(p.member[a][Q.cols])
            if sel.size < 10:
                continue
            cm = Q.cols[sel]
            Vs = V[:, sel].toarray()
            Own = Vs / mc[sel][None, :]
            W = Vs / np.where(aum > 0, aum, np.inf)[:, None]
            # same-company pairs: the parent zeroes them; a holder's other share class is
            # dropped from its book for that stock only in the parent - here a CIK's other
            # lines stay in the book (small: a few dozen dual-class companies)
            OW = Own * W
            Hl = W * liq_all[:, sel]
            HlOwn = Hl * Own
            HlOwnW = HlOwn * W
            OwnG = Own * gfc[:, None]
            OwnGW = OwnG * W
            for w in ws:
                X = xs[w][a:bb][:, cm]
                ok = np.isfinite(X)
                X0 = np.where(ok, X, 0.0)
                okf = ok.astype(np.float64)
                S = X0 @ W.T  # rows x filers
                Dn = okf @ W.T
                with np.errstate(invalid="ignore", divide="ignore"):
                    P = np.where(Dn > 0, S / Dn, np.nan)
                # all
                num = S @ Own - X0 * (np.ones_like(S) @ OW)
                den = Dn @ Own - okf * (np.ones_like(S) @ OW)
                _put(outs[("all", w)], a, bb, cm, num, den, ok)
                # neg (all holders in the denominator)
                G = (P < 0).astype(np.float64)
                num_n = (G * S) @ Own - X0 * (G @ OW)
                _put(outs[("neg", w)], a, bb, cm, num_n, den, ok)
                # fastconc
                num_f = S @ OwnG - X0 * (np.ones_like(S) @ OwnGW)
                den_f = Dn @ OwnG - okf * (np.ones_like(S) @ OwnGW)
                _put(outs[("fastconc", w)], a, bb, cm, num_f, den_f, ok)
                # liqbook
                num_l = S @ HlOwn - X0 * (np.ones_like(S) @ HlOwnW)
                den_l = Dn @ HlOwn - okf * (np.ones_like(S) @ HlOwnW)
                _put(outs[("liqbook", w)], a, bb, cm, num_l, den_l, ok)
    return outs


def _period_of(Q, fil: pl.DataFrame, r0: int, p) -> object:
    """Report period of quarter object Q (the rx cache keys quarters by period)."""
    from veyra.research.alphas.rx import _own_build as b

    for q, obj in b._Q.items():
        if obj is Q:
            return q
    raise KeyError("quarter not found")


def _put(out, a, b, cm, num, den, ok) -> None:
    with np.errstate(invalid="ignore", divide="ignore"):
        v = np.where(den > 1e-12, num / den, np.nan)
    out[a:b, cm] = v


def press(p, c, cut: str, w: int, ws: tuple[int, ...]) -> np.ndarray:
    """Cached (cut, w) pressure panel; all cuts and ``ws`` are built together."""
    pt = price_tag(p)  # built from returns and dollar volume
    name = f"press_{cut}_{w}_{pt}"
    if not D.path(p, name).exists():
        for (k, ww), arr in press_cuts(p, c, ws).items():
            D.cached(p, f"press_{k}_{ww}_{pt}", lambda arr=arr: arr)
    return D.cached(p, name, lambda: press_cuts(p, c, ws)[(cut, w)])


# --------------------------------------------------------------------------- quarterly layers

ADV_CLASS = D.config.DATA_DIR / "clean" / "sec" / "adv" / "filer_class_13f.parquet"
ADV_HF_QUESTION = np.datetime64("2011-11-05")  # before it hedge funds sit in private_fund


def lay_quarters(p, df: pl.DataFrame, col: str, max_age: int | None = None) -> np.ndarray:
    """(T, N) from a per-(security_id, period) table: each period's value applies from its
    snapshot session (``ownership.snapshot_date``) until the next period's snapshot, at most
    ``max_age`` sessions (default the rx cap, 130). Securities absent in a period get NaN."""
    from veyra.research.alphas.rx import _own_build as b

    periods = sorted(df["period"].unique().to_list())
    out = np.full((p.T, p.N), np.nan)
    pos = {s: i for i, s in enumerate(p.ids)}
    for q, r0, r1 in b.windows(p, periods):
        if max_age is not None:
            r1 = min(r1, r0 + max_age)
        d = df.filter(pl.col("period") == q)
        cols = np.array([pos.get(s, -1) for s in d["security_id"].to_list()], dtype=np.int64)
        v = d[col].cast(pl.Float64).to_numpy()
        ok = cols >= 0
        out[r0:r1, cols[ok]] = v[ok][None, :]
    return out


def adviser_classes(*more: str) -> pl.DataFrame:
    """(filer_cik, period, known, adviser_type, *more) of the 13F filings matched to a Form ADV
    and known by their quarter's snapshot, by ``known``. An amendment filed later, sometimes
    years later under another adviser class, is not public yet when the quarter is used."""
    d = pl.read_parquet(ADV_CLASS, columns=["filer_cik", "period", "known", "adviser_type", *more])
    d = d.filter(pl.col("adviser_type").is_not_null()).join(_snapshots(d), on="period")
    return d.filter(pl.col("known") <= pl.col("snap_")).drop("snap_").sort("known", "adviser_type")


def _snapshots(d: pl.DataFrame) -> pl.DataFrame:
    """(period, snap_): the snapshot session of every quarter in ``d``."""
    from veyra.links import ownership

    q = d["period"].drop_nulls().unique().to_list()
    return pl.DataFrame({"period": q, "snap_": [ownership.snapshot_date(x) for x in q]},
                        schema={"period": d.schema["period"], "snap_": pl.Date})  # fmt: skip


def hf_filers() -> pl.DataFrame:
    """(filer_cik, period, hf) for 13F filings matched to a Form ADV: ``hf`` when the
    adviser's latest ADV known at the 13F filing classes it ``hedge_fund``, or
    ``private_fund`` for ADVs from before the form asked about hedge funds (2011-11-05).
    Per (filer, period) the class at the latest filing ``adviser_classes`` gives."""
    d = adviser_classes("adv_known")
    hf = (pl.col("adviser_type") == "hedge_fund") | (
        (pl.col("adviser_type") == "private_fund")
        & (pl.col("adv_known") < pl.lit(ADV_HF_QUESTION.item()))
    )
    return d.group_by("filer_cik", "period").agg(hf.last().alias("hf"))


def hf_share(p) -> np.ndarray:
    """(T, N) share of the company's market cap held by hedge-fund 13F filers (Form ADV
    class), as of the latest quarter public at t (0 where no hedge fund reports it)."""

    def f():
        from veyra.links import ownership
        from veyra.research.alphas.rx import _own_build as b

        pos, _ = b.load()
        cls = hf_filers()
        x = pos.join(cls, on=["filer_cik", "period"], how="left").with_columns(
            pl.col("hf").fill_null(False)
        )
        agg = x.group_by("security_id", "period").agg(
            pl.col("value").filter(pl.col("hf")).sum().alias("hfv"),
            pl.col("value").sum().alias("inst"),
        )
        agg = with_mcap_q(agg, ownership.quarter_mcaps())
        agg = agg.with_columns((pl.col("hfv") / pl.col("mcap")).clip(0.0, 1.0).alias("hfs"))
        return lay_quarters(p, agg, "hfs")

    return D.cached(p, "hf_share", f)


def with_mcap_q(agg: pl.DataFrame, mcap: pl.DataFrame) -> pl.DataFrame:
    """Add ``mcap`` per (security_id, period) to a table with ``inst`` (total 13F value of
    the security that quarter): our market cap where known, else ``inst`` over the quarter's
    median ratio of 13F value to market cap (``ownership.with_mcap``'s rule, per period, over
    the securities that had been members by the period's snapshot, ``seen_by_then``)."""
    from veyra.links import ownership

    agg = seen_by_then(agg)
    m = agg.join(mcap.select("security_id", "period", "mcap"), on=["security_id", "period"],
                 how="left")  # fmt: skip
    ok = pl.col("mcap").is_not_null() & (pl.col("mcap") > 0)
    rat = (
        m.filter(ok & pl.col("seen"))
        .group_by("period")
        .agg((pl.col("inst") / pl.col("mcap")).median().alias("ratio"), pl.len().alias("nb"))
    )
    m = m.join(rat, on="period", how="left").with_columns(
        pl.when(pl.col("nb").fill_null(0) >= 20).then(pl.col("ratio"))
        .otherwise(ownership.INST_SHARE).alias("ratio")
    )  # fmt: skip
    m = m.with_columns(
        pl.when(ok).then(pl.col("mcap")).otherwise(pl.col("inst") / pl.col("ratio")).alias("mcap")
    )
    return m.filter(pl.col("mcap").is_not_null() & (pl.col("mcap") > 0)).drop("ratio", "nb", "seen")


def seen_by_then(d: pl.DataFrame, p=None) -> pl.DataFrame:
    """Add ``seen``: the security had been a universe member by the snapshot of the row's
    ``period``. The 13F tables hold every security that is a member at some time, also years
    later: whatever compares the securities of a quarter takes these only. For a table of the
    securities of a panel ``p`` it is a member on its sessions that counts: one that left
    before the panel starts is in it only for coming back later."""
    from veyra.links import ownership

    if p is None:
        since = ownership.member_since()
    else:
        first = p.dates.astype("datetime64[D]")[np.argmax(p.member, axis=0)]
        since = pl.DataFrame({"security_id": list(p.ids), "since": first}).with_columns(
            pl.col("since").cast(pl.Date) - pl.duration(days=1))  # fmt: skip
        since = since.filter(pl.Series(np.asarray(p.member).any(axis=0)))
    return (
        d.join(_snapshots(d), on="period", how="left")
        .join(since, on="security_id", how="left")
        .with_columns((pl.col("since") < pl.col("snap_")).fill_null(False).alias("seen"))
        .drop("since", "snap_")
    )


def members_by(p, q) -> pl.Series:
    """Securities of ``p`` that had been universe members by the snapshot of report quarter
    ``q``: the positions table holds the later members too, so a filer's book (its weights and
    its return) is summed over these only."""
    from veyra.links import ownership

    snap = np.datetime64(ownership.snapshot_date(q), "D")
    r = int(np.searchsorted(p.dates.astype("datetime64[D]"), snap, side="right"))
    m = np.asarray(p.member[:r]).any(axis=0)
    return pl.Series("security_id", [s for s, x in zip(p.ids, m, strict=True) if x], pl.String)


# --------------------------------------------------------------------------- 13F options (O4)


def _effective_accessions(subs: pl.DataFrame, q, asof) -> pl.DataFrame:
    """``ownership.effective_rows`` on the submission list of one period: the latest full
    report known by ``asof`` per filer plus NEW HOLDINGS amendments known on or after it."""
    r = subs.filter((pl.col("period") == q) & (pl.col("known") <= asof))
    full = ~pl.col("amendment_type").fill_null("").eq("NEW HOLDINGS")
    base = (
        r.filter(full).sort("known", "accession").group_by("filer_cik")
        .agg(pl.col("accession").last().alias("base"), pl.col("known").last().alias("bk"))
    )  # fmt: skip
    adds = (
        r.filter(~full).join(base, on="filer_cik", how="left")
        .filter(pl.col("bk").is_null() | (pl.col("known") >= pl.col("bk")))
        .select("accession")
    )  # fmt: skip
    return pl.concat([base.select(pl.col("base").alias("accession")), adds])


def option_table() -> pl.DataFrame:
    """Per (security_id, period): call and put notional of active 13F filers (<= 500 share
    positions), all puts and "naked" puts (the filer reports no shares of the stock), the
    numbers of call and put filers and the total 13F share value ``inst``. Rows as public on
    the quarter's snapshot date (amendment rules as ``ownership.effective_rows``); suspect
    rows out; option value is the underlying's notional as reported."""
    from veyra.links import ownership
    from veyra.research.alphas.rx import _own_build as b

    pos, fil = b.load()
    src = ownership.holdings_sources()
    subs = (
        src.select("filer_cik", "period", "accession", "known", "amendment_type").unique()
        .collect(engine="streaming")
    )  # fmt: skip
    opt = (
        src.filter(pl.col("put_call").is_in(["CALL", "PUT"]) & ~pl.col("suspect").fill_null(False)
                   & (pl.col("value") > 0) & pl.col("security_id").is_not_null())
        .select("filer_cik", "period", "accession", "security_id", "put_call", "value")
        .collect(engine="streaming")
    )  # fmt: skip
    nodes = set(pos["security_id"].unique().to_list())
    out = []
    for q in sorted(pos["period"].unique().to_list()):
        asof = ownership.snapshot_date(q)
        acc = _effective_accessions(subs, q, asof)
        o = opt.filter(pl.col("period") == q).join(acc, on="accession", how="semi")
        o = o.filter(pl.col("security_id").is_in(nodes))
        act = fil.filter((pl.col("period") == q) & (pl.col("npos") <= 500))["filer_cik"]
        o = o.filter(pl.col("filer_cik").is_in(act.implode()))
        sh = pos.filter(pl.col("period") == q).select("filer_cik", "security_id",
                                                     pl.lit(True).alias("has_sh"))  # fmt: skip
        o = o.join(sh, on=["filer_cik", "security_id"], how="left").with_columns(
            pl.col("has_sh").fill_null(False)
        )
        g = o.group_by("security_id").agg(
            pl.col("value").filter(pl.col("put_call") == "CALL").sum().alias("call"),
            pl.col("value").filter(pl.col("put_call") == "PUT").sum().alias("put"),
            pl.col("value").filter((pl.col("put_call") == "PUT") & ~pl.col("has_sh")).sum()
            .alias("put_naked"),
            pl.col("filer_cik").filter(pl.col("put_call") == "CALL").n_unique().alias("n_call"),
            pl.col("filer_cik").filter(pl.col("put_call") == "PUT").n_unique().alias("n_put"),
        )  # fmt: skip
        inst = pos.filter(pl.col("period") == q).group_by("security_id").agg(
            pl.col("value").sum().alias("inst"))  # fmt: skip
        t = inst.join(g, on="security_id", how="left").fill_null(0).with_columns(
            pl.lit(q).alias("period"))  # fmt: skip
        out.append(t)
    return pl.concat(out, how="diagonal_relaxed")


_OPT: dict[str, pl.DataFrame] = {}


def option_table_cached() -> pl.DataFrame:
    """``option_table()`` cached on disk, named by the last 13F quarter it covers and the FL
    group's tables and code (``_cache.tag``; its rx positions are named by theirs)."""
    from veyra.research.alphas.dx import _cache as K
    from veyra.research.alphas.rx import _own_build as b

    if "t" not in _OPT:
        tag = K.tag("fl", D.VERSION)
        path = D.ROOT / f"option_table_v{D.VERSION}_{b.LAST_PERIOD:%Y%m}_{tag}.parquet"
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            option_table().write_parquet(path)
        _OPT["t"] = pl.read_parquet(path)
    return _OPT["t"]


def option_net(p, max_age: int, naked: bool = True) -> np.ndarray:
    """(T, N) (calls - puts) notional of active 13F filers over market cap, from the
    quarter's snapshot session for at most ``max_age`` sessions (0 where a stock has no
    option rows, NaN where it has no 13F rows); ``naked`` counts only puts of filers that
    hold no shares of the stock."""

    def f():
        from veyra.links import ownership

        t = with_mcap_q(option_table_cached(), ownership.quarter_mcaps())
        put = "put_naked" if naked else "put"
        t = t.with_columns(((pl.col("call") - pl.col(put)) / pl.col("mcap")).alias("net"))
        return lay_quarters(p, t, "net", max_age=max_age)

    return D.cached(p, f"opt_net_{'naked' if naked else 'all'}_{max_age}", f)


# --------------------------------------------------------------------------- O5, O6, O8


def quarter_prices(p) -> pl.DataFrame:
    """(security_id, period, px): split-adjusted price level (total-return index) at the last
    session on or before each quarter end, for quarter-on-quarter share-change estimates."""
    from veyra.research.alphas.rx import _own_build as b

    pos, _ = b.load()
    periods = sorted(pos["period"].unique().to_list())
    dates = p.dates.astype("datetime64[D]")
    lp = np.asarray(p.logp, dtype=np.float64)
    out = []
    for q in periods:
        r = int(np.searchsorted(dates, np.datetime64(q, "D"), side="right")) - 1
        if r < 0:
            continue
        v = lp[max(r - 5, 0) : r + 1]
        last = v[-1]
        for k in range(v.shape[0] - 2, -1, -1):  # a name without a bar that day: last bar
            last = np.where(np.isfinite(last), last, v[k])
        out.append(pl.DataFrame({"security_id": p.ids, "period": [q] * p.N, "lpx": last}))
    return pl.concat(out).filter(pl.col("lpx").is_finite())


def fast_flow(p) -> pl.DataFrame:
    """(security_id, period, flow, inst): net buying by fast filers in the quarter = sum over
    filers in the top tercile of trailing four-quarter mean turnover (at least three quarters
    known, active filers) that also filed the previous quarter, of value_q - value_{q-1} x
    price_q / price_{q-1} (dollar value of the change in split-adjusted shares)."""
    from veyra.research.alphas.rx import _own_build as b

    pos, fil = b.load()
    fil = fil.sort("filer_cik", "period").with_columns(
        pl.col("turnover").rolling_mean(4, min_samples=3).over("filer_cik").alias("to4")
    )
    px = quarter_prices(p)
    periods = sorted(pos["period"].unique().to_list())
    out = []
    for q0, q in zip(periods[:-1], periods[1:], strict=True):
        fq = fil.filter((pl.col("period") == q) & (pl.col("npos") <= 500)
                        & pl.col("to4").is_not_null())  # fmt: skip
        if fq.height < 30:
            continue
        cut = fq["to4"].quantile(2 / 3)
        fast = fq.filter(pl.col("to4") >= cut)["filer_cik"]
        both = fil.filter(pl.col("period") == q0)["filer_cik"]
        a = pos.filter((pl.col("period") == q) & pl.col("filer_cik").is_in(fast.implode())
                       & pl.col("filer_cik").is_in(both.implode())).select(
            "filer_cik", "security_id", "value")  # fmt: skip
        b0 = pos.filter((pl.col("period") == q0) & pl.col("filer_cik").is_in(fast.implode())
                        ).select("filer_cik", "security_id", pl.col("value").alias("v0"))  # fmt: skip
        j = a.join(b0, on=["filer_cik", "security_id"], how="full", coalesce=True).with_columns(
            pl.col("value").fill_null(0.0), pl.col("v0").fill_null(0.0)
        )
        j = j.filter(pl.col("filer_cik").is_in(both.implode()))
        pr = (px.filter(pl.col("period") == q).join(
            px.filter(pl.col("period") == q0).select("security_id", pl.col("lpx").alias("l0")),
            on="security_id").select("security_id", (pl.col("lpx") - pl.col("l0")).exp()
                                     .alias("g")))  # fmt: skip
        j = j.join(pr, on="security_id", how="inner")
        g = j.group_by("security_id").agg(
            (pl.col("value") - pl.col("v0") * pl.col("g")).sum().alias("flow")
        )
        inst = pos.filter(pl.col("period") == q).group_by("security_id").agg(
            pl.col("value").sum().alias("inst"))  # fmt: skip
        out.append(inst.join(g, on="security_id", how="left")
                   .with_columns(pl.col("flow").fill_null(0.0), pl.lit(q).alias("period")))  # fmt: skip
    return pl.concat(out)


def best_ideas(p, k: int) -> pl.DataFrame:
    """(security_id, period, score, inst): per active filer, the k positions with the largest
    volatility-scaled tilt (portfolio weight minus the stock's market-cap weight within the
    filer's holdings of ``members_by`` then, over its 63-session volatility before the
    snapshot); per stock, the
    number of filers with it among their top k over the number of active filers holding it."""
    from veyra.links import ownership
    from veyra.research.alphas.rx import _own_build as b

    pos, fil = b.load()
    mc = ownership.quarter_mcaps()
    lr = np.log1p(np.asarray(p.ret, dtype=np.float64))
    out = []
    periods = sorted(pos["period"].unique().to_list())
    dates = p.dates.astype("datetime64[D]")
    for q in periods:
        snap = np.datetime64(ownership.snapshot_date(q), "D")
        r = int(np.searchsorted(dates, snap)) - 1
        if r < 63 or r >= p.T:
            continue
        with np.errstate(invalid="ignore"):
            vol = np.nanstd(lr[r - 62 : r + 1], axis=0)
        vt = pl.DataFrame({"security_id": p.ids, "vol": vol}).filter(
            pl.col("vol").is_finite() & (pl.col("vol") > 0)
        )
        act = fil.filter((pl.col("period") == q) & (pl.col("npos") <= 500))["filer_cik"]
        x = (pos.filter((pl.col("period") == q) & pl.col("filer_cik").is_in(act.implode())
                        & pl.col("security_id").is_in(members_by(p, q).implode()))
             .join(mc.filter(pl.col("period") == q).select("security_id", "mcap"),
                   on="security_id")
             .join(vt, on="security_id"))  # fmt: skip
        x = x.with_columns(
            (pl.col("value") / pl.col("value").sum().over("filer_cik")).alias("w"),
            (pl.col("mcap") / pl.col("mcap").sum().over("filer_cik")).alias("mw"),
        ).with_columns(((pl.col("w") - pl.col("mw")) / pl.col("vol")).alias("tilt"))
        x = x.with_columns(pl.col("tilt").rank("ordinal", descending=True).over("filer_cik")
                           .alias("rk"))  # fmt: skip
        g = x.group_by("security_id").agg(
            ((pl.col("rk") <= k).sum() / pl.len()).alias("score"), pl.len().alias("nh")
        )
        out.append(g.with_columns(pl.lit(q).alias("period")))
    return pl.concat(out)


def filing_events(p, k_aum: bool = True) -> np.ndarray:
    """(T, N) O5 event scores on the session each 13F report became public (the filer's last
    filing for the quarter by its snapshot date, whose holdings these are; ``known`` from the
    13F filing index): value of the
    filer's new positions (held now, absent from its previous quarter's report) over market
    cap, times the filer's AUM percentile among active filers; summed over filers."""

    def f():
        from veyra.links import ownership
        from veyra.research.alphas.rx import _own_build as b

        pos, fil = b.load()
        kn = pl.read_parquet(ADV_CLASS, columns=["filer_cik", "period", "known"]).with_columns(
            pl.col("known").cast(pl.Date)
        )
        mc = ownership.quarter_mcaps()
        periods = sorted(pos["period"].unique().to_list())
        rows = []
        for q0, q in zip(periods[:-1], periods[1:], strict=True):
            fq = fil.filter((pl.col("period") == q) & (pl.col("npos") <= 500)).with_columns(
                (pl.col("aum").rank() / pl.len()).alias("aum_pct")
            )
            prev = pos.filter(pl.col("period") == q0).select("filer_cik", "security_id")
            filed_prev = fil.filter(pl.col("period") == q0)["filer_cik"].unique()
            cur = pos.filter((pl.col("period") == q)
                             & pl.col("filer_cik").is_in(filed_prev.implode()))  # fmt: skip
            new = cur.join(prev, on=["filer_cik", "security_id"], how="anti")
            new = (new.join(fq.select("filer_cik", "aum_pct"), on="filer_cik")
                   .join(kn.filter((pl.col("period") == q)
                                   & (pl.col("known") <= ownership.snapshot_date(q)))
                         .group_by("filer_cik").agg(pl.col("known").max()), on="filer_cik")
                   .join(mc.filter(pl.col("period") == q).select("security_id", "mcap"),
                         on="security_id"))  # fmt: skip
            rows.append(new.select("security_id", "known",
                                   (pl.col("value") / pl.col("mcap") * pl.col("aum_pct"))
                                   .alias("s")))  # fmt: skip
        ev = pl.concat(rows)
        a = D.lay(p, ev.with_columns(pl.col("known").cast(pl.Date)), ["s"], "known",
                  agg="sum")["s"]  # fmt: skip
        return np.where(np.isfinite(a), a, 0.0)

    return D.cached(p, "o5_events", f)


def inst_value(p) -> np.ndarray:
    """(T, N) total dollar value of 13F share holdings (all filers), latest quarter public."""

    def f():
        from veyra.research.alphas.rx import _own_build as b

        pos, _ = b.load()
        agg = pos.group_by("security_id", "period").agg(pl.col("value").sum().alias("inst"))
        return lay_quarters(p, agg, "inst")

    return D.cached(p, "inst_value", f)


# --------------------------------------------------------------------------- O3

FILINGS_13F = D.config.DATA_DIR / "clean" / "sec" / "filings_13f.parquet"
LATE_DAYS = 90


def reveal_events(p) -> np.ndarray:
    """(T, N) O3 event scores on the ``known`` session of late NEW HOLDINGS amendments
    (filed more than ``LATE_DAYS`` after the period end, i.e. well after the 45-day deadline:
    positions released from confidential treatment, or late additions): revealed share-row
    value over market cap, summed over filers."""

    def f():
        from veyra.links import ownership

        fl = pl.read_parquet(FILINGS_13F, columns=["accession", "period", "filed",
                                                   "amendment_type", "known"])  # fmt: skip
        acc = fl.filter(
            (pl.col("amendment_type") == "NEW HOLDINGS")
            & ((pl.col("filed") - pl.col("period")).dt.total_days() > LATE_DAYS)
        )
        rows = (
            pl.scan_parquet(ownership.XML_PATH)
            .filter(pl.col("accession").is_in(acc["accession"].implode())
                    & pl.col("put_call").is_null() & ~pl.col("suspect").fill_null(False)
                    & pl.col("security_id").is_not_null() & (pl.col("value") > 0))
            .select("accession", "security_id", "period", "value")
            .collect()
        )  # fmt: skip
        rows = rows.join(acc.select("accession", "known"), on="accession")
        mc = ownership.quarter_mcaps()
        rows = rows.join(mc, on=["security_id", "period"], how="inner")
        ev = rows.select("security_id", pl.col("known").cast(pl.Date),
                         (pl.col("value") / pl.col("mcap")).alias("s"))  # fmt: skip
        a = D.lay(p, ev, ["s"], "known", agg="sum")["s"]
        return np.where(np.isfinite(a), a, 0.0)

    return D.cached(p, "o3_events", f)


def owner_share(p, kind: str) -> np.ndarray:
    """(T, N) share of market cap held by a filer group, latest quarter public: ``active``
    (<= 500 positions) or ``hiturn`` (active, turnover above the quarter's median)."""

    def f():
        from veyra.links import ownership
        from veyra.research.alphas.rx import _own_build as b

        pos, fil = b.load()
        act = fil.filter(pl.col("npos") <= 500)
        if kind == "active":
            g = act
        elif kind == "hiturn":  # active filers above the quarter's median turnover
            g = act.filter(pl.col("turnover") > pl.col("turnover").median().over("period"))
        else:
            raise ValueError(kind)
        g = g.select("filer_cik", "period", pl.lit(True).alias("g"))
        x = pos.join(g, on=["filer_cik", "period"], how="left").with_columns(
            pl.col("g").fill_null(False)
        )
        agg = x.group_by("security_id", "period").agg(
            pl.col("value").filter(pl.col("g")).sum().alias("gv"),
            pl.col("value").sum().alias("inst"))  # fmt: skip
        agg = with_mcap_q(agg, ownership.quarter_mcaps())
        agg = agg.with_columns((pl.col("gv") / pl.col("mcap")).clip(0.0, 1.0).alias("s"))
        return lay_quarters(p, agg, "s")

    return D.cached(p, f"owner_share_{kind}", f)


def breadth_change(p) -> pl.DataFrame:
    """(security_id, period, db): change in the number of 13F filers holding the stock
    between consecutive quarters, over filers that filed in both, as a share of them (by the
    filers table: the positions table lacks the filers that hold no member of any time)."""
    from veyra.research.alphas.rx import _own_build as b

    pos, fil = b.load()
    periods = sorted(pos["period"].unique().to_list())
    out = []
    for q0, q in zip(periods[:-1], periods[1:], strict=True):
        f0 = pos.filter(pl.col("period") == q0)
        f1 = pos.filter(pl.col("period") == q)
        a0, a1 = (fil.filter(pl.col("period") == x)["filer_cik"].to_list() for x in (q0, q))
        both = set(a0) & set(a1)
        bl = pl.Series(list(both), dtype=pos.schema["filer_cik"])
        n0 = f0.filter(pl.col("filer_cik").is_in(bl.implode())).group_by("security_id").len()
        n1 = f1.filter(pl.col("filer_cik").is_in(bl.implode())).group_by("security_id").len()
        j = n1.join(n0, on="security_id", how="full", coalesce=True, suffix="_0").fill_null(0)
        out.append(j.select("security_id", ((pl.col("len").cast(pl.Int64) - pl.col("len_0").cast(pl.Int64)) / len(both))
                            .alias("db"), pl.lit(q).alias("period")))  # fmt: skip
    return pl.concat(out)


def filer_quarter_returns(p, rel_lr: np.ndarray) -> pl.DataFrame:
    """(filer_cik, period, ret, r_end): each active filer's (npos 10..500) value-weighted
    SIC2-relative log return (``ctx.rel_lr``) of its reported positions of ``period`` (in
    ``members_by`` its snapshot) from the period's
    snapshot session close to the next period's snapshot session close (``r_end``, the row at
    whose close the return is known)."""

    def f():
        from veyra.research.alphas.rx import _own_build as b

        pos, fil = b.load()
        periods = sorted(pos["period"].unique().to_list())
        w = b.windows(p, periods)  # (q, r0, r1): q known from row r0 to r1
        # double precision: a whole-history running sum differenced over one quarter (in
        # float32, on the float32 panel, it lost about 1e-4 of a quarter's return)
        cum = np.vstack([np.zeros(p.N), np.cumsum(np.nan_to_num(rel_lr), axis=0, dtype=np.float64)])
        out = []
        for (q, r0, _), (_, r_next, _) in zip(w[:-1], w[1:], strict=True):
            # close r0 -> close r_next: cum rows are shifted by one
            R = cum[r_next + 1] - cum[r0 + 1]
            act = fil.filter((pl.col("period") == q) & pl.col("npos").is_between(10, 500))
            x = (pos.filter((pl.col("period") == q)
                            & pl.col("security_id").is_in(members_by(p, q).implode()))
                 .join(act.select("filer_cik"), on="filer_cik")
                 .join(pl.DataFrame({"security_id": p.ids, "R": R}), on="security_id"))  # fmt: skip
            g = x.group_by("filer_cik").agg(
                ((pl.col("value") * pl.col("R")).sum() / pl.col("value").sum()).alias("ret")
            )
            out.append(g.with_columns(pl.lit(q).alias("period"), pl.lit(r_next).alias("r_end")))
        return pl.concat(out)

    # rows and returns are the panel's: keyed by its sessions, securities and prices
    path = D.ROOT / D._key(p) / f"o7_filer_ret_v1_{price_tag(p)}.parquet"
    if path.exists():
        return pl.read_parquet(path)
    d = f()
    path.parent.mkdir(parents=True, exist_ok=True)
    d.write_parquet(path)
    return d


def skill_weighted(p, rel_lr: np.ndarray, L: int) -> pl.DataFrame:
    """(security_id, period, score): holdings-weighted mean of the holders' shrunk skill
    (sum of their last <= L realised quarterly returns over (n + 4), at least 4 quarters),
    using only returns realised by the period's snapshot (the quarter before ends there).

    Look-back cap (decision 12): the score of a period is used up to the last row of its
    window (``b.windows``), so only quarters whose holdings snapshot (the first row a quarter's
    return reads) lies within ``LOOKBACK_SESSIONS`` of that row count, by date: a filer with
    gaps in its filings never reaches further back than its last L quarters would."""
    from veyra.research.alphas.rx import _own_build as b

    fr = filer_quarter_returns(p, rel_lr)
    pos, fil = b.load()
    periods = sorted(pos["period"].unique().to_list())
    win = {q: (r0, r1) for q, r0, r1 in b.windows(p, periods)}
    first = pl.DataFrame({"period": list(win), "r_start": [v[0] for v in win.values()]},
                         schema={"period": fr.schema["period"], "r_start": pl.Int64})  # fmt: skip
    fr = fr.join(first, on="period", how="inner")
    out = []
    for q in periods:
        if q not in win:
            continue
        r0, r1 = win[q]
        h = fr.filter((pl.col("r_end") <= r0)
                      & (pl.col("r_start") >= r1 - 1 - LOOKBACK_SESSIONS)).sort("period")  # fmt: skip
        h = h.group_by("filer_cik").agg(pl.col("ret").tail(L).sum().alias("s"),
                                        pl.col("ret").tail(L).len().alias("n"))  # fmt: skip
        sk = h.filter(pl.col("n") >= 4).select(
            "filer_cik", (pl.col("s") / (pl.col("n") + 4)).alias("skill")
        )
        act = fil.filter((pl.col("period") == q) & pl.col("npos").is_between(10, 500))
        x = (pos.filter(pl.col("period") == q).join(act.select("filer_cik"), on="filer_cik")
             .join(sk, on="filer_cik"))  # fmt: skip
        g = (
            x.group_by("security_id")
            .agg(
                ((pl.col("value") * pl.col("skill")).sum() / pl.col("value").sum()).alias("score"),
                pl.len().alias("nh"),
            )
            .filter(pl.col("nh") >= 3)
        )
        out.append(g.with_columns(pl.lit(q).alias("period")))
    return pl.concat(out)


def flow_split(p) -> pl.DataFrame:
    """(security_id, period, F, U): per report quarter, a cross-sectional OLS of the stock's
    quarter log return (total-return index, quarter end to quarter end) on aggregate 13F net
    buying over market cap (this quarter's 13F value minus last quarter's value carried at
    the stock's return, over market cap; winsorised at 1/99%); F = fitted part, U = residual.
    Cut-offs and fit are those of the securities ``seen_by_then``.
    Everything is public at the quarter's 13F snapshot."""
    from veyra.links import ownership
    from veyra.research.alphas.rx import _own_build as b

    pos, _ = b.load()
    agg = pos.group_by("security_id", "period").agg(pl.col("value").sum().alias("inst"))
    agg = with_mcap_q(agg, ownership.quarter_mcaps())
    px = quarter_prices(p)
    d = agg.join(px, on=["security_id", "period"]).sort("security_id", "period")
    d = d.with_columns(
        pl.col("inst").shift(1).over("security_id").alias("inst0"),
        pl.col("lpx").shift(1).over("security_id").alias("lpx0"),
        pl.col("period").shift(1).over("security_id").alias("p0"),
    ).filter(pl.col("inst0").is_not_null()
             & ((pl.col("period") - pl.col("p0")).dt.total_days() < 100))  # fmt: skip
    d = (
        d.with_columns(
            (pl.col("lpx") - pl.col("lpx0")).alias("R"),
        )
        .with_columns(
            ((pl.col("inst") - pl.col("inst0") * pl.col("R").exp()) / pl.col("mcap")).alias("flow"),
        )
        .filter(pl.col("R").is_finite() & pl.col("flow").is_finite())
    )
    d = seen_by_then(d, p)
    at = lambda k, q: pl.col(k).filter(pl.col("seen")).quantile(q).over("period")  # noqa: E731
    d = d.with_columns(pl.col(k).clip(at(k, 0.01), at(k, 0.99)) for k in ("flow", "R"))
    out = []
    for (_q,), g in d.group_by(["period"]):
        s = g["seen"].to_numpy()
        if s.sum() < 100:
            continue
        x, y = g["flow"].to_numpy(), g["R"].to_numpy()
        X = np.column_stack([np.ones_like(x), x])
        beta, *_ = np.linalg.lstsq(X[s], y[s], rcond=None)
        F = beta[1] * (x - x[s].mean())
        out.append(
            g.select("security_id", "period").with_columns(
                pl.Series("F", F), pl.Series("U", y - X @ beta)
            )
        )
    return pl.concat(out).sort("security_id", "period")
