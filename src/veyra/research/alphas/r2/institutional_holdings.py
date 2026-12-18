"""Round-2 alphas from the institutional_holdings catalogue
(docs/alpha_research/ideas/institutional_holdings.md).

One section per thesis; each keeps its own helpers and ``ctx.get`` keys (prefix ``r2ow<id>_``).

OW1 ``skill_trade_follow``: a manager's information shows in what it *changes*. Managers whose
disclosed buys beat their disclosed sells over the quarter after disclosure keep doing so,
and their new trades are under-used. Each active 13F filer's quarterly trades (the change in
split-adjusted shares, valued at the quarter-end close) are weighted by its point-in-time
trade skill and summed per stock. Report: docs/alpha_research/reports/institutional_holdings/OW1.md.

Timing (decision 1; catalogue S0-S8). A filer's report for quarter q counts from
``k(f, q)``, the ``known`` session of its first full report (13F-HR original or restatement)
for q: the first session after the filing date from 2013-Q2 on, the acceptance day (before
15:30) in the text era. Its trades need its first full report for q-1, known by k(f, q).
Every price-based input of a trade is fixed at the quarter end (close, splits, market cap,
63-session dollar volume at the last session on or before q), long before k(f, q). Trade
skill uses sector-relative returns over S(q)+1 .. S(q+1) (S = the second session after the
45-day deadline) and is usable from row S(q+1)+1. Filings known after 2023-12-31 are never
read.

Look-back (decision 12): with L = 12 quarters of track record, a score reads holdings at most
L + 2 quarters and about 50 days back (about 3.7 years, 930 sessions): the oldest trade in
the skill window needs the report of quarter q_new - L, and an epoch's skill is used until
the next epoch, S(q_new + 2) + 1. A live trade ends at most 200 calendar days after its
quarter end (``ROLL``). L <= 12 keeps every score within the 1,008-session cap.
"""

from __future__ import annotations

import bisect
from dataclasses import dataclass
from datetime import date, timedelta

import numpy as np
import polars as pl
from scipy import sparse

from veyra import config
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "OW"
LAST_KNOWN = date(2023, 12, 31)  # never read filings known from 2024 on


# =========================================================================================
# OW1 · skill_trade_follow
# =========================================================================================

_OW1_XML = config.DATA_DIR / "clean" / "sec" / "holdings_13f.parquet"
_OW1_TEXT = config.DATA_DIR / "clean" / "sec" / "13f_text" / "holdings_13f_text.parquet"
_OW1_TEXT_LAST = date(2013, 3, 31)  # text-era report periods end here (S1)
_OW1_FIRST = date(2007, 12, 31)  # first report quarter read (trades from 2008-Q1)
_OW1_ACT = (10, 500)  # S3: ACT filers, mapped share positions
_OW1_CONC = (10, 60)  # S3: CONC filers
_OW1_MIN_N = 6  # S8: at least 6 quarters of trade returns
_OW1_MAX_AGE = 200  # ROLL: a report counts until 200 calendar days after its quarter end
_OW1_TAU_CLIP = 0.2  # a filer's trade as a fraction of the company, clipped (data guard)
_OW1_MIN_GROUP = 8  # S6: sector mean needs 8 member returns, else the market mean
_OW1_MEMO: dict[tuple, _Ow1Base] = {}


def _ow1_quarter_ends(last: date) -> list[date]:
    out, y, m = [], _OW1_FIRST.year, _OW1_FIRST.month
    while True:
        q = date(y + m // 12, m % 12 + 1, 1) - timedelta(days=1)
        if q > last:
            return out
        out.append(q)
        m += 3
        if m > 12:
            y, m = y + 1, m - 12


def _ow1_snapshot(q: date) -> date:
    """S(q): the second session after the 45-day filing deadline (``ownership.snapshot_date``)."""
    from veyra.links import ownership

    return ownership.snapshot_date(q)


def _ow1_rows(q: date, last: date) -> pl.DataFrame:
    """Share rows of every filer's first full report for quarter ``q`` (S1, S2 at k(f, q)):
    ``filer``, ``sid``, ``shares``, ``value``, ``known``. Options, principal amounts and
    ``suspect`` rows out; nothing known after ``last``."""
    path = _OW1_TEXT if q <= _OW1_TEXT_LAST else _OW1_XML
    r = (
        pl.scan_parquet(path)
        .filter(
            (pl.col("period") == q)
            & (pl.col("known") <= last)
            & pl.col("security_id").is_not_null()
            & pl.col("put_call").is_null()
            & ~pl.col("suspect").fill_null(False)
            & (pl.col("sh_prn").fill_null("SH") != "PRN")
            & (pl.col("value") > 0)
            & (pl.col("shares") > 0)
        )
        .select(
            pl.col("filer_cik").cast(pl.Int64).alias("filer"),
            "known",
            "accession",
            pl.col("amendment_type").cast(pl.String),
            pl.col("security_id").alias("sid"),
            pl.col("shares").cast(pl.Float64),
            pl.col("value").cast(pl.Float64),
        )  # fmt: skip
        .filter(pl.col("amendment_type").fill_null("") != "NEW HOLDINGS")
        .collect()
    )
    first = (
        r.select("filer", "known", "accession")
        .unique()
        .sort("filer", "known", "accession")
        .unique("filer", keep="first")
        .select("accession")
    )
    return (
        r.join(first, on="accession", how="semi")
        .group_by("filer", "sid")
        .agg(pl.col("shares").sum(), pl.col("value").sum(), pl.col("known").first())
    )


@dataclass
class _Ow1Base:
    """Per report quarter j (``qs[j]``): filer statistics, the trades of filers with
    consecutive reports, and their trade returns.

    - ``meta``: filer, j, known row ``a`` (first session on or after ``known``), ``known``,
      ``npos``, ``aum``, ``has_trade``.
    - ``tr[j]``: (filers_j, N) CSR of trade dollars T_fi (panel columns only) with
      ``tr_f[j]`` its filer CIKs; ``mc[j]``, ``dv[j]`` (N,) market cap and 63-session mean
      dollar volume at the quarter end.
    - ``rt``: filer, j, ``rt`` (trade-portfolio return), ``rb`` (book return), known from
      row ``e`` = S(q_{j+1}) + 1.
    - ``snap_row[j]``: row of S(q_j) (T when after the panel).
    """

    qs: list[date]
    meta: pl.DataFrame
    tr: list
    tr_f: list
    aum_f: list
    mc: list
    dv: list
    rt: pl.DataFrame
    snap_row: np.ndarray
    epoch_row: np.ndarray


def _ow1_sector_rel(p, c: Ctx) -> np.ndarray:
    """S6: ``ar`` = return minus the equal-weighted mean of members in the same 2-digit SIC
    (at least 8 with a return, else all members); ``ret_suspect`` bars NaN. float64."""
    r = np.where(p.suspect, np.nan, p.ret).astype(np.float64)
    sic, mem = c.sic, p.member
    out = np.full(r.shape, np.nan)
    for t in range(r.shape[0]):
        ok = mem[t] & np.isfinite(r[t]) & (sic[t] >= 0)
        if not ok.any():
            continue
        g = sic[t, ok].astype(np.int64)
        s = np.bincount(g, weights=r[t, ok], minlength=100)
        n = np.bincount(g, minlength=100)
        mkt = r[t, ok].mean()
        with np.errstate(invalid="ignore", divide="ignore"):
            gm = np.where(n >= _OW1_MIN_GROUP, s / np.maximum(n, 1), mkt)
        gi = sic[t].astype(np.int64)
        out[t] = r[t] - np.where(gi >= 0, gm[np.clip(gi, 0, None)], mkt)
    return out


def _ow1_base(p, c: Ctx, last: date | None = None) -> _Ow1Base:
    key = (id(p.ret), id(p.close), p.T, p.N, str(p.dates[0]), str(p.dates[-1]), last)
    if key in _OW1_MEMO:
        return _OW1_MEMO[key]
    _OW1_MEMO.clear()
    dates = p.dates.astype("datetime64[D]")
    end = dates[-1].astype(object)
    last = min(LAST_KNOWN, end) if last is None else min(last, LAST_KNOWN, end)
    qs = _ow1_quarter_ends(last)
    col = {s: i for i, s in enumerate(p.ids)}
    T, N = p.T, p.N
    qrow = np.searchsorted(dates, np.array(qs, dtype="datetime64[D]"), side="right") - 1
    snaps = [_ow1_snapshot(q) for q in qs]
    snap_row = np.searchsorted(dates, np.array(snaps, dtype="datetime64[D]"), side="left")
    snap_row = np.where(np.array(snaps, dtype="datetime64[D]") <= dates[-1], snap_row, T)

    # quarter-end inputs: close, cumulative split factor, market cap, dollar volume
    close = np.asarray(p.close, dtype=np.float64)
    spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0).astype(np.float64)
    lspl = np.cumsum(np.log(spl), axis=0)
    mcap = c.fund("mcap")
    dv63 = c.dv_mean(63)

    # sector-relative returns, cumulated to the snapshot rows
    ar = np.nan_to_num(_ow1_sector_rel(p, c))
    car = np.cumsum(ar, axis=0)
    del ar
    car_at = {int(r): car[r].copy() for r in set(snap_row.tolist()) if r < T}
    del car

    metas, trs, tr_fs, aums, mcs, dvs, rts = [], [], [], [], [], [], []
    prev = prox = None
    for j, q in enumerate(qs):
        rows = _ow1_rows(q, last)
        st = rows.group_by("filer").agg(
            pl.len().alias("npos"), pl.col("value").sum().alias("aum"), pl.col("known").first()
        )
        rows = rows.with_columns(
            pl.col("sid").replace_strict(col, default=-1, return_dtype=pl.Int64).alias("col")
        ).filter(pl.col("col") >= 0)
        rq = int(qrow[j])
        if rq < 0:
            mc_q = np.full(N, np.nan)
            cl_q = np.full(N, np.nan)
            dv_q = np.full(N, np.nan)
            ls_q = np.zeros(N)
        else:
            mc_q = np.asarray(mcap[rq], dtype=np.float64)
            cl_q = close[rq]
            dv_q = np.asarray(dv63[rq], dtype=np.float64)
            ls_q = lspl[rq]
        # market cap where ours is missing: the security's 13F value in the reports of
        # q-1 known by S(q-1) (all public before any report for q), over that quarter's
        # median ratio of 13F value to market cap (``ownership.with_mcap``), carried to the
        # end of q with the price change (split-adjusted close)
        if prox is not None and rq >= 0:
            p_inst, p_cl, p_ls = prox
            est = p_inst * np.exp(ls_q - p_ls) * cl_q / p_cl
        else:
            est = np.full(N, np.nan)
        mc_q = np.where(np.isfinite(mc_q) & (mc_q > 0), mc_q,
                        np.where(np.isfinite(est) & (est > 0), est, np.nan))  # fmt: skip
        if rq >= 0:
            rs = rows.filter(pl.col("known") <= snaps[j])
            inst = np.zeros(N)
            np.add.at(inst, rs["col"].to_numpy(), rs["value"].to_numpy())
            mc0 = np.asarray(mcap[rq], dtype=np.float64)
            both = np.isfinite(mc0) & (mc0 > 0) & (inst > 0)
            ratio = float(np.median(inst[both] / mc0[both])) if both.sum() >= 20 else 0.7
            with np.errstate(invalid="ignore", divide="ignore"):
                prox = (np.where(inst > 0, inst / ratio, np.nan), cl_q, ls_q)
        mcs.append(mc_q)
        dvs.append(dv_q)

        st = st.with_columns(pl.lit(j).alias("j"))
        tr_f = np.zeros(0, dtype=np.int64)
        mat = sparse.csr_matrix((0, N))
        aum_f = np.zeros(0)
        if prev is not None and rq >= 0:
            prows, pst, ls_prev = prev
            ok_f = (
                st.select("filer", "known")
                .join(pst.select("filer", pl.col("known").alias("kp")), on="filer")
                .filter(pl.col("kp") <= pl.col("known"))
                .select("filer")
            )
            a = rows.join(ok_f, on="filer", how="semi").select("filer", "col", "shares")
            b = prows.join(ok_f, on="filer", how="semi").select(
                "filer", "col", pl.col("shares").alias("sp")
            )
            m = a.join(b, on=["filer", "col"], how="full", coalesce=True).with_columns(
                pl.col("shares").fill_null(0.0), pl.col("sp").fill_null(0.0)
            )
            cc = m["col"].to_numpy()
            fac = np.exp(ls_q[cc] - ls_prev[cc])  # splits over (q-1, q]
            tval = (m["shares"].to_numpy() - m["sp"].to_numpy() * fac) * cl_q[cc]
            keep = np.isfinite(tval) & (np.abs(tval) > 0)
            fil = m["filer"].to_numpy()[keep]
            tr_f, inv = np.unique(fil, return_inverse=True)
            mat = sparse.csr_matrix((tval[keep], (inv, cc[keep])), shape=(tr_f.size, N))
            mat.sum_duplicates()
            aum_map = dict(zip(st["filer"].to_list(), st["aum"].to_list(), strict=True))
            aum_f = np.array([aum_map[int(f)] for f in tr_f], dtype=np.float64)
        trs.append(mat)
        tr_fs.append(tr_f)
        aums.append(aum_f)
        metas.append(st.with_columns(pl.col("filer").is_in(tr_f.tolist()).alias("has_trade")))
        prev = (rows.select("filer", "col", "shares"), st, ls_q)

        # trade-portfolio and book returns over S(q)+1 .. S(q+1) (S8)
        if j + 1 < len(qs) and snap_row[j + 1] < T and snap_row[j] < T and tr_f.size:
            arq = car_at[int(snap_row[j + 1])] - car_at[int(snap_row[j])]
            okc = np.isfinite(arq)
            arq = np.where(okc, arq, 0.0)
            pos = mat.copy()
            pos.data = np.where(okc[pos.indices], np.maximum(pos.data, 0.0), 0.0)
            neg = mat.copy()
            neg.data = np.where(okc[neg.indices], np.maximum(-neg.data, 0.0), 0.0)
            sp_, sn_ = np.asarray(pos.sum(1)).ravel(), np.asarray(neg.sum(1)).ravel()
            with np.errstate(invalid="ignore", divide="ignore"):
                rt = np.where(sp_ > 0, (pos @ arq) / sp_, 0.0) - np.where(
                    sn_ > 0, (neg @ arq) / sn_, 0.0
                )
            rt = np.where((sp_ > 0) | (sn_ > 0), rt, np.nan)
            # book return: value-weighted over the report's panel names with a return
            hv = rows.filter(pl.col("filer").is_in(tr_f.tolist()))
            fi = np.searchsorted(tr_f, hv["filer"].to_numpy())
            hc = hv["col"].to_numpy()
            hw = np.where(okc[hc], hv["value"].to_numpy(), 0.0)
            num = np.bincount(fi, weights=hw * arq[hc], minlength=tr_f.size)
            den = np.bincount(fi, weights=hw, minlength=tr_f.size)
            with np.errstate(invalid="ignore", divide="ignore"):
                rb = np.where(den > 0, num / den, np.nan)
            rts.append(pl.DataFrame({"filer": tr_f, "j": np.full(tr_f.size, j), "rt": rt,
                                     "rb": rb}))  # fmt: skip

    meta = pl.concat(metas).with_columns(
        pl.col("known")
        .map_batches(lambda s: pl.Series(np.searchsorted(dates, s.to_numpy().astype(
            "datetime64[D]"), side="left")), return_dtype=pl.Int64)
        .alias("a")
    )  # fmt: skip
    epoch_row = np.full(len(qs), T, dtype=np.int64)  # RT(q_j) usable from this row
    for j in range(len(qs) - 1):
        if snap_row[j + 1] < T:
            epoch_row[j] = snap_row[j + 1] + 1
    rt = pl.concat(rts) if rts else pl.DataFrame(
        schema={"filer": pl.Int64, "j": pl.Int64, "rt": pl.Float64, "rb": pl.Float64})  # fmt: skip
    base = _Ow1Base(qs, meta, trs, tr_fs, aums, mcs, dvs, rt, snap_row, epoch_row)
    _OW1_MEMO[key] = base
    return base


def _ow1_skill(b: _Ow1Base, L: int, field: str = "rt") -> pl.DataFrame:
    """Per epoch quarter j (skill usable from row ``epoch_row[j]``): each filer's
    SKT = sum of its last <= L quarterly trade returns (j-L+1 .. j) / (n + 4), n >= 6
    (``field`` "rt"; "rb": book returns; "rk": each quarter's centred percentile of RT), and
    ``sk`` = its percentile among the filers with a value that were ACT in quarter j.
    A quarter's report counts (its trade return, its ACT status) only if it was known before
    the epoch row of that quarter: a late filer's trades were not public when RT closed."""
    ep = pl.DataFrame({"j": np.arange(len(b.qs)), "ep": b.epoch_row})
    on_time = (
        b.meta.select("filer", pl.col("j").cast(pl.Int64), "a", "npos")
        .join(ep, on="j")
        .filter(pl.col("a") < pl.col("ep"))
    )
    act = on_time.filter(pl.col("npos").is_between(*_OW1_ACT)).select("filer", "j")
    out = []
    rt = (
        b.rt.with_columns(pl.col("j").cast(pl.Int64))
        .filter(pl.col("rt" if field == "rk" else field).is_finite())
        .join(on_time.select("filer", "j"), on=["filer", "j"], how="semi")
    )
    if field == "rk":  # robust: the quarter's percentile of RT among filers, centred at 0
        rt = rt.with_columns(
            ((pl.col("rt").rank() / pl.col("rt").count()).over("j") - 0.5).alias("rk")
        )
    for j in range(len(b.qs)):
        w = (
            rt.filter(pl.col("j").is_between(j - L + 1, j))
            .group_by("filer")
            .agg(pl.col(field).sum().alias("s"), pl.len().alias("n"))
            .filter(pl.col("n") >= _OW1_MIN_N)
            .join(act.filter(pl.col("j") == j), on="filer", how="semi")
        )
        if w.height < 20:
            continue
        sk = (w["s"] / (w["n"] + 4)).to_numpy()
        pct = (np.argsort(np.argsort(sk, kind="stable"), kind="stable") + 1) / sk.size
        out.append(pl.DataFrame({"filer": w["filer"], "je": np.full(w.height, j),
                                 "sk": pct, "skt": sk}))  # fmt: skip
    return pl.concat(out) if out else pl.DataFrame(
        schema={"filer": pl.Int64, "je": pl.Int64, "sk": pl.Float64, "skt": pl.Float64})  # fmt: skip


def _ow1_events(b: _Ow1Base, p, clock: str, hold: int, skip: int, group=_OW1_ACT) -> pl.DataFrame:
    """Live windows of each filer's trade quarter: filer, j, ``a`` (first row), ``b`` (end,
    exclusive).

    - ``roll``: from k(f, q) (+ ``skip`` sessions) for ``hold`` sessions, ended early by the
      filer's next full report and by the 200-day age limit.
    - ``snap``: from S(q) to S(q+1), for filers whose reports were known by S(q)."""
    T = p.T
    dates = p.dates.astype("datetime64[D]")
    m = b.meta.filter(pl.col("npos").is_between(*group)).sort("filer", "j")
    nxt = (
        b.meta.sort("filer", "j")
        .with_columns(
            # the first row at which any later quarter's report is known (a late report
            # for the next quarter must not keep this one live past a newer one)
            pl.col("a")
            .reverse()
            .cum_min()
            .reverse()
            .shift(-1)
            .over("filer")
            .fill_null(T)
            .alias("a_next")
        )
        .select("filer", "j", "a_next")
    )
    m = m.join(nxt, on=["filer", "j"]).filter(pl.col("has_trade"))
    age_end = np.searchsorted(
        dates, np.array([q + timedelta(days=_OW1_MAX_AGE + 1) for q in b.qs],
                        dtype="datetime64[D]"), side="left")  # fmt: skip
    j = m["j"].to_numpy()
    if clock == "roll":
        a = m["a"].to_numpy() + skip
        e = np.minimum.reduce([a + hold, m["a_next"].to_numpy(), age_end[j]])
    else:
        sr = b.snap_row
        a = sr[j]
        nxt_snap = np.array([sr[i + 1] if i + 1 < len(sr) else T for i in j])
        e = np.minimum(nxt_snap, a + hold)
        ok = m["a"].to_numpy() <= a  # report known by the snapshot
        a = np.where(ok, a, T)
    e = np.minimum(e, T)
    return pl.DataFrame({"filer": m["filer"], "j": j, "a": a, "b": e}).filter(
        pl.col("a") < pl.col("b")
    )


def _ow1_lay(p, c: Ctx, *, L: int = 12, clock: str = "roll", hold: int = 100, skip: int = 0,
             size: str = "mc", weight: str = "sk", decay: bool = False, group=_OW1_ACT,
             skill: str = "rt") -> np.ndarray:  # fmt: skip
    """X_i(t) = sum over live trade quarters of filers f of g(sk_f(t)) * x_fi, where x is the
    trade scaled by ``size`` ("mc": fraction of the company, clipped at +-0.2; "dv": over
    63 sessions of dollar volume; "aum": over the filer's 13F book; "sign": +-1) and g by
    ``weight`` ("sk": sk - 0.5; "top": 1 if sk >= 0.8; "low": 1 if sk <= 0.2; "unsk": -1 if
    sk <= 0.2; "tb<hi>": +1 if sk >= hi, -1 if sk <= 1 - hi; "all": 1 for every filer, skill
    or not). ``sk_f(t)`` is
    the skill of the latest epoch at or before t. ``decay``: weight times 1 - (t - a) / hold.
    Names without a live trade get 0."""
    b = _ow1_base(p, c)
    T, N = p.T, p.N
    ev = _ow1_events(b, p, clock, hold, skip, group)
    sk = _ow1_skill(b, L, skill)
    ep = b.epoch_row  # epoch quarter j -> first usable row
    # per event, its pieces between skill epochs
    je_of = {}  # filer -> sorted (row, sk)
    for f, je, s in sk.select("filer", "je", "sk").iter_rows():
        je_of.setdefault(f, []).append((int(ep[je]), s))
    for v in je_of.values():
        v.sort()
    if weight == "sk":
        g = lambda s: s - 0.5  # noqa: E731
    elif weight == "top":
        g = lambda s: 1.0 if s >= 0.8 else 0.0  # noqa: E731
    elif weight == "low":
        g = lambda s: 1.0 if s <= 0.2 else 0.0  # noqa: E731
    elif weight == "unsk":
        g = lambda s: -1.0 if s <= 0.2 else 0.0  # noqa: E731
    elif weight.startswith("tb"):  # skilled minus unskilled: +1 above hi, -1 below 1 - hi
        thr = float(weight[2:])
        g = lambda s: 1.0 if s >= thr else (-1.0 if s <= 1 - thr else 0.0)  # noqa: E731
    else:
        g = lambda s: 1.0  # noqa: E731
    # deltas: (row, j, filer, coefficient, slope coefficient, +1 start / -1 end)
    drow, dj, dfil, dcoef, dslope, don = [], [], [], [], [], []
    hrows = {f: [r for r, _ in v] for f, v in je_of.items()}
    for f, j, a, e in ev.iter_rows():
        if weight == "all":
            pieces = [(a, e, 1.0)]
        else:
            hist, hr = je_of.get(f, []), hrows.get(f, [])
            k = bisect.bisect_right(hr, a) - 1
            cur = hist[k][1] if k >= 0 else None
            pieces, lo = [], a
            k += 1
            while k < len(hr) and hr[k] < e:
                if cur is not None:
                    pieces.append((lo, hr[k], g(cur)))
                lo, cur = hr[k], hist[k][1]
                k += 1
            if cur is not None:
                pieces.append((lo, e, g(cur)))
        for lo, hi, w in pieces:
            if w == 0.0 or hi <= lo:
                continue
            c0 = w * (1 + a / hold) if decay else w
            s0 = w / hold if decay else 0.0
            drow += [lo, hi]
            dj += [j, j]
            dfil += [f, f]
            dcoef += [c0, -c0]
            dslope += [s0, -s0]
            don += [1.0, -1.0]
    D = np.zeros((T + 1, N))
    S = np.zeros((T + 1, N)) if decay else None
    A = np.zeros((T + 1, N))  # number of live contributions, to zero exact cancellations
    d = pl.DataFrame({"row": drow, "j": dj, "filer": dfil, "w": dcoef, "s": dslope, "on": don},
                     schema={"row": pl.Int64, "j": pl.Int64, "filer": pl.Int64,
                             "w": pl.Float64, "s": pl.Float64, "on": pl.Float64})  # fmt: skip
    for (j,), dj_ in d.group_by("j"):
        mat, tf = b.tr[j], b.tr_f[j]
        if size == "mc":
            with np.errstate(invalid="ignore", divide="ignore"):
                inv = np.where(np.isfinite(b.mc[j]) & (b.mc[j] > 0), 1.0 / b.mc[j], 0.0)
            x = mat @ sparse.diags(inv)
            x.data = np.clip(x.data, -_OW1_TAU_CLIP, _OW1_TAU_CLIP)
        elif size == "dv":
            with np.errstate(invalid="ignore", divide="ignore"):
                inv = np.where(np.isfinite(b.dv[j]) & (b.dv[j] > 0), 1.0 / (63 * b.dv[j]), 0.0)
            x = mat @ sparse.diags(inv)
            x.data = np.clip(x.data, -1.0, 1.0)
        elif size == "aum":
            x = sparse.diags(1.0 / b.aum_f[j]) @ mat
        else:
            x = mat.copy()
            x.data = np.sign(x.data)
        x = x.tocsr()
        ind = x.copy()
        ind.data = (ind.data != 0).astype(np.float64)
        fi = np.searchsorted(tf, dj_["filer"].to_numpy())
        for (r,), dr in dj_.with_columns(pl.Series("fi", fi)).group_by("row"):
            if r >= T + 1:
                continue
            vec = np.zeros(tf.size)
            np.add.at(vec, dr["fi"].to_numpy(), dr["w"].to_numpy())
            D[r] += x.T @ vec
            cnt = np.zeros(tf.size)
            np.add.at(cnt, dr["fi"].to_numpy(), dr["on"].to_numpy())
            A[r] += ind.T @ cnt
            if decay:
                sv = np.zeros(tf.size)
                np.add.at(sv, dr["fi"].to_numpy(), dr["s"].to_numpy())
                S[r] += x.T @ sv
    X = np.cumsum(D[:T], axis=0)
    if decay:
        X -= np.arange(T)[:, None] * np.cumsum(S[:T], axis=0)
    live = np.cumsum(A[:T], axis=0) > 0.5
    X = np.where(live, X, 0.0)
    return X.astype(np.float32)


_N1 = "r2_ow1_skill_trade_follow"
_D1 = ("13F trades of active filers (10-500 positions) weighted by point-in-time trade skill "
       "(SKT: buys minus sells, sector-relative return over the quarter after disclosure)")  # fmt: skip


def _ow1(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow1_{key}", lambda: _ow1_lay(p, c, **kw))

    return f


_OW1_VARIANTS = [
    # suffix, kwargs, transform, description, horizon
    ("", {}, "z", "; sum (sk - 0.5) x tau, L = 12, ROLL, live 100 sessions (catalogue)", "1-3m"),
    ("__l8", {"L": 8}, "z", "; track record L = 8 quarters (variant a)", "1-3m"),
    (
        "__snap",
        {"clock": "snap"},
        "z",
        "; SNAP clock: quarter frozen at S(q) until S(q+1) (variant b)",
        "1-3m",
    ),
    ("__top", {"weight": "top"}, "z", "; only filers with sk >= 0.8, sum tau (variant c)", "1-3m"),
    ("__dv", {"size": "dv"}, "z", "; trades over 63 sessions of dollar volume (variant d)", "1-3m"),
    ("__aum", {"size": "aum"}, "z", "; trades as a share of the filer's book (conviction)", "1-3m"),
    (
        "__sign",
        {"size": "sign"},
        "z",
        "; skilled buyers minus sellers: sum (sk - 0.5) x sign",
        "1-3m",
    ),
    ("__conc", {"group": _OW1_CONC}, "z", "; only CONC filers (10-60 positions)", "1-3m"),
    (
        "__raw",
        {"weight": "all"},
        "z",
        "; control: net buying of all active filers, no skill",
        "1-3m",
    ),
    ("__low", {"weight": "low"}, "z", "; control: only filers with sk <= 0.2", "1-3m"),
    ("__decay", {"decay": True}, "z", "; linear decay over the 100 live sessions", "1-3m"),
    (
        "__late",
        {"skip": 5},
        "z",
        "; skip the first 5 sessions after disclosure (copycat test)",
        "1-3m",
    ),
    ("__rank", {}, "rank", "; rank transform instead of z", "1-3m"),
    (
        "__skb",
        {"skill": "rb"},
        "z",
        "; book skill SKB (value-weighted book return) instead of trade skill",
        "1-3m",
    ),
    # round 2, after the diagnosis: the main score is top-skill minus low-skill buying (its
    # P&L correlates +0.55 with __top, -0.56 with __low, -0.03 with plain net buying)
    (
        "__tb",
        {"weight": "tb0.8"},
        "z",
        "; skilled minus unskilled: +tau for sk >= 0.8, -tau for sk <= 0.2",
        "1-3m",
    ),
    (
        "__tb9",
        {"weight": "tb0.9"},
        "z",
        "; skilled minus unskilled, deciles: sk >= 0.9 vs <= 0.1",
        "1-3m",
    ),
    (
        "__tb7",
        {"weight": "tb0.7"},
        "z",
        "; skilled minus unskilled, terciles-ish: sk >= 0.7 vs <= 0.3",
        "1-3m",
    ),
    ("__unsk", {"weight": "unsk"}, "z", "; fade the unskilled: -tau for sk <= 0.2", "1-3m"),
    (
        "__tb_conc",
        {"weight": "tb0.8", "group": _OW1_CONC},
        "z",
        "; skilled minus unskilled, CONC filers only",
        "1-3m",
    ),
    ("__tb_l8", {"weight": "tb0.8", "L": 8}, "z", "; skilled minus unskilled, L = 8", "1-3m"),
    (
        "__tb_rk",
        {"weight": "tb0.8", "skill": "rk"},
        "z",
        "; skilled minus unskilled, robust skill (mean centred percentile of RT per quarter)",
        "1-3m",
    ),
    (
        "__tb_h42",
        {"weight": "tb0.8", "hold": 42},
        "z",
        "; skilled minus unskilled, live 42 sessions",
        "1-3m",
    ),
    ("__tb_rank", {"weight": "tb0.8"}, "rank", "; skilled minus unskilled, rank transform", "1-3m"),
    # round 3: plateau of the live window and of L; copycat check
    (
        "__tb_h21",
        {"weight": "tb0.8", "hold": 21},
        "z",
        "; skilled minus unskilled, live 21 sessions",
        "weeks",
    ),
    (
        "__tb_h63",
        {"weight": "tb0.8", "hold": 63},
        "z",
        "; skilled minus unskilled, live 63 sessions",
        "1-3m",
    ),
    ("__tb_l10", {"weight": "tb0.8", "L": 10}, "z", "; skilled minus unskilled, L = 10", "1-3m"),
    (
        "__tb_h42_late",
        {"weight": "tb0.8", "hold": 42, "skip": 5},
        "z",
        "; skilled minus "
        "unskilled, live 42 sessions from the 6th session after disclosure (copycat test)",
        "1-3m",
    ),
    (
        "__tb_h42_rank",
        {"weight": "tb0.8", "hold": 42},
        "rank",
        "; skilled minus unskilled, live 42 sessions, rank transform",
        "1-3m",
    ),
]


def _ow1_key(kw: dict) -> str:
    if not kw:
        return "main"
    parts = []
    for k, v in sorted(kw.items()):
        v = "x".join(map(str, v)) if isinstance(v, tuple) else str(v)
        parts.append(f"{k}{v}")
    return "_".join(parts)


for _suf, _kw, _tr, _desc, _hz in _OW1_VARIANTS:
    alpha(_N1 + _suf, FAMILY, "OW1", _D1 + _desc, horizon=_hz, transform=_tr)(
        _ow1(_ow1_key(_kw), **_kw)
    )


_OW1_TB42 = {"weight": "tb0.8", "hold": 42}


@alpha(
    _N1 + "__tb_h42_liq", FAMILY, "OW1",
    _D1 + "; skilled minus unskilled, live 42 sessions, only names in the top two thirds of "
    "63-session dollar volume (as of t-1, held 21 sessions)",
    horizon="1-3m", transform="z", gated=True,
)  # fmt: skip
def _ow1_tb_h42_liq(p, c):
    from veyra.research import ops

    x = _ow1(_ow1_key(_OW1_TB42), **_OW1_TB42)(p, c)
    liq = ops.delay(c.liq_rank(63), 1)
    return ops.gate(x, liq > -1.0 / 6.0, hold=21)


# =========================================================================================
# OW23 · forced_vs_chosen_selling
# =========================================================================================
# A manager facing redemptions sells across its whole book: uninformed pressure that should
# reverse. A manager with stable assets that sells a few names has a reason: those should keep
# falling. Report: docs/alpha_research/reports/institutional_holdings/OW23.md.
#
# Per ACT filer and quarter q with its first full report for q-1 known by k(f, q) (OW1's
# report selection, S1-S2):
# - positions valued at our closes: a q-1 position needs a close at both quarter ends (no
#   close at q: a merger or delisting, neither held nor sold); trades T_fi as in OW1;
# - implied flow FL_f = sum T_fi / AUM_f(q-1) = [AUM(q) - AUM(q-1)(1 + RH)] / AUM(q-1), RH the
#   price return of the q-1 book at q-1 weights; winsorised at +-0.6;
# - sellfrac = share of q-1 positions cut (split-adjusted shares down more than 0.5%),
#   exitfrac = share sold out, buyfrac = share of q positions added to or new.
# Forced filer: FL <= -15% and sellfrac >= 0.6; FS_i = sum of their tau-_fi (tau = T / market
# cap at q, clipped at 0.2, OW1's market-cap fallback). Chosen sale: FL >= -5% and sellfrac <=
# 0.4; CS_i = sum of their tau-_fi. A filer-quarter is live from k(f, q) for ``hold`` sessions
# (ROLL: ended early by any later report of the filer and 200 days after q). Every price input
# is fixed at the quarter end, before k(f, q). Score z(FS) - z(CS) (z over the day's universe,
# zeros included, clipped at +-3); sessions with nothing live are NaN. Holdings read go back
# at most two quarters and about 200 days (well inside the 4-year cap).

_OW23_FLW = 0.6  # winsorise the implied flow
_OW23_TOL = 0.005  # a position counts as cut / added beyond 0.5% of split-adjusted shares
_OW23_ADV_AGE = 500  # S3: an ADV older than this at the 13F's known date is not used
_OW23_PF_HF_END = date(2011, 11, 5)  # before: hedge funds are ADV "private_fund" (S3)
_OW23_ADV = config.DATA_DIR / "clean" / "sec" / "adv" / "filer_class_13f.parquet"
_OW23_MEMO: dict[tuple, _Ow23Base] = {}


def _ow23_rows(q: date, last: date) -> pl.DataFrame:
    """``_ow1_rows`` (each filer's first full report for ``q``, share rows) plus the
    report's ``accession`` (for the ADV type)."""
    path = _OW1_TEXT if q <= _OW1_TEXT_LAST else _OW1_XML
    r = (
        pl.scan_parquet(path)
        .filter(
            (pl.col("period") == q)
            & (pl.col("known") <= last)
            & pl.col("security_id").is_not_null()
            & pl.col("put_call").is_null()
            & ~pl.col("suspect").fill_null(False)
            & (pl.col("sh_prn").fill_null("SH") != "PRN")
            & (pl.col("value") > 0)
            & (pl.col("shares") > 0)
        )
        .select(
            pl.col("filer_cik").cast(pl.Int64).alias("filer"),
            "known",
            "accession",
            pl.col("amendment_type").cast(pl.String),
            pl.col("security_id").alias("sid"),
            pl.col("shares").cast(pl.Float64),
        )  # fmt: skip
        .filter(pl.col("amendment_type").fill_null("") != "NEW HOLDINGS")
        .collect()
    )
    first = (
        r.select("filer", "known", "accession")
        .unique()
        .sort("filer", "known", "accession")
        .unique("filer", keep="first")
        .select("accession")
    )
    return (
        r.join(first, on="accession", how="semi")
        .group_by("filer", "sid")
        .agg(pl.col("shares").sum(), pl.col("known").first(), pl.col("accession").first())
    )


@dataclass
class _Ow23Base:
    """Per report quarter j (``qs[j]``):

    - ``meta``: every filer's first full report: filer, j, ``a`` (first row on or after
      ``known``), npos;
    - ``fil[j]``: filers with at least 10 positions and a report for q-1 known by k(f, q), in CSR row order: filer,
      j, a, npos, dly (days from the quarter end to ``known``), nprev, nq, aum0, fl, sellfrac,
      exitfrac, buyfrac, hf, mf;
    - ``tr[j]``: their trades T_fi (CSR, panel columns); ``mc[j]``, ``dv[j]`` (N,) market cap
      and 63-session mean dollar volume at the quarter end; ``qar[j]`` (N,) the sector-relative
      return over the quarter (S6);
    - ``snap_row[j]``: row of S(q_j) (T when after the panel)."""

    qs: list[date]
    meta: pl.DataFrame
    fil: list
    tr: list
    mc: list
    dv: list
    qar: list
    snap_row: np.ndarray


def _ow23_adv(last: date) -> pl.DataFrame:
    """accession -> hf, mf (S3 ADV types, ADV at most 500 days old at the 13F's known)."""
    t = pl.col("adviser_type")
    return (
        pl.scan_parquet(_OW23_ADV)
        .filter((pl.col("known") <= last) & (pl.col("adv_age_days") <= _OW23_ADV_AGE))
        .select(
            "accession",
            (
                (t == "hedge_fund")
                | ((t == "private_fund") & (pl.col("adv_known") < _OW23_PF_HF_END))
            ).alias("hf"),
            (t == "mutual_fund").alias("mf"),
        )  # fmt: skip
        .unique("accession")
        .collect()
    )


def _ow23_base(p, c: Ctx) -> _Ow23Base:
    dates = p.dates.astype("datetime64[D]")
    last = min(LAST_KNOWN, dates[-1].astype(object))
    key = (id(p.ret), id(p.close), p.T, p.N, str(p.dates[0]), str(p.dates[-1]), last)
    if key in _OW23_MEMO:
        return _OW23_MEMO[key]
    _OW23_MEMO.clear()
    qs = _ow1_quarter_ends(last)
    col = {s: i for i, s in enumerate(p.ids)}
    T, N = p.T, p.N
    qrow = np.searchsorted(dates, np.array(qs, dtype="datetime64[D]"), side="right") - 1
    snaps = [_ow1_snapshot(q) for q in qs]
    snap_row = np.searchsorted(dates, np.array(snaps, dtype="datetime64[D]"), side="left")
    snap_row = np.where(np.array(snaps, dtype="datetime64[D]") <= dates[-1], snap_row, T)

    close = np.asarray(p.close, dtype=np.float64)
    spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0).astype(np.float64)
    lspl = np.cumsum(np.log(spl), axis=0)
    mcap = c.fund("mcap")
    dv63 = c.dv_mean(63)
    car = np.cumsum(np.nan_to_num(_ow1_sector_rel(p, c)), axis=0)
    car_q = {int(r): car[r].copy() for r in qrow.tolist() if r >= 0}
    del car
    adv = _ow23_adv(last)

    metas, fils, trs, mcs, dvs, qars = [], [], [], [], [], []
    prev = prox = None
    for j, q in enumerate(qs):
        rows = _ow23_rows(q, last)
        st = (
            rows.group_by("filer")
            .agg(pl.len().alias("npos"), pl.col("known").first(), pl.col("accession").first())
            .with_columns(pl.lit(j).cast(pl.Int64).alias("j"))
        )
        metas.append(st.select("filer", "j", "known", "npos"))
        rows = rows.with_columns(
            pl.col("sid").replace_strict(col, default=-1, return_dtype=pl.Int64).alias("col")
        ).filter(pl.col("col") >= 0)
        rq = int(qrow[j])
        nan = np.full(N, np.nan)
        if rq < 0:
            mc_q, cl_q, dv_q, ls_q = nan, nan, nan, np.zeros(N)
        else:
            mc_q = np.asarray(mcap[rq], dtype=np.float64)
            cl_q, ls_q = close[rq], lspl[rq]
            dv_q = np.asarray(dv63[rq], dtype=np.float64)
        # OW1's market-cap fallback: 13F value of q-1 reports known by S(q-1), scaled
        if prox is not None and rq >= 0:
            p_inst, p_cl, p_ls = prox
            est = p_inst * np.exp(ls_q - p_ls) * cl_q / p_cl
        else:
            est = nan
        mc_q = np.where(np.isfinite(mc_q) & (mc_q > 0), mc_q,
                        np.where(np.isfinite(est) & (est > 0), est, np.nan))  # fmt: skip
        if rq >= 0:
            rs = rows.filter(pl.col("known") <= snaps[j])
            inst = np.zeros(N)
            np.add.at(inst, rs["col"].to_numpy(), rs["shares"].to_numpy() * np.nan_to_num(
                cl_q[rs["col"].to_numpy()]))  # fmt: skip
            mc0 = np.asarray(mcap[rq], dtype=np.float64)
            both = np.isfinite(mc0) & (mc0 > 0) & (inst > 0)
            ratio = float(np.median(inst[both] / mc0[both])) if both.sum() >= 20 else 0.7
            with np.errstate(invalid="ignore", divide="ignore"):
                prox = (np.where(inst > 0, inst / ratio, np.nan), cl_q, ls_q)
        mcs.append(mc_q)
        dvs.append(dv_q)
        qars.append(car_q[rq] - car_q[int(qrow[j - 1])] if j and qrow[j - 1] >= 0 else nan)

        fil = None
        mat = sparse.csr_matrix((0, N))
        if prev is not None and rq >= 0:
            prows, pst, ls_prev, cl_prev = prev
            ok_f = (
                st.filter(pl.col("npos") >= _OW1_ACT[0])
                .select("filer", "known", "npos", "accession")
                .join(pst.select("filer", pl.col("known").alias("kp")), on="filer")
                .filter(pl.col("kp") <= pl.col("known"))
                .sort("filer")
            )
            ff = ok_f["filer"].to_numpy()
            a = rows.join(ok_f, on="filer", how="semi").select("filer", "col", "shares")
            b = prows.join(ok_f, on="filer", how="semi").select(
                "filer", "col", pl.col("shares").alias("sp")
            )
            m = a.join(b, on=["filer", "col"], how="full", coalesce=True).with_columns(
                pl.col("shares").fill_null(0.0), pl.col("sp").fill_null(0.0)
            )
            cc = m["col"].to_numpy()
            sh, sp = m["shares"].to_numpy(), m["sp"].to_numpy()
            fi = np.searchsorted(ff, m["filer"].to_numpy())
            spa = sp * np.exp(ls_q[cc] - ls_prev[cc])  # q-1 shares, split-adjusted to q
            clq, clp = cl_q[cc], cl_prev[cc]
            okq = np.isfinite(clq) & (clq > 0)
            held = (sp > 0) & okq & np.isfinite(clp) & (clp > 0)
            use = held | ((sp == 0) & okq)
            tval = np.where(use, (sh - spa) * np.where(okq, clq, 0.0), 0.0)
            nf = ff.size

            def cnt(x, w=None, fi=fi, nf=nf):
                return np.bincount(fi, weights=x if w is None else np.where(x, w, 0.0),
                                   minlength=nf)  # fmt: skip

            aum0 = cnt(held, sp * np.where(held, clp, 0.0))
            nprev = cnt(held.astype(np.float64))
            nsold = cnt((held & (sh < spa * (1 - _OW23_TOL))).astype(np.float64))
            nexit = cnt((held & (sh == 0)).astype(np.float64))
            nq = cnt((use & (sh > 0)).astype(np.float64))
            nbuy = cnt((use & (sh > spa * (1 + _OW23_TOL))).astype(np.float64))
            tsum = cnt(tval)
            with np.errstate(invalid="ignore", divide="ignore"):
                fl = np.clip(np.where(aum0 > 0, tsum / aum0, np.nan), -_OW23_FLW, _OW23_FLW)
                fil = (
                    ok_f.select("filer", "npos", "accession")
                    .with_columns(
                        pl.lit(j).cast(pl.Int64).alias("j"),
                        (ok_f["known"] - pl.lit(q)).dt.total_days().alias("dly"),
                        pl.Series("nprev", nprev),
                        pl.Series("nq", nq),
                        pl.Series("aum0", aum0),
                        pl.Series("fl", fl).fill_nan(None),
                        pl.Series("sellfrac", np.where(nprev > 0, nsold / nprev, np.nan)).fill_nan(
                            None
                        ),
                        pl.Series("exitfrac", np.where(nprev > 0, nexit / nprev, np.nan)).fill_nan(
                            None
                        ),
                        pl.Series("buyfrac", np.where(nq > 0, nbuy / nq, np.nan)).fill_nan(None),
                    )  # fmt: skip
                    .join(adv, on="accession", how="left")
                    .with_columns(pl.col("hf").fill_null(False), pl.col("mf").fill_null(False))
                    .drop("accession")
                )
            keep = use & (tval != 0)
            mat = sparse.csr_matrix((tval[keep], (fi[keep], cc[keep])), shape=(nf, N))
            mat.sum_duplicates()
        fils.append(fil)
        trs.append(mat)
        prev = (rows.select("filer", "col", "shares"), st, ls_q, cl_q)

    meta = pl.concat(metas).with_columns(
        pl.col("known")
        .map_batches(lambda s: pl.Series(np.searchsorted(dates, s.to_numpy().astype(
            "datetime64[D]"), side="left")), return_dtype=pl.Int64)
        .alias("a")
    )  # fmt: skip
    fils = [
        None
        if f is None
        else f.join(meta.select("filer", "j", "a"), on=["filer", "j"]).sort(
            "filer"
        )  # CSR row order
        for f in fils
    ]
    base = _Ow23Base(qs, meta, fils, trs, mcs, dvs, qars, snap_row)
    _OW23_MEMO[key] = base
    return base


def _ow23_windows(b: _Ow23Base, p, clock: str, hold: int, cap: bool, skip: int = 0) -> pl.DataFrame:
    """Live window [a, e) of each (filer, j) in ``b.fil``: ``roll`` from k(f, q) for ``hold``
    sessions, with ``cap`` ended by any later report of the filer known first and by the 200-day
    age limit; ``snap`` from S(q) to S(q+1) for reports known by S(q)."""
    T = p.T
    dates = p.dates.astype("datetime64[D]")
    nxt = (
        b.meta.sort("filer", "j")
        .with_columns(
            pl.col("a")
            .reverse()
            .cum_min()
            .reverse()
            .shift(-1)
            .over("filer")
            .fill_null(T)
            .alias("a_next")
        )  # fmt: skip
        .select("filer", "j", "a_next")
    )
    fr = [f for f in b.fil if f is not None]
    m = pl.concat(fr).join(nxt, on=["filer", "j"])
    j = m["j"].to_numpy()
    a0 = m["a"].to_numpy()
    if clock == "roll":
        a = a0 + skip  # ``skip``: start that many sessions after k(f, q)
        e = a + hold
        if cap:
            age_end = np.searchsorted(dates, np.array(
                [q + timedelta(days=_OW1_MAX_AGE + 1) for q in b.qs], dtype="datetime64[D]"),
                side="left")  # fmt: skip
            e = np.minimum.reduce([e, m["a_next"].to_numpy(), age_end[j]])
    else:
        sr = b.snap_row
        a = sr[j]
        e = np.array([sr[i + 1] if i + 1 < len(sr) else T for i in j])
        a = np.where(a0 <= a, a, T)
    return m.with_columns(pl.Series("a", a), pl.Series("e", np.minimum(e, T))).filter(
        pl.col("a") < pl.col("e")
    )


def _ow23_sum(b: _Ow23Base, p, ev: pl.DataFrame, xmat) -> tuple[np.ndarray, np.ndarray]:
    """sum over live (filer, j) windows of ``w`` x row f of ``xmat(j)`` (an (filers_j, N)
    CSR in ``b.fil[j]`` order): (T, N) float64 sum and its count of live contributions."""
    T, N = p.T, p.N
    D = np.zeros((T + 1, N))
    A = np.zeros((T + 1, N))
    ev = ev.filter(pl.col("w") != 0)
    for (j,), dj in ev.group_by("j"):
        x = xmat(j).tocsr()
        ind = x.copy()
        ind.data = (ind.data != 0).astype(np.float64)
        ff = b.fil[j]["filer"].to_numpy()
        fi = np.searchsorted(ff, dj["filer"].to_numpy())
        w = dj["w"].to_numpy()
        rows = np.concatenate([dj["a"].to_numpy(), dj["e"].to_numpy()])
        fis = np.concatenate([fi, fi])
        ws = np.concatenate([w, -w])
        on = np.concatenate([np.ones(fi.size), -np.ones(fi.size)])
        for r in np.unique(rows):
            k = rows == r
            vec = np.zeros(ff.size)
            np.add.at(vec, fis[k], ws[k])
            D[r] += x.T @ vec
            cv = np.zeros(ff.size)
            np.add.at(cv, fis[k], on[k])
            A[r] += ind.T @ cv
    X = np.cumsum(D[:T], axis=0)
    live = np.cumsum(A[:T], axis=0) > 0.5
    return np.where(live, X, 0.0), live


def _ow23_lay(p, c: Ctx, *, ff: float = -0.15, sf: float = 0.6, fc: float = -0.05,
              sc: float = 0.4, fbuy: float = 0.15, grp: str = "act", size: str = "mc",
              legs: str = "fc", cond: str = "", exitmax: float | None = None,
              clock: str = "roll", hold: int = 63, cap: bool = True, skip: int = 0,
              nmax: int = _OW1_ACT[1], dly: str = "") -> np.ndarray:  # fmt: skip
    """The OW23 score. ``legs``: "fc" z(FS) - z(CS) (catalogue); "f" FS; "c" -CS; "fb" z(FS) -
    z(FB), FB the purchases of forced buyers (FL >= ``fbuy`` and buyfrac >= ``sf``); "fcont"
    sum of tau- x max(-FL, 0) over filers with sellfrac >= 0.5 (flow-weighted pressure).
    ``grp``: "act" (10-500 positions), "hf" or "mf" (ADV type, within ACT), "mfall" (mutual-fund
    advisers of any size from 10 positions), "all" (every filer from 10 positions), "nomf" (ACT
    filers that are not mutual-fund advisers). ``nmax``: the ACT upper bound on positions.
    ``skip``: windows start that many sessions after k(f, q). ``dly``: "early" only reports
    known at most 35 days after the quarter end, "late" only the others. ``size``: "mc" (tau, fraction of the company),
    "dv" (dollars over 63 sessions of dollar volume, clipped at 1), "cnt" (one per filer).
    ``cond`` "down" ("cdown"): forced-leg (chosen-leg) names only where the stock's quarter
    sector-relative return was negative. ``exitmax``: forced filers must have sold out of at most this share of
    their positions (pro-rata selling)."""
    from veyra.research import ops

    b = _ow23_base(p, c)
    ev = _ow23_windows(b, p, clock, hold, cap, skip)
    if dly:
        ev = ev.filter((pl.col("dly") <= 35) if dly == "early" else (pl.col("dly") > 35))
    act = pl.col("npos") <= nmax
    ev = ev.filter({"act": act, "hf": act & pl.col("hf"), "mf": act & pl.col("mf"),
                    "nomf": act & ~pl.col("mf"),
                    "mfall": pl.col("mf"), "all": pl.lit(True)}[grp])  # fmt: skip
    sell, buy = {}, {}

    def x_of(j: int, side: int):
        memo = sell if side < 0 else buy
        if j not in memo:
            mat = b.tr[j].tocsr(copy=True)
            mat.data = np.maximum(side * mat.data, 0.0)  # tau- or tau+ in dollars
            if size == "mc":
                inv = np.where(np.isfinite(b.mc[j]) & (b.mc[j] > 0), 1.0 / b.mc[j], 0.0)
                x = (mat @ sparse.diags(inv)).tocsr()
                x.data = np.minimum(x.data, _OW1_TAU_CLIP)
            elif size == "dv":
                ok = np.isfinite(b.dv[j]) & (b.dv[j] > 0)
                inv = np.where(ok, 1.0 / (63 * np.where(ok, b.dv[j], 1.0)), 0.0)
                x = (mat @ sparse.diags(inv)).tocsr()
                x.data = np.minimum(x.data, 1.0)
            else:
                x = mat.copy()
                x.data = (x.data > 0).astype(np.float64)
            x.eliminate_zeros()
            memo[j] = x
        return memo[j]

    def leg(w: pl.Expr, side: int = -1, down: bool = False):
        e = ev.with_columns(w.fill_null(0.0).cast(pl.Float64).alias("w"))
        if down:

            def xm(j):
                d = np.where(np.isfinite(b.qar[j]) & (b.qar[j] < 0), 1.0, 0.0)
                return x_of(j, side) @ sparse.diags(d)
        else:

            def xm(j):
                return x_of(j, side)

        return _ow23_sum(b, p, e, xm)

    fl, sfr = pl.col("fl"), pl.col("sellfrac")
    forced = (fl <= ff) & (sfr >= sf)
    if exitmax is not None:
        forced = forced & (pl.col("exitfrac") <= exitmax)
    chosen = (fl >= fc) & (sfr <= sc)
    univ = c.univ

    def z(x, live):
        zz = ops.cs_zscore(np.where(univ, x, np.nan), univ, clip=3.0)
        return np.where(live.any(axis=1, keepdims=True), np.nan_to_num(zz), np.nan)

    if legs == "f":
        X, live = leg(forced.cast(pl.Float64), down=cond == "down")
    elif legs == "c":
        X, live = leg(chosen.cast(pl.Float64), down=cond == "cdown")
        X = -X
    elif legs == "fcont":
        X, live = leg(pl.when(sfr >= 0.5).then(-fl.clip(upper_bound=0.0)).otherwise(0.0))
    else:
        F, lf = leg(forced.cast(pl.Float64), down=cond == "down")
        if legs == "fb":
            B, lb = leg(((fl >= fbuy) & (pl.col("buyfrac") >= sf)).cast(pl.Float64), side=1)
        else:
            B, lb = leg(chosen.cast(pl.Float64), down=cond == "cdown")
        zf, zb = z(F, lf & univ), z(B, lb & univ)
        X = np.where(np.isfinite(zf) | np.isfinite(zb), np.nan_to_num(zf) - np.nan_to_num(zb),
                     np.nan)  # fmt: skip
        return np.where(univ, X, np.nan).astype(np.float32)
    rowlive = (live & univ).any(axis=1, keepdims=True)
    return np.where(rowlive & univ, X, np.nan).astype(np.float32)


_N23 = "r2_ow23_forced_vs_chosen_selling"
_D23 = ("13F implied flows of active filers (10-500 positions): forced sellers (outflow <= "
        "-15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%)")  # fmt: skip


def _ow23(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow23_{key}", lambda: _ow23_lay(p, c, **kw))

    return f


_OW23_VARIANTS = [
    # suffix, kwargs, transform, description
    ("", {}, "z", "; z(FS) - z(CS), ROLL, live 63 sessions (catalogue a)"),
    ("__forced", {"legs": "f"}, "z", "; forced leg alone: FS (long the forced-sold)"),
    ("__chosen", {"legs": "c"}, "z", "; chosen leg alone: -CS (short the chosen sales)"),
    (
        "__fdown",
        {"legs": "f", "cond": "down"},
        "z",
        "; FS only where the stock's quarter sector-relative return < 0 (variant c)",
    ),
    ("__hf", {"grp": "hf"}, "z", "; hedge-fund filers only (ADV, variant b)"),
    ("__mf", {"grp": "mf"}, "z", "; mutual-fund advisers only (ADV; Coval-Stafford's sample)"),
    ("__t10", {"ff": -0.10}, "z", "; forced threshold -10% (variant d)"),
    ("__t25", {"ff": -0.25}, "z", "; forced threshold -25% (variant d)"),
    ("__dv", {"size": "dv"}, "z", "; trades over 63 sessions of dollar volume (variant e)"),
    (
        "__prorata",
        {"exitmax": 0.25},
        "z",
        "; forced filers sold out of at most 25% of positions (pro-rata redemption selling)",
    ),
    (
        "__fb",
        {"legs": "fb"},
        "z",
        "; forced sales minus forced purchases (flow >= +15%, adds to >= 60%): Coval-Stafford",
    ),
    (
        "__fcont",
        {"legs": "fcont"},
        "z",
        "; flow-weighted pressure: sum tau- x outflow over filers cutting >= 50% of positions",
    ),
    ("__cnt", {"size": "cnt"}, "z", "; breadth: number of forced minus chosen sellers"),
    ("__snap", {"clock": "snap"}, "z", "; SNAP clock: S(q) to S(q+1)"),
    (
        "__h126",
        {"hold": 126, "cap": False},
        "z",
        "; live 126 sessions from k(f, q), not ended by later reports (slow reversal)",
    ),
    # round 2, after the diagnosis: the forced leg's IC is positive (t 3.2) but its z-weighted
    # P&L is not (the largest tau, in the least liquid names, lose); the chosen leg is the
    # wrong way round; mutual-fund advisers carry the only positive result
    ("__rank", {}, "rank", "; rank transform"),
    ("__forced_rank", {"legs": "f"}, "rank", "; forced leg alone, rank transform"),
    ("__forced_cnt", {"legs": "f", "size": "cnt"}, "z", "; number of forced sellers"),
    (
        "__cdown",
        {"cond": "cdown"},
        "z",
        "; chosen sales only of names whose quarter sector-relative return < 0 (not profit-taking)",
    ),
    (
        "__chosen_cdown",
        {"legs": "c", "cond": "cdown"},
        "z",
        "; chosen leg alone, only names whose quarter sector-relative return < 0",
    ),
    ("__mf_forced", {"legs": "f", "grp": "mf"}, "z", "; mutual-fund advisers, forced leg alone"),
    ("__mf_chosen", {"legs": "c", "grp": "mf"}, "z", "; mutual-fund advisers, chosen leg alone"),
    ("__mf_rank", {"grp": "mf"}, "rank", "; mutual-fund advisers, rank transform"),
    ("__mfall", {"grp": "mfall"}, "z", "; mutual-fund advisers of any size (from 10 positions)"),
    ("__all", {"grp": "all"}, "z", "; every filer from 10 positions (giants included)"),
    ("__mf_t10", {"grp": "mf", "ff": -0.10}, "z", "; mutual-fund advisers, forced at -10%"),
    ("__mf_t25", {"grp": "mf", "ff": -0.25}, "z", "; mutual-fund advisers, forced at -25%"),
    (
        "__mf_h126",
        {"grp": "mf", "hold": 126, "cap": False},
        "z",
        "; mutual-fund advisers, live 126 sessions, not ended by later reports",
    ),
    (
        "__mf_cnt",
        {"grp": "mf", "size": "cnt"},
        "z",
        "; mutual-fund advisers, number of forced minus chosen sellers",
    ),
    # round 3: only mutual-fund advisers (Coval-Stafford's population) work; both legs do, and
    # are uncorrelated (0.03). Their plateau, timing, scaling and the non-MF control
    (
        "__mf_s200",
        {"grp": "mf", "nmax": 200},
        "z",
        "; mutual-fund advisers with 10-200 positions (closer to a single fund)",
    ),
    (
        "__mf_dv",
        {"grp": "mf", "size": "dv"},
        "z",
        "; mutual-fund advisers, trades over 63 sessions of dollar volume",
    ),
    ("__mf_h42", {"grp": "mf", "hold": 42}, "z", "; mutual-fund advisers, live 42 sessions"),
    ("__mf_h21", {"grp": "mf", "hold": 21}, "z", "; mutual-fund advisers, live 21 sessions"),
    ("__mf_snap", {"grp": "mf", "clock": "snap"}, "z", "; mutual-fund advisers, SNAP clock"),
    (
        "__mf_late",
        {"grp": "mf", "skip": 5},
        "z",
        "; mutual-fund advisers, from the 6th session after disclosure (copycat test)",
    ),
    (
        "__mf_fb",
        {"grp": "mf", "legs": "fb"},
        "z",
        "; mutual-fund advisers, forced sales minus forced purchases",
    ),
    (
        "__mf_fcont",
        {"grp": "mf", "legs": "fcont"},
        "z",
        "; mutual-fund advisers, flow-weighted pressure (sum tau- x outflow, cut >= 50%)",
    ),
    (
        "__mf_cdown",
        {"grp": "mf", "cond": "cdown"},
        "z",
        "; mutual-fund advisers, chosen sales only of names with quarter sector-relative return < 0",
    ),
    (
        "__mf_prorata",
        {"grp": "mf", "exitmax": 0.25},
        "z",
        "; mutual-fund advisers, forced filers sold out of at most 25% of positions",
    ),
    ("__nomf", {"grp": "nomf"}, "z", "; control: ACT filers that are not mutual-fund advisers"),
    # round 4: in mutual-fund advisers, the edge sits in the first weeks after disclosure (live
    # 21 or 42 beats 63; skipping 5 sessions loses half of h0); chosen sales of losers help
    ("__mf_h10", {"grp": "mf", "hold": 10}, "z", "; mutual-fund advisers, live 10 sessions"),
    ("__mf_h5", {"grp": "mf", "hold": 5}, "z", "; mutual-fund advisers, live 5 sessions"),
    (
        "__mf_h21_forced",
        {"grp": "mf", "hold": 21, "legs": "f"},
        "z",
        "; mutual-fund advisers, live 21 sessions, forced leg alone",
    ),
    (
        "__mf_h21_chosen",
        {"grp": "mf", "hold": 21, "legs": "c"},
        "z",
        "; mutual-fund advisers, live 21 sessions, chosen leg alone",
    ),
    (
        "__mf_h21_cdown",
        {"grp": "mf", "hold": 21, "cond": "cdown"},
        "z",
        "; mutual-fund advisers, live 21 sessions, chosen sales only of quarter losers",
    ),
    (
        "__mf_h42_cdown",
        {"grp": "mf", "hold": 42, "cond": "cdown"},
        "z",
        "; mutual-fund advisers, live 42 sessions, chosen sales only of quarter losers",
    ),
    (
        "__mf_h21_t10",
        {"grp": "mf", "hold": 21, "ff": -0.10},
        "z",
        "; mutual-fund advisers, live 21 sessions, forced at -10%",
    ),
    (
        "__mf_h21_t25",
        {"grp": "mf", "hold": 21, "ff": -0.25},
        "z",
        "; mutual-fund advisers, live 21 sessions, forced at -25%",
    ),
    (
        "__mf_h21_rank",
        {"grp": "mf", "hold": 21},
        "rank",
        "; mutual-fund advisers, live 21 sessions, rank transform",
    ),
    (
        "__mf_h21_late",
        {"grp": "mf", "hold": 21, "skip": 5},
        "z",
        "; mutual-fund advisers, live 21 sessions from the 6th session after disclosure",
    ),
    ("__h21", {"hold": 21}, "z", "; all ACT filers, live 21 sessions (control)"),
    # round 5: the short window works for all ACT filers too; is it the earnings season (early
    # filers' windows overlap the quarter's announcements)? Split by filing delay, and by leg
    ("__h21_forced", {"hold": 21, "legs": "f"}, "z", "; ACT, live 21 sessions, forced leg alone"),
    ("__h21_chosen", {"hold": 21, "legs": "c"}, "z", "; ACT, live 21 sessions, chosen leg alone"),
    (
        "__h21_early",
        {"hold": 21, "dly": "early"},
        "z",
        "; ACT, live 21 sessions, reports known within 35 days of the quarter end",
    ),
    (
        "__h21_dlate",
        {"hold": 21, "dly": "late"},
        "z",
        "; ACT, live 21 sessions, reports known more than 35 days after the quarter end",
    ),
    (
        "__mf_h21_early",
        {"grp": "mf", "hold": 21, "dly": "early"},
        "z",
        "; mutual-fund advisers, live 21 sessions, reports known within 35 days",
    ),
    (
        "__mf_h21_dlate",
        {"grp": "mf", "hold": 21, "dly": "late"},
        "z",
        "; mutual-fund advisers, live 21 sessions, reports known after 35 days",
    ),
    ("__h10", {"hold": 10}, "z", "; all ACT filers, live 10 sessions"),
]

for _suf, _kw, _tr, _desc in _OW23_VARIANTS:
    alpha(_N23 + _suf, FAMILY, "OW23", _D23 + _desc, horizon="1-3m", transform=_tr)(
        _ow23(_ow1_key(_kw), **_kw)
    )
