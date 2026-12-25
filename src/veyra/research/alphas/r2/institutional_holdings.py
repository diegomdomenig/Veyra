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
45-day deadline) and is usable from row S(q+1)+1. Filings known after ``LAST_KNOWN`` are
never read (2023-12-31 sealed; the holdout end when open).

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
from veyra.research.panel import DEV_END

FAMILY = "OW"
# last ``known`` date read: the panel's end (``panel.DEV_END``): 2023-12-31 while the holdout is
# sealed, never a holdout filing; the holdout end when it is open (its own data root)
LAST_KNOWN = DEV_END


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


def _members_by(p, snap: date) -> np.ndarray:
    """Which columns had been universe members by the snapshot: a quarter's ratio of 13F value to
    market cap is the median over these, not over who joins the universe later. So are the sums
    over a filer's book (its skill, flow and return): the stocks that join later have often
    risen, and holding them is no skill anybody could see yet."""
    r = np.searchsorted(p.dates.astype("datetime64[D]"), np.datetime64(snap), side="right")
    return np.asarray(p.member[:r]).any(axis=0)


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
            both = np.isfinite(mc0) & (mc0 > 0) & (inst > 0) & _members_by(p, snaps[j])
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
            okc = np.isfinite(arq) & _members_by(p, snaps[j])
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
            both = np.isfinite(mc0) & (mc0 > 0) & (inst > 0) & _members_by(p, snaps[j])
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
            traded = use & (tval != 0)
            # the filer's book: stocks that are members by S(q) (``_members_by``)
            seen = _members_by(p, snaps[j])[cc]
            held, use = held & seen, use & seen
            nf = ff.size

            def cnt(x, w=None, fi=fi, nf=nf):
                # float64 always: np.bincount gives int64 on an empty ``fi`` even with weights,
                # and the quarters' frames are stacked (a quarter with no matched rows)
                return np.bincount(fi, weights=x if w is None else np.where(x, w, 0.0),
                                   minlength=nf).astype(np.float64)  # fmt: skip

            aum0 = cnt(held, sp * np.where(held, clp, 0.0))
            nprev = cnt(held.astype(np.float64))
            nsold = cnt((held & (sh < spa * (1 - _OW23_TOL))).astype(np.float64))
            nexit = cnt((held & (sh == 0)).astype(np.float64))
            nq = cnt((use & (sh > 0)).astype(np.float64))
            nbuy = cnt((use & (sh > spa * (1 + _OW23_TOL))).astype(np.float64))
            tsum = cnt(use, tval)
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
            mat = sparse.csr_matrix((tval[traded], (fi[traded], cc[traded])), shape=(nf, N))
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


# =========================================================================================
# OW38 · cost_basis_overhang
# =========================================================================================
# Holders sitting on gains sell too readily and holders sitting on losses hold on, so prices
# under-react (Frazzini 2006). The holders' cost basis is rebuilt from their 13F share
# histories. Report: docs/alpha_research/reports/institutional_holdings/OW38.md.
#
# Per filer f with 10-500 positions (ACT) in its first full report for quarter q_j (OW1's
# report selection, S1-S2) and each panel stock it holds there:
# - share history: split-adjusted shares in that filer's first full reports for q_{j-M+1} ..
#   q_j, using only reports known by k(f, q_j) (a late filing is not used early) and only
#   quarters where the filer had at most 500 positions; a missing quarter (a gap) restarts
#   the history after it;
# - average cost (catalogue): shares added in quarter m cost the stock's mean split-adjusted
#   close over m; a cut keeps the cost per share; a re-entry after an exit restarts. The
#   oldest quarter of the window counts as bought in that quarter (decision 12: a cost basis
#   may not reach back more than 4 years). FIFO cost (Frazzini's choice): sales remove the
#   oldest lots first.
# - RP_i(t) = sum_f sh_fi cost_fi / sum_f sh_fi over the live filer-quarters (ROLL: from
#   k(f, q) until any later report of the filer is known, at most 200 days after q; SNAP: from
#   S(q) to S(q+1)). CGO_i(t) = 1 - RP_i(t) / P_i(t-1), clipped to [-2, 1], P the
#   split-adjusted close (price only, no dividends).
# Look-back: M <= 13 quarters. The oldest price read is the start of q_{j-12}, 13 quarters
# before q_j's end, and a filer-quarter is used at most 200 days after q_j: about 1,390
# calendar days (about 960 sessions), inside the 1,008-session cap. The momentum control
# reads 253 sessions; PR46's turnover-weighted CGO 828.

_OW38_NMAX = 500  # positions: ACT upper bound; history quarters above it count as gaps
_OW38_MS = (4, 8, 13)  # cost windows in quarters (13 is the most decision 12 allows)
_OW38_KEY = 8192  # position key = filer * _OW38_KEY + panel column
_OW38_MEMO: dict[tuple, _Ow38Base] = {}


@dataclass
class _Ow38Base:
    """Per report quarter j (``qs[j]``):

    - ``fil[j]``: ACT filers of quarter j with a panel position: filer, j, ``a`` (row of
      k(f, q_j)), ``e`` (ROLL end: the first row any later report of the filer is known, or
      200 days after q_j), npos, mf, hf;
    - ``pos[j]``: their positions: ``fi`` (row in ``fil[j]``), ``col``, ``s`` (shares in
      index units: shares x exp(-cumulative log split) at q_j) and the costs per index unit
      ``avg4``, ``avg8``, ``avg13`` (average cost over M quarters), ``fifo13``, plus ``new4``:
      the share of the position bought in the last 4 quarters (FIFO lots);
    - ``pq[j]`` (N,) the split-adjusted close at q_j's end (last close within the quarter);
    - ``snap_row[j]``: row of S(q_j) (T when after the panel)."""

    qs: list[date]
    fil: list
    pos: list
    pq: list
    snap_row: np.ndarray


def _ow38_base(p, c: Ctx) -> _Ow38Base:
    dates = p.dates.astype("datetime64[D]")
    last = min(LAST_KNOWN, dates[-1].astype(object))
    key = (id(p.ret), id(p.close), p.T, p.N, str(p.dates[0]), str(p.dates[-1]), last)
    if key in _OW38_MEMO:
        return _OW38_MEMO[key]
    _OW38_MEMO.clear()
    qs = _ow1_quarter_ends(last)
    col = {s: i for i, s in enumerate(p.ids)}
    T, N = p.T, p.N
    MX = max(_OW38_MS)
    qrow = np.searchsorted(dates, np.array(qs, dtype="datetime64[D]"), side="right") - 1
    snaps = [_ow1_snapshot(q) for q in qs]
    snap_row = np.searchsorted(dates, np.array(snaps, dtype="datetime64[D]"), side="left")
    snap_row = np.where(np.array(snaps, dtype="datetime64[D]") <= dates[-1], snap_row, T)
    age_end = np.searchsorted(dates, np.array(
        [q + timedelta(days=_OW1_MAX_AGE + 1) for q in qs], dtype="datetime64[D]"),
        side="left")  # fmt: skip

    # split-adjusted closes (index units): quarter means and quarter-end values
    spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0).astype(np.float64)
    lspl = np.cumsum(np.log(spl), axis=0)
    del spl
    cm, pq, lsq = [], [], []
    nan = np.full(N, np.nan)
    for j in range(len(qs)):
        r1 = int(qrow[j]) + 1
        r0 = int(qrow[j - 1]) + 1 if j else 0
        if r1 <= 0 or r1 <= r0:
            cm.append(nan)
            pq.append(nan)
            lsq.append(np.zeros(N))
            continue
        ap = np.asarray(p.close[r0:r1], dtype=np.float64) * np.exp(lspl[r0:r1])
        ok = np.isfinite(ap) & (ap > 0)
        n = ok.sum(axis=0)
        with np.errstate(invalid="ignore", divide="ignore"):
            cm.append(np.where(n > 0, np.where(ok, ap, 0.0).sum(axis=0) / n, np.nan))
        lastok = np.where(ok.any(axis=0), ok.shape[0] - 1 - np.argmax(ok[::-1], axis=0), 0)
        pq.append(np.where(n > 0, ap[lastok, np.arange(N)], np.nan))
        lsq.append(lspl[r1 - 1].copy())
    del lspl
    adv = _ow23_adv(last)

    store: dict[int, tuple] = {}  # quarter m -> (sorted keys, shares, sorted filers, known)
    metas, fils, poss = [], [], []
    for j, q in enumerate(qs):
        rows = _ow23_rows(q, last)
        st = rows.group_by("filer").agg(
            pl.len().alias("npos"), pl.col("known").first(), pl.col("accession").first()
        )
        metas.append(st.select("filer", pl.lit(j).cast(pl.Int64).alias("j"), "known"))
        small = st.filter(pl.col("npos") <= _OW38_NMAX)
        rows = (
            rows.join(small.select("filer"), on="filer", how="semi")
            .with_columns(
                pl.col("sid").replace_strict(col, default=-1, return_dtype=pl.Int64).alias("col")
            )
            .filter(pl.col("col") >= 0)
        )
        if qrow[j] < 0:
            store[j] = None
            fils.append(None)
            poss.append(None)
            continue
        cc = rows["col"].to_numpy()
        k = rows["filer"].to_numpy() * _OW38_KEY + cc
        s = rows["shares"].to_numpy() * np.exp(-lsq[j][cc])
        o = np.argsort(k)
        sf = small.sort("filer")
        kd = sf["known"].to_numpy().astype("datetime64[D]")
        store[j] = (k[o], s[o], sf["filer"].to_numpy(), kd)
        store.pop(j - MX, None)

        # ACT filers of quarter j with a panel position, and their positions
        fj = (
            sf.filter(pl.col("npos") >= _OW1_ACT[0])
            .join(rows.select("filer").unique(), on="filer", how="semi")
            .join(adv, on="accession", how="left")
            .with_columns(
                pl.col("hf").fill_null(False),
                pl.col("mf").fill_null(False),
                pl.lit(j).cast(pl.Int64).alias("j"),
            )  # fmt: skip
            .drop("accession")
            .sort("filer")
        )
        ff = fj["filer"].to_numpy()
        kj = fj["known"].to_numpy().astype("datetime64[D]")
        pk = store[j][0]
        pfil = pk // _OW38_KEY
        sel = np.isin(pfil, ff)
        pk, ps = pk[sel], store[j][1][sel]
        fi = np.searchsorted(ff, pk // _OW38_KEY)
        pc = (pk % _OW38_KEY).astype(np.int64)
        P = pk.size
        # history: shares at m = j-MX+1 .. j and each filer's run start (first quarter after
        # the latest quarter without a report known by k(f, q_j))
        H = np.zeros((P, MX))
        m0f = np.full(ff.size, j - MX + 1, dtype=np.int64)
        for i in range(MX):
            m = j - MX + 1 + i
            if m == j:
                H[:, i] = ps
                continue
            sm = store.get(m)
            if m < 0 or sm is None:
                m0f = np.maximum(m0f, m + 1)
                continue
            keys, sh, sfil, skn = sm
            if sfil.size == 0:
                m0f = np.maximum(m0f, m + 1)
                continue
            x = np.minimum(np.searchsorted(sfil, ff), sfil.size - 1)
            has = (sfil[x] == ff) & (skn[x] <= kj)  # report for m known by k(f, q_j)
            m0f = np.where(has, m0f, np.maximum(m0f, m + 1))
            y = np.minimum(np.searchsorted(keys, pk), keys.size - 1)
            H[:, i] = np.where(keys[y] == pk, sh[y], 0.0)
        m0 = m0f[fi]
        cq = np.stack([cm[j - MX + 1 + i][pc] if j - MX + 1 + i >= 0 else np.full(P, np.nan)
                       for i in range(MX)], axis=1)  # fmt: skip
        it = np.int16 if max(ff.size, N) < 32767 else np.int32  # memory: 20M positions
        out = {"fi": fi.astype(it), "col": pc.astype(it),
               "s": ps.astype(np.float32)}  # fmt: skip
        # lots: shares added in quarter k (the run's first quarter: all its shares); average
        # cost keeps a lot's share of the position through cuts, so its weight at q_j is
        # lot_k x prod_{m > k} rho_m, rho_m = s_m / s_{m-1} on a cut (0 on an exit), else 1
        Hp = np.concatenate([np.zeros((P, 1)), H[:, :-1]], axis=1)
        inc = np.maximum(H - Hp, 0.0)
        with np.errstate(invalid="ignore", divide="ignore"):
            rho = np.where(Hp > H, H / np.where(Hp > 0, Hp, 1.0), 1.0)
        R = np.ones((P, MX))
        R[:, :-1] = np.cumprod(rho[:, :0:-1], axis=1)[:, ::-1]
        kk = np.arange(MX)[None, :]
        for Mq in _OW38_MS:
            k0 = (np.maximum(m0, j - Mq + 1) - (j - MX + 1))[:, None]
            w = np.where(kk == k0, H, np.where(kk > k0, inc, 0.0)) * R
            with np.errstate(invalid="ignore", divide="ignore"):
                out[f"avg{Mq}"] = (np.where(w > 0, w * cq, 0.0).sum(axis=1) / ps).astype(
                    np.float32)  # fmt: skip
        # FIFO lots over the full window: sales remove the oldest lots first
        k0 = (np.maximum(m0, j - MX + 1) - (j - MX + 1))[:, None]
        lot = np.where(kk == k0, H, np.where(kk > k0, inc, 0.0))
        sold = np.where(kk > k0, np.maximum(Hp - H, 0.0), 0.0).sum(axis=1)
        rem = np.clip(np.cumsum(lot, axis=1) - sold[:, None], 0.0, lot)
        with np.errstate(invalid="ignore", divide="ignore"):
            out["fifo13"] = (np.where(rem > 0, rem * cq, 0.0).sum(axis=1) / ps).astype(
                np.float32)  # fmt: skip
            out["new4"] = (rem[:, -4:].sum(axis=1) / ps).astype(np.float32)
        fils.append(fj.select("filer", "j", "known", "npos", "mf", "hf"))
        poss.append(out)

    meta = pl.concat(metas).with_columns(
        pl.col("known")
        .map_batches(lambda s: pl.Series(np.searchsorted(dates, s.to_numpy().astype(
            "datetime64[D]"), side="left")), return_dtype=pl.Int64)
        .alias("a")
    )  # fmt: skip
    nxt = (
        meta.sort("filer", "j")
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
        .select("filer", "j", "a", "a_next")
    )
    for j, f in enumerate(fils):
        if f is None:
            continue
        f = f.join(nxt, on=["filer", "j"], how="left").sort("filer")
        e = np.minimum(f["a_next"].to_numpy(), age_end[j])
        fils[j] = f.with_columns(pl.Series("e", np.minimum(e, T))).drop("a_next", "known")
    base = _Ow38Base(qs, fils, poss, pq, snap_row)
    _OW38_MEMO[key] = base
    return base


def _ow38_agg(p, c: Ctx, *, cost: str = "avg13", grp: str = "act", clock: str = "roll",
              meas: str = "rp", minh: int = 1) -> np.ndarray:  # fmt: skip
    """Share-weighted mean over the live filer-quarters of a per-position value, (T, N)
    float64, NaN where no filer is live. ``meas`` "rp": the cost per index unit (RP);
    "qend": the gain at the quarter-end close, 1 - cost / P(q); "new": the share of the
    position bought in the last 4 quarters; "sh": the summed shares (index units), not a
    mean. ``grp``: "act" (10-500 positions), "mf" / "hf" (ADV types within ACT), "conc"
    (10-60 positions). ``minh``: at least this many live holders."""
    b = _ow38_base(p, c)
    T, N = p.T, p.N
    num = np.zeros((T + 1, N))
    den = np.zeros((T + 1, N))
    cnt = np.zeros((T + 1, N), dtype=np.float32)
    for j, f in enumerate(b.fil):
        if f is None or f.height == 0:
            continue
        ps = b.pos[j]
        g = {"act": np.ones(f.height, dtype=bool), "mf": f["mf"].to_numpy(),
             "hf": f["hf"].to_numpy(), "conc": f["npos"].to_numpy() <= 60}[grp]  # fmt: skip
        if clock == "roll":
            a, e = f["a"].to_numpy(), f["e"].to_numpy()
        else:
            a = np.where(f["a"].to_numpy() <= b.snap_row[j], b.snap_row[j], T)
            e = np.full(f.height, b.snap_row[j + 1] if j + 1 < len(b.qs) else T)
        a, e = np.minimum(a, T), np.minimum(e, T)
        fi, cc = ps["fi"].astype(np.int64), ps["col"].astype(np.int64)
        s = ps["s"].astype(np.float64)
        x = ps[cost].astype(np.float64) if meas != "new" else ps["new4"].astype(np.float64)
        if meas == "qend":
            with np.errstate(invalid="ignore", divide="ignore"):
                x = 1.0 - x / b.pq[j][cc]
        elif meas == "sh":
            x = np.ones_like(s)
        keep = g[fi] & (a[fi] < e[fi]) & np.isfinite(x) & np.isfinite(s) & (s > 0)
        if not keep.any():
            continue
        fi, cc, s, x = fi[keep], cc[keep], s[keep], x[keep]
        ra, re_ = a[fi], e[fi]
        r0, r1 = int(ra.min()), int(re_.max()) + 1
        nb = (r1 - r0) * N
        ia, ie = (ra - r0) * N + cc, (re_ - r0) * N + cc
        for arr, w in ((num, s * x), (den, s), (cnt, None)):
            d = np.bincount(ia, weights=w, minlength=nb) - np.bincount(ie, weights=w, minlength=nb)
            arr[r0:r1] += d.reshape(r1 - r0, N).astype(arr.dtype)
    np.cumsum(num, axis=0, out=num)
    np.cumsum(den, axis=0, out=den)
    np.cumsum(cnt, axis=0, out=cnt)
    with np.errstate(invalid="ignore", divide="ignore"):
        if meas == "sh":
            out = np.where(cnt[:T] > 0.5, den[:T], np.nan)
        else:
            out = np.where((cnt[:T] >= minh - 0.5) & (cnt[:T] > 0.5) & (den[:T] > 0),
                           num[:T] / den[:T], np.nan)  # fmt: skip
    return out


def _ow38_ap(p, c: Ctx) -> np.ndarray:
    """Split-adjusted close in index units (close x exp(cumulative log split)), carried at
    most 5 sessions over missing bars; row s uses rows <= s."""

    def f():
        spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0).astype(np.float64)
        ap = np.asarray(p.close, dtype=np.float64) * np.exp(np.cumsum(np.log(spl), axis=0))
        from veyra.research import ops

        return ops.ffill(np.where(ap > 0, ap, np.nan), 5)

    return c.get("r2ow38_ap", f, double=True)


def _ow38_cgo(p, c: Ctx, lag: int = 1, **kw) -> np.ndarray:
    """CGO_i(t) = 1 - RP_i(t) / P_i(t-lag), clipped to [-2, 1]; for ``meas`` "qend" the
    share-weighted gain at each filer's quarter-end close (no price after the quarter)."""
    from veyra.research import ops

    k = _ow1_key(kw) + (f"_lag{lag}" if lag != 1 else "")

    def f():
        rp = _ow38_agg(p, c, **kw)
        if kw.get("meas") == "qend":
            return np.clip(rp, -2.0, 1.0)
        if kw.get("meas") == "new":  # not a gain: the share bought in the last 4 quarters
            return rp
        P1 = ops.delay(_ow38_ap(p, c), lag)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(1.0 - rp / P1, -2.0, 1.0)

    return c.get(f"r2ow38_cgo_{k}", f)


def _ow38_rets(p, c: Ctx) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """mom (12-1: log total return t-253 .. t-22), r21 (t-22 .. t-1) and the sector-relative
    21-session return ar21 (sum of S6 ``ar`` over t-21 .. t-1), all through t-1."""
    from veyra.research import ops

    def f_mom():
        lp = np.asarray(p.logp, dtype=np.float64)
        return ops.delay(lp, 22) - ops.delay(lp, 253)

    def f_r21():
        lp = np.asarray(p.logp, dtype=np.float64)
        return ops.delay(lp, 1) - ops.delay(lp, 22)

    def f_ar21():
        ar = _ow1_sector_rel(p, c)
        cs = np.cumsum(np.nan_to_num(ar), axis=0)
        n = np.cumsum(np.isfinite(ar), axis=0, dtype=np.float64)
        s21 = cs - ops.delay(cs, 21)
        n21 = n - ops.delay(n, 21)
        return ops.delay(np.where(n21 >= 15, s21, np.nan), 1)

    return (c.get("r2ow38_mom", f_mom), c.get("r2ow38_r21", f_r21),
            c.get("r2ow38_ar21", f_ar21))  # fmt: skip


def _ow38_longrets(p, c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """Long price-path measures through t-1: lt, the log total return t-756 .. t-253 (the
    evaluator's ``ltrev`` exposure, one session later), and ma, 1 - the mean total-return
    index over t-756 .. t-1 (at least 504 values) / its value at t-1: a price-only analogue of
    a 3-year cost basis."""
    from veyra.research import ops

    def f_lt():
        lp = np.asarray(p.logp, dtype=np.float64)
        return ops.delay(lp, 253) - ops.delay(lp, 756)

    def f_ma():
        lp = np.asarray(p.logp, dtype=np.float64)
        m = ops.ts_mean(np.exp(lp), 756, 504)
        with np.errstate(invalid="ignore", divide="ignore"):
            return ops.delay(1.0 - m / np.exp(lp), 1)

    return c.get("r2ow38_lt", f_lt), c.get("r2ow38_ma", f_ma)


def _ow38_lay(p, c: Ctx, *, cost: str = "avg13", grp: str = "act", clock: str = "roll",
              meas: str = "rp", minh: int = 1, ctrl: str = "mom", form: str = "z",
              lag: int = 1) -> np.ndarray:  # fmt: skip
    """The OW38 score. zc = z(CGO) over the universe (clipped at 3), residualised by
    ``ctrl``: "mom" on 12-1 momentum (catalogue), "none", "xpx" on momentum, the 21-session
    return and PR46's turnover-weighted price CGO (the institutional part only). ``form``:
    "z" zc; "news" zc where its sign matches the sign of the sector-relative 21-session return,
    else 0 (catalogue e); "inter" the demeaned product zc x z(ar21); "loss" min(zc, 0);
    "gain" max(zc, 0); "io" z(IO x CGO) with IO the ACT holders' share of the company;
    "dz" zc minus zc 63 sessions earlier. ``ctrl`` "xr21": on momentum and the 21-session
    return only; "xlt" as "xpx" plus the return t-756 .. t-253 and the 756-session
    mean-price ratio (``_ow38_longrets``); "xltn" as "xlt" plus the share of the holdings
    bought in the last 4 quarters. ``lag``: CGO against the close of t - lag (22:
    without the last month)."""
    from veyra.research import ops

    univ = c.univ
    agg = {"cost": cost, "grp": grp, "clock": clock, "meas": meas, "minh": minh}
    cgo = _ow38_cgo(p, c, lag=lag, **agg)
    mom, r21, ar21 = _ow38_rets(p, c)
    if form == "io":
        P1 = ops.delay(_ow38_ap(p, c), 1)
        mc1 = ops.delay(ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70), 1)
        sh = _ow38_agg(p, c, cost=cost, grp=grp, clock=clock, meas="sh")
        with np.errstate(invalid="ignore", divide="ignore"):
            io = np.clip(np.where(mc1 > 0, sh * P1 / mc1, np.nan), 0.0, 1.5)
        cgo = np.where(np.isfinite(io), cgo * io, np.nan)
    x = np.where(univ, cgo, np.nan).astype(np.float32)
    zc = ops.cs_zscore(x, univ, clip=3.0)
    if ctrl == "mom":
        zc = ops.cs_neutralize(zc, [mom], univ)
    elif ctrl == "xpx":
        from veyra.research.alphas.r2.px_risk import _pr46_cgo

        pxc = ops.delay(_pr46_cgo(p, c), 1)
        zc = ops.cs_neutralize(zc, [mom, r21, pxc], univ)
    elif ctrl == "xr21":
        zc = ops.cs_neutralize(zc, [mom, r21], univ)
    elif ctrl in ("xlt", "xltn"):  # every price-path control: also 3-year return, MA ratio
        from veyra.research.alphas.r2.px_risk import _pr46_cgo

        ex = [mom, r21, ops.delay(_pr46_cgo(p, c), 1), *_ow38_longrets(p, c)]
        if ctrl == "xltn":  # and the share of the holdings bought in the last 4 quarters
            ex.append(_ow38_cgo(p, c, **{**agg, "meas": "new"}))
        zc = ops.cs_neutralize(zc, ex, univ)
    if form == "news":
        ok = np.isfinite(ar21) & np.isfinite(zc)
        zc = np.where(ok, np.where(np.sign(zc) == np.sign(ar21), zc, 0.0), np.nan)
    elif form == "inter":
        za = ops.cs_zscore(np.where(univ, ar21, np.nan), univ, clip=3.0)
        zc = ops.cs_demean(zc * za, univ)
    elif form == "loss":
        zc = np.minimum(zc, 0.0)
    elif form == "gain":
        zc = np.maximum(zc, 0.0)
    elif form == "dz":
        zc = zc - ops.delay(zc, 63)
    return np.where(univ, zc, np.nan).astype(np.float32)


_N38 = "r2_ow38_cost_basis_overhang"
_D38 = ("Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost "
        "rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P")  # fmt: skip


def _ow38(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow38_{key}", lambda: _ow38_lay(p, c, **kw))

    return f


_OW38_VARIANTS = [
    # suffix, kwargs, transform, description
    ("", {}, "z", "; resid(z(CGO) | 12-1 momentum), ROLL (catalogue a)"),
    ("__raw", {"ctrl": "none"}, "z", "; raw z(CGO), no momentum control (variant b)"),
    ("__fifo", {"cost": "fifo13"}, "z", "; first-in-first-out cost (variant c, Frazzini)"),
    ("__mf", {"grp": "mf"}, "z", "; mutual-fund advisers (ADV) only (variant d)"),
    (
        "__news",
        {"form": "news"},
        "z",
        "; zc where its sign matches the 21-session news (variant e)",
    ),
    ("__inter", {"form": "inter"}, "z", "; demeaned zc x z(sector-relative 21-session return)"),
    ("__xpx", {"ctrl": "xpx"}, "z", "; resid on momentum, 21-session return and price CGO (PR46)"),
    ("__qend", {"meas": "qend"}, "z", "; gain at each filer's quarter-end close (no later price)"),
    ("__m8", {"cost": "avg8"}, "z", "; cost window 8 quarters"),
    ("__m4", {"cost": "avg4"}, "z", "; cost window 4 quarters"),
    ("__snap", {"clock": "snap"}, "z", "; SNAP clock: S(q) to S(q+1)"),
    (
        "__io",
        {"form": "io"},
        "z",
        "; z(IO x CGO): overhang weighted by the ACT share of the company",
    ),
    ("__loss", {"form": "loss"}, "z", "; loss side only: min(zc, 0)"),
    ("__gain", {"form": "gain"}, "z", "; gain side only: max(zc, 0)"),
    ("__rank", {}, "rank", "; rank transform"),
    # round 2, after the diagnosis: with P(t-1) the CGO is mostly the last month's return (P&L
    # correlation -0.69 with 1-month reversal, +0.77 with the price CGO at h0; h0 -0.12 against
    # 0.81 at h60). Without it (resid on 21-session return and price CGO, or the gain at the
    # quarter-end close) h0 is 0.86 / 0.63. Which control matters, and the plateau around it
    ("__xr21", {"ctrl": "xr21"}, "z", "; resid on momentum and the 21-session return only"),
    ("__p22", {"lag": 22}, "z", "; CGO against the close of t-22 (without the last month)"),
    ("__p22_xpx", {"lag": 22, "ctrl": "xpx"}, "z", "; CGO at t-22, resid as __xpx"),
    ("__qend_xpx", {"meas": "qend", "ctrl": "xpx"}, "z", "; quarter-end gain, resid as __xpx"),
    ("__xpx_fifo", {"cost": "fifo13", "ctrl": "xpx"}, "z", "; __xpx with FIFO cost"),
    ("__xpx_m8", {"cost": "avg8", "ctrl": "xpx"}, "z", "; __xpx, cost window 8 quarters"),
    ("__xpx_m4", {"cost": "avg4", "ctrl": "xpx"}, "z", "; __xpx, cost window 4 quarters"),
    ("__xpx_mf", {"grp": "mf", "ctrl": "xpx"}, "z", "; __xpx, mutual-fund advisers only"),
    ("__xpx_hf", {"grp": "hf", "ctrl": "xpx"}, "z", "; __xpx, hedge-fund advisers only"),
    ("__xpx_conc", {"grp": "conc", "ctrl": "xpx"}, "z", "; __xpx, filers with 10-60 positions"),
    ("__xpx_minh3", {"minh": 3, "ctrl": "xpx"}, "z", "; __xpx, at least 3 live holders"),
    ("__xpx_gain", {"form": "gain", "ctrl": "xpx"}, "z", "; __xpx, gain side only"),
    ("__xpx_loss", {"form": "loss", "ctrl": "xpx"}, "z", "; __xpx, loss side only"),
    ("__xpx_news", {"form": "news", "ctrl": "xpx"}, "z", "; __xpx where its sign matches news"),
    ("__xpx_io", {"form": "io", "ctrl": "xpx"}, "z", "; z(IO x CGO), resid as __xpx"),
    ("__xpx_rank", {"ctrl": "xpx"}, "rank", "; __xpx, rank transform"),
]

for _suf, _kw, _tr, _desc in _OW38_VARIANTS:
    alpha(_N38 + _suf, FAMILY, "OW38", _D38 + _desc, horizon="1-3m", transform=_tr)(
        _ow38(_ow1_key(_kw), **_kw)
    )


_OW38_VARIANTS_R3 = [
    # round 3: the __xpx family's score correlates +0.65 with the 3-year return t-756 .. t-253
    # (the evaluator's ltrev exposure). Is the 13F cost basis more than long-run momentum?
    (
        "__xlt",
        {"ctrl": "xlt"},
        "z",
        "; resid on every price path: as __xpx plus the return "
        "t-756 .. t-253 and the 756-session mean-price ratio",
    ),
    ("__p22_xlt", {"lag": 22, "ctrl": "xlt"}, "z", "; CGO at t-22, resid as __xlt"),
    ("__xlt_io", {"form": "io", "ctrl": "xlt"}, "z", "; z(IO x CGO), resid as __xlt"),
    ("__xlt_fifo", {"cost": "fifo13", "ctrl": "xlt"}, "z", "; __xlt with FIFO cost"),
]
for _suf, _kw, _tr, _desc in _OW38_VARIANTS_R3:
    alpha(_N38 + _suf, FAMILY, "OW38", _D38 + _desc, horizon="1-3m", transform=_tr)(
        _ow38(_ow1_key(_kw), **_kw)
    )


@alpha(_N38 + "__lt_ctrl", FAMILY, "OW38", "Control for OW38: z of the log total return "
       "t-756 .. t-253 (the 3-year return before the last year)", horizon="1-3m", transform="z")  # fmt: skip
def _ow38_lt_ctrl(p, c):
    from veyra.research import ops

    lt = _ow38_longrets(p, c)[0]
    return ops.cs_zscore(np.where(c.univ, lt, np.nan).astype(np.float32), c.univ, clip=3.0)


@alpha(_N38 + "__ma_ctrl", FAMILY, "OW38", "Control for OW38: z of 1 - the 756-session mean "
       "total-return index / its value at t-1 (price-only 3-year cost basis)", horizon="1-3m",
       transform="z")  # fmt: skip
def _ow38_ma_ctrl(p, c):
    from veyra.research import ops

    ma = _ow38_longrets(p, c)[1]
    return ops.cs_zscore(np.where(c.univ, ma, np.nan).astype(np.float32), c.univ, clip=3.0)


_OW38_VARIANTS_R4 = [
    # round 4: after every price-path control the score is stronger (1.28 / 1.12 at h0), its
    # P&L uncorrelated with the controls. What is left is when the institutions bought (their
    # cost against the price path). Is it recent accumulation (flow)? Plateau and splits
    (
        "__new_ctrl",
        {"meas": "new", "ctrl": "none"},
        "z",
        "; control: z(share of the ACT holdings bought in the last 4 quarters), not a gain",
    ),
    (
        "__xltn",
        {"ctrl": "xltn"},
        "z",
        "; as __xlt, also resid on the share bought in the last 4 quarters",
    ),
    ("__xlt_m8", {"cost": "avg8", "ctrl": "xlt"}, "z", "; __xlt, cost window 8 quarters"),
    ("__xlt_m4", {"cost": "avg4", "ctrl": "xlt"}, "z", "; __xlt, cost window 4 quarters"),
    ("__xlt_mf", {"grp": "mf", "ctrl": "xlt"}, "z", "; __xlt, mutual-fund advisers only"),
    ("__xlt_hf", {"grp": "hf", "ctrl": "xlt"}, "z", "; __xlt, hedge-fund advisers only"),
    ("__xlt_rank", {"ctrl": "xlt"}, "rank", "; __xlt, rank transform"),
    ("__xlt_gain", {"form": "gain", "ctrl": "xlt"}, "z", "; __xlt, gain side only"),
    ("__xlt_loss", {"form": "loss", "ctrl": "xlt"}, "z", "; __xlt, loss side only"),
    ("__qend_xlt", {"meas": "qend", "ctrl": "xlt"}, "z", "; quarter-end gain, resid as __xlt"),
    ("__xlt_news", {"form": "news", "ctrl": "xlt"}, "z", "; __xlt where its sign matches news"),
]
for _suf, _kw, _tr, _desc in _OW38_VARIANTS_R4:
    alpha(_N38 + _suf, FAMILY, "OW38", _D38 + _desc, horizon="1-3m", transform=_tr)(
        _ow38(_ow1_key(_kw), **_kw)
    )


# =========================================================================================
# OW46 · press_levered_hf
# =========================================================================================
# A levered fund must cut positions when its book falls; an unlevered mutual fund need not.
# Pressure on a stock should be strongest when its losing holders are levered hedge funds
# (Brunnermeier & Pedersen 2009). Report:
# docs/alpha_research/reports/institutional_holdings/OW46.md.
#
# Holder pressure (catalogue S11), for holder group G with holder weights g_f and look-back w:
#   HP_i(t) = sum_f g_f Own_fi (S_f - W_fi x_i) / sum_f g_f Own_fi (D_f - W_fi ok_i)
# x_j = log total return over t-w .. t-1 (closes through t-1), W_fj = the filer's book weight
# (value at the quarter-end close over its panel names), S_f = sum_j W_fj x_j, D_f = sum_j W_fj
# over names with a return: each holder's leave-one-out book return, weighted by the share of
# the company it owns (Own_fi = value at the quarter end / market cap at the quarter end, OW1's
# 13F fallback where ours is missing). Reports: OW1's selection (each filer's first full report
# for q, share rows, no ``suspect``). ADV type of the 13F filing (``filer_class_13f``, the ADV
# known at the 13F's known date, at most 500 days old): HF = hedge_fund, or private_fund for
# ADVs known before 2011-11-05 (S3). Leverage proxy LEV_f = RAUM / the 13F share value of the
# whole report (unmapped rows included); g_f = its percentile against the LEV of the previous
# quarter's HF filers known by S(q-1), a reference that is public before any report for q
# (no late filer of quarter q can move another filer's weight). Clocks: SNAP (catalogue: S(q)
# to S(q+1), reports known by S(q)) or ROLL (from k(f, q), ended by any later report of the
# filer known and 200 days after q). Score ORTH(HP) = cross-sectional residual of z(HP) on the
# stock's own w- and 5-session returns and its 2-digit SIC w-session return, all through t-1.
# Names without a live holder in the group have no score (NaN). Holdings read go back at most
# two quarters (the reference LEV) and about 200 days; returns w + 1 <= 64 sessions.

_OW46_FIRST = date(2010, 12, 31)  # first report quarter used (scores from early 2011)
_OW46_NMIN = 10  # filers with fewer mapped share positions are left out
_OW46_MEMO: dict[tuple, _Ow46Base] = {}


def _ow46_rows(q: date, last: date) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Each filer's first full report for ``q`` (as ``_ow23_rows``): its share rows mapped to a
    security (``filer``, ``sid``, ``shares``), and per filer ``npos`` (mapped positions),
    ``aum13`` (13F value of every share row of the report, unmapped rows included),
    ``known``, ``accession``."""
    path = _OW1_TEXT if q <= _OW1_TEXT_LAST else _OW1_XML
    r = (
        pl.scan_parquet(path)
        .filter(
            (pl.col("period") == q)
            & (pl.col("known") <= last)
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
    r = r.join(first, on="accession", how="semi")
    pos = r.filter(pl.col("sid").is_not_null()).group_by("filer", "sid").agg(pl.col("shares").sum())
    st = r.group_by("filer").agg(
        pl.col("value").sum().alias("aum13"),
        pl.col("known").first(),
        pl.col("accession").first(),
        pl.col("sid").filter(pl.col("sid").is_not_null()).n_unique().alias("npos"),
    )
    return pos, st


def _ow46_adv(last: date) -> pl.DataFrame:
    """accession -> hf, mf (as ``_ow23_adv``), raum, hf_share, era (exempt reporting adviser:
    no RAUM), for ADVs at most 500 days old at the 13F's known date."""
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
            "raum",
            "hf_share",
            (pl.col("filer_kind") == "era").alias("era"),
        )  # fmt: skip
        .unique("accession")
        .collect()
    )


@dataclass
class _Ow46Base:
    """Per report quarter j (``qs[j]``, None before ``_OW46_FIRST``):

    - ``fil[j]``: filers with at least 10 mapped positions that are ACT (at most 500) or a
      hedge-fund or mutual-fund adviser, in CSR row order: filer, npos, aum13, raum, lev, hf,
      mf, ``a`` (row of k(f, q)), ``e`` (ROLL end), ``g`` (LEV percentile against the previous
      quarter's HF filers known by S(q-1); NaN without a LEV);
    - ``V[j]``: (filers, N) CSR of position values at the quarter-end close (panel names);
    - ``mc[j]``: (N,) market cap at the quarter end (OW1's 13F fallback);
    - ``snap_row[j]``: row of S(q_j) (T when after the panel);
    - ``seen[j]``: (N,) members by S(q_j), the stocks of a book's return (``_members_by``)."""

    qs: list[date]
    fil: list
    V: list
    mc: list
    snap_row: np.ndarray
    seen: list


def _ow46_base(p, c: Ctx) -> _Ow46Base:
    dates = p.dates.astype("datetime64[D]")
    last = min(LAST_KNOWN, dates[-1].astype(object))
    key = (id(p.ret), id(p.close), p.T, p.N, str(p.dates[0]), str(p.dates[-1]), last)
    if key in _OW46_MEMO:
        return _OW46_MEMO[key]
    while len(_OW46_MEMO) >= 2:  # the real panel's base and at most one other (leak checks)
        _OW46_MEMO.pop(next(iter(_OW46_MEMO)))
    qs = _ow1_quarter_ends(last)
    col = {s: i for i, s in enumerate(p.ids)}
    T, N = p.T, p.N
    qrow = np.searchsorted(dates, np.array(qs, dtype="datetime64[D]"), side="right") - 1
    snaps = [_ow1_snapshot(q) for q in qs]
    snap_row = np.searchsorted(dates, np.array(snaps, dtype="datetime64[D]"), side="left")
    snap_row = np.where(np.array(snaps, dtype="datetime64[D]") <= dates[-1], snap_row, T)
    age_end = np.searchsorted(dates, np.array(
        [q + timedelta(days=_OW1_MAX_AGE + 1) for q in qs], dtype="datetime64[D]"),
        side="left")  # fmt: skip
    close = np.asarray(p.close, dtype=np.float64)
    spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0).astype(np.float64)
    lspl = np.cumsum(np.log(spl), axis=0)
    del spl
    mcap = c.fund("mcap")
    adv = _ow46_adv(last)
    nan = np.full(N, np.nan)

    metas, fils, Vs, mcs = [], [], [], []
    prox = ref = None
    for j, q in enumerate(qs):
        rq = int(qrow[j])
        if q < _OW46_FIRST - timedelta(days=95) or rq < 0:  # quarter before the first: only
            fils.append(None)  # its fallback cap and LEV reference are needed
            Vs.append(None)
            mcs.append(None)
            continue
        pos, st = _ow46_rows(q, last)
        metas.append(st.select("filer", pl.lit(j).cast(pl.Int64).alias("j"), "known"))
        pos = pos.with_columns(
            pl.col("sid").replace_strict(col, default=-1, return_dtype=pl.Int64).alias("col")
        ).filter(pl.col("col") >= 0)
        cl_q, ls_q = close[rq], lspl[rq]
        mc_q = np.asarray(mcap[rq], dtype=np.float64)
        # OW1's market-cap fallback: the 13F value of q-1 reports known by S(q-1), over that
        # quarter's median ratio to our market cap, carried by the price change
        if prox is not None:
            p_inst, p_cl, p_ls = prox
            est = p_inst * np.exp(ls_q - p_ls) * cl_q / p_cl
        else:
            est = nan
        mc_q = np.where(np.isfinite(mc_q) & (mc_q > 0), mc_q,
                        np.where(np.isfinite(est) & (est > 0), est, np.nan))  # fmt: skip
        early = st.filter(pl.col("known") <= snaps[j]).select("filer")
        rs = pos.join(early, on="filer", how="semi")
        cc = rs["col"].to_numpy()
        inst = np.zeros(N)
        np.add.at(inst, cc, rs["shares"].to_numpy() * np.nan_to_num(cl_q[cc]))
        mc0 = np.asarray(mcap[rq], dtype=np.float64)
        both = np.isfinite(mc0) & (mc0 > 0) & (inst > 0) & _members_by(p, snaps[j])
        ratio = float(np.median(inst[both] / mc0[both])) if both.sum() >= 20 else 0.7
        with np.errstate(invalid="ignore", divide="ignore"):
            prox = (np.where(inst > 0, inst / ratio, np.nan), cl_q, ls_q)

        f = (
            st.filter(pl.col("npos") >= _OW46_NMIN)
            .join(adv, on="accession", how="left")
            .with_columns(
                pl.col("hf").fill_null(False),
                pl.col("mf").fill_null(False),
                pl.col("era").fill_null(False),
                (pl.col("raum") / pl.col("aum13")).alias("lev"),
            )
            .filter((pl.col("npos") <= _OW1_ACT[1]) | pl.col("hf") | pl.col("mf"))
            .sort("filer")
        )
        # LEV reference: HF filers of this quarter known by S(q), used for quarter j + 1
        new_ref = np.sort(
            f.filter(pl.col("hf") & (pl.col("known") <= snaps[j]) & pl.col("lev").is_finite()
                     & (pl.col("lev") > 0))["lev"].to_numpy()
        )  # fmt: skip
        if q < _OW46_FIRST:
            fils.append(None)
            Vs.append(None)
            mcs.append(None)
            ref = new_ref
            continue
        lev = f["lev"].to_numpy().astype(np.float64)
        ok = np.isfinite(lev) & (lev > 0)
        if ref is not None and ref.size >= 20:
            g = np.where(ok, np.searchsorted(ref, np.where(ok, lev, 0.0), side="right")
                         / ref.size, np.nan)  # fmt: skip
        else:
            g = np.full(lev.size, np.nan)
        ref = new_ref
        ff = f["filer"].to_numpy()
        pk = pos.join(f.select("filer"), on="filer", how="semi")
        pc = pk["col"].to_numpy()
        val = pk["shares"].to_numpy() * cl_q[pc]
        okv = np.isfinite(val) & (val > 0)
        fi = np.searchsorted(ff, pk["filer"].to_numpy())
        V = sparse.csr_matrix((val[okv], (fi[okv], pc[okv])), shape=(ff.size, N))
        V.sum_duplicates()
        fils.append(f.with_columns(pl.Series("g", g), pl.lit(j).cast(pl.Int64).alias("j")))
        Vs.append(V)
        mcs.append(mc_q)

    meta = pl.concat(metas).with_columns(
        pl.col("known")
        .map_batches(lambda s: pl.Series(np.searchsorted(dates, s.to_numpy().astype(
            "datetime64[D]"), side="left")), return_dtype=pl.Int64)
        .alias("a")
    )  # fmt: skip
    nxt = (
        meta.sort("filer", "j")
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
        .select("filer", "j", "a", "a_next")
    )
    for j, f in enumerate(fils):
        if f is None:
            continue
        f = f.join(nxt, on=["filer", "j"], how="left").sort("filer")
        e = np.minimum(f["a_next"].to_numpy(), age_end[j])
        fils[j] = f.with_columns(pl.Series("e", np.minimum(e, T))).drop("a_next")
    base = _Ow46Base(qs, fils, Vs, mcs, snap_row, [_members_by(p, x) for x in snaps])
    _OW46_MEMO[key] = base
    return base


def _ow46_x(p, c: Ctx, w: int, skip: int = 0) -> np.ndarray:
    """x_w(t): log total return over t-w-skip .. t-1-skip (closes through t-1)."""
    from veyra.research import ops

    def f():
        lp = np.asarray(p.logp, dtype=np.float64)
        return ops.delay(lp, 1 + skip) - ops.delay(lp, 1 + w + skip)

    return c.get(f"r2ow46_x{w}" + (f"s{skip}" if skip else ""), f)


def _ow46_windows(b: _Ow46Base, p, j: int, clock: str) -> tuple[np.ndarray, np.ndarray]:
    """Live rows [a, e) of each filer of quarter j (``b.fil[j]`` order); a = e when not live."""
    T = p.T
    f = b.fil[j]
    if clock == "roll":
        a, e = f["a"].to_numpy(), f["e"].to_numpy()
    else:
        s0 = int(b.snap_row[j])
        s1 = int(b.snap_row[j + 1]) if j + 1 < len(b.qs) else T
        a = np.where(f["a"].to_numpy() <= s0, s0, T)
        e = np.full(f.height, s1)
    a, e = np.minimum(a, T), np.minimum(e, T)
    return a, np.maximum(a, e)


def _ow46_hp(p, c: Ctx, *, grp: str = "hf", g: str = "lev", w: int = 10,
             clock: str = "snap", neg: bool = False, pos: bool = False, skip: int = 0,
             norm: bool = True) -> np.ndarray:  # fmt: skip
    """HP_i[G, g, w](t), (T, N) float64, NaN where no filer of the group is live on i.
    ``grp``: "hf" (hedge-fund advisers, any size from 10 positions), "hfact" (hedge funds with
    at most 500 positions), "mf" (mutual-fund advisers from 10 positions), "act" (all filers
    with 10-500 positions), "nohf" (ACT filers that are not hedge funds). ``g``: "lev" (LEV
    percentile; filers without a LEV out), "one", "hi" / "lo" (1 in the top / bottom third of
    the LEV reference, else out), "lev5" (LEV percentile, filers with LEV above 5 out: mostly
    macro, credit or multi-asset books, whose RAUM is not equity leverage). ``neg``: in the
    numerator only holders whose w-session book return is negative (the old ``neg`` cut);
    ``pos`` only those with a positive one. ``skip``: returns over t-w-skip .. t-1-skip.
    ``norm`` False: the numerator alone (the ownership-weighted sum of the holders'
    leave-one-out book returns: pressure that grows with how much of i the group owns), NaN
    where no group holder is live."""
    b = _ow46_base(p, c)
    T, N = p.T, p.N
    X = _ow46_x(p, c, w, skip)
    num = np.zeros((T, N))
    den = np.zeros((T, N))
    for j, f in enumerate(b.fil):
        if f is None or f.height == 0:
            continue
        hf, mf, npos = f["hf"].to_numpy(), f["mf"].to_numpy(), f["npos"].to_numpy()
        act = npos <= _OW1_ACT[1]
        sel = {"hf": hf, "hfact": hf & act, "mf": mf, "act": act, "nohf": act & ~hf}[grp]
        gp = f["g"].to_numpy()
        lev = f["lev"].to_numpy()
        if g == "one":
            gw = np.ones(f.height)
        elif g == "lev":
            gw = np.nan_to_num(gp)
        elif g == "hi":
            gw = (np.nan_to_num(gp) > 2 / 3).astype(np.float64)
        elif g == "lo":
            gw = (np.isfinite(gp) & (gp <= 1 / 3)).astype(np.float64)
        else:  # lev5
            gw = np.where(np.isfinite(lev) & (lev <= 5.0), np.nan_to_num(gp), 0.0)
        a, e = _ow46_windows(b, p, j, clock)
        keep = sel & (gw > 0) & (a < e)
        if not keep.any():
            continue
        V = b.V[j][np.flatnonzero(keep)]
        gw, a, e = gw[keep], a[keep], e[keep]
        book = (V @ sparse.diags(b.seen[j].astype(np.float64))).tocsr()
        tot = np.asarray(book.sum(axis=1)).ravel()
        W = (sparse.diags(np.where(tot > 0, 1.0 / np.where(tot > 0, tot, 1.0), 0.0)) @ book).tocsr()
        mc = b.mc[j]
        inv = np.where(np.isfinite(mc) & (mc > 0), 1.0 / np.where(mc > 0, mc, 1.0), 0.0)
        Own = (V @ sparse.diags(inv)).tocsr()
        Own.data = np.minimum(Own.data, 1.0)
        Own.eliminate_zeros()
        OW = Own.multiply(W).tocsr()
        r0, r1 = int(a.min()), int(e.max())
        rows = np.arange(r0, r1)
        L = ((rows[:, None] >= a[None, :]) & (rows[:, None] < e[None, :])).astype(np.float64)
        G = L * gw[None, :]  # (R, F) live weight
        xb = np.asarray(X[r0:r1], dtype=np.float64)
        ok = np.isfinite(xb)
        x0 = np.where(ok, xb, 0.0)
        okf = ok.astype(np.float64)
        S = (W @ x0.T).T  # (R, F) book returns (unnormalised)
        D = (W @ okf.T).T
        Gn = G * (S < 0) if neg else (G * (S > 0) if pos else G)
        num[r0:r1] += (Own.T @ (Gn * S).T).T - x0 * (OW.T @ Gn.T).T
        den[r0:r1] += (Own.T @ (G * D).T).T - okf * (OW.T @ G.T).T
    if not norm:
        return np.where(den > 1e-12, num, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 1e-12, num / den, np.nan)


def _ow46_orth(p, c: Ctx, hp: np.ndarray, w: int) -> np.ndarray:
    """ORTH(., w): residual of z(hp) on the own w- and 5-session returns and the 2-digit SIC
    w-session return, all through t-1 (float32)."""
    from veyra.research import ops

    univ = c.univ
    ind = c.get(f"r2ow46_ind{w}", lambda: ops.delay(ops.ts_sum(c.ind_lr, w), 1))
    z = ops.cs_zscore(np.where(univ, hp, np.nan).astype(np.float32), univ, clip=3.0)
    return ops.cs_neutralize(z, [_ow46_x(p, c, w), _ow46_x(p, c, 5), ind], univ)


def _ow46_lay(p, c: Ctx, *, grp: str = "hf", g: str = "lev", w: int = 10, clock: str = "snap",
              neg: bool = False, orth: bool = True, form: str = "", pos: bool = False,
              skip: int = 0, norm: bool = True, reg: str = "") -> np.ndarray:  # fmt: skip
    """The OW46 score: ORTH(HP[grp, g, w]) (``orth`` False: z(HP) only). ``form`` "mfc": the
    contrast ORTH(HP[HF, g, w]) - ORTH(HP[MF, 1, w]) (catalogue b), each z-scored; a name
    with only one of the two takes that one. "xact": the HF score's cross-sectional residual
    on the same score from ACT filers that are not hedge funds (what HF holders add).
    ``reg`` "dn" / "up": only sessions whose equal-weighted universe log return over
    t-w .. t-1 is negative / positive (NaN for every name on the others: no position)."""
    from veyra.research import ops

    univ = c.univ
    kw = {"grp": grp, "g": g, "w": w, "clock": clock, "neg": neg}
    if pos or skip or not norm:  # keys of the first batches unchanged
        kw.update(pos=pos, skip=skip, norm=norm)

    def one(**k):
        hp = c.get(f"r2ow46_hp_{_ow1_key(k)}", lambda: _ow46_hp(p, c, **k))
        if orth:
            return _ow46_orth(p, c, hp, w)
        return ops.cs_zscore(np.where(univ, hp, np.nan).astype(np.float32), univ, clip=3.0)

    x = one(**kw)
    if form == "mfc":
        zh = ops.cs_zscore(x, univ, clip=3.0)
        zm = ops.cs_zscore(one(**{**kw, "grp": "mf", "g": "one"}), univ, clip=3.0)
        x = np.where(np.isfinite(zh) | np.isfinite(zm), np.nan_to_num(zh) - np.nan_to_num(zm),
                     np.nan)  # fmt: skip
    elif form == "xact":
        xo = one(**{**kw, "grp": "nohf", "g": "one"})
        x = ops.cs_neutralize(x, [xo], univ)
    if reg:
        lm = np.log1p(np.asarray(c.mkt, dtype=np.float64))
        cs = np.concatenate([[0.0], np.cumsum(np.nan_to_num(lm))])
        t = np.arange(p.T)
        mw = np.where(t >= w, cs[t] - cs[np.maximum(t - w, 0)], np.nan)  # rows t-w .. t-1
        on = (mw < 0) if reg == "dn" else (mw > 0)
        x = np.where(on[:, None], x, np.nan)
    return np.where(univ, x, np.nan).astype(np.float32)


_N46 = "r2_ow46_press_levered_hf"
_D46 = ("Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns "
        "weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and "
        "industry returns")  # fmt: skip


def _ow46(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow46_{key}", lambda: _ow46_lay(p, c, **kw))

    return f


_OW46_VARIANTS = [
    # suffix, kwargs, transform, description
    ("", {}, "z", "; HF filers, g = LEV percentile, w = 10, SNAP, ORTH (catalogue)"),
    ("__w5", {"w": 5}, "z", "; look-back w = 5 sessions"),
    ("__w21", {"w": 21}, "z", "; look-back w = 21 sessions"),
    ("__neg", {"neg": True}, "z", "; losing holders only in the numerator (variant c)"),
    ("__raw", {"orth": False}, "z", "; z(HP) without the ORTH step"),
    ("__roll", {"clock": "roll"}, "z", "; ROLL clock: from each filer's own 13F known date"),
]

for _suf, _kw, _tr, _desc in _OW46_VARIANTS:
    alpha(_N46 + _suf, FAMILY, "OW46", _D46 + _desc, horizon="weeks", transform=_tr)(
        _ow46(_ow1_key(_kw), **_kw)
    )


_OW46_VARIANTS_R2 = [
    # leverage weighting (catalogue d and the LEV diagnosis) and holder groups (catalogue b),
    # planned with the first batch
    ("__g1", {"g": "one"}, "z", "; all HF filers, no leverage weight (variant d)"),
    ("__hilev", {"g": "hi"}, "z", "; only HF filers in the top third of LEV"),
    ("__lolev", {"g": "lo"}, "z", "; only HF filers in the bottom third of LEV (leverage test)"),
    ("__lev5", {"g": "lev5"}, "z", "; LEV percentile, HF filers with LEV above 5 left out"),
    ("__hfact", {"grp": "hfact"}, "z", "; HF filers with at most 500 positions"),
    ("__mf", {"grp": "mf", "g": "one"}, "z", "; control: mutual-fund advisers' pressure"),
    ("__mfc", {"form": "mfc"}, "z", "; contrast: ORTH(HP[HF, LEV]) - ORTH(HP[MF]) (variant b)"),
    ("__act", {"grp": "act", "g": "one"}, "z", "; control: all ACT filers (old base family)"),
    ("__nohf", {"grp": "nohf", "g": "one"}, "z", "; control: ACT filers that are not HF"),
]
for _suf, _kw, _tr, _desc in _OW46_VARIANTS_R2:
    alpha(_N46 + _suf, FAMILY, "OW46", _D46 + _desc, horizon="weeks", transform=_tr)(
        _ow46(_ow1_key(_kw), **_kw)
    )


_OW46_VARIANTS_R3 = [
    # after the first two rounds: leverage weighting adds nothing (__g1 >= main, __lolev >
    # __hilev), mutual funds and non-HF ACT filers give stronger pressure, the main's P&L is
    # 0.81 correlated with the ACT pressure and nothing is left after it, and the losing-holder
    # cut (__neg) is flat. Which side carries it, is the size of the HF stake the signal,
    # does HF add anything to other holders, and is it stronger in falling markets?
    ("__pos", {"pos": True}, "z", "; winning holders only in the numerator"),
    ("__amt", {"norm": False}, "z", "; numerator only: pressure scaled by the HF stake"),
    (
        "__amtneg",
        {"norm": False, "neg": True},
        "z",
        "; numerator only, losing holders only: HF stake under loss",
    ),
    ("__skip1", {"skip": 1}, "z", "; book returns over t-11 .. t-2 (skip the last session)"),
    ("__xact", {"form": "xact"}, "z", "; resid on the same score from non-HF ACT filers"),
    ("__dn", {"reg": "dn"}, "z", "; only sessions after a falling market (w-session EW return)"),
    ("__up", {"reg": "up"}, "z", "; only sessions after a rising market"),
    (
        "__act_dn",
        {"grp": "act", "g": "one", "reg": "dn"},
        "z",
        "; control: ACT pressure, only sessions after a falling market",
    ),
]
for _suf, _kw, _tr, _desc in _OW46_VARIANTS_R3:
    alpha(_N46 + _suf, FAMILY, "OW46", _D46 + _desc, horizon="weeks", transform=_tr)(
        _ow46(_ow1_key(_kw), **_kw)
    )


_OW46_VARIANTS_R4 = [
    # the winning-holder side carries the HF score (__pos 1.19 at h0, __neg 0.14): is that
    # asymmetry special to hedge funds or general to all active holders?
    ("__g1_pos", {"g": "one", "pos": True}, "z", "; all HF filers, winning holders only"),
    (
        "__act_pos",
        {"grp": "act", "g": "one", "pos": True},
        "z",
        "; control: ACT filers, winning holders only",
    ),
    (
        "__act_neg",
        {"grp": "act", "g": "one", "neg": True},
        "z",
        "; control: ACT filers, losing holders only",
    ),
]
for _suf, _kw, _tr, _desc in _OW46_VARIANTS_R4:
    alpha(_N46 + _suf, FAMILY, "OW46", _D46 + _desc, horizon="weeks", transform=_tr)(
        _ow46(_ow1_key(_kw), **_kw)
    )


_OW46_VARIANTS_R5 = [
    # plateau of the winning-HF-holder score (__g1_pos) across the look-back and the clock
    ("__g1_pos_w5", {"g": "one", "pos": True, "w": 5}, "z", "; __g1_pos, w = 5"),
    ("__g1_pos_w21", {"g": "one", "pos": True, "w": 21}, "z", "; __g1_pos, w = 21"),
    ("__g1_pos_roll", {"g": "one", "pos": True, "clock": "roll"}, "z", "; __g1_pos, ROLL clock"),
]
for _suf, _kw, _tr, _desc in _OW46_VARIANTS_R5:
    alpha(_N46 + _suf, FAMILY, "OW46", _D46 + _desc, horizon="weeks", transform=_tr)(
        _ow46(_ow1_key(_kw), **_kw)
    )


# =========================================================================================
# OW67 Â· 13d_first_fast
# =========================================================================================
# A new 13D is read first by specialists; generalists and index-aware holders adjust over the
# next days, so the announcement move continues briefly (catalogue E, S9). Report:
# docs/alpha_research/reports/institutional_holdings/OW67.md.
#
# Events: a stake's first filing on Schedule 13D (an original, not an amendment, with no
# filing of the same (filer, security) stake in the ``_OW67_WIN`` calendar days before), by a
# non-index holder (``NSUBJ``: at most 50 distinct subject companies filed on in the same
# window), ``pct`` >= 5, and not a deal 13D (``flag_deal`` without an activist flag).
# Value v = 1 + clip((pct - 5) / 5, 0, 2).
#
# Timing (decision 1). Clock "k" (the 15:30 version): an event enters at row K = ``known``,
# the acceptance session if EDGAR accepted it before 15:30 ET, else the next session; the
# position bought at the close of K earns from K+1. Clock "c" (the close version): every event
# enters at the first session after its acceptance date (same-day events one session later),
# i.e. what a close-of-day reader of EDGAR would trade. Per-event inputs read the 15:30
# snapshot of K (``r_1530``) and full bars through K-1 only (liquidity rank, run-up).
#
# Look-back (decision 12): the first-filing and NSUBJ windows are ``_OW67_WIN`` = 1,380
# calendar days (at most 986 sessions) before the event, and a score holds an event at most
# H - 1 <= 20 sessions, so a score reads filings at most 1,006 sessions back. The long-hold
# control (126 sessions) uses ``_OW67_WIN_LONG`` = 1,230 days (at most 879 + 125 sessions).
# Filings known after ``LAST_KNOWN`` are never read. No position = NaN: a session with no live
# event in the universe is NaN for every name; names without an event hold 0 (not gated).

_OW67_STAKES = config.DATA_DIR / "clean" / "sec" / "stakes_filings.parquet"
_OW67_ACTFLAGS = (
    "flag_board",
    "flag_strategic",
    "flag_sale",
    "flag_buyback",
    "flag_management",
    "flag_engagement",
)
_OW67_WIN = 1380  # calendar days: first-filing and NSUBJ windows (H <= 21)
_OW67_WIN_LONG = 1230  # calendar days, for the 126-session long-hold control
_OW67_NSUBJ_MAX = 50  # S9: non-index holder
_OW67_CUT = 15 * 60 + 30  # 15:30 ET in minutes
_OW67_MEMO: dict[tuple, object] = {}


def _ow67_table(win: int) -> pl.DataFrame:
    """OW67 events (one row per first 13D and security, filings known by ``LAST_KNOWN``):
    ``security_id``, ``known``, ``acc_date`` (acceptance date, New York), ``acc_min``
    (minutes after midnight, New York; null without an acceptance time), ``event_date``,
    ``pct``, ``v``, ``act`` (an activist flag), ``fund`` (main reporting person not IN or CO),
    ``filer_cik``."""
    key = ("tab", win, LAST_KNOWN)
    if key in _OW67_MEMO:
        return _OW67_MEMO[key]
    cols = [
        "security_id", "schedule", "amendment", "accepted", "known", "event_date",
        "subject_cik", "filer_cik", "percent", "percent_last", "below5", "person_types",
        "flag_deal", *_OW67_ACTFLAGS,
    ]  # fmt: skip
    s = pl.read_parquet(_OW67_STAKES, columns=cols).filter(
        pl.col("known").is_not_null(), pl.col("known") <= LAST_KNOWN,
        pl.col("filer_cik").is_not_null(),
    )  # fmt: skip
    et = pl.col("accepted").dt.convert_time_zone("America/New_York")
    s = s.with_columns(
        et.dt.date().alias("acc_date"),
        (et.dt.hour().cast(pl.Int32) * 60 + et.dt.minute().cast(pl.Int32)).alias("acc_min"),
    ).sort("known", "accepted", nulls_last=True)
    # NSUBJ: distinct subject companies the filer filed on (any schedule, mapped or not) with
    # ``known`` in [known - win, known]
    subj = s.select("filer_cik", "subject_cik", pl.col("known").alias("k2")).unique()
    # previous filing of the same stake (filer, security), by acceptance order
    m = s.filter(pl.col("security_id").is_not_null()).with_columns(
        pl.col("known").shift(1).over("filer_cik", "security_id").alias("prev_known")
    )
    first = pl.col("prev_known").is_null() | (
        (pl.col("known") - pl.col("prev_known")).dt.total_days() > win
    )
    pct = (
        pl.when(pl.col("below5").fill_null(False))
        .then(0.0)
        .otherwise(pl.coalesce("percent", "percent_last"))
    )
    act = pl.any_horizontal([pl.col(f).fill_null(False) for f in _OW67_ACTFLAGS])
    d = m.filter((pl.col("schedule") == "13D") & ~pl.col("amendment").fill_null(False) & first)
    d = d.with_columns(pct.alias("pct"), act.alias("act")).filter(
        (pl.col("pct") >= 5) & ~(pl.col("flag_deal").fill_null(False) & ~pl.col("act"))
    )
    ev = d.select("filer_cik", "known").unique()
    ns = (
        ev.join(subj, on="filer_cik")
        .filter(
            (pl.col("k2") <= pl.col("known"))
            & ((pl.col("known") - pl.col("k2")).dt.total_days() <= win)
        )
        .group_by("filer_cik", "known")
        .agg(pl.col("subject_cik").n_unique().alias("nsubj"))
    )
    d = d.join(ns, on=["filer_cik", "known"], how="left").filter(
        pl.col("nsubj").fill_null(0) <= _OW67_NSUBJ_MAX
    )
    main_type = pl.col("person_types").list.first()
    out = d.select(
        "security_id", "known", "acc_date", "acc_min", "event_date", "pct",
        (1 + ((pl.col("pct") - 5) / 5).clip(0, 2)).alias("v"), "act",
        (main_type.is_not_null() & ~main_type.is_in(["IN", "CO"])).alias("fund"),
        "filer_cik",
    )  # fmt: skip
    _OW67_MEMO[key] = out
    return out


def _ow67_events(p, c: Ctx, win: int = _OW67_WIN) -> dict[str, np.ndarray]:
    """OW67 events on panel ``p``, as numpy columns: ``col``; ``k`` (row of ``known``, the
    15:30 clock) and ``kc`` (row of the first session after the acceptance date, the close
    clock); ``sd`` (accepted before 15:30 of a session, traded that day); ``v``, ``act``,
    ``fund``; ``small`` (less liquid half: 63-session dollar-volume rank at K-1 below the
    median); ``rx`` (industry-relative log return close K-1 -> 15:30 K, NaN without a
    snapshot); ``ru`` (industry-relative log return over K-10 .. K-1)."""
    key = ("ev", win, LAST_KNOWN)
    hit = _OW67_MEMO.get(key)
    if hit is not None and hit[0] is p:  # the same panel object, not a reused id
        return hit[1]
    t = _ow67_table(win)
    dates = p.dates.astype("datetime64[D]")
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(x, -1) for x in t["security_id"].to_list()], dtype=np.int64)
    kn = t["known"].to_numpy().astype("datetime64[D]")
    acc = t["acc_date"].to_numpy().astype("datetime64[D]")
    k = np.searchsorted(dates, kn, "left")
    acc_ok = ~np.isnat(acc)
    kc = np.where(acc_ok, np.searchsorted(dates, np.where(acc_ok, acc, kn), "right"), k)
    am = t["acc_min"].fill_null(24 * 60).to_numpy()
    T = len(dates)
    ok = (col >= 0) & (k < T) & (k >= 11)
    k_safe = np.minimum(k, T - 1)
    sd = ok & acc_ok & (am < _OW67_CUT) & (dates[k_safe] == np.where(acc_ok, acc, kn))
    e = {
        "col": col[ok], "k": k[ok], "kc": np.minimum(kc[ok], T), "sd": sd[ok],
        "v": t["v"].to_numpy()[ok].astype(np.float64), "act": t["act"].to_numpy()[ok],
        "fund": t["fund"].to_numpy()[ok],
    }  # fmt: skip
    r, cc = e["k"], e["col"]
    lq = c.liq_rank(63)
    e["small"] = np.asarray(lq[r - 1, cc] < 0)
    # day-K reaction to 15:30 and run-up, industry-relative (members of the same SIC2 on the
    # row, at least 3 with a value), computed on the event rows only
    r1530, lr = c.r_1530, c.lr
    sic, mem = c.sic, p.member
    rx = np.full(len(r), np.nan)
    ru = np.full(len(r), np.nan)

    def rel(x_row, row, j):
        okr = mem[row] & np.isfinite(x_row) & (sic[row] >= 0)
        g = sic[row] == sic[row, j]
        sel = okr & g
        if sel.sum() < 3 or not np.isfinite(x_row[j]):
            return np.nan
        return x_row[j] - x_row[sel].mean()

    for i in range(len(r)):
        rx[i] = rel(np.log1p(r1530[r[i]].astype(np.float64)), r[i], cc[i])
        acc_ru = 0.0
        for a in range(1, 11):
            v = rel(lr[r[i] - a].astype(np.float64), r[i] - a, cc[i])
            acc_ru = acc_ru + (0.0 if not np.isfinite(v) else v)
        ru[i] = acc_ru
    e["rx"], e["ru"] = rx, ru
    _OW67_MEMO[key] = (p, e)
    return e


def _ow67_mask(e: dict, sel: str) -> np.ndarray:
    """Events kept by ``sel``: "all", "sd" (accepted before 15:30, same-day), "late" (the
    others), "act", "fund", "actfund", "small" (less liquid half at K-1), "big", "pos" /
    "neg" (day-K reaction to 15:30 above / below 0), "quiet" (its absolute value below 1%);
    several joined by "&" are all required."""
    m = np.ones(len(e["k"]), dtype=bool)
    rx = e["rx"]
    for s in sel.split("&"):
        if s == "sd":
            m = m & e["sd"]
        elif s == "late":
            m = m & ~e["sd"]
        elif s == "act":
            m = m & e["act"]
        elif s == "fund":
            m = m & e["fund"]
        elif s == "actfund":
            m = m & e["act"] & e["fund"]
        elif s == "small":
            m = m & e["small"]
        elif s == "big":
            m = m & ~e["small"]
        elif s == "pos":
            m = m & (rx > 0)
        elif s == "neg":
            m = m & (rx < 0)
        elif s == "quiet":
            m = m & (np.abs(rx) < 0.01)
        elif s != "all":
            raise ValueError(sel)
    return m


def _ow67_lay(p, c: Ctx, *, clock: str = "k", H: int = 5, sel: str = "all", val: str = "v",
              shape: str = "hold", skip: int = 0, win: int = _OW67_WIN) -> np.ndarray:  # fmt: skip
    """(T, N) OW67 score: each selected event's value held (``shape`` "hold") or linearly
    decayed (``shape`` "decay": x (1 - a / H) at age a) over rows E .. E + H - 1, where E is
    the entry row (``clock`` "k": ``known``; "c": the session after the acceptance date) plus
    ``skip``; overlapping events of a name are summed. ``sel``: see ``_ow67_mask``. ``val``:
    "v" (catalogue), "nv" (-v), "eq" (1), "rx" (the reaction, clipped at +-0.2), "vrx" (v x
    sign of the reaction). Universe names without a live event get 0; a row with no live
    event in the universe is NaN."""
    e = _ow67_events(p, c, win)
    m = _ow67_mask(e, sel)
    rx = e["rx"]
    if val == "v":
        x = e["v"]
    elif val == "eq":
        x = np.ones(len(m))
    elif val == "nv":
        x = -e["v"]
    elif val == "rx":
        x = np.clip(rx, -0.2, 0.2)
        m = m & np.isfinite(rx) & (rx != 0)
    elif val == "vrx":
        x = e["v"] * np.sign(rx)
        m = m & np.isfinite(rx) & (rx != 0)
    else:
        raise ValueError(val)
    T, N = p.ret.shape
    row = (e["k"] if clock == "k" else e["kc"]) + skip
    m = m & (row < T)
    E = np.zeros((T, N), dtype=np.float64)
    n = np.zeros((T, N), dtype=np.float32)
    np.add.at(E, (row[m], e["col"][m]), x[m])
    np.add.at(n, (row[m], e["col"][m]), 1.0)
    return _ow67_hold(c, E, n, H, shape)


def _ow67_hold(c: Ctx, E: np.ndarray, n: np.ndarray, H: int, shape: str) -> np.ndarray:
    """Hold or linearly decay the event array ``E`` (values on entry rows; ``n`` the event
    counts) over H rows; NaN outside the universe and on rows without a live event."""
    T, N = E.shape
    S = np.zeros((T, N), dtype=np.float64)
    L = np.zeros((T, N), dtype=np.float32)
    for a in range(H):
        w = 1.0 if shape == "hold" else 1.0 - a / H
        S[a:] += w * E[: T - a]
        L[a:] += n[: T - a]
    univ = c.univ
    live = (L > 0) & univ
    S = np.where(univ, S, np.nan)
    S[~live.any(axis=1)] = np.nan
    return S.astype(np.float32)


def _ow67(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow67_{key}", lambda: _ow67_lay(p, c, **kw))

    return f


_N67 = "r2_ow67_13d_first_fast"
_D67 = (
    "First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + "
    "clip((pct - 5) / 5, 0, 2) held H sessions from the entry row"
)


def _ow67_key(kw: dict) -> str:
    return "_".join(f"{k}{v}" for k, v in sorted(kw.items())) or "main"


_OW67_VARIANTS = [
    # suffix, kwargs, transform, description
    ("", {}, "rank", "; 15:30 clock (known), H = 5 (catalogue main)"),
    ("__h1", {"H": 1}, "rank", "; H = 1: the first session after entry only"),
    ("__h3", {"H": 3}, "rank", "; H = 3"),
    ("__h10", {"H": 10}, "rank", "; H = 10"),
    ("__h21", {"H": 21}, "rank", "; H = 21"),
    ("__close", {"clock": "c"}, "rank", "; close clock: entry the session after acceptance"),
    ("__close_h1", {"clock": "c", "H": 1}, "rank", "; close clock, H = 1"),
    ("__sd", {"sel": "sd"}, "rank", "; only filings accepted before 15:30 (same-day, b)"),
    ("__late", {"sel": "late"}, "rank", "; only filings accepted after 15:30 (next day, b)"),
]
for _suf, _kw, _tr, _desc in _OW67_VARIANTS:
    alpha(_N67 + _suf, FAMILY, "OW67", _D67 + _desc, horizon="days", transform=_tr)(
        _ow67(_ow67_key(_kw), **_kw)
    )


_OW67_VARIANTS_R2 = [
    # who files and where (catalogue c, d; "stronger in ranks 1,001-2,000"), value and shape,
    # planned with the first batch
    ("__act", {"sel": "act"}, "rank", "; ACTFLAG required (variant c)"),
    ("__fund", {"sel": "fund"}, "rank", "; main reporting person not IN or CO (variant d)"),
    ("__actfund", {"sel": "actfund"}, "rank", "; ACTFLAG and funds only (c and d)"),
    ("__small", {"sel": "small"}, "rank", "; less liquid half at K-1 (63-session $ volume)"),
    ("__big", {"sel": "big"}, "rank", "; more liquid half at K-1"),
    ("__eq", {"val": "eq"}, "rank", "; v = 1 (no stake-size weight)"),
    ("__z", {}, "z", "; z transform (stake-size weight kept in the book)"),
    ("__sd_h1", {"sel": "sd", "H": 1}, "rank", "; same-day filings, H = 1"),
    ("__decay10", {"H": 10, "shape": "decay"}, "rank", "; DECAY(v, K, 10)"),
]
for _suf, _kw, _tr, _desc in _OW67_VARIANTS_R2:
    alpha(_N67 + _suf, FAMILY, "OW67", _D67 + _desc, horizon="days", transform=_tr)(
        _ow67(_ow67_key(_kw), **_kw)
    )


_OW67_VARIANTS_R3 = [
    # after the event study: the whole announcement move (about +2% industry-relative, t 11)
    # is in the price by 15:30 of K, and nothing follows over 21 sessions; K+22 .. K+63 is
    # -1.35% (t -2.1). Does the reaction itself carry anything (continuation or reversal),
    # do events the market has not yet reacted to drift, and is the later give-back real?
    ("__rx", {"val": "rx"}, "rank", "; value = day-K reaction to 15:30 (+-0.2), signed"),
    ("__pos", {"sel": "pos"}, "rank", "; events with a positive day-K reaction to 15:30"),
    ("__neg", {"sel": "neg"}, "rank", "; events with a negative day-K reaction to 15:30"),
    ("__quiet", {"sel": "quiet"}, "rank", "; events with |day-K reaction to 15:30| < 1%"),
    (
        "__fade",
        {"val": "nv", "skip": 21, "H": 42, "win": _OW67_WIN_LONG},
        "rank",
        "; -v held K+21 .. K+62 (the later give-back; window 1,230 days)",
    ),
    (
        "__d126_ctrl",
        {"sel": "act", "val": "eq", "H": 126, "shape": "decay", "win": _OW67_WIN_LONG},
        "rank",
        "; control: the old dx_activist_13d_drift shape, ACTFLAG events, DECAY 126",
    ),
]
for _suf, _kw, _tr, _desc in _OW67_VARIANTS_R3:
    alpha(_N67 + _suf, FAMILY, "OW67", _D67 + _desc, horizon="days", transform=_tr)(
        _ow67(_ow67_key(_kw), **_kw)
    )


def _ow67_ann_lay(p, c: Ctx, H: int = 5, nm: int = 5) -> np.ndarray:
    """Control: the announcement-day move without a 13D. For each OW67 event with a day-K
    reaction (15:30 clock), the ``nm`` universe names of the same row and the same
    63-session dollar-volume decile at K-1, with no OW67 event in K-20 .. K, whose
    industry-relative log return close K-1 -> 15:30 K is closest to the event's; each gets
    the event's v, held H sessions."""
    e = _ow67_events(p, c)
    T, N = p.ret.shape
    E = np.zeros((T, N), dtype=np.float64)
    n = np.zeros((T, N), dtype=np.float32)
    lq, r1530, sic, mem, univ = c.liq_rank(63), c.r_1530, c.sic, p.member, c.univ
    recent: dict[int, set] = {}
    for r, j in zip(e["k"], e["col"], strict=True):
        for a in range(21):
            recent.setdefault(int(r) + a, set()).add(int(j))
    rows: dict[int, np.ndarray] = {}
    for i in np.argsort(e["k"], kind="stable"):
        r, j, rx = int(e["k"][i]), int(e["col"][i]), e["rx"][i]
        if not np.isfinite(rx) or r >= T:
            continue
        if r not in rows:
            x = np.log1p(r1530[r].astype(np.float64))
            ok = mem[r] & np.isfinite(x) & (sic[r] >= 0)
            g = np.clip(sic[r].astype(np.int64), 0, None)
            s = np.bincount(g[ok], weights=x[ok], minlength=100)
            k = np.bincount(g[ok], minlength=100)
            with np.errstate(invalid="ignore", divide="ignore"):
                mu = np.where(k >= 3, s / k, np.nan)
            rows[r] = np.where(sic[r] >= 0, x - mu[g], np.nan)
        x = rows[r]
        dec = np.floor((lq[r - 1].astype(np.float64) + 0.5) * 10).clip(0, 9)
        cand = univ[r] & np.isfinite(x) & np.isfinite(dec) & (dec == dec[j])
        cand[list(recent.get(r, ()))] = False
        idx = np.flatnonzero(cand)
        if len(idx) == 0:
            continue
        pick = idx[np.argsort(np.abs(x[idx] - rx), kind="stable")[:nm]]
        E[r, pick] += e["v"][i]
        n[r, pick] += 1.0
    return _ow67_hold(c, E, n, H, "hold")


alpha(
    _N67 + "__ann_ctrl", FAMILY, "OW67", "Control for OW67: the announcement-day move without "
    "a 13D. Per event, 5 names of the same $-volume decile, no OW67 event in 21 sessions, with "
    "the closest industry-relative close K-1 -> 15:30 K return; v held 5 sessions",
    horizon="days",
)(lambda p, c: c.get("r2ow67_ann", lambda: _ow67_ann_lay(p, c)))  # fmt: skip


_OW67_VARIANTS_R4 = [
    # after batches 1-2: v and the transform never matter (1-3 live names a session, all at
    # the top rank or clipped at z = 3), the whole move is priced by 15:30 of K, and only the
    # less liquid half is above 0 (__small 0.16 at h0, __big -0.41), as the catalogue
    # predicted. Is the small-name result a plateau over H, the clock, filing time and intent?
    ("__small_h1", {"sel": "small", "H": 1}, "rank", "; less liquid half, H = 1"),
    ("__small_h3", {"sel": "small", "H": 3}, "rank", "; less liquid half, H = 3"),
    ("__small_h10", {"sel": "small", "H": 10}, "rank", "; less liquid half, H = 10"),
    ("__small_h21", {"sel": "small", "H": 21}, "rank", "; less liquid half, H = 21"),
    ("__small_close", {"sel": "small", "clock": "c"}, "rank", "; less liquid half, close clock"),
    ("__small_sd", {"sel": "small&sd"}, "rank", "; less liquid half, same-day filings"),
    ("__small_late", {"sel": "small&late"}, "rank", "; less liquid half, next-day filings"),
    ("__small_act", {"sel": "small&act"}, "rank", "; less liquid half, ACTFLAG required"),
    ("__small_vol", {"sel": "small"}, "rank", "; less liquid half, scale = vol"),
]
for _suf, _kw, _tr, _desc in _OW67_VARIANTS_R4:
    alpha(
        _N67 + _suf, FAMILY, "OW67", _D67 + _desc, horizon="days", transform=_tr,
        scale="vol" if _suf.endswith("_vol") else "rank",
    )(_ow67(_ow67_key(_kw), **_kw))  # fmt: skip


_OW67_VARIANTS_R5 = [
    # plateau of the best h0 expression (__small_act) over the hold
    ("__small_act_h1", {"sel": "small&act", "H": 1}, "rank", "; __small_act, H = 1"),
    ("__small_act_h3", {"sel": "small&act", "H": 3}, "rank", "; __small_act, H = 3"),
    ("__small_act_h10", {"sel": "small&act", "H": 10}, "rank", "; __small_act, H = 10"),
    ("__small_act_h21", {"sel": "small&act", "H": 21}, "rank", "; __small_act, H = 21"),
]
for _suf, _kw, _tr, _desc in _OW67_VARIANTS_R5:
    alpha(_N67 + _suf, FAMILY, "OW67", _D67 + _desc, horizon="days", transform=_tr)(
        _ow67(_ow67_key(_kw), **_kw)
    )


# =========================================================================================
# OW73 · activist_track_record
# =========================================================================================
# Activists differ in clout. A track record computed from each filer's own past campaigns is
# point in time where fame is not (catalogue E, S9). Report:
# docs/alpha_research/reports/institutional_holdings/OW73.md.
#
# Events: OW67's first 13Ds (``_ow67_table(_OW67_WIN_LONG)``: non-index holder, pct >= 5, no
# pure deal 13D), 15:30 clock (row K = ``known``). The filer is the EDGAR filer CIK of the
# filing (``filer_cik``; every row has exactly one filer CIK, joint filers file under the one
# CIK that submits; co-reporting persons are not matched).
#
# Campaigns (the record's inputs): every original Schedule 13D (not an amendment) by the filer
# with pct >= 5 and not a pure deal 13D, on a panel security, at most one per (filer, subject
# company) in a record window (the earliest). C = AR(k, k + 126), the S6 sector-relative return
# (``_ow1_sector_rel``) summed over the campaign's known row and the next 126 rows; the clout
# variant uses ar[k] + ar[k + 1]. A campaign enters the record of an event at K only once its
# return is complete by the close of K - 1: k + 126 <= K - 1.
#
# Record: TR = sum C / (n + 3) over the filer's campaigns known in rows [K - rec, K - 127],
# n >= nmin (default 2). tr = mid-rank percentile of TR among all filers with n >= nmin in the
# same window at K (records that exist at K only). Value v (tr - 0.5) 2, fixed at entry, then
# DECAY (or HOLD) over H rows from K.
#
# Look-back (decision 12): a score at t reads an event at most H - 1 + skip <= 125 rows back;
# the event's value reads campaigns from K - rec, rec = 882 by default, so at most 1,007 rows;
# the event's own first-filing and NSUBJ windows are 1,230 calendar days (at most 879 rows,
# plus 125: 1,004). Decision 12 has no exception for records, so the catalogue's "from 2004"
# runs as this trailing 3.5-year window. Filings known after ``LAST_KNOWN`` are never read.
# No position = NaN (``_ow67_hold``).

_OW73_REC = 882  # rows: campaigns known in [K - 882, K - 127] (with H <= 126: <= 1,007 back)
_OW73_LAG = 127  # rows: C = AR(k, k + 126) is complete by the close of K - 1
_OW73_MEMO: dict[tuple, object] = {}


def _ow73_ar(p, c: Ctx) -> np.ndarray:
    """S6 ``ar`` (float32 cache)."""
    return c.get("r2ow73_ar", lambda: _ow1_sector_rel(p, c))


def _ow73_camps(p, c: Ctx) -> dict[str, np.ndarray]:
    """Campaigns on panel ``p`` sorted by row: ``filer`` (filer CIK string), ``subj`` (subject
    CIK, else the security id), ``k`` (row of ``known``), ``c126`` = AR(k, k + 126) (NaN if the
    window runs past the panel or holds no return), ``c2`` = ar[k] + ar[k + 1] (clout), ``d126``
    = AR(k + 1, k + 126) (the drift after the filing day). One row per (filer, accession), the
    first security of the filing that was in the universe at ``k``."""
    key = ("camps", LAST_KNOWN)
    hit = _OW73_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    cols = [
        "security_id", "accn", "schedule", "amendment", "known", "subject_cik", "filer_cik",
        "percent", "percent_last", "below5", "flag_deal", *_OW67_ACTFLAGS,
    ]  # fmt: skip
    s = pl.read_parquet(_OW67_STAKES, columns=cols).filter(
        pl.col("known").is_not_null(), pl.col("known") <= LAST_KNOWN,
        pl.col("filer_cik").is_not_null(), pl.col("security_id").is_not_null(),
        pl.col("schedule") == "13D", ~pl.col("amendment").fill_null(False),
    )  # fmt: skip
    pct = (
        pl.when(pl.col("below5").fill_null(False))
        .then(0.0)
        .otherwise(pl.coalesce("percent", "percent_last"))
    )
    act = pl.any_horizontal([pl.col(f).fill_null(False) for f in _OW67_ACTFLAGS])
    s = s.filter((pct >= 5) & ~(pl.col("flag_deal").fill_null(False) & ~act))
    pos = {x: i for i, x in enumerate(p.ids)}
    s = s.with_columns(
        pl.col("security_id").replace_strict(pos, default=-1, return_dtype=pl.Int64).alias("col")
    ).filter(pl.col("col") >= 0)
    dates = p.dates.astype("datetime64[D]")
    T = len(dates)
    k = np.searchsorted(dates, s["known"].to_numpy().astype("datetime64[D]"), "left")
    # members at k only: another column is in the panel because it joined the universe later
    mem = (k < T) & p.member[np.minimum(k, T - 1), s["col"].to_numpy()]
    s = s.with_columns(pl.Series("k", k)).filter(pl.Series(mem, dtype=pl.Boolean))
    s = s.sort("known", "accn", "security_id").unique(["filer_cik", "accn"], keep="first")
    s = s.sort("known", "accn", "security_id")
    k, col = s["k"].to_numpy(), s["col"].to_numpy()
    filer = s["filer_cik"].to_numpy()
    subj = s.select(pl.coalesce("subject_cik", "security_id")).to_series().to_numpy()
    ar = _ow73_ar(p, c)
    c126 = np.full(len(k), np.nan)
    c2 = np.full(len(k), np.nan)
    d126 = np.full(len(k), np.nan)
    for i in range(len(k)):
        x = ar[k[i] : k[i] + 127, col[i]].astype(np.float64)
        if len(x) == 127 and np.isfinite(x).any():
            c126[i] = np.nansum(x)
        if len(x) == 127 and np.isfinite(x[1:]).any():
            d126[i] = np.nansum(x[1:])
        if len(x) >= 2 and np.isfinite(x[:2]).any():
            c2[i] = np.nansum(x[:2])
    out = {"filer": filer, "subj": subj, "k": k, "c126": c126, "c2": c2, "d126": d126}
    _OW73_MEMO[key] = (p, out)
    return out


def _ow73_events(p, c: Ctx) -> dict[str, np.ndarray]:
    """OW67 events with the long first-filing window (``_ow67_events``) plus ``filer``."""
    key = ("ev", LAST_KNOWN)
    hit = _OW73_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    win = _OW67_WIN_LONG
    e = dict(_ow67_events(p, c, win))
    t = _ow67_table(win)
    dates = p.dates.astype("datetime64[D]")
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(x, -1) for x in t["security_id"].to_list()], dtype=np.int64)
    k = np.searchsorted(dates, t["known"].to_numpy().astype("datetime64[D]"), "left")
    ok = (col >= 0) & (k < len(dates)) & (k >= 11)
    e["filer"] = t["filer_cik"].to_numpy()[ok]
    assert len(e["filer"]) == len(e["k"]) and (k[ok] == e["k"]).all()
    _OW73_MEMO[key] = (p, e)
    return e


def _ow73_inc_table(win: int) -> pl.DataFrame:
    """OW70-style increases (filings known by ``LAST_KNOWN``): a Schedule 13D amendment by a
    non-index holder (NSUBJ <= 50 in ``win`` days), not a pure deal 13D, whose pct is >= 5 and
    at least 1 point above the same stake's previous filing (any schedule) known within ``win``
    calendar days before: ``security_id``, ``known``, ``filer_cik``, ``dpct``."""
    key = ("inc", win, LAST_KNOWN)
    if key in _OW73_MEMO:
        return _OW73_MEMO[key]
    cols = [
        "security_id", "schedule", "amendment", "accepted", "known", "subject_cik",
        "filer_cik", "percent", "percent_last", "below5", "flag_deal", *_OW67_ACTFLAGS,
    ]  # fmt: skip
    s = pl.read_parquet(_OW67_STAKES, columns=cols).filter(
        pl.col("known").is_not_null(), pl.col("known") <= LAST_KNOWN,
        pl.col("filer_cik").is_not_null(),
    )  # fmt: skip
    s = s.sort("known", "accepted", nulls_last=True)
    subj = s.select("filer_cik", "subject_cik", pl.col("known").alias("k2")).unique()
    pct = (
        pl.when(pl.col("below5").fill_null(False))
        .then(0.0)
        .otherwise(pl.coalesce("percent", "percent_last"))
    )
    act = pl.any_horizontal([pl.col(f).fill_null(False) for f in _OW67_ACTFLAGS])
    m = s.filter(pl.col("security_id").is_not_null()).with_columns(
        pct.alias("pct"), act.alias("act")
    )
    m = m.with_columns(
        pl.col("known").shift(1).over("filer_cik", "security_id").alias("prev_known"),
        pl.col("pct").shift(1).over("filer_cik", "security_id").alias("prev_pct"),
    )
    d = m.filter(
        (pl.col("schedule") == "13D") & pl.col("amendment").fill_null(False)
        & pl.col("prev_known").is_not_null()
        & ((pl.col("known") - pl.col("prev_known")).dt.total_days() <= win)
        & (pl.col("pct") >= 5) & ((pl.col("pct") - pl.col("prev_pct")) >= 1)
        & ~(pl.col("flag_deal").fill_null(False) & ~pl.col("act"))
    )  # fmt: skip
    ev = d.select("filer_cik", "known").unique()
    ns = (
        ev.join(subj, on="filer_cik")
        .filter(
            (pl.col("k2") <= pl.col("known"))
            & ((pl.col("known") - pl.col("k2")).dt.total_days() <= win)
        )
        .group_by("filer_cik", "known")
        .agg(pl.col("subject_cik").n_unique().alias("nsubj"))
    )
    d = d.join(ns, on=["filer_cik", "known"], how="left").filter(
        pl.col("nsubj").fill_null(0) <= _OW67_NSUBJ_MAX
    )
    out = d.select(
        "security_id", "known", "filer_cik", (pl.col("pct") - pl.col("prev_pct")).alias("dpct")
    ).sort("known", "security_id", "filer_cik")
    _OW73_MEMO[key] = out
    return out


def _ow73_src(p, c: Ctx, src: str) -> dict[str, np.ndarray]:
    """Events of source ``src``: "first" (``_ow73_events``), "inc" (``_ow73_inc_table`` on the
    panel, v = 1, ``small`` from the 63-session dollar-volume rank at K-1) or "both"."""
    if src == "first":
        return _ow73_events(p, c)
    key = ("src", src, LAST_KNOWN)
    hit = _OW73_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    t = _ow73_inc_table(_OW67_WIN_LONG)
    dates = p.dates.astype("datetime64[D]")
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(x, -1) for x in t["security_id"].to_list()], dtype=np.int64)
    k = np.searchsorted(dates, t["known"].to_numpy().astype("datetime64[D]"), "left")
    ok = (col >= 0) & (k < len(dates)) & (k >= 11)
    k, col = k[ok], col[ok]
    lq = c.liq_rank(63)
    inc = {
        "k": k, "col": col, "filer": t["filer_cik"].to_numpy()[ok], "v": np.ones(len(k)),
        "small": np.asarray(lq[k - 1, col] < 0), "first": np.zeros(len(k), dtype=bool),
    }  # fmt: skip
    if src == "inc":
        out = inc
    elif src == "both":
        e = _ow73_events(p, c)
        f = {"k": e["k"], "col": e["col"], "filer": e["filer"], "v": e["v"], "small": e["small"]}
        f["first"] = np.ones(len(e["k"]), dtype=bool)
        out = {a: np.concatenate([f[a], inc[a]]) for a in f}
    else:
        raise ValueError(src)
    _OW73_MEMO[key] = (p, out)
    return out


def _ow73_records(p, c: Ctx, meas: str = "c126", nmin: int = 2, rec: int = _OW73_REC,
                  src: str = "first"):  # fmt: skip
    """Per event of ``src`` (``_ow73_src`` order): ``n`` (the filer's campaigns in rows
    [K - rec, K - 127] with a value, one per subject company, the earliest), ``tr_raw`` (sum of
    ``meas`` / (n + 3); NaN if n < nmin), ``tr`` (mid-rank percentile of tr_raw among the
    filers with n >= nmin in the same window; NaN if n < nmin) and ``nref`` (that count)."""
    key = ("rec", meas, nmin, rec, src, LAST_KNOWN)
    hit = _OW73_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    e = _ow73_src(p, c, src)
    cm = _ow73_camps(p, c)
    ck, cval = cm["k"], cm[meas]
    fin = np.isfinite(cval)
    ck, cval, cf, cs = ck[fin], cval[fin], cm["filer"][fin], cm["subj"][fin]
    fcode = {f: i for i, f in enumerate(sorted(set(cf.tolist()) | set(e["filer"].tolist())))}
    cfi = np.array([fcode[f] for f in cf], dtype=np.int64)
    pair = np.unique(np.stack([cfi, np.unique(cs, return_inverse=True)[1]]), axis=1,
                     return_inverse=True)[1].ravel()  # fmt: skip
    m = len(e["k"])
    n = np.zeros(m, dtype=np.int64)
    tr_raw = np.full(m, np.nan)
    tr = np.full(m, np.nan)
    nref = np.zeros(m, dtype=np.int64)
    for i in range(m):
        K = int(e["k"][i])
        a = np.searchsorted(ck, K - rec, "left")
        b = np.searchsorted(ck, K - _OW73_LAG, "right")
        if b <= a:
            continue
        _, first = np.unique(pair[a:b], return_index=True)  # earliest campaign per pair
        sel = a + first
        f, x = cfi[sel], cval[sel]
        nf = np.bincount(f, minlength=len(fcode))
        sf = np.bincount(f, weights=x, minlength=len(fcode))
        ref = nf >= nmin
        trs = sf[ref] / (nf[ref] + 3)
        me = fcode[e["filer"][i]]
        n[i] = nf[me]
        nref[i] = ref.sum()
        if nf[me] >= nmin:
            v = sf[me] / (nf[me] + 3)
            tr_raw[i] = v
            tr[i] = ((trs < v).sum() + 0.5 * (trs == v).sum()) / len(trs)
    out = {"n": n, "tr_raw": tr_raw, "tr": tr, "nref": nref}
    _OW73_MEMO[key] = (p, out)
    return out


def _ow73_lay(p, c: Ctx, *, meas: str = "c126", nmin: int = 2, val: str = "tr", H: int = 126,
              shape: str = "decay", sel: str = "all", skip: int = 0, rec: int = _OW73_REC,
              src: str = "first") -> np.ndarray:  # fmt: skip
    """(T, N) OW73 score. Events with a record (n >= nmin) and ``sel`` ("all"; "good" / "poor":
    tr above / below 0.5; OW67's "small", "act", ... joined by "&"); value ``val``: "tr"
    (v (tr - 0.5) 2), "sgn" (v sign(tr - 0.5)), "exp" (v: experience only), "ctrl" (v for
    every OW67 event, no record needed). ``src``: "first" (OW67 first 13Ds), "inc" (OW70-style
    increases), "both". Held (``shape`` "hold") or linearly decayed over rows
    K + skip .. K + skip + H - 1; overlapping events summed; NaN on rows without a live event."""
    if H + skip > 126 or rec + H - 1 + skip > 1008:
        raise ValueError("look-back past 1,008 rows")
    e = _ow73_src(p, c, src)
    r = _ow73_records(p, c, meas, nmin, rec, src)
    tr = r["tr"]
    has = np.isfinite(tr)
    m = np.ones(len(tr), dtype=bool) if val == "ctrl" else has.copy()
    for s in sel.split("&"):
        if s == "good":
            m = m & (tr > 0.5)
        elif s == "poor":
            m = m & (tr < 0.5)
        elif s == "small" and src != "first":
            m = m & e["small"]
        elif s != "all":
            m = m & _ow67_mask(e, s)
    if val == "tr":
        x = e["v"] * (np.nan_to_num(tr, nan=0.5) - 0.5) * 2
    elif val == "sgn":
        x = e["v"] * np.sign(np.nan_to_num(tr, nan=0.5) - 0.5)
    elif val in ("exp", "ctrl"):
        x = e["v"]
    else:
        raise ValueError(val)
    T, N = p.ret.shape
    row = e["k"] + skip
    m = m & (row < T)
    E = np.zeros((T, N), dtype=np.float64)
    cnt = np.zeros((T, N), dtype=np.float32)
    np.add.at(E, (row[m], e["col"][m]), x[m])
    np.add.at(cnt, (row[m], e["col"][m]), 1.0)
    return _ow67_hold(c, E, cnt, H, shape)


def _ow73(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow73_{key}", lambda: _ow73_lay(p, c, **kw))

    return f


_N73 = "r2_ow73_activist_track_record"
_D73 = (
    "OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a "
    "point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 "
    "sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2"
)

_OW73_VARIANTS = [
    # suffix, kwargs, transform, description; planned before any result
    ("", {}, "rank", "; n >= 2, DECAY 126 (catalogue main, a)"),
    ("__h63", {"H": 63}, "rank", "; DECAY 63 (d)"),
    ("__hold63", {"H": 63, "shape": "hold"}, "rank", "; HOLD 63 (d)"),
    ("__hold126", {"shape": "hold"}, "rank", "; HOLD 126 (d)"),
    ("__exp2", {"val": "exp"}, "rank", "; experience only: v for any filer with n >= 2"),
    ("__exp5", {"val": "exp", "nmin": 5}, "rank", "; experience only: v if n >= 5 (b)"),
    ("__clout", {"meas": "c2"}, "rank", "; clout: record of ar[k] + ar[k + 1] (c)"),
    ("__clout_h5", {"meas": "c2", "H": 5, "shape": "hold"}, "rank", "; clout, HOLD 5 (c)"),
    ("__good", {"sel": "good"}, "rank", "; good records only (tr > 0.5): the long side"),
    ("__poor", {"sel": "poor"}, "rank", "; poor records only (tr < 0.5): the short side"),
    ("__sgn", {"val": "sgn"}, "rank", "; value v sign(tr - 0.5)"),
    ("__n1", {"nmin": 1}, "rank", "; n >= 1 (shrunk by n + 3; more events)"),
    ("__evt_ctrl", {"val": "ctrl"}, "rank", "; control: every OW67 event, v, DECAY 126"),
]
for _suf, _kw, _tr, _desc in _OW73_VARIANTS:
    alpha(_N73 + _suf, FAMILY, "OW73", _D73 + _desc, horizon="months", transform=_tr)(
        _ow73(_ow67_key(_kw), **_kw)
    )


_OW73_VARIANTS_R2 = [
    # after the ex event study (814 OW67 events; 216 with a filer record, n >= 2): the record
    # does not rank the next 126 sessions (Spearman about 0), experienced filers show a small
    # early drift (K+6 .. K+21 +0.8%, t 1.6). Record on the drift only, more events from
    # increases, experience with a short hold, and the catalogue's less liquid half.
    ("__drift", {"meas": "d126"}, "rank", "; record of the drift AR(k + 1, k + 126) only"),
    ("__inc", {"src": "inc"}, "rank", "; OW70-style 13D/A increases (+1 pct point) only"),
    ("__both", {"src": "both"}, "rank", "; first 13Ds and OW70-style increases"),
    ("__exp2_hold21", {"val": "exp", "H": 21, "shape": "hold"}, "rank", "; n >= 2, v, HOLD 21"),
    ("__exp2_small", {"val": "exp", "sel": "small"}, "rank", "; n >= 2, v, less liquid half"),
    ("__small", {"sel": "small"}, "rank", "; less liquid half at K-1"),
    ("__exp1", {"val": "exp", "nmin": 1}, "rank", "; experience only: v if n >= 1"),
]
for _suf, _kw, _tr, _desc in _OW73_VARIANTS_R2:
    alpha(_N73 + _suf, FAMILY, "OW73", _D73 + _desc, horizon="months", transform=_tr)(
        _ow73(_ow67_key(_kw), **_kw)
    )


_OW73_VARIANTS_R3 = [
    # after batches 1-2: on all events the record and experience lose over 126 sessions, but
    # experience with HOLD 21 (__exp2_hold21 0.36 at h0) and the record in the less liquid half
    # (__small 0.36; experience alone there 0.02) are positive. Plateaus over the hold, the
    # record at the short hold, and each side of the record in the less liquid half.
    ("__exp2_hold10", {"val": "exp", "H": 10, "shape": "hold"}, "rank", "; n >= 2, v, HOLD 10"),
    ("__exp2_hold42", {"val": "exp", "H": 42, "shape": "hold"}, "rank", "; n >= 2, v, HOLD 42"),
    ("__exp2_hold63", {"val": "exp", "H": 63, "shape": "hold"}, "rank", "; n >= 2, v, HOLD 63"),
    (
        "__exp5_hold21",
        {"val": "exp", "nmin": 5, "H": 21, "shape": "hold"},
        "rank",
        "; n >= 5, v, HOLD 21",
    ),
    ("__hold21", {"H": 21, "shape": "hold"}, "rank", "; record value, HOLD 21"),
    (
        "__small_hold21",
        {"sel": "small", "H": 21, "shape": "hold"},
        "rank",
        "; less liquid half, HOLD 21",
    ),
    ("__small_h63", {"sel": "small", "H": 63}, "rank", "; less liquid half, DECAY 63"),
    ("__small_good", {"sel": "small&good"}, "rank", "; less liquid half, good records only"),
    ("__small_poor", {"sel": "small&poor"}, "rank", "; less liquid half, poor records only"),
    (
        "__small_drift",
        {"sel": "small", "meas": "d126"},
        "rank",
        "; less liquid half, record of the drift AR(k + 1, k + 126)",
    ),
]
for _suf, _kw, _tr, _desc in _OW73_VARIANTS_R3:
    alpha(_N73 + _suf, FAMILY, "OW73", _D73 + _desc, horizon="months", transform=_tr)(
        _ow73(_ow67_key(_kw), **_kw)
    )


_OW73_VARIANTS_R4 = [
    # after batch 3: the record works in the less liquid half only (__small 0.36, __small_drift
    # 0.52; experience alone there 0.02). The other half, and plateaus of __small_drift over the
    # hold, the minimum record, the measure and each side.
    ("__big", {"sel": "big"}, "rank", "; more liquid half at K-1"),
    ("__big_drift", {"sel": "big", "meas": "d126"}, "rank", "; more liquid half, drift record"),
    (
        "__drift_hold21",
        {"meas": "d126", "H": 21, "shape": "hold"},
        "rank",
        "; drift record, HOLD 21",
    ),
    (
        "__small_drift_hold21",
        {"sel": "small", "meas": "d126", "H": 21, "shape": "hold"},
        "rank",
        "; less liquid half, drift record, HOLD 21",
    ),
    (
        "__small_drift_h63",
        {"sel": "small", "meas": "d126", "H": 63},
        "rank",
        "; less liquid half, drift record, DECAY 63",
    ),
    (
        "__small_drift_good",
        {"sel": "small&good", "meas": "d126"},
        "rank",
        "; less liquid half, drift record, good records only",
    ),
    (
        "__small_drift_poor",
        {"sel": "small&poor", "meas": "d126"},
        "rank",
        "; less liquid half, drift record, poor records only",
    ),
    (
        "__small_drift_n1",
        {"sel": "small", "meas": "d126", "nmin": 1},
        "rank",
        "; less liquid half, drift record, n >= 1",
    ),
    (
        "__small_clout",
        {"sel": "small", "meas": "c2"},
        "rank",
        "; less liquid half, clout record (ar[k] + ar[k + 1])",
    ),
]
for _suf, _kw, _tr, _desc in _OW73_VARIANTS_R4:
    alpha(_N73 + _suf, FAMILY, "OW73", _D73 + _desc, horizon="months", transform=_tr)(
        _ow73(_ow67_key(_kw), **_kw)
    )


# =========================================================================================
# OW80 · activist_sub5
# =========================================================================================
# An activist's 13F shows the names it holds below the 13D threshold. A sizeable, growing
# sub-5% position is a campaign in preparation, or at least a stock an expert in fixable
# companies has chosen (catalogue E, S9). Report:
# docs/alpha_research/reports/institutional_holdings/OW80.md.
#
# Activist set A(t), point in time: 13D filers with at least ``amin`` distinct subject
# companies on which they filed an original Schedule 13D (not an amendment; pct >= 5; not a
# pure deal 13D; non-index holder, NSUBJ <= 50 in the 1,380 days before; ``aflag``: carrying an
# ACTFLAG) with ``known`` row in [t - 1,000, t]. Any subject company counts, on the panel or
# not. The catalogue's S9 (at least 3 with ACTFLAG in 5 years) runs as 4 years (decision 12).
#
# Join to 13F (catalogue: CIK match, exact normalised-name match as a fallback). A 13F report
# of filer CIK c and name n matches a 13D filing if the 13D filer CIK is c, or the normalised
# 13D filer name (or any of ``filer_names``) is n; ``match`` "pers" also accepts the names of
# the 13D's reporting persons (``stakes_persons``), "cik" only the CIK. Names are normalised
# (upper case, punctuation out, trailing legal suffixes LP, LLC, INC, ... out). The 13F side
# uses only the report's own name, and the 13D side only filings known by t: the join is
# point in time.
#
# 13F reports (``ROLL``, S2): per filer and quarter q, report versions in ``known`` order: the
# original 13F-HR or a RESTATEMENT replaces the report, NEW HOLDINGS amendments add their rows
# (other amendments are ignored). A version counts from its known row (the first session after
# the filing date from 2013-Q2; the acceptance session before 15:30 in the text era) until the
# next version, the first row any later quarter's report is known ("held until the filer's next
# report"), or 200 calendar days after q, whichever is first. Share rows only (no options or
# principal amounts, no suspect rows). AUM = the value of all share rows, mapped or not;
# w = V / AUM; Own = V / MC(q) (market cap at the last session on or before q). Shares are
# compared with the q - 1 report as known at the version's known date (split-adjusted with the
# panel's split factors over (q - 1, q]); positions without a q - 1 report have no trade.
#
# Score: for 13F filers in A(t), positions with lo <= Own < 5%, w >= wmin, shares not reduced
# against q - 1, and no live 13D/G stake by the filer (same matching) in the security: the
# latest matched filing on the security known in [t - 1,000, t] has pct >= 5. X_i = sum over
# filers of Own (1 + 1{shares rose >= 20% or NEW}). Not demeaned: names without a position hold
# 0; a row with no position in the universe is NaN.
#
# Look-back (decision 12): A(t), its non-index test (NSUBJ <= 50 at t, over the filer's
# filings known in [t - 1,000, t]) and the stake check read 13D/G filings known at most 1,000
# rows back. A 13F report counts at most 200 days after its quarter end and the q - 1 report it
# is compared with ended about 290 days before t. The good-record variant reads OW73 campaigns
# known in rows [a - 860, a - 127] (each with returns through a - 1) at the version's first row
# a, and a version lives at most about 140 rows: at most 1,000 rows back. Filings known after
# ``LAST_KNOWN`` are never read; 13D/G filings known before the panel start are not read.

_OW80_WIN = 1000  # rows: A(t) and live-stake windows
_OW80_PERSONS = config.DATA_DIR / "clean" / "sec" / "stakes_persons.parquet"
_OW80_REC = 860  # rows: OW73 record window for the good-record variant
_OW80_GIANT = 1000  # 13F reports with more share positions are left out (index complexes)
_OW80_SUFFIX = frozenset(
    {
        "LP",
        "LLC",
        "INC",
        "LTD",
        "CORP",
        "CORPORATION",
        "CO",
        "L",
        "P",
        "LLP",
        "PLC",
        "LIMITED",
        "THE",
        "INCORPORATED",
        "COMPANY",
    }
)
_OW80_MEMO: dict[tuple, object] = {}


def _ow80_norm(x: str | None) -> str | None:
    """Normalised entity name: upper case, & -> AND, punctuation to spaces, trailing legal
    suffixes and a leading THE dropped."""
    if x is None:
        return None
    import re

    x = re.sub(r"[^A-Z0-9 ]", " ", x.upper().replace("&", " AND "))
    toks = x.split()
    while toks and toks[-1] in _OW80_SUFFIX:
        toks.pop()
    while toks and toks[0] == "THE":
        toks.pop(0)
    return " ".join(toks) or None


def _ow80_d13(p) -> dict:
    """13D/G filings on panel ``p``'s rows (known from the panel start to ``LAST_KNOWN``):
    numpy columns ``ci`` (filer CIK), ``k`` (row of ``known``), ``subj`` (code of the subject
    company: ``subject_cik``, else the security id), ``col`` (panel column, -1 off the panel),
    ``live`` (pct >= 5), ``camp`` (an original Schedule 13D, pct >= 5, not a pure deal 13D),
    ``act`` (an ACTFLAG); and ``names`` / ``pnames`` (per filing: normalised filer names /
    reporting-person names)."""
    key = ("d13", LAST_KNOWN)
    hit = _OW80_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    dates = p.dates.astype("datetime64[D]")
    d0 = dates[0].astype(object)
    cols = [
        "accn", "security_id", "schedule", "amendment", "known", "subject_cik", "filer_cik",
        "filer_name", "filer_names", "percent", "percent_last", "below5", "flag_deal",
        *_OW67_ACTFLAGS,
    ]  # fmt: skip
    s = pl.read_parquet(_OW67_STAKES, columns=cols).filter(
        pl.col("known").is_not_null(), pl.col("known") <= LAST_KNOWN, pl.col("known") >= d0,
        pl.col("filer_cik").is_not_null(),
    )  # fmt: skip
    pct = (
        pl.when(pl.col("below5").fill_null(False))
        .then(0.0)
        .otherwise(pl.coalesce("percent", "percent_last"))
    )
    act = pl.any_horizontal([pl.col(f).fill_null(False) for f in _OW67_ACTFLAGS])
    s = s.with_columns(pct.fill_null(0.0).alias("pct"), act.alias("act")).sort(
        "known", "accn", "security_id", nulls_last=True
    )
    camp = (
        (pl.col("schedule") == "13D") & ~pl.col("amendment").fill_null(False)
        & (pl.col("pct") >= 5) & ~(pl.col("flag_deal").fill_null(False) & ~pl.col("act"))
    )  # fmt: skip
    s = s.with_columns(camp.alias("camp"))
    pos = {x: i for i, x in enumerate(p.ids)}
    col = np.array([pos.get(x, -1) if x is not None else -1 for x in s["security_id"].to_list()],
                   dtype=np.int64)  # fmt: skip
    subj_s = s.select(pl.coalesce("subject_cik", "security_id")).to_series().to_list()
    sc = {x: i for i, x in enumerate(sorted({x for x in subj_s if x is not None}))}
    subj = np.array([sc.get(x, -1) for x in subj_s], dtype=np.int64)
    k = np.searchsorted(dates, s["known"].to_numpy().astype("datetime64[D]"), "left")
    names = [
        {n for n in (_ow80_norm(a) for a in [fn, *(fl or [])]) if n}
        for fn, fl in zip(s["filer_name"].to_list(), s["filer_names"].to_list(), strict=True)
    ]
    pers = (
        pl.read_parquet(_OW80_PERSONS, columns=["accn", "name"])
        .filter(pl.col("accn").is_in(s["accn"].unique().implode()))
        .group_by("accn")
        .agg(pl.col("name"))
    )
    pm = dict(zip(pers["accn"].to_list(), pers["name"].to_list(), strict=True))
    pnames = [{n for n in (_ow80_norm(a) for a in pm.get(acc, [])) if n} for acc in s["accn"]]
    out = {
        "ci": s["filer_cik"].cast(pl.Int64).to_numpy(), "k": k, "subj": subj, "col": col,
        "live": s["pct"].to_numpy() >= 5, "camp": s["camp"].to_numpy(),
        "act": s["act"].to_numpy(), "names": names, "pnames": pnames,
    }  # fmt: skip
    keep = k < len(dates)
    for a in ("ci", "k", "subj", "col", "live", "camp", "act"):
        out[a] = out[a][keep]
    out["names"] = [x for x, kk in zip(names, keep, strict=True) if kk]
    out["pnames"] = [x for x, kk in zip(pnames, keep, strict=True) if kk]
    _OW80_MEMO[key] = (p, out)
    return out


def _ow80_keys(d: dict, match: str) -> dict:
    """Index of 13D filings by match key: ("C", cik) and, unless ``match`` is "cik",
    ("N", normalised name) for the filer names (and the reporting persons for "pers")."""
    idx: dict = {}
    for i, ci in enumerate(d["ci"].tolist()):
        idx.setdefault(("C", ci), []).append(i)
        if match == "cik":
            continue
        nm = d["names"][i] | (d["pnames"][i] if match == "pers" else set())
        for n in nm:
            idx.setdefault(("N", n), []).append(i)
    return {a: np.array(b, dtype=np.int64) for a, b in idx.items()}


def _ow80_nsubj_ok(p, d: dict, ci: int, W: int) -> np.ndarray:
    """(T,) bool: 13D filer ``ci`` is a non-index holder at t: at most 50 distinct subject
    companies with a filing (any schedule) known in rows [t - W, t]."""
    key = ("ns", ci, W, LAST_KNOWN)
    hit = _OW80_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    T = p.T
    sel = np.flatnonzero(d["ci"] == ci)
    cnt = _ow80_count(T, d["k"][sel], d["subj"][sel], W)
    out = cnt <= _OW67_NSUBJ_MAX
    _OW80_MEMO[key] = (p, out)
    return out


def _ow80_count(T: int, k: np.ndarray, g: np.ndarray, W: int) -> np.ndarray:
    """(T,) number of distinct groups ``g`` with an entry at a row in [t - W, t] (entries at
    rows ``k``)."""
    diff = np.zeros(T + 1, dtype=np.int64)
    for gg in np.unique(g):
        kk = np.sort(k[g == gg])
        s, e = kk[0], min(kk[0] + W + 1, T)
        for x in kk[1:]:
            if x <= e:
                e = min(x + W + 1, T)
            else:
                diff[s] += 1
                diff[e] -= 1
                s, e = x, min(x + W + 1, T)
        diff[s] += 1
        diff[e] -= 1
    return np.cumsum(diff[:T])


def _ow80_acount(p, d: dict, sel: np.ndarray, W: int, aflag: bool) -> np.ndarray:
    """(T,) A(t) count for one 13F identity: distinct subject companies of its matched
    campaigns (13D filings ``sel``; ``aflag``: with an ACTFLAG) known in rows [t - W, t], each
    counted only while its filer CIK is a non-index holder at t."""
    T = p.T
    m = sel[d["camp"][sel] & (d["act"][sel] if aflag else True)]
    if m.size == 0:
        return np.zeros(T, dtype=np.int64)
    cnt = np.zeros(T, dtype=np.int64)
    for sj in np.unique(d["subj"][m]):
        pres = np.zeros(T, dtype=bool)
        ms = m[d["subj"][m] == sj]
        for ci in np.unique(d["ci"][ms]):
            on = np.zeros(T + 1, dtype=np.int64)
            for kk in d["k"][ms[d["ci"][ms] == ci]]:
                on[kk] += 1
                on[min(kk + W + 1, T)] -= 1
            pres |= (np.cumsum(on[:T]) > 0) & _ow80_nsubj_ok(p, d, int(ci), W)
        cnt += pres
    return cnt


def _ow80_f13names() -> pl.DataFrame:
    """Distinct (``filer_cik``, ``filer_name``) of 13F filings known by ``LAST_KNOWN``, with
    the normalised name ``nn``."""
    key = ("f13names", LAST_KNOWN)
    if key in _OW80_MEMO:
        return _OW80_MEMO[key]
    out = (
        pl.concat([
            pl.scan_parquet(src).filter(pl.col("known") <= LAST_KNOWN)
            .select("filer_cik", "filer_name").unique().collect()
            for src in (_OW1_XML, _OW1_TEXT)
        ])
        .unique()
        .with_columns(
            pl.col("filer_name").map_elements(_ow80_norm, return_dtype=pl.String).alias("nn")
        )
    )  # fmt: skip
    _OW80_MEMO[key] = out
    return out


def _ow80_f13(p, c: Ctx, match: str, who: str = "act") -> dict:
    """Sub-threshold positions of the 13F reports of filers that match a campaign 13D
    (``match``; ``who`` "conc": instead every filer with a report of 10-60 share positions,
    for the control), one row per (report version, panel security): numpy columns ``vid``,
    ``ident`` (index into ``idents``: (CIK, normalised name) of the report), ``a``, ``b`` (live
    rows [a, b)), ``col``, ``own`` (V / MC(q)), ``w`` (V / AUM), ``sh``, ``psh`` (q - 1 shares,
    split-adjusted; 0 if absent from a q - 1 report), ``prev`` (a q - 1 report was known),
    ``value``. Only positions with own < 5% and w >= 0.5% (and own >= 0.4% for "conc")."""
    key = ("f13", match, who, LAST_KNOWN)
    hit = _OW80_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    d = _ow80_d13(p)
    dates = p.dates.astype("datetime64[D]")
    T, N = p.T, p.N
    cm = d["camp"]
    ciks = set(d["ci"][cm].tolist())
    nms: set = set()
    if match != "cik":
        for i in np.flatnonzero(cm):
            nms |= d["names"][i] | (d["pnames"][i] if match == "pers" else set())
    fn = _ow80_f13names()
    cand = fn.filter(pl.col("filer_cik").is_in(list(ciks)) | pl.col("nn").is_in(list(nms)))
    cand = sorted(set(cand["filer_cik"].to_list()))
    first = date(2007, 6, 30)
    small = None
    if who == "conc":  # reports with at most 120 share rows (10-60 positions checked below)
        small = (
            pl.concat([
                pl.scan_parquet(src).filter(
                    pl.col("known") <= LAST_KNOWN, pl.col("period") >= first,
                    pl.col("put_call").is_null(), ~pl.col("suspect").fill_null(False),
                    pl.col("sh_prn").fill_null("SH") != "PRN",
                ).group_by("accession").agg(pl.col("filer_cik").first(), pl.len())
                .filter(pl.col("len") <= 120).collect(engine="streaming")
                for src in (_OW1_TEXT, _OW1_XML)
            ])
        )  # fmt: skip
        cand = sorted(set(small["filer_cik"].to_list()))
    frames = []
    for src, lo, hi in ((_OW1_TEXT, first, _OW1_TEXT_LAST), (_OW1_XML, _OW1_TEXT_LAST, None)):
        f = pl.scan_parquet(src).filter(
            pl.col("filer_cik").is_in(cand), pl.col("known") <= LAST_KNOWN,
            (pl.col("period") >= lo) if src is _OW1_TEXT else (pl.col("period") > lo),
            pl.col("put_call").is_null(), ~pl.col("suspect").fill_null(False),
            pl.col("sh_prn").fill_null("SH") != "PRN", pl.col("value") > 0, pl.col("shares") > 0,
        )  # fmt: skip
        if hi is not None:
            f = f.filter(pl.col("period") <= hi)
        if small is not None:
            f = f.filter(pl.col("accession").is_in(small["accession"].implode()))
        frames.append(
            f.select(
                pl.col("filer_cik").cast(pl.Int64).alias("filer"),
                "filer_name",
                "period",
                "known",
                "accession",
                "form",
                pl.col("amendment_type").cast(pl.String),
                pl.coalesce("security_id", "cusip").alias("key"),
                "security_id",
                pl.col("shares").cast(pl.Float64),
                pl.col("value").cast(pl.Float64),
            ).collect()  # fmt: skip
        )
    r = pl.concat(frames)
    del frames
    kind = (
        pl.when(pl.col("amendment_type") == "NEW HOLDINGS").then(pl.lit("add"))
        .when(pl.col("amendment_type") == "RESTATEMENT").then(pl.lit("full"))
        .when((pl.col("form") == "13F-HR") & pl.col("amendment_type").is_null()).then(pl.lit("full"))
        .otherwise(pl.lit("skip"))
    )  # fmt: skip
    r = r.with_columns(kind.alias("kind")).filter(pl.col("kind") != "skip")
    acc = (
        r.group_by("accession")
        .agg(
            pl.col("filer").first(),
            pl.col("period").first(),
            pl.col("known").min(),
            pl.col("kind").first(),
            pl.col("filer_name").first(),
        )  # fmt: skip
        .sort("filer", "period", "known", "accession")
    )
    # report versions: a full report replaces, NEW HOLDINGS rows add (to the latest full one)
    vmap_v, vmap_a, vrow = [], [], []
    cur_key, base = None, None
    for fi, pe, kn, ac, kd, nm in acc.select(
        "filer", "period", "known", "accession", "kind", "filer_name"
    ).iter_rows():
        if (fi, pe) != cur_key:
            cur_key, base = (fi, pe), None
        if kd == "full":
            base = [ac]
        elif base is None:
            continue
        else:
            base = [*base, ac]
        v = len(vrow)
        vrow.append((v, fi, pe, kn, _ow80_norm(nm)))
        vmap_v += [v] * len(base)
        vmap_a += base
    ver = pl.DataFrame(vrow, schema={"vid": pl.Int64, "filer": pl.Int64, "period": pl.Date,
                                     "known": pl.Date, "nn": pl.String}, orient="row")  # fmt: skip
    vm = pl.DataFrame({"vid": vmap_v, "accession": vmap_a})
    vr = (
        r.select("accession", "key", "security_id", "shares", "value")
        .join(vm, on="accession")
        .group_by("vid", "key")
        .agg(pl.col("security_id").first(), pl.col("shares").sum(), pl.col("value").sum())
    )
    del r
    st = vr.group_by("vid").agg(pl.col("value").sum().alias("aum"), pl.len().alias("npos"))
    ver = ver.join(st, on="vid").filter(
        pl.col("npos").is_between(10, 60) if who == "conc" else pl.col("npos") <= _OW80_GIANT
    )
    # live rows: [a, b), b = next version of the quarter, the first row a later quarter's
    # report is known, or 200 days after the quarter end
    ver = ver.with_columns(
        pl.col("known").map_batches(lambda s: pl.Series(np.searchsorted(
            dates, s.to_numpy().astype("datetime64[D]"), side="left")), return_dtype=pl.Int64
        ).alias("a"),
        (pl.col("period") + pl.duration(days=_OW1_MAX_AGE + 1)).map_batches(lambda s: pl.Series(
            np.searchsorted(dates, s.to_numpy().astype("datetime64[D]"), side="left")),
            return_dtype=pl.Int64).alias("age_end"),
    ).sort("filer", "period", "known", "vid")  # fmt: skip
    firsts = (
        ver.group_by("filer", "period").agg(pl.col("a").min().alias("a0")).sort("filer", "period")
    )
    firsts = firsts.with_columns(
        pl.col("a0").reverse().cum_min().reverse().shift(-1).over("filer").fill_null(T)
        .alias("a_next")
    )  # fmt: skip
    ver = ver.join(firsts.select("filer", "period", "a_next"), on=["filer", "period"])
    ver = ver.with_columns(
        pl.col("a").shift(-1).over("filer", "period").fill_null(T).alias("a_v")
    ).with_columns(
        pl.min_horizontal("a_v", "a_next", "age_end", pl.lit(T)).alias("b")
    )  # fmt: skip
    # q - 1 report as known at this version's known date
    ver = ver.with_columns(
        (pl.col("period").dt.month_start() - pl.duration(days=1)).dt.offset_by("-2mo")
        .dt.month_end().alias("pp")
    )  # fmt: skip
    prv = ver.select("filer", pl.col("period").alias("pp"), pl.col("known").alias("pk"),
                     pl.col("vid").alias("pvid")).sort("pk")  # fmt: skip
    ver = ver.sort("known").join_asof(
        prv,
        left_on="known",
        right_on="pk",
        by=["filer", "pp"],
        strategy="backward",
        check_sortedness=False,
    )
    # positions on the panel with own < 5% and w >= 0.5%
    col = {s: i for i, s in enumerate(p.ids)}
    vp = (
        vr.filter(pl.col("security_id").is_not_null())
        .with_columns(pl.col("security_id").replace_strict(col, default=-1,
                                                           return_dtype=pl.Int64).alias("col"))
        .filter(pl.col("col") >= 0)
        .join(ver.select("vid", "filer", "period", "pp", "pvid", "a", "b", "aum", "nn"), on="vid")
        .filter(pl.col("a") < pl.col("b"))
    )  # fmt: skip
    prev_sh = vr.filter(pl.col("security_id").is_not_null()).select(
        pl.col("vid").alias("pvid"), "security_id", pl.col("shares").alias("psh")
    )
    vp = vp.join(prev_sh, on=["pvid", "security_id"], how="left").with_columns(
        pl.col("pvid").is_not_null().alias("prev"), pl.col("psh").fill_null(0.0)
    )
    qr = {}
    for q in vp["period"].unique().to_list() + vp["pp"].unique().to_list():
        qr[q] = int(np.searchsorted(dates, np.datetime64(q, "D"), side="right")) - 1
    qrow = np.array([qr[q] for q in vp["period"].to_list()], dtype=np.int64)
    prow = np.array([qr[q] for q in vp["pp"].to_list()], dtype=np.int64)
    cc = vp["col"].to_numpy()
    mcap = c.fund("mcap")
    mc = np.where(qrow >= 0, mcap[np.maximum(qrow, 0), cc], np.nan).astype(np.float64)
    spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0)
    lsp = np.log(spl.astype(np.float64))
    need = sorted(set(qrow.tolist()) | set(prow.tolist()))
    csum = np.cumsum(lsp, axis=0)
    ls_at = {r: (csum[r] if r >= 0 else np.zeros(N)) for r in need}
    del csum, lsp, spl
    fac = np.array([np.exp(ls_at[a][j] - ls_at[b][j]) for a, b, j in
                    zip(qrow.tolist(), prow.tolist(), cc.tolist(), strict=True)])  # fmt: skip
    val = vp["value"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        own = val / mc
    w = val / vp["aum"].to_numpy()
    keep = np.isfinite(own) & (own < 0.05) & (w >= 0.005)
    if who == "conc":
        keep &= own >= 0.004
    idents = sorted(set(zip(ver["filer"].to_list(), ver["nn"].to_list(), strict=True)),
                    key=lambda x: (x[0], x[1] or ""))  # fmt: skip
    icode = {x: i for i, x in enumerate(idents)}
    vid_ = np.array([icode[x] for x in zip(ver["filer"].to_list(), ver["nn"].to_list(),
                                           strict=True)], dtype=np.int64)  # fmt: skip
    ident = np.array([icode[x] for x in zip(vp["filer"].to_list(), vp["nn"].to_list(),
                                            strict=True)], dtype=np.int64)  # fmt: skip
    out = {
        "vid": vp["vid"].to_numpy()[keep], "ident": ident[keep], "a": vp["a"].to_numpy()[keep],
        "b": vp["b"].to_numpy()[keep], "col": cc[keep], "own": own[keep], "w": w[keep],
        "sh": vp["shares"].to_numpy()[keep], "psh": (vp["psh"].to_numpy() * fac)[keep],
        "prev": vp["prev"].to_numpy()[keep], "value": val[keep], "idents": idents,
        "v_ident": vid_, "v_a": ver["a"].to_numpy(), "v_b": ver["b"].to_numpy(),
        "v_vid": ver["vid"].to_numpy(),
    }  # fmt: skip
    _OW80_MEMO[key] = (p, out)
    return out


def _ow80_amask(p, match: str, ident: int, amin: int, aflag: bool, who: str = "act"
                ) -> np.ndarray:  # fmt: skip
    """(T,) bool: the 13F identity ``ident`` (of ``who``'s reports) is in A(t)."""
    key = ("am", match, who, ident, aflag, LAST_KNOWN)
    hit = _OW80_MEMO.get(key)
    if hit is None or hit[0] is not p:
        d = _ow80_d13(p)
        idx = _ow80_idx(p, match)
        sel = _ow80_sel(d, idx, match, ident, p, who)
        hit = (p, _ow80_acount(p, d, sel, _OW80_WIN, aflag))
        _OW80_MEMO[key] = hit
    return hit[1] >= amin


def _ow80_idx(p, match: str) -> dict:
    key = ("idx", match, LAST_KNOWN)
    hit = _OW80_MEMO.get(key)
    if hit is None or hit[0] is not p:
        hit = (p, _ow80_keys(_ow80_d13(p), match))
        _OW80_MEMO[key] = hit
    return hit[1]


def _ow80_sel(d: dict, idx: dict, match: str, ident: int, p, who: str = "act") -> np.ndarray:
    """13D filings matched to 13F identity ``ident`` (CIK, normalised name)."""
    f = _OW80_MEMO[("f13", match, who, LAST_KNOWN)][1]
    ci, nn = f["idents"][ident]
    parts = [idx.get(("C", ci), np.zeros(0, dtype=np.int64))]
    if match != "cik" and nn:
        parts.append(idx.get(("N", nn), np.zeros(0, dtype=np.int64)))
    return np.unique(np.concatenate(parts))


def _ow80_stake(p, match: str, ident: int, col: int, a: int, b: int, mode: str,
                who: str = "act") -> np.ndarray:  # fmt: skip
    """(b - a,) bool: rows of [a, b) where the 13F identity has a 13D/G stake in ``col``:
    ``mode`` "live": the latest matched filing on the security known in [t - 1,000, t] has
    pct >= 5; "ever": any matched filing on it known in that window."""
    d = _ow80_d13(p)
    sel = _ow80_sel(d, _ow80_idx(p, match), match, ident, p, who)
    sel = sel[d["col"][sel] == col]
    out = np.zeros(b - a, dtype=bool)
    if sel.size == 0:
        return out
    k, lv = d["k"][sel], d["live"][sel]
    o = np.argsort(k, kind="stable")
    k, lv = k[o], lv[o]
    t = np.arange(a, b)
    j = np.searchsorted(k, t, "right") - 1  # latest filing known by t
    has = (j >= 0) & (t - k[np.maximum(j, 0)] <= _OW80_WIN)
    if mode == "ever":
        return has
    return has & lv[np.maximum(j, 0)]


def _ow80_lay(p, c: Ctx, *, match: str = "name", amin: int = 3, aflag: bool = True,
              lo: float = 0.01, wmin: float = 0.02, keep: str = "nored", val: str = "own2",
              H: int = 0, sel: str = "all", stake: str = "live", good: bool = False,
              who: str = "act") -> np.ndarray:  # fmt: skip
    """(T, N) OW80 score: X_i(t) = sum over 13F identities in A(t) (at least ``amin``
    campaign subjects, ``aflag``: with an ACTFLAG) of their live positions with lo <= Own < 5%,
    w >= wmin, ``keep`` ("nored": shares not reduced against q - 1; "rise": up at least 20% or
    NEW; "new": NEW (absent at q - 1, value >= $1M); "any") and no stake (``stake``: "live" or
    "ever"; see ``_ow80_stake``), valued ``val`` ("own2": Own (1 + 1{rose >= 20% or NEW});
    "own": Own; "eq": 1). ``H`` > 0: only the first H rows of each report version. ``sel``:
    "small" / "big" (63-session dollar-volume rank at t - 1 below / above the median).
    ``good``: only identities whose OW73 record (``_ow80_tr``) at the version's first row is
    at least 0.5. ``who`` "conc" (control): the same positions of filers with 10-60 share
    positions, while not in A(t) with ``amin`` = 1 (any 13D intent). Names without a position
    hold 0; rows without one are NaN."""
    f = _ow80_f13(p, c, match, who)
    sh, psh, prev = f["sh"], f["psh"], f["prev"]
    rose = prev & (sh >= 1.2 * psh)
    new = prev & (psh <= 0) & (f["value"] >= 1e6)
    m = (f["own"] >= lo) & (f["w"] >= wmin)
    if keep == "nored":
        m &= prev & (sh >= 0.999 * psh)
    elif keep == "rise":
        m &= rose
    elif keep == "new":
        m &= new
    elif keep != "any":
        raise ValueError(keep)
    if val == "own2":
        x = f["own"] * (1.0 + rose)
    elif val == "own":
        x = f["own"].copy()
    elif val == "eq":
        x = np.ones(len(m))
    else:
        raise ValueError(val)
    T, N = p.ret.shape
    X = np.zeros((T, N), dtype=np.float64)
    L = np.zeros((T, N), dtype=bool)
    if sel in ("small", "big"):
        lq = c.liq_rank(63)
    trv = _ow80_tr(p, c, match) if good else None
    for i in np.flatnonzero(m):
        a, b, j, idn = int(f["a"][i]), int(f["b"][i]), int(f["col"][i]), int(f["ident"][i])
        if H:
            b = min(b, a + H)
        if a >= b:
            continue
        if good and not (trv.get(int(f["vid"][i]), np.nan) >= 0.5):
            continue
        if who == "conc":
            on = ~_ow80_amask(p, match, idn, 1, False, who)[a:b]
        else:
            on = _ow80_amask(p, match, idn, amin, aflag)[a:b]
        on = on & ~_ow80_stake(p, match, idn, j, a, b, stake, who)
        if sel in ("small", "big"):
            r = (
                np.asarray(lq[max(a - 1, 0) : b - 1, j])
                if a >= 1
                else np.r_[np.nan, lq[: b - 1, j]]
            )
            on = on & ((r < 0) if sel == "small" else (r >= 0))
        X[a:b, j] += np.where(on, x[i], 0.0)
        L[a:b, j] |= on
    univ = c.univ
    live = L & univ
    X = np.where(univ, X, np.nan)
    X[~live.any(axis=1)] = np.nan
    return X.astype(np.float32)


def _ow80_tr(p, c: Ctx, match: str) -> dict:
    """OW73's record (catalogue a) per report version, at its first row a: the matched 13D
    filers' campaigns (``_ow73_camps``) known in rows [a - 860, a - 127], the earliest per
    subject company; TR = sum C / (n + 3), n >= 2; tr = mid-rank percentile among the 13D filer
    CIKs with n >= 2 in the same window. {vid: tr}; versions without a record are absent."""
    key = ("tr", match, LAST_KNOWN)
    hit = _OW80_MEMO.get(key)
    if hit is not None and hit[0] is p:
        return hit[1]
    f = _ow80_f13(p, c, match)
    d = _ow80_d13(p)
    idx = _ow80_idx(p, match)
    cm = _ow73_camps(p, c)
    fin = np.isfinite(cm["c126"])
    ck, cv = cm["k"][fin], cm["c126"][fin]
    cci = np.array([int(x) for x in cm["filer"][fin]], dtype=np.int64)
    cs = np.unique(cm["subj"][fin], return_inverse=True)[1].ravel()
    out: dict = {}
    pop: dict = {}
    for v, idn, a in zip(f["v_vid"].tolist(), f["v_ident"].tolist(), f["v_a"].tolist(),
                         strict=True):  # fmt: skip
        mine = set(d["ci"][_ow80_sel(d, idx, match, idn, p)].tolist())
        lo_, hi_ = (
            np.searchsorted(ck, a - _OW80_REC, "left"),
            np.searchsorted(ck, a - _OW73_LAG, "right"),
        )
        if hi_ <= lo_ or not mine:
            continue
        if a not in pop:
            w = pl.DataFrame({"ci": cci[lo_:hi_], "s": cs[lo_:hi_], "x": cv[lo_:hi_],
                              "k": ck[lo_:hi_]})  # fmt: skip
            g = (
                w.sort("k").unique(["ci", "s"], keep="first")
                .group_by("ci").agg(pl.col("x").sum(), pl.len().alias("n"))
                .filter(pl.col("n") >= 2)
            )  # fmt: skip
            pop[a] = (g["x"] / (g["n"] + 3)).to_numpy()
        sel = np.flatnonzero(np.isin(cci[lo_:hi_], list(mine))) + lo_
        if sel.size == 0:
            continue
        _, fi = np.unique(cs[sel], return_index=True)  # earliest per subject (sorted by k)
        n = fi.size
        if n < 2 or pop[a].size == 0:
            continue
        x = cv[sel][fi].sum() / (n + 3)
        trs = pop[a]
        out[v] = float(((trs < x).sum() + 0.5 * (trs == x).sum()) / trs.size)
    _OW80_MEMO[key] = (p, out)
    return out


def _ow80(key: str, **kw):
    def f(p, c):
        return c.get(f"r2ow80_{key}", lambda: _ow80_lay(p, c, **kw))

    return f


_N80 = "r2_ow80_activist_sub5"
_D80 = (
    "13F positions of point-in-time activists (13D filers with at least 3 subject companies "
    "with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, "
    "w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), "
    "held until the filer's next report"
)

_OW80_VARIANTS = [
    # suffix, kwargs, transform, description; planned before any result
    ("", {}, "rank", " (catalogue main)"),
    ("__z", {}, "z", "; z transform (Own sizes the bet)"),
    ("__a2", {"amin": 2, "aflag": False}, "rank", "; A(t): at least 2 subjects, any 13D intent"),
    ("__a1", {"amin": 1, "aflag": False}, "rank", "; A(t): at least 1 subject, any 13D intent"),
    ("__pers", {"match": "pers"}, "rank", "; 13D reporting-person names also matched to 13F"),
    (
        "__a2_pers",
        {"amin": 2, "aflag": False, "match": "pers"},
        "rank",
        "; A(t) at least 2 subjects, any intent; reporting-person names matched",
    ),
    ("__own05", {"lo": 0.005}, "rank", "; Own floor 0.5%"),
    ("__own2", {"lo": 0.02}, "rank", "; Own floor 2%"),
    ("__rise", {"keep": "rise"}, "rank", "; only positions with shares up >= 20% or NEW"),
    ("__new", {"keep": "new"}, "rank", "; only NEW positions (absent at q - 1, value >= $1M)"),
    ("__any", {"keep": "any"}, "rank", "; no condition on the share change"),
    ("__wt5", {"wmin": 0.05}, "rank", "; book weight w >= 5% (conviction)"),
    ("__ever", {"stake": "ever"}, "rank", "; no 13D/G by the filer on the name in the window"),
    ("__hold21", {"H": 21}, "rank", "; only the first 21 sessions after each 13F report"),
    ("__hold63", {"H": 63}, "rank", "; only the first 63 sessions after each 13F report"),
    ("__small", {"sel": "small"}, "rank", "; less liquid half at t - 1 (63-session $ volume)"),
    ("__big", {"sel": "big"}, "rank", "; more liquid half at t - 1"),
    ("__good", {"good": True}, "rank", "; filers with an OW73 record tr >= 0.5 only"),
]
for _suf, _kw, _tr, _desc in _OW80_VARIANTS:
    alpha(_N80 + _suf, FAMILY, "OW80", _D80 + _desc, horizon="months", transform=_tr)(
        _ow80(_ow67_key(_kw), **_kw)
    )


alpha(
    _N80 + "__conc_ctrl", FAMILY, "OW80", "Control for OW80: the same positions (1% <= Own < "
    "5%, w >= 2%, shares not reduced, value Own (1 + 1{shares up >= 20%})) of 13F filers with "
    "10-60 share positions that are not in A(t) with at least 1 subject (any 13D intent)",
    horizon="months",
)(_ow80(_ow67_key({"who": "conc"}), who="conc"))  # fmt: skip


_OW80_VARIANTS_R2 = [
    # after batch 1 and the ex event study: the catalogue main is negative (-0.42 at h0); after
    # a position goes live, the less liquid half drifts up (A2: +52 bp over 5 sessions, t 3.4)
    # and the more liquid half down, and rising or NEW positions gain in the first 5 sessions
    # after the 13F is known (A2: +25 / +30 bp). The broader A sets, the less liquid half, and
    # a 5-session hold after each report.
    ("__a2_small", {"amin": 2, "aflag": False, "sel": "small"}, "rank", "; A2, less liquid half"),
    ("__a1_small", {"amin": 1, "aflag": False, "sel": "small"}, "rank", "; A1, less liquid half"),
    ("__hold5", {"H": 5}, "rank", "; only the first 5 sessions after each 13F report"),
    ("__a2_hold5", {"amin": 2, "aflag": False, "H": 5}, "rank", "; A2, first 5 sessions"),
    (
        "__a2_rise_hold5",
        {"amin": 2, "aflag": False, "keep": "rise", "H": 5},
        "rank",
        "; A2, shares up >= 20% or NEW, first 5 sessions",
    ),
    (
        "__a2_small_hold5",
        {"amin": 2, "aflag": False, "sel": "small", "H": 5},
        "rank",
        "; A2, less liquid half, first 5 sessions",
    ),
    ("__a2_new", {"amin": 2, "aflag": False, "keep": "new"}, "rank", "; A2, NEW positions only"),
    ("__a2_rise", {"amin": 2, "aflag": False, "keep": "rise"}, "rank", "; A2, shares up >= 20%"),
]
for _suf, _kw, _tr, _desc in _OW80_VARIANTS_R2:
    alpha(_N80 + _suf, FAMILY, "OW80", _D80 + _desc, horizon="months", transform=_tr)(
        _ow80(_ow67_key(_kw), **_kw)
    )


_OW80_VARIANTS_R3 = [
    # after batches 2-4: the only positive pocket is the less liquid half shortly after the 13F
    # is known (__a2_small_hold5 0.34 at h0); the A2 book in that half held to the next report
    # is flat (-0.06), and every Own floor above 0.5% is worse. Plateau of the short hold, the
    # other A sets, the share-change filters there, and the matching control.
    (
        "__a2_small_hold3",
        {"amin": 2, "aflag": False, "sel": "small", "H": 3},
        "rank",
        "; A2, less liquid half, first 3 sessions",
    ),
    (
        "__a2_small_hold10",
        {"amin": 2, "aflag": False, "sel": "small", "H": 10},
        "rank",
        "; A2, less liquid half, first 10 sessions",
    ),
    (
        "__a2_small_hold21",
        {"amin": 2, "aflag": False, "sel": "small", "H": 21},
        "rank",
        "; A2, less liquid half, first 21 sessions",
    ),
    (
        "__a1_small_hold5",
        {"amin": 1, "aflag": False, "sel": "small", "H": 5},
        "rank",
        "; A1, less liquid half, first 5 sessions",
    ),
    ("__small_hold5", {"sel": "small", "H": 5}, "rank", "; less liquid half, first 5 sessions"),
    (
        "__a2_small_rise_hold5",
        {"amin": 2, "aflag": False, "sel": "small", "keep": "rise", "H": 5},
        "rank",
        "; A2, less liquid half, shares up >= 20% or NEW, first 5 sessions",
    ),
    (
        "__a2_small_new",
        {"amin": 2, "aflag": False, "sel": "small", "keep": "new"},
        "rank",
        "; A2, less liquid half, NEW positions only",
    ),
]
for _suf, _kw, _tr, _desc in _OW80_VARIANTS_R3:
    alpha(_N80 + _suf, FAMILY, "OW80", _D80 + _desc, horizon="months", transform=_tr)(
        _ow80(_ow67_key(_kw), **_kw)
    )

alpha(
    _N80 + "__conc_small_hold5_ctrl", FAMILY, "OW80", "Control for OW80: __conc_ctrl (filers "
    "with 10-60 share positions, not 13D filers) in the less liquid half, first 5 sessions "
    "after each 13F report", horizon="months",
)(_ow80(_ow67_key({"who": "conc", "sel": "small", "H": 5}), who="conc", sel="small", H=5))  # fmt: skip
