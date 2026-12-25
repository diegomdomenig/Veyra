"""Round-2 alphas from the analyst-actions catalogue (docs/alpha_research/ideas/analyst_actions.md).

Benzinga licence: analyst headlines are read in memory only, by the fixed parser
``veyra.research.intraday.alphas.r2_earnings.parse_rating`` (imported, not copied), and turned
into structured fields at once. Nothing here keeps, prints or quotes a headline or article
text: the disk caches hold ids, security ids, times, broker keys, action codes, target numbers
and channel flags only.

Shared helpers (catalogue G0-G7), built once for every AN thesis. Each returns either a polars
frame (kept in ``Ctx._cache``) or a (T, N) array under a ``ctx.get`` key (seedable in leak
checks):

- ``_bz_tables()``: the two Benzinga tables, 2010-01-01 .. the end of the panel's last year
  (``_HI``: 2023-12-31 sealed) New York (filtered on the
  publication time before anything is collected), cached on disk under
  ``<research dir>/r2_an/`` (numbers only): ``items`` (one row per single-ticker analyst-channel
  article: id, security_id, ny, known, broker, action, pt_dir, pt_old, pt_new) and ``arts`` (one
  row per article x security for non-analyst articles with at most two tickers: security_id,
  known, ny, ern) for the G7 news flags.
- ``_company(p, rows, cols)``: company code of a column on a row (``Panel.company``, G1).
- ``_it(c)``: the G1 item table ``IT`` on the panel: deduplicated items with ``cc`` (company),
  ``col`` (tagged column), ``k`` (known row, 15:30 rule, never before Benzinga's ``known``),
  ``ny`` / ``ny0`` (latest / first publication time of the deduplicated group), ``slot``
  (0 PRE, 1 INTRA, 2 LATE), ``a`` (+1 UP / -1 DN / 0), ``e`` (signed item), ``news`` / ``ern``
  (G7 flags), ``nrow``.
- ``_items_panel(c, key, filt, val)``: (T, N) sum of ``val`` over the IT rows matching
  ``filt``, at row k, spread to every column of the company (seedable ``ctx.get`` key).
- G3: ``_ar``, ``_ar_on``, ``_sig``, ``_sig_on``, ``_z`` (event rows: row k holds session k's
  full-day value; delay to use), ``_move`` (G7 MOVE flag usable at row k), ``_small``.
- G4: ``_decay`` / ``_hold`` (overlapping events summed, NaN where nothing is live) and
  ``_min_live``.
- G5: ``_nb`` (distinct brokers over k in t-251 .. t) and ``_ni`` (deduplicated items in a
  trailing window).
- G2 / G6: ``_cum`` (cumulative split factor), ``_P`` (split-adjusted close, P = close x cum:
  the direction was checked on AAPL's 7-for-1 of 2014-06-09), ``_targets`` (valid target,
  T, U, base-chain T0, dT, gapP per item) and ``_tp_book`` (live target book in upside terms:
  TPn, IU and friends).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import DEV_END

FAMILY = "AN"
NY = "America/New_York"
_AN_V = "an_v1"
_LO = (2010, 1, 1)  # first New York publication date read (2010-2011 serve as history)
# first New York publication date NOT read: the year after the panel's end (``panel.DEV_END``),
# (2024, 1, 1) while the holdout is sealed (never 2024+), (2027, 1, 1) when it is open
_HI = (DEV_END.year + 1, 1, 1)
_ANA7 = (
    "analyst ratings", "price target", "upgrades", "downgrades", "initiation", "reiteration",
    "analyst color",
)  # fmt: skip
_ERN = ("earnings", "guidance")
MIN_LIVE = 20  # G4: sessions with fewer live names hold no book


# =========================================================================== shared data (G1)


def _bz_tables():
    """(items, arts) polars frames, built once and kept on disk (numbers only).

    ``items``: single-ticker Benzinga articles in any of the six analyst channels published
    from 2010-01-01 to the end of the panel's last year (``_HI``) New York time, parsed by
    ``parse_rating``: id, security_id,
    ny (naive New York), known (Benzinga's 15:30-rule session, backdating included), broker,
    action, pt_dir, pt_old, pt_new.
    ``arts``: article x security links (at most two tickers) of articles in none of the six
    analyst channels nor ``analyst color``, same dates: security_id, known, ny, ern (channel
    ``earnings`` or ``guidance``)."""
    import datetime as dt
    import hashlib
    import os
    from pathlib import Path

    import polars as pl

    from veyra import config
    from veyra.research import panel as P
    from veyra.research import sources
    from veyra.research.intraday.alphas import r2_earnings as R

    if "tabs" in _MEMO:
        return _MEMO["tabs"]
    h = hashlib.blake2b(digest_size=8)
    h.update(f"{_AN_V}|{_LO}|{_HI}|".encode())
    h.update(Path(R.__file__).read_bytes())  # the parser
    h.update(sources.files(("clean/benzinga/news.parquet",
                            "clean/benzinga/news_tickers.parquet")).encode())  # fmt: skip
    root = P.research_dir() / "r2_an"
    pi = root / f"items_{h.hexdigest()}.parquet"
    pa = root / f"arts_{h.hexdigest()}.parquet"
    if pi.exists() and pa.exists():
        out = (pl.read_parquet(pi), pl.read_parquet(pa))
        _MEMO["tabs"] = out
        return out
    bz = config.DATA_DIR / "clean" / "benzinga"
    # New York midnight of Jan 1 is 05:00 UTC (EST): exact publication-date bounds
    lo = dt.datetime(*_LO, 5, tzinfo=dt.UTC)
    hi = dt.datetime(*_HI, 5, tzinfo=dt.UTC)
    win = (pl.col("published") >= lo) & (pl.col("published") < hi)
    nt = (
        pl.scan_parquet(bz / "news_tickers.parquet")
        .filter(win & pl.col("security_id").is_not_null() & (pl.col("n_tickers") == 1))
        .select("id", "security_id", "published", "known")
    )
    art = (
        pl.scan_parquet(bz / "news.parquet")
        .filter(win & pl.col("channels").list.eval(pl.element().is_in(list(_ANA7[:6])))
                .list.any().fill_null(False))
        .select("id", "title")
    )  # fmt: skip
    df = nt.join(art, on="id", how="inner").collect()
    parsed = [R.parse_rating(s or "") for s in df["title"].to_list()]
    df = df.drop("title")
    ps = pl.DataFrame(parsed, schema={"broker": pl.String, "action": pl.Int8, "pt_dir": pl.Int8,
                                      "pt_old": pl.Float64, "pt_new": pl.Float64})  # fmt: skip
    del parsed
    items = pl.concat([df, ps], how="horizontal").with_columns(
        pl.col("published").dt.convert_time_zone(NY).dt.replace_time_zone(None).alias("ny")
    ).select("id", "security_id", "ny", "known", "broker", "action", "pt_dir", "pt_old",
             "pt_new").sort("ny", "id")  # fmt: skip
    del df, ps
    nt2 = (
        pl.scan_parquet(bz / "news_tickers.parquet")
        .filter(win & pl.col("security_id").is_not_null() & (pl.col("n_tickers") <= 2))
        .select("id", "security_id", "published", "known")
    )
    ch = (
        pl.scan_parquet(bz / "news.parquet")
        .filter(win)
        .select(
            "id",
            pl.col("channels").list.eval(pl.element().is_in(list(_ANA7))).list.any()
            .fill_null(False).alias("ana"),
            pl.col("channels").list.eval(pl.element().is_in(list(_ERN))).list.any()
            .fill_null(False).alias("ern"),
        )
    )  # fmt: skip
    arts = (
        nt2.join(ch, on="id", how="inner")
        .filter(~pl.col("ana"))
        .unique(["id", "security_id"])
        .with_columns(pl.col("published").dt.convert_time_zone(NY).dt.replace_time_zone(None)
                      .alias("ny"))
        .select("security_id", "known", "ny", "ern")
        .collect()
    )  # fmt: skip
    for path, tab in ((pi, items), (pa, arts)):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_name(f"{path.stem}.{os.getpid()}.tmp.parquet")
            tab.write_parquet(tmp)
            os.replace(tmp, path)
        except OSError:  # read-only (leak checks) or a concurrent writer: keep it in memory
            pass
    _MEMO["tabs"] = (items, arts)
    return items, arts


_MEMO: dict = {}


def _company(p, rows: np.ndarray, cols: np.ndarray) -> np.ndarray:
    """int64 company code of each (row, column) (G1 company mapping): the point-in-time
    company of the line on that row (``panel.company_at``; share classes share a code, a
    line without a known company has its own)."""
    from veyra.research.panel import company_at

    return company_at(p, rows, cols)


def _known_rows(p, known, ny) -> np.ndarray:
    """Known row: the first session on or after Benzinga's ``known`` date, and never before
    the 15:30 rule on the New York time ``ny`` (``dx._ev_common.ny_session``). T if after the
    panel."""
    from veyra.research.alphas.dx import _ev_common as E

    d = np.asarray(known).astype("datetime64[D]")
    r = np.searchsorted(c_dates(p), d, side="left")
    return np.maximum(r, E.ny_session(p, np.asarray(ny).astype("datetime64[m]")))


def c_dates(p) -> np.ndarray:
    return p.dates.astype("datetime64[D]")


def _it(c: Ctx):
    """G1 item table ``IT`` on the panel (polars, cached in the context), one row per
    deduplicated item, sorted by (k, cc, broker):

    - ``cc`` company code, ``col`` tagged panel column, ``k`` known row (< T);
    - ``broker`` ("" = anonymous), ``action`` (+1, -1, 0, 2 or null), ``pt_dir``, ``pt_old``,
      ``pt_new`` (NaN = none);
    - ``ny`` latest and ``ny0`` first publication time (naive New York) of the group;
      ``nrow`` raw rows merged;
    - ``a``: +1 UP, -1 DN, else 0 (RC = a != 0); ``e``: a for RC rows, else pt_dir;
    - ``slot`` from ``ny0``: 1 INTRA (09:30 <= t < 15:30 cut-off of k, on k), 2 LATE (cut-off
      <= t < close of the session before k, on that session), 0 PRE (everything else: after
      the close of k-1 up to 09:30 of k, weekends and holidays, and late-inserted items);
    - ``news``: G7 NEWS, a non-analyst article with at most two tickers on the company with
      known row in k-2 .. k published before ``ny0``; ``ern``: the same restricted to the
      ``earnings`` / ``guidance`` channels (ERN).

    Deduplication (G1): rows with a broker are merged on (company, broker, k), keeping the
    latest row's fields and filling a null action, a zero pt_dir and missing targets from the
    latest earlier row that has them; anonymous rows (broker "") are merged on (company, k,
    action, pt_dir, pt_new). ``ny0`` (the first appearance) dates the slot and the news
    flags: "published earlier than the item" means before the item was first public."""
    import polars as pl

    from veyra.qa.nyse_calendar import cutoff_minutes

    key = "r2an_it"
    if key in c._cache:
        return c._cache[key]
    p = c.p
    items, _ = _bz_tables()
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in items["security_id"].to_list()], dtype=np.int64)
    df = items.with_columns(pl.Series("col", col)).filter(pl.col("col") >= 0)
    k = _known_rows(p, df["known"].to_numpy(), df["ny"].to_numpy())
    cc = _company(p, k, df["col"].to_numpy())
    df = df.with_columns(pl.Series("k", k.astype(np.int64)),
                         pl.Series("cc", cc),
                         pl.col("broker").fill_null(""))  # fmt: skip
    df = df.filter(pl.col("k") < p.T).sort("ny", "id")
    nan = float("nan")
    agg = [
        pl.col("id").last(), pl.col("col").last(), pl.col("ny").last(),
        pl.col("ny").first().alias("ny0"), pl.len().alias("nrow"),
    ]  # fmt: skip
    b = (
        df.filter(pl.col("broker") != "")
        .group_by("cc", "broker", "k", maintain_order=True)
        .agg(*agg, pl.col("action").drop_nulls().last(),
             pl.col("pt_dir").filter(pl.col("pt_dir") != 0).last(),
             pl.col("pt_new").filter(pl.col("pt_new").is_not_nan()).last(),
             pl.col("pt_old").filter(pl.col("pt_old").is_not_nan()).last())
    )  # fmt: skip
    a = (
        df.filter(pl.col("broker") == "")
        .with_columns(pl.col("pt_new").fill_nan(-1.0).alias("_pk"),
                      pl.col("action").fill_null(-9).alias("_ak"))  # fmt: skip
        .group_by("cc", "k", "_ak", "pt_dir", "_pk", maintain_order=True)
        .agg(*agg, pl.col("broker").first(), pl.col("action").first(),
             pl.col("pt_new").first(),
             pl.col("pt_old").filter(pl.col("pt_old").is_not_nan()).last())
        .drop("_ak", "_pk")
    )  # fmt: skip
    cols = ["cc", "broker", "k", "id", "col", "ny", "ny0", "nrow", "action", "pt_dir",
            "pt_new", "pt_old"]  # fmt: skip
    it = pl.concat([b.select(cols), a.select(cols)], how="vertical_relaxed").with_columns(
        pl.col("pt_dir").fill_null(0).cast(pl.Int8),
        pl.col("pt_new").fill_null(nan), pl.col("pt_old").fill_null(nan),
    )  # fmt: skip
    it = it.with_columns(
        pl.when(pl.col("action").is_in([1, -1])).then(pl.col("action")).otherwise(0)
        .cast(pl.Int8).alias("a")
    ).with_columns(
        pl.when(pl.col("a") != 0).then(pl.col("a")).otherwise(pl.col("pt_dir")).cast(pl.Int8)
        .alias("e")
    ).sort("k", "cc", "broker", "ny")  # fmt: skip
    # slot (G1) from the first appearance
    dts = c_dates(p)
    kk = it["k"].to_numpy()
    ny0 = it["ny0"].to_numpy().astype("datetime64[m]")
    d0 = ny0.astype("datetime64[D]")
    m0 = (ny0 - d0.astype("datetime64[m]")).astype(np.int64)
    kd = dts[kk]
    pdd = dts[np.maximum(kk - 1, 0)]
    cut_k, cut_p = cutoff_minutes(kd), cutoff_minutes(pdd)
    intra = (d0 == kd) & (m0 >= 570) & (m0 < cut_k)
    late = (d0 == pdd) & (m0 >= cut_p) & (m0 < cut_p + 30)
    slot = np.where(intra, 1, np.where(late, 2, 0)).astype(np.int8)
    it = it.with_columns(pl.Series("slot", slot), pl.int_range(pl.len()).alias("_i"))
    # G7 NEWS / ERN: an article on the company known in k-2 .. k, published before ny0
    g = _art_first(c)
    news = np.zeros(it.height, dtype=bool)
    ern = np.zeros(it.height, dtype=bool)
    for d in (0, 1, 2):
        j = (
            it.select("_i", "cc", (pl.col("k") - d).alias("kr"), "ny0")
            .join(g, on=["cc", "kr"], how="left")
            .sort("_i")
        )
        news |= (j["n_any"] < j["ny0"]).fill_null(False).to_numpy()
        ern |= (j["n_ern"] < j["ny0"]).fill_null(False).to_numpy()
    it = it.with_columns(pl.Series("news", news), pl.Series("ern", ern)).drop("_i")
    c._cache[key] = it
    return it


def _art_first(c: Ctx):
    """Non-analyst articles (at most two tickers) per (company ``cc``, known row ``kr``): the
    earliest publication time ``n_any`` and the earliest of the earnings / guidance ones
    ``n_ern`` (null if none)."""
    import polars as pl

    key = "r2an_artfirst"
    if key in c._cache:
        return c._cache[key]
    p = c.p
    _, arts = _bz_tables()
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in arts["security_id"].to_list()], dtype=np.int64)
    ok = col >= 0
    A = arts.filter(pl.Series(ok))
    kr = _known_rows(p, A["known"].to_numpy(), A["ny"].to_numpy())
    cc = _company(p, kr, col[ok])
    g = (
        pl.DataFrame({"cc": cc, "kr": kr.astype(np.int64), "ny": A["ny"], "ern": A["ern"]})
        .filter(pl.col("kr") < p.T)
        .group_by("cc", "kr")
        .agg(pl.col("ny").min().alias("n_any"),
             pl.col("ny").filter(pl.col("ern")).min().alias("n_ern"))
    )  # fmt: skip
    c._cache[key] = g
    return g


def _spread(c: Ctx, df, val: np.ndarray, dtype=np.float32, at: np.ndarray | None = None
            ) -> np.ndarray:  # fmt: skip
    """(T, N) sum of ``val`` over the rows of ``df`` (columns ``k`` and ``cc``) at row k,
    added to every panel column of the company ``cc`` on row ``at`` (default k)."""
    from veyra.research.panel import company_cols

    p = c.p
    out = np.zeros(p.ret.shape, dtype=np.float64)
    if df.height == 0:
        return out.astype(dtype)
    k = df["k"].to_numpy()
    v = np.asarray(val, dtype=np.float64)
    e, cols = company_cols(p, k if at is None else at, df["cc"].to_numpy())
    np.add.at(out, (k[e], cols), v[e])
    return out.astype(dtype)


def _items_panel(c: Ctx, key: str, filt=None, val=None) -> np.ndarray:
    """(T, N) seedable ``ctx.get`` array ``key``: the sum over IT rows matching the polars
    expression ``filt`` of the expression ``val`` (default 1: a count), at row k (known by
    15:30 of k), on every column of the company."""
    import polars as pl

    def f():
        it = _it(c)
        d = it.filter(filt) if filt is not None else it
        if val is None:
            return _spread(c, d, np.ones(d.height))
        return _spread(c, d, d.select(val.cast(pl.Float64)).to_series().to_numpy())

    return c.get(key, f)


# =========================================================================== G3 returns


def _grp_demean(c: Ctx, r: np.ndarray, mask: np.ndarray, min_n: int = 8) -> np.ndarray:
    """r minus the equal-weighted mean of the ``mask`` names of its 2-digit SIC that session
    (``min_n``+ names; otherwise the mean of all ``mask`` names). float32."""
    sic = c.sic
    out = np.full(r.shape, np.nan, dtype=np.float32)
    for t in range(r.shape[0]):
        ok = mask[t] & np.isfinite(r[t])
        if ok.sum() < 2:
            continue
        rt = r[t].astype(np.float64)
        g = np.clip(sic[t].astype(np.int64), 0, None)
        okg = ok & (sic[t] >= 0)
        s = np.bincount(g[okg], weights=rt[okg], minlength=100)
        n = np.bincount(g[okg], minlength=100)
        allm = rt[ok].mean()
        with np.errstate(invalid="ignore", divide="ignore"):
            gm = np.where(n >= min_n, s / n, allm)
        mu = np.where(sic[t] >= 0, gm[g], allm)
        out[t] = (rt - mu).astype(np.float32)
    return out


def _ar(c: Ctx) -> np.ndarray:
    """G3 ``ar[k]``: simple return of k (``ret_suspect`` bars dropped) minus the equal-weighted
    mean of the universe members of its 2-digit SIC (8+ names, else all members). Row k holds
    session k's full-day value (event rows: usable from row k+1)."""
    return c.get("r2an_ar", lambda: _grp_demean(c, np.where(c.p.suspect, np.nan, c.p.ret),
                                                c.p.member))  # fmt: skip


def _ar_on(c: Ctx) -> np.ndarray:
    """G3 ``ar_on[k]``: the same on the overnight return ``r_on`` (usable at row k)."""
    return c.get("r2an_ar_on", lambda: _grp_demean(c, np.where(c.p.suspect, np.nan, c.p.r_on),
                                                   c.p.member))  # fmt: skip


def _sig(c: Ctx) -> np.ndarray:
    """G3 ``sigma[t]``: std of ``ar`` over t-63 .. t-1 (40+ values), usable at row t."""
    return c.get("r2an_sig", lambda: ops.delay(ops.ts_std(_ar(c), 63, 40), 1))


def _sig_on(c: Ctx) -> np.ndarray:
    """G3 ``sigma_on[t]``: std of ``ar_on`` over t-63 .. t-1."""
    return c.get("r2an_sig_on", lambda: ops.delay(ops.ts_std(_ar_on(c), 63, 40), 1))


def _z(c: Ctx) -> np.ndarray:
    """G3 ``z[k] = ar[k] / sigma[k]``, clipped at +-6 (event rows: usable from row k+1)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(_ar(c) / _sig(c), -6, 6).astype(np.float32)

    return c.get("r2an_z", f)


def _z1530(c: Ctx) -> np.ndarray:
    """Industry-adjusted close(t-1) -> 15:30 move of t (``r_1530``, members' SIC means as in
    ``ar``) over sigma[t] (through t-1), clipped at +-6; usable at row t."""

    def f():
        a = _grp_demean(c, c.r_1530, c.p.member)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / _sig(c), -6, 6).astype(np.float32)

    return c.get("r2an_z1530", f)


def _move(c: Ctx, zmin: float = 2.0) -> np.ndarray:
    """G7 ``MOVE`` at row k: max(|z[k-1]|, |z[k-2]|) >= ``zmin`` (bool; closes through k-1)."""
    az = np.nan_to_num(np.abs(_z(c)), nan=0.0)
    m = np.zeros(az.shape, dtype=bool)
    m[1:] = az[:-1] >= zmin
    m[2:] |= az[:-2] >= zmin
    return m


def _small(c: Ctx) -> np.ndarray:
    """Ranks 1,001-2,000 at row t: universe rank by market cap at the close of t-1 above
    1,000 (half of a small test panel)."""

    def f():
        mc = ops.delay(c.fund("mcap"), 1)
        u = c.univ
        out = np.zeros(mc.shape, dtype=bool)
        for t in range(mc.shape[0]):
            ok = u[t] & np.isfinite(mc[t])
            if ok.sum() < 10:
                continue
            idx = np.flatnonzero(ok)
            order = idx[np.argsort(-mc[t, idx], kind="stable")]
            out[t, order[min(1000, len(idx) // 2) :]] = True
        return out

    return c.get("r2an_small", f)


# =========================================================================== G4 event -> score


def _place(x: np.ndarray, H: int, shape: str = "decay") -> np.ndarray:
    """G4 ``DECAY(x, k, H)`` (``shape`` "decay": x (1 - a/H) at age a = 0 .. H-1) or
    ``HOLD(x, k, H)`` ("hold": x for H rows) of the event values ``x`` (row k = start row;
    0 or NaN = no event). Overlapping events are summed. NaN where no event is live."""
    ev = np.isfinite(x) & (x != 0)
    xv = np.where(ev, x, 0).astype(np.float32)
    out = np.zeros(x.shape, dtype=np.float32)
    live = np.zeros(x.shape, dtype=bool)
    for a in range(H):
        w = np.float32(1.0 - a / H) if shape == "decay" else np.float32(1.0)
        if a == 0:
            out += w * xv
            live |= ev
        else:
            out[a:] += w * xv[:-a]
            live[a:] |= ev[:-a]
    return np.where(live, out, np.float32(np.nan)).astype(np.float32)


def _min_live(c: Ctx, s: np.ndarray, n: int = MIN_LIVE) -> np.ndarray:
    """NaN for every name on sessions with fewer than ``n`` live universe names (G4)."""
    k = (np.isfinite(s) & c.univ).sum(axis=1)
    return np.where((k >= n)[:, None], s, np.float32(np.nan)).astype(np.float32)


# =========================================================================== G5 coverage


def _nb(c: Ctx, life: int = 252) -> np.ndarray:
    """G5 ``NB[t]``: distinct brokers (broker != "") with any item on the company with k in
    t-``life``+1 .. t, on every column of the company (float32; known at 15:30 of t)."""
    import polars as pl

    def f():
        it = _it(c).filter(pl.col("broker") != "").select("cc", "broker", "k").unique()
        it = it.sort("cc", "broker", "k").with_columns(
            pl.col("k").shift(-1).over("cc", "broker").alias("nxt")
        )
        T = c.p.T
        k = it["k"].to_numpy()
        end = np.minimum(k + life, it["nxt"].fill_null(10**9).to_numpy())
        d = np.zeros((T + 1, c.p.N), dtype=np.float32)
        add = _spread(c, it, np.ones(it.height))
        d[:T] += add
        ok = end < T
        # removed from the lines it was added to (the company on its own row)
        rem = _spread(c, it.filter(pl.Series(ok)).with_columns(pl.Series("k", end[ok])),
                      np.ones(int(ok.sum())), at=k[ok])  # fmt: skip
        d[:T] -= rem
        return np.cumsum(d[:T], axis=0, dtype=np.float64).astype(np.float32)

    return c.get(f"r2an_nb{life}", f)


def _ni(c: Ctx, w: int) -> np.ndarray:
    """G5 ``NI_w[t]``: deduplicated items (all rows) on the company with k in t-w+1 .. t."""

    def f():
        x = _items_panel(c, "r2an_nitem")
        cs = np.cumsum(x, axis=0, dtype=np.float64)
        out = cs.copy()
        out[w:] -= cs[:-w]
        return out.astype(np.float32)

    return c.get(f"r2an_ni{w}", f)


# =========================================================================== G2 / G6 targets


def _cum(c: Ctx) -> np.ndarray:
    """G2 cumulative split factor through t (float64): the product of ``split`` (new shares
    per old share taking effect that session) up to and including row t."""
    s = c.p.split
    return c.get("r2an_cum", lambda: np.cumprod(np.where(np.isfinite(s) & (s > 0), s, 1.0),
                                                axis=0, dtype=np.float64), double=True)  # fmt: skip


def _P(c: Ctx) -> np.ndarray:
    """G2 split-adjusted close ``P[t] = close[t] x cum[t]`` (float64; in the units of the
    panel's first row). The catalogue writes close / cum; with ``split`` = new shares per old
    share that would drop by split^2 at a split. Checked on AAPL's 7-for-1 (2014-06-09):
    close x cum is continuous."""
    return c.get("r2an_P", lambda: c.p.close.astype(np.float64) * _cum(c), double=True)


def _targets(c: Ctx, max_days: int = 400):
    """G6 per item (IT rows with a target, on the tagged column; polars, cached):
    ``T`` (split-adjusted target, P units), ``U = T / P[k-1] - 1``, ``valid`` (T / P[k-1] in
    [0.2, 5]), ``T0`` (base chain: (a) the headline ``pt_old`` on the same basis, else (c) the
    same broker's previous valid T on the company known 1 .. ``max_days`` calendar days
    earlier; dropped when ``pt_dir`` disagrees with sign(T - T0)), ``dT = ln(T / T0)`` clipped
    to +-0.7, ``k0`` (that previous item's row) and ``gapP = ln(P[k-1] / P[k0-1])``.

    Split basis: a target stated on the session of a split (split[k] != 1) is read on the
    pre-split basis (cum[k-1]) or the post-split one (cum[k]), whichever puts it nearer the
    last close. Route (b) of G6 (the text rule) is not built."""
    import polars as pl

    key = "r2an_targets"
    if key in c._cache:
        return c._cache[key]
    it = _it(c).filter(pl.col("pt_new").is_finite() & (pl.col("pt_new") > 0)
                       & (pl.col("k") >= 2))  # fmt: skip
    cum = _cum(c)
    P = _P(c)
    k = it["k"].to_numpy()
    col = it["col"].to_numpy()
    pc = P[k - 1, col]
    f0, f1 = cum[k - 1, col], cum[k, col]
    pt = it["pt_new"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        u0, u1 = np.abs(np.log(pt * f0 / pc)), np.abs(np.log(pt * f1 / pc))
        fac = np.where((f1 != f0) & (u1 < u0), f1, f0)
        T = pt * fac
        ratio = T / pc
        valid = np.isfinite(ratio) & (ratio >= 0.2) & (ratio <= 5)
        po = it["pt_old"].to_numpy()
        Ta = po * fac
        ok_a = np.isfinite(Ta) & (Ta > 0) & valid & (np.abs(np.log(Ta / T)) <= np.log(5))
    dts = c_dates(c.p)
    t = it.with_columns(
        pl.Series("T", np.where(valid, T, np.nan)), pl.Series("U", np.where(valid, ratio - 1, np.nan)),
        pl.Series("valid", valid), pl.Series("Ta", np.where(ok_a, Ta, np.nan)),
        pl.Series("day", dts[k]),
    )  # fmt: skip
    # (c) the same broker's previous valid target on the company
    v = t.filter(pl.col("valid") & (pl.col("broker") != "")).sort("cc", "broker", "k")
    v = v.with_columns(
        pl.col("T").shift(1).over("cc", "broker").alias("Tc"),
        pl.col("k").shift(1).over("cc", "broker").alias("k0"),
        pl.col("day").shift(1).over("cc", "broker").alias("d0"),
        pl.col("col").shift(1).over("cc", "broker").alias("col0"),
    ).with_columns(
        pl.when((pl.col("day") - pl.col("d0")).dt.total_days() <= max_days)
        .then(pl.col("Tc")).alias("Tc"),
        pl.when((pl.col("day") - pl.col("d0")).dt.total_days() <= max_days)
        .then(pl.col("k0")).alias("k0"),
    ).select("cc", "broker", "k", "Tc", "k0", "col0")  # fmt: skip
    t = t.join(v, on=["cc", "broker", "k"], how="left")
    T0 = np.where(np.isfinite(t["Ta"].to_numpy()), t["Ta"].to_numpy(),
                  t["Tc"].fill_null(np.nan).to_numpy())  # fmt: skip
    Tn = t["T"].to_numpy()
    pdir = t["pt_dir"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        bad = (pdir != 0) & (np.sign(Tn - T0) != pdir)
        T0 = np.where(bad, np.nan, T0)
        dT = np.clip(np.log(Tn / T0), -0.7, 0.7)
    k0 = t["k0"].fill_null(-1).to_numpy()
    c0 = t["col0"].fill_null(-1).to_numpy()
    okg = (k0 >= 1) & (c0 >= 0)
    pk0 = np.where(okg, P[np.maximum(k0 - 1, 0), np.maximum(c0, 0)], np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        gapP = np.log(P[t["k"].to_numpy() - 1, t["col"].to_numpy()] / pk0)
    t = t.with_columns(pl.Series("T0", T0), pl.Series("dT", dT), pl.Series("gapP", gapP),
                       pl.Series("k0", np.where(okg, k0, -1))).drop("Ta", "Tc", "col0", "day")  # fmt: skip
    c._cache[key] = t
    return t


def _tp_book(c: Ctx, A: int = 126) -> dict[str, np.ndarray]:
    """G6 live target book at t, in upside terms so that share classes and splits cancel: for
    each company and broker (broker != "") the latest valid target with k <= t and age <= ``A``
    sessions, read as u = T / P_tag[t-1] - 1 on its tagged column. (T, N) float32 arrays on
    every column of the company: ``TPn`` (brokers in the book), ``IU`` (median u, clipped to
    [-0.9, 3], needs TPn >= 2), ``IUmean``, ``IUhi``, ``IUlo``, ``IUsd``. Memory: expands each
    target over its live rows (tens of millions of rows)."""
    import polars as pl

    key = f"r2an_tpbook{A}"
    if key in c._cache:
        return c._cache[key]
    T = c.p.T
    tg = _targets(c).filter(pl.col("valid") & (pl.col("broker") != "")).sort("cc", "broker", "k")
    tg = tg.with_columns(pl.col("k").shift(-1).over("cc", "broker").alias("nxt"))
    tg = tg.with_columns(pl.min_horizontal(pl.col("k") + A, pl.col("nxt").fill_null(10**9),
                                           pl.lit(T)).alias("end"))  # fmt: skip
    ex = tg.select("cc", "col", "T", pl.int_ranges("k", "end").alias("t")).explode("t")
    ex = ex.filter(pl.col("t") >= 1)
    P = _P(c)
    tt = ex["t"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        u = ex["T"].to_numpy() / P[tt - 1, ex["col"].to_numpy()] - 1
    ex = ex.select("cc", "t").with_columns(pl.Series("u", u)).filter(pl.col("u").is_finite())
    g = ex.group_by("cc", "t").agg(
        pl.len().alias("n"), pl.col("u").median().alias("med"), pl.col("u").mean().alias("mean"),
        pl.col("u").max().alias("hi"), pl.col("u").min().alias("lo"), pl.col("u").std().alias("sd"),
    )  # fmt: skip
    del ex
    g = g.rename({"t": "k"})
    out = {}
    cnt = _spread(c, g, g["n"].to_numpy())
    out["TPn"] = cnt
    has = cnt > 0
    for nm, colname in (("IU", "med"), ("IUmean", "mean"), ("IUhi", "hi"), ("IUlo", "lo"),
                        ("IUsd", "sd")):  # fmt: skip
        v = _spread(c, g, g[colname].fill_null(np.nan).to_numpy())
        out[nm] = np.where(has, v, np.float32(np.nan)).astype(np.float32)
    out["IU"] = np.where(cnt >= 2, np.clip(out["IU"], -0.9, 3), np.float32(np.nan)).astype(
        np.float32
    )
    c._cache[key] = out
    return out


# =========================================================================== AN1
# AN1 ``rc_quiet_signed``: a rating change that follows no news and no price move is the
# analyst's own information, which the market absorbs over weeks. Report:
# docs/alpha_research/reports/analyst_actions/AN1.md.
#
# Events: IT rows with a = +-1 (UP / DN). Per company and known session k the signed sums of a
# are kept in three seedable arrays by news class: ``r2an1_s_nn`` (no NEWS), ``r2an1_s_ne``
# (NEWS but not ERN), ``r2an1_s_er`` (ERN). MOVE (max |z| of k-1, k-2 >= 2) comes from prices.
# QUIET = no NEWS, no ERN, no MOVE; PROMPTED = MOVE or ERN. Score: x = sign of the sum of a over
# the class's events of (company, k), placed with DECAY(x, k, H) at row k (traded at the close
# of k); overlapping events summed; NaN where nothing is live; sessions with fewer than 20 live
# universe names NaN. Gated, transform "z" (the evaluator's winsorised z = G4's standardising).

D1 = "AN1"
H1 = "weeks"
B1 = "r2_an1_rc_quiet_signed"


def _an1_sums(c: Ctx) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(no-news, news-not-earnings, earnings) sums of a over RC items at row k."""
    import polars as pl

    rc = pl.col("a") != 0
    nn = _items_panel(c, "r2an1_s_nn", rc & ~pl.col("news") & ~pl.col("ern"), pl.col("a"))
    ne = _items_panel(c, "r2an1_s_ne", rc & pl.col("news") & ~pl.col("ern"), pl.col("a"))
    er = _items_panel(c, "r2an1_s_er", rc & pl.col("ern"), pl.col("a"))
    return nn, ne, er


def _an1_x(c: Ctx, cls: str = "quiet") -> np.ndarray:
    """Signed sum of a of the class's RC events at row k: "quiet" (no NEWS, no ERN, no
    MOVE), "px" (no MOVE; news ignored), "nonews" (no NEWS / ERN; moves ignored),
    "prompted" (MOVE or ERN: the doubt-test contrast), "nonquiet" (the complement of
    quiet), "all" (every RC event)."""
    nn, ne, er = _an1_sums(c)
    mv = _move(c)
    tot = nn + ne + er
    if cls == "quiet":
        return np.where(mv, 0, nn).astype(np.float32)
    if cls == "px":
        return np.where(mv, 0, tot).astype(np.float32)
    if cls == "nonews":
        return nn
    if cls == "prompted":
        return np.where(mv, tot, er).astype(np.float32)
    if cls == "nonquiet":
        return np.where(mv, tot, ne + er).astype(np.float32)
    return tot


def _an1(c: Ctx, *, cls: str = "quiet", H: int = 21, shape: str = "decay", agg: str = "sign",
         leg: str | None = None, nbw: bool = False, nbmax: float | None = None,
         size: str | None = None, slot: str | None = None,
         react: tuple[float, float] | None = None, unabs: bool = False,
         xrev: bool = False) -> np.ndarray:  # fmt: skip
    """AN1 score. ``agg`` "sign" (x = sign of the summed a) or "sum" (x = the net count).
    ``leg`` "up" / "dn": one side only (ungated book: 0 for every other name, see the
    registrations). ``nbw``: x / sqrt(1 + NB[k]). ``nbmax``: events with NB[k] <= nbmax only.
    ``size`` "small" / "large": the score gated to ranks 1,001-2,000 / 1-1,000 at row t.
    ``slot``: "pre" / "intra" items only (needs separate sums, see ``_an1_slot``).
    ``react`` (lo, hi): events whose 15:30 reaction sign(x) * z1530[k] lies in [lo, hi) only
    (the tape's verdict by the decision time). ``unabs``: x * clip(1 - sign(x) * z1530[k] / 2,
    0, 2), more weight where the stock has not moved with the change. ``xrev``: control, x =
    -sign(z1530[k]) on the same event name-days (a 15:30 reversal on event names)."""
    x = _an1_x(c, cls) if slot is None else _an1_slot(c, slot)
    x = np.sign(x).astype(np.float32) if agg == "sign" else x
    if react is not None or unabs or xrev:
        zr = np.nan_to_num(_z1530(c), nan=0.0)
        ax = np.sign(x) * zr
        if react is not None:
            x = np.where((ax >= react[0]) & (ax < react[1]), x, 0).astype(np.float32)
        if unabs:
            x = (x * np.clip(1 - ax / 2, 0, 2)).astype(np.float32)
        if xrev:
            x = np.where(x != 0, -np.sign(zr), 0).astype(np.float32)
    if leg == "up":
        x = np.where(x > 0, x, 0).astype(np.float32)
    elif leg == "dn":
        x = np.where(x < 0, x, 0).astype(np.float32)
    if nbmax is not None:
        x = np.where(_nb(c) <= nbmax, x, 0).astype(np.float32)
    if nbw:
        x = (x / np.sqrt(1.0 + _nb(c))).astype(np.float32)
    s = _place(x, H, shape)
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if leg is not None:  # one-sided: every other live-session universe name at 0
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _an1_slot(c: Ctx, slot: str) -> np.ndarray:
    """Quiet signed sums of a over items of one publication slot ("pre": PRE or LATE, known
    at the open of k; "intra": published during k before the cut-off)."""
    import polars as pl

    sl = pl.col("slot") == 1 if slot == "intra" else pl.col("slot") != 1
    q = (pl.col("a") != 0) & ~pl.col("news") & ~pl.col("ern") & sl
    x = _items_panel(c, f"r2an1_s_nn_{slot}", q, pl.col("a"))
    return np.where(_move(c), 0, x).astype(np.float32)


def _reg1(suffix: str, desc: str, *, transform: str = "z", gated: bool = True, **kw):
    name = B1 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an1(c, **kw)

    alpha(name, FAMILY, D1, desc, horizon=H1, transform=transform, gated=gated)(f)


_reg1("", "QUIET rating changes (Benzinga analyst items, UP +1 / DN -1; no non-analyst article "
      "on k-2 .. k before the item, no earnings article, max |z| of k-1, k-2 < 2): x = sign of "
      "the summed a per company and known session k, DECAY(x, k, 21) from row k (traded at "
      "the close of k); overlaps summed; gated z")  # fmt: skip
_reg1("h10", "As main, DECAY over 10 sessions", H=10)
_reg1("h5", "As main, DECAY over 5 sessions (added after the event study: the drift sits in "
      "k+1 .. k+5)", H=5)  # fmt: skip
_reg1("h42", "As main, DECAY over 42 sessions", H=42)
_reg1("hold21", "As main, HOLD(x, k, 21) instead of the linear decay", shape="hold")
_reg1("sum", "As main with x = the net number of quiet rating changes (not its sign)",
      agg="sum")  # fmt: skip
_reg1("rank", "As main with the rank transform", transform="rank")
_reg1("up", "Up leg: quiet upgrades only, DECAY 21, every other universe name at 0 "
      "(ungated rank: upgraded names against the rest)", leg="up", transform="rank",
      gated=False)  # fmt: skip
_reg1("dn", "Down leg: quiet downgrades only, DECAY 21, every other universe name at 0 "
      "(ungated rank)", leg="dn", transform="rank", gated=False)  # fmt: skip
_reg1("px", "Quiet by price only: rating changes without MOVE, news ignored", cls="px")
_reg1("nonews", "Quiet by news only: rating changes without a NEWS / ERN article, moves "
      "ignored", cls="nonews")  # fmt: skip
_reg1("nbw", "As main with x / sqrt(1 + NB[k]) (NB: distinct brokers over the last 252 "
      "sessions)", nbw=True)  # fmt: skip
_reg1("ctrl_prompted", "Doubt-test contrast: PROMPTED rating changes (MOVE or ERN), same "
      "construction", cls="prompted")  # fmt: skip
_reg1("ctrl_nonquiet", "Contrast: every rating change that is not QUIET (NEWS, ERN or MOVE)",
      cls="nonquiet")  # fmt: skip
_reg1("ctrl_all", "Control: every rating change, no quiet filter", cls="all")
_reg1("small", "As main, ranks 1,001-2,000 only (market cap at t-1)", size="small")
_reg1("large", "As main, ranks 1-1,000 only", size="large")
_reg1("nb5", "As main, events with NB[k] <= 5 only (thinly covered)", nbmax=5)
_reg1("pre", "As main, items known at the open of k only (PRE and LATE slots)", slot="pre")
_reg1("intra", "As main, items published during session k before the cut-off only (INTRA)",
      slot="intra")  # fmt: skip

# Reaction-conditioned expressions (added after the event study: the quiet drift after k sits in
# the events the 15:30 tape has not yet confirmed, a * z1530[k] below ~0.66; events with a large
# move already in the direction of the change reverse in 2017-2021).
_reg1("muted", "Quiet rating changes the tape has not confirmed by 15:30 of k (sign(x) * "
      "z1530[k] < 0.66, about the lower 40%), DECAY 10", H=10, react=(-99.0, 0.66))  # fmt: skip
_reg1("muted_h5", "As muted, DECAY 5", H=5, react=(-99.0, 0.66))
_reg1("muted_h21", "As muted, DECAY 21", H=21, react=(-99.0, 0.66))
_reg1("muted0", "As muted with the stricter cut sign(x) * z1530[k] < 0 (moved against the "
      "change)", H=10, react=(-99.0, 0.0))  # fmt: skip
_reg1("muted12", "As muted with the looser cut sign(x) * z1530[k] < 1.2 (about the lower 60%)",
      H=10, react=(-99.0, 1.2))  # fmt: skip
_reg1("muted_all", "As muted on every rating change (no quiet filter): does the filter still "
      "matter once the reaction is known?", cls="all", H=10, react=(-99.0, 0.66))  # fmt: skip
_reg1("unabs", "Quiet rating changes weighted by clip(1 - sign(x) * z1530[k] / 2, 0, 2) (more "
      "weight the less the stock moved with the change), DECAY 10", H=10, unabs=True)  # fmt: skip
_reg1("ctrl_confirmed", "Contrast: quiet rating changes with sign(x) * z1530[k] >= 2 (already "
      "confirmed by the tape), DECAY 10", H=10, react=(2.0, 99.0))  # fmt: skip
_reg1("ctrl_rev", "Control: on the quiet event name-days, x = -sign(z1530[k]) (a 15:30 "
      "reversal of the event-day move, no analyst direction), DECAY 10", H=10, xrev=True)  # fmt: skip

# Plateau of the reaction-conditioned book without the quiet filter (added after batch 2:
# ``__muted_all`` was the broadest and steadiest of the reaction family).
_reg1("muted_all_h5", "As muted_all, DECAY 5", cls="all", H=5, react=(-99.0, 0.66))
_reg1("muted_all_h21", "As muted_all, DECAY 21", cls="all", H=21, react=(-99.0, 0.66))
_reg1("muted_all0", "As muted_all with sign(x) * z1530[k] < 0", cls="all", H=10,
      react=(-99.0, 0.0))  # fmt: skip
_reg1("muted_all12", "As muted_all with sign(x) * z1530[k] < 1.2", cls="all", H=10,
      react=(-99.0, 1.2))  # fmt: skip
_reg1("muted_px", "As muted on rating changes without MOVE (news ignored), DECAY 10", cls="px",
      H=10, react=(-99.0, 0.66))  # fmt: skip
_reg1("muted_nonews", "As muted on rating changes without a NEWS / ERN article (moves "
      "ignored), DECAY 10", cls="nonews", H=10, react=(-99.0, 0.66))  # fmt: skip

# Robustness of ``__muted_all`` (added after batch 4): size halves and the two legs.
_reg1("muted_all_small", "As muted_all, ranks 1,001-2,000 only", cls="all", H=10,
      react=(-99.0, 0.66), size="small")  # fmt: skip
_reg1("muted_all_large", "As muted_all, ranks 1-1,000 only", cls="all", H=10,
      react=(-99.0, 0.66), size="large")  # fmt: skip
_reg1("muted_all_up", "Up leg of muted_all: unconfirmed upgrades only, every other universe "
      "name at 0 (ungated rank)", cls="all", H=10, react=(-99.0, 0.66), leg="up",
      transform="rank", gated=False)  # fmt: skip
_reg1("muted_all_dn", "Down leg of muted_all: unconfirmed downgrades only, every other "
      "universe name at 0 (ungated rank)", cls="all", H=10, react=(-99.0, 0.66), leg="dn",
      transform="rank", gated=False)  # fmt: skip


# =========================================================================== AN14
# AN14 ``rc_valuation_vs_fundamental``: a rating change read together with the target stated
# with it. F (fundamental): a * pt_dir > 0 (downgrade with a cut target, upgrade with a raised
# one); V (valuation): a * pt_dir < 0; N: pt_dir = 0 (no target direction in the item). F should
# drift, V should not. Report: docs/alpha_research/reports/analyst_actions/AN14.md.
#
# Events: IT rows with a = +-1, joined to their G6 target fields (``_targets``: U at issue, dT
# on the base chain). Per company and known session k the sums of a by cell are kept in
# seedable arrays (``r2an14_*``). Score: x per company-session from the cell signs, placed with
# DECAY(x, k, H) at row k (traded at the close of k); overlaps summed; NaN where nothing is
# live; sessions with fewer than 20 live universe names NaN. Gated, transform "z".

D14 = "AN14"
H14 = "1-3 months"
B14 = "r2_an14_rc_valuation_vs_fundamental"


def _an14_rows(c: Ctx):
    """RC rows of IT (a = +-1; every one has a broker) with their target fields (polars,
    cached): ``cell`` (+1 F, -1 V, 0 N on the parsed pt_dir), ``pdx`` (extended target
    direction: pt_dir, else sign(dT) when |dT| >= 0.01, else 0 when dT exists and the target is
    unchanged, else null), ``cellx`` (+1 a * pdx > 0, -1 a * pdx <= 0, 0 pdx unknown),
    ``mag`` (1 + min(|dT|, 0.5) / 0.25 where dT exists, else 1), ``U`` (upside at issue)."""
    import polars as pl

    key = "r2an14_rows"
    if key in c._cache:
        return c._cache[key]
    rc = _it(c).filter(pl.col("a") != 0)
    tg = _targets(c).select("cc", "broker", "k", "col", "U", "dT")
    rc = rc.join(tg, on=["cc", "broker", "k", "col"], how="left").with_columns(
        pl.col("U").fill_null(np.nan), pl.col("dT").fill_null(np.nan)
    )
    ap = pl.col("a").cast(pl.Int16) * pl.col("pt_dir").cast(pl.Int16)
    hd = pl.col("dT").is_finite()
    pdx = (
        pl.when(pl.col("pt_dir") != 0).then(pl.col("pt_dir").cast(pl.Float64))
        .when(hd & (pl.col("dT").abs() >= 0.01)).then(pl.col("dT").sign())
        .when(hd).then(pl.lit(0.0))
        .otherwise(pl.lit(None, dtype=pl.Float64))
    )  # fmt: skip
    rc = rc.with_columns(
        pl.when(ap > 0).then(1).when(ap < 0).then(-1).otherwise(0).cast(pl.Int8).alias("cell"),
        pdx.alias("pdx"),
        pl.when(hd).then(1 + pl.col("dT").abs().clip(0, 0.5) / 0.25).otherwise(1.0).alias("mag"),
    ).with_columns(
        pl.when(pl.col("pdx").is_null()).then(0)
        .when(pl.col("a").cast(pl.Float64) * pl.col("pdx") > 0).then(1)
        .otherwise(-1).cast(pl.Int8).alias("cellx")
    )  # fmt: skip
    c._cache[key] = rc
    return rc


def _an14_panel(c: Ctx, key: str, filt, val=None) -> np.ndarray:
    """(T, N) seedable ``ctx.get`` array ``key``: the sum of ``val`` (default 1) over the AN14
    RC rows matching ``filt``, at row k (known by 15:30 of k), on every column of the company."""
    import polars as pl

    def f():
        d = _an14_rows(c).filter(filt)
        if val is None:
            return _spread(c, d, np.ones(d.height))
        return _spread(c, d, d.select(val.cast(pl.Float64)).to_series().to_numpy())

    return c.get(key, f)


def _an14_x(c: Ctx, mode: str) -> np.ndarray:
    """Event value x at row k (company-session) for ``mode``:
    "base" sign(sF - sV) with sF, sV the signs of the summed a of the F and V rows;
    "base_up" / "base_dn" the same on upgrades / downgrades only (still two-signed); "upx"
    within upgrades, +1 with a raised target (F) and -1 without one (N or V); "f", "v",
    "n" one cell with sign a; "nov" every RC except V (sign of the summed a of F and N rows);
    "all" every RC; "vrev" every RC with V reversed, sign(sign(F + N) - sV); "grade"
    sF + 0.5 sN - sV; "mag" the F rows' summed a * mag minus sV; "ext"
    sign(sFx - sVx) on the extended classification; "fx" / "vx" its cells; "dhard" -1 for a
    downgrade with U <= 0 (new target at or below the price); "dsoft" -1 for a downgrade with
    U > 0.1."""
    import polars as pl

    a = pl.col("a")
    if mode in (
        "base",
        "base_up",
        "base_dn",
        "f",
        "v",
        "n",
        "nov",
        "all",
        "grade",
        "mag",
        "vrev",
        "upx",
    ):
        f = _an14_panel(c, "r2an14_f", pl.col("cell") == 1, a)
        v = _an14_panel(c, "r2an14_v", pl.col("cell") == -1, a)
        n = _an14_panel(c, "r2an14_n", pl.col("cell") == 0, a)
        sf, sv, sn = np.sign(f), np.sign(v), np.sign(n)
        if mode == "base":
            x = np.sign(sf - sv)
        elif mode == "base_up":
            x = (sf > 0).astype(np.float32) - (sv > 0)
        elif mode == "base_dn":
            x = (sv < 0).astype(np.float32) - (sf < 0)
        elif mode == "upx":
            x = (sf > 0).astype(np.float32) - ((sn > 0) | (sv > 0))
        elif mode == "f":
            x = sf
        elif mode == "v":
            x = sv
        elif mode == "n":
            x = sn
        elif mode == "nov":
            x = np.sign(f + n)
        elif mode == "all":
            x = np.sign(f + v + n)
        elif mode == "vrev":
            x = np.sign(np.sign(f + n) - sv)
        elif mode == "grade":
            x = sf + 0.5 * sn - sv
        else:
            fm = _an14_panel(c, "r2an14_fmag", pl.col("cell") == 1, a * pl.col("mag"))
            x = fm - sv
        return np.asarray(x, dtype=np.float32)
    if mode in ("ext", "fx", "vx"):
        fx = np.sign(_an14_panel(c, "r2an14_fx", pl.col("cellx") == 1, a))
        vx = np.sign(_an14_panel(c, "r2an14_vx", pl.col("cellx") == -1, a))
        x = {"ext": np.sign(fx - vx), "fx": fx, "vx": vx}[mode]
        return np.asarray(x, dtype=np.float32)
    if mode == "dhard":
        d = _an14_panel(c, "r2an14_dhard", (a == -1) & (pl.col("U") <= 0))
        return np.where(d > 0, -1, 0).astype(np.float32)
    if mode == "dsoft":
        d = _an14_panel(c, "r2an14_dsoft", (a == -1) & (pl.col("U") > 0.1))
        return np.where(d > 0, -1, 0).astype(np.float32)
    raise ValueError(mode)


def _an14(c: Ctx, *, mode: str = "base", H: int = 42, shape: str = "decay",
          react: tuple[float, float] | None = None, ra: bool = False, leg: str | None = None,
          size: str | None = None) -> np.ndarray:  # fmt: skip
    """AN14 score: x = ``_an14_x(mode)``; ``react`` (lo, hi): events whose 15:30 reaction
    sign(x) * z1530[k] lies in [lo, hi) only (AN1's tape-confirmation filter; ``ra``: measured
    on the sign of the company-session's summed a instead of x, for modes that reverse V); ``leg``
    "up" /
    "dn": one side, every other live-session universe name at 0 (register ungated);
    ``size`` "small" / "large": gated to ranks 1,001-2,000 / 1-1,000 at row t. DECAY / HOLD over
    ``H`` from row k; fewer than 20 live names -> NaN."""
    x = _an14_x(c, mode)
    if react is not None:
        sx = np.sign(_an14_x(c, "all")) if ra else np.sign(x)
        ax = sx * np.nan_to_num(_z1530(c), nan=0.0)
        x = np.where((ax >= react[0]) & (ax < react[1]), x, 0).astype(np.float32)
    if leg == "up":
        x = np.where(x > 0, x, 0).astype(np.float32)
    elif leg == "dn":
        x = np.where(x < 0, x, 0).astype(np.float32)
    s = _place(x, H, shape)
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if leg is not None or mode in ("dhard", "dsoft"):  # one-sided: the rest of the universe at 0
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _reg14(suffix: str, desc: str, *, transform: str = "z", gated: bool = True, **kw):
    name = B14 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an14(c, **kw)

    alpha(name, FAMILY, D14, desc, horizon=H14, transform=transform, gated=gated)(f)


_reg14("", "Rating changes read with the target direction stated with them (Benzinga analyst "
       "items): x = sign(sF - sV) per company and known session k, F = a * pt_dir > 0 "
       "(fundamental), V = a * pt_dir < 0 (valuation), N (no target direction) left out; "
       "DECAY(x, k, 42) from row k (traded at the close of k); gated z")  # fmt: skip
_reg14("h10", "As main, DECAY over 10 sessions (short hold)", H=10)
_reg14("h21", "As main, DECAY over 21 sessions", H=21)
_reg14("h63", "As main, DECAY over 63 sessions", H=63)
_reg14("f", "Cell F only (downgrade with a cut target, upgrade with a raised one), sign a, "
       "DECAY 42", mode="f")  # fmt: skip
_reg14("v", "Cell V only (rating change against its target direction), sign a, DECAY 42: the "
       "doubt-test cell", mode="v")  # fmt: skip
_reg14("n", "Cell N only (no target direction parsed), sign a, DECAY 42", mode="n")
_reg14("nov", "Every rating change except V, sign a, DECAY 42 (does dropping V help the "
       "all-changes book?)", mode="nov")  # fmt: skip
_reg14("all", "Control: every rating change, sign a, DECAY 42", mode="all")
_reg14("grade", "Graded: x = sF + 0.5 sN - sV (F full, N half, V reversed), DECAY 42",
       mode="grade")  # fmt: skip
_reg14("mag", "F weighted by the target change: a * (1 + min(|dT|, 0.5) / 0.25) on the base "
       "chain where dT exists (1 otherwise), minus sV; DECAY 42", mode="mag")  # fmt: skip
_reg14("ext", "As main on the extended classification: target direction from pt_dir, else "
       "the sign of dT (base chain), an unchanged target (|dT| < 0.01) counted as V", mode="ext")  # fmt: skip
_reg14("dn_hard", "Hard downgrades: new target at or below the price (U <= 0), short leg "
       "against every other universe name at 0 (ungated rank), DECAY 42", mode="dhard",
       transform="rank", gated=False)  # fmt: skip
_reg14("dn_soft", "Soft downgrades: new target still above the price (U > 0.1), short leg "
       "against every other universe name at 0 (ungated rank), DECAY 42", mode="dsoft",
       transform="rank", gated=False)  # fmt: skip
_reg14("up", "Main on upgrades only: +1 with a raised target (F), -1 with a cut target (V), "
       "DECAY 42", mode="base_up")  # fmt: skip
_reg14("dn", "Main on downgrades only: -1 with a cut target (F), +1 with a raised target (V), "
       "DECAY 42", mode="base_dn")  # fmt: skip

# Added after the event study (ex, simple returns): F does not drift more than N or V once the
# 15:30 reaction is known; the drift sits in unconfirmed changes (a * z1530[k] < 0.66, AN1),
# where V does not drift; upgrades with a raised target drift in both eras.
_reg14("muted", "Main restricted to rating changes the tape has not confirmed by 15:30 of k "
       "(a * z1530[k] < 0.66, AN1's cut): x = sign(sF - sV), DECAY 21", mode="base", H=21,
       react=(-99.0, 0.66), ra=True)  # fmt: skip
_reg14("f_muted", "Cell F, unconfirmed by 15:30 of k (a * z1530[k] < 0.66), sign a, DECAY 21",
       mode="f", H=21, react=(-99.0, 0.66))  # fmt: skip
_reg14("muted_nov", "Every unconfirmed rating change (a * z1530[k] < 0.66) except V, sign a, "
       "DECAY 21: AN1's main without the V cell", mode="nov", H=21, react=(-99.0, 0.66))  # fmt: skip
_reg14("muted_vrev", "Every unconfirmed rating change (a * z1530[k] < 0.66), sign a, with the V "
       "cell reversed (-a), DECAY 21", mode="vrev", H=21, react=(-99.0, 0.66), ra=True)  # fmt: skip
_reg14("f_up", "Upgrades with a raised target (cell F, up leg) against every other universe "
       "name at 0 (ungated rank), DECAY 42", mode="f", leg="up", transform="rank",
       gated=False)  # fmt: skip

# Added after batch 4: the F cell's up leg (upgrade with a raised target) is the one part that
# drifts in both eras; controls (N and all upgrades), the F-vs-rest contrast within upgrades,
# horizon and the 15:30 cut; and the horizon plateau of ``__muted_nov``.
_reg14("f_up_h21", "As f_up, DECAY 21", mode="f", leg="up", H=21, transform="rank", gated=False)
_reg14("f_up_h63", "As f_up, DECAY 63", mode="f", leg="up", H=63, transform="rank", gated=False)
_reg14("f_up_muted", "As f_up on upgrades the tape has not confirmed by 15:30 of k (z1530[k] < "
       "0.66)", mode="f", leg="up", react=(-99.0, 0.66), transform="rank", gated=False)  # fmt: skip
_reg14("n_up", "Control: upgrades without a target direction (cell N, up leg) against every "
       "other universe name at 0 (ungated rank), DECAY 42", mode="n", leg="up",
       transform="rank", gated=False)  # fmt: skip
_reg14("all_up", "Control: every upgrade against every other universe name at 0 (ungated "
       "rank), DECAY 42", mode="all", leg="up", transform="rank", gated=False)  # fmt: skip
_reg14("upx", "Within upgrades: +1 with a raised target (F), -1 without one (N or V), DECAY 42 "
       "(gated z: upgraded names only)", mode="upx")  # fmt: skip
_reg14("muted_nov_h10", "As muted_nov, DECAY 10", mode="nov", H=10, react=(-99.0, 0.66))
_reg14("muted_nov_h42", "As muted_nov, DECAY 42", mode="nov", H=42, react=(-99.0, 0.66))
_reg14("muted_vrev_h10", "As muted_vrev, DECAY 10", mode="vrev", H=10, react=(-99.0, 0.66),
       ra=True)  # fmt: skip

# Added after batch 5: plateau of ``__muted_vrev`` over the cut and a longer hold.
_reg14("muted_vrev12", "As muted_vrev with the looser cut a * z1530[k] < 1.2", mode="vrev", H=21,
       react=(-99.0, 1.2), ra=True)  # fmt: skip
_reg14("muted_vrev0", "As muted_vrev with the stricter cut a * z1530[k] < 0", mode="vrev", H=21,
       react=(-99.0, 0.0), ra=True)  # fmt: skip
_reg14("muted_vrev_h42", "As muted_vrev, DECAY 42", mode="vrev", H=42, react=(-99.0, 0.66),
       ra=True)  # fmt: skip


# =========================================================================== AN32
# AN32 ``pt_rev_own_prev``: target revisions carry news that the market absorbs over weeks.
# The change is read against each broker's own previous target (G6 base chain: (a) the headline
# pt_old, else (c) the same broker's previous valid target on the company within 400 calendar
# days), so it covers every year, not only 2012. Report:
# docs/alpha_research/reports/analyst_actions/AN32.md.
#
# Events: items with a finite base-chain dT (``_targets``), |dT| < 0.01 set to 0 (unchanged).
# Score: rev_w[t] = mean of dT over the company's items with k in t-w+1 .. t, the latest per
# broker (a later item of the same broker on the company with a dT replaces the earlier one;
# anonymous items count one each); NaN where there is none (gated: no position); sessions with
# fewer than 20 live universe names NaN; transform "z" (G4's winsorised standardisation). An
# item enters at row k (known by 15:30 of k, traded at the close of k). Route (b) of G6 (the
# "+text" chain) is not built.

D32 = "AN32"
H32 = "1-3 months"
B32 = "r2_an32_pt_rev_own_prev"
_AN32_N0 = 63  # sessions since T0 assumed for route (a) items without a previous broker item


def _an32_rows(c: Ctx):
    """Items with a finite base-chain dT (polars, cached), with ``route`` (1 = (a) headline
    pt_old, 3 = (c) the broker's previous target), ``dT`` (0 where |dT| < 0.01), ``n0`` (sessions
    k - k0 since the broker's previous target item, NaN if none within 400 days), ``sig``
    (sigma[k] of the tagged column, ar std over k-63 .. k-1), ``zc`` (z1530[k] of the tagged
    column, NaN -> 0: the 15:30 move of the known session), ``gb`` (latest-per-broker group:
    company x broker; each anonymous item its own group) and ``nxt`` (the next row k of the
    same group, 10**9 if none)."""
    import polars as pl

    key = "r2an32_rows"
    if key in c._cache:
        return c._cache[key]
    t = _targets(c).filter(pl.col("dT").is_finite())
    po, pn = pl.col("pt_old"), pl.col("pt_new")
    ra = po.is_finite() & (po > 0) & ((po / pn).log().abs() <= np.log(5))
    t = t.with_columns(
        pl.when(ra).then(1).otherwise(3).cast(pl.Int8).alias("route"),
        pl.when(pl.col("dT").abs() < 0.01).then(0.0).otherwise(pl.col("dT")).alias("dT"),
        pl.when(pl.col("k0") >= 0).then((pl.col("k") - pl.col("k0")).cast(pl.Float64))
        .otherwise(np.nan).alias("n0"),
    ).sort("cc", "broker", "k", "col")  # fmt: skip
    k = t["k"].to_numpy()
    col = t["col"].to_numpy()
    sig = _sig(c)[k, col].astype(np.float64)
    zc = np.nan_to_num(_z1530(c)[k, col].astype(np.float64), nan=0.0)
    gb = t.select(pl.struct("cc", "broker").rank("dense").cast(pl.Int64)).to_series().to_numpy()
    anon = (t["broker"] == "").to_numpy()
    gb = np.where(anon, -1 - np.arange(t.height), gb).astype(np.int64)
    t = t.with_columns(pl.Series("sig", sig), pl.Series("zc", zc), pl.Series("gb", gb))
    t = t.with_columns(pl.col("k").shift(-1).over("gb").fill_null(10**9).alias("nxt"))
    c._cache[key] = t
    return t


def _an32_val(r, val: str) -> np.ndarray:
    """Item value: "dT", "sign" (sign of dT, 0 unchanged) or "vol" (dT / (sigma[k] *
    sqrt(n0)), n0 = sessions since the broker's previous target, 63 where unknown, clipped to
    5 .. 400)."""
    d = r["dT"].to_numpy().astype(np.float64)
    if val == "dT":
        return d
    if val == "sign":
        return np.sign(d)
    if val == "vol":
        n0 = np.clip(np.nan_to_num(r["n0"].to_numpy(), nan=_AN32_N0), 5, 400)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = d / (r["sig"].to_numpy() * np.sqrt(n0))
        return np.where(np.isfinite(v), v, 0.0)
    raise ValueError(val)


def _an32_filt(tag: str):
    """Item filter: "d03" |dT| >= 0.03; "rc" / "ra" route (c) / (a) only; "mu" unconfirmed by
    15:30 of k (sign(dT) * z1530[k] < 0.66, AN1's cut); "mu0" sign(dT) * z1530[k] < 0; "cf"
    confirmed (sign(dT) * z1530[k] >= 0.66, dT != 0)."""
    import polars as pl

    sz = pl.col("dT").sign() * pl.col("zc")
    return {
        "d03": pl.col("dT").abs() >= 0.03,
        "rc": pl.col("route") == 3,
        "ra": pl.col("route") == 1,
        "mu": sz < 0.66,
        "mu0": sz < 0,
        "cf": (sz >= 0.66) & (pl.col("dT") != 0),
    }[tag]


def _an32_win(c: Ctx, w: int, val: str = "dT", ftag: str = "") -> tuple[np.ndarray, np.ndarray]:
    """Seedable (T, N) arrays ``r2an32_s{w}_{val}_{ftag}`` (sum of the item values) and
    ``r2an32_n{w}_{ftag}`` (number of items) over the company's live items at row t: an item
    with known row k is live on rows k .. min(k + w, next item of its broker group) - 1, so each
    broker counts with its latest item in t-w+1 .. t. ``ftag`` filters the items (``_an32_filt``)
    after the latest-per-broker rule (a later filtered-out item still replaces an earlier one)."""
    import polars as pl

    T = c.p.T

    def live(vals: bool):
        r = _an32_rows(c)
        if ftag:
            r = r.filter(_an32_filt(ftag))
        k = r["k"].to_numpy()
        end = np.minimum(k + w, r["nxt"].to_numpy())
        v = _an32_val(r, val) if vals else np.ones(r.height)
        d = _spread(c, r, v, dtype=np.float64)
        ok = end < T
        d -= _spread(c, r.filter(pl.Series(ok)).with_columns(pl.Series("k", end[ok])), v[ok],
                     dtype=np.float64, at=k[ok])  # fmt: skip
        out = np.cumsum(d, axis=0)
        out[np.abs(out) < 1e-9] = 0.0
        return out.astype(np.float32)

    s = c.get(f"r2an32_s{w}_{val}_{ftag}", lambda: live(True))
    n = c.get(f"r2an32_n{w}_{ftag}", lambda: live(False))
    return s, n


def _an32_cons(c: Ctx, lag: int = 63, A: int = 126) -> np.ndarray:
    """Consensus revision ``ln(TPmean[t] / TPmean[t-lag])`` over the brokers (broker != "")
    live in the target book (latest valid target, age <= ``A`` sessions) at both t and t-lag,
    on every column of the company; NaN where no broker is live at both dates. Seedable key
    ``r2an32_cons{lag}_{A}``."""
    import polars as pl

    def f():
        T = c.p.T
        tg = (
            _targets(c).filter(pl.col("valid") & (pl.col("broker") != ""))
            .select("cc", "broker", "k", "T").sort("cc", "broker", "k")
        )  # fmt: skip
        tg = tg.with_columns(pl.struct("cc", "broker").rank("dense").cast(pl.Int64).alias("gb"))
        tg = tg.with_columns(pl.col("k").shift(-1).over("gb").alias("nxt"))
        tg = tg.with_columns(pl.min_horizontal(pl.col("k") + A, pl.col("nxt").fill_null(10**9),
                                               pl.lit(T)).alias("end"))  # fmt: skip
        ex = (
            tg.select("gb", "cc", pl.col("T").cast(pl.Float32),
                      pl.int_ranges("k", "end", dtype=pl.Int32).alias("t"))
            .explode("t").drop_nulls("t")
        )  # fmt: skip
        del tg
        old = ex.select("gb", (pl.col("t") + lag).alias("t"), pl.col("T").alias("T0"))
        old = old.filter(pl.col("t") < T)
        g = (
            ex.join(old, on=["gb", "t"], how="inner")
            .group_by("cc", "t")
            .agg(pl.col("T").cast(pl.Float64).mean().alias("m1"),
                 pl.col("T0").cast(pl.Float64).mean().alias("m0"))
        )  # fmt: skip
        del ex, old
        g = g.rename({"t": "k"}).with_columns(pl.col("k").cast(pl.Int64))
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.log(g["m1"].to_numpy() / g["m0"].to_numpy())
        v = np.where(np.isfinite(v), np.clip(v, -0.7, 0.7), 0.0)
        val = _spread(c, g, v, dtype=np.float64)
        has = _spread(c, g, np.ones(g.height), dtype=np.float64) > 0
        return np.where(has, val, np.nan).astype(np.float32)

    return c.get(f"r2an32_cons{lag}_{A}", f)


def _an32_own(c: Ctx, w: int) -> np.ndarray:
    """The stock's own w-session log return through t-1 (closes of t-w-1 .. t-1; 0 where
    missing)."""
    return c.get(f"r2an32_own{w}",
                 lambda: np.nan_to_num(ops.delay(ops.ts_sum(c.lr, w, max(w // 2, 1)), 1)))  # fmt: skip


def _an32(c: Ctx, *, w: int = 42, val: str = "dT", ftag: str = "", agg: str = "mean",
          own: bool = False, ctrl_mom: bool = False, size: str | None = None,
          cons: int | None = None) -> np.ndarray:  # fmt: skip
    """AN32 score at row t: ``agg`` "mean" (sum / count of the live items: the catalogue's
    rev_w) or "sum" over the company's live items (``_an32_win``); ``own``: minus the stock's
    own w-session log return through t-1 (the old idea's form); ``ctrl_mom``: control, the own
    w-session return on the same names (is the book only price momentum?); ``cons``: the
    consensus version over ``cons`` sessions instead; ``size`` "small" / "large": ranks
    1,001-2,000 / 1-1,000 at t. NaN without a live item; fewer than 20 live names -> NaN."""
    if cons is not None:
        sc = _an32_cons(c, cons)
    else:
        s, n = _an32_win(c, w, val, ftag)
        with np.errstate(invalid="ignore", divide="ignore"):
            sc = np.where(n > 0, s / n if agg == "mean" else s, np.nan)
    if own or ctrl_mom:
        o = _an32_own(c, w)
        sc = np.where(np.isfinite(sc), o if ctrl_mom else sc - o, np.nan)
    sc = sc.astype(np.float32)
    if size is not None:
        sm = _small(c)
        sc = np.where(sm if size == "small" else (~sm & c.univ), sc, np.float32(np.nan))
    return _min_live(c, sc)


def _reg32(suffix: str, desc: str, *, transform: str = "z", gated: bool = True, **kw):
    name = B32 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an32(c, **kw)

    alpha(name, FAMILY, D32, desc, horizon=H32, transform=transform, gated=gated)(f)


_reg32("", "Target revision momentum on each broker's own previous target (Benzinga analyst "
       "items, G6 base chain: headline old target, else the same broker's previous valid "
       "target within 400 days): mean of dT = ln(T / T0) over the company's items known in the "
       "last 42 sessions, latest per broker; no position without one; gated z")  # fmt: skip
_reg32("w10", "As main over the last 10 sessions (short hold)", w=10)
_reg32("w21", "As main over the last 21 sessions", w=21)
_reg32("w63", "As main over the last 63 sessions", w=63)
_reg32("own", "As main minus the stock's own 42-session log return through t-1 (the old "
       "idea's form: the revision beyond the price move)", own=True)  # fmt: skip
_reg32("own_w21", "As own over 21 sessions (the old dx_pt_rev_mom window)", w=21, own=True)
_reg32("vol", "As main with each dT divided by sigma[k] * sqrt(sessions since the broker's "
       "previous target; 63 if unknown, clipped 5 .. 400)", val="vol")  # fmt: skip
_reg32("sign", "As main with the sign of dT (direction only; unchanged = 0)", val="sign")
_reg32("sum", "As main with the sum of dT over the live brokers (not the mean)", agg="sum")
_reg32("d03", "As main on revisions with |dT| >= 0.03 only", ftag="d03")
_reg32("rc", "As main on route (c) revisions only (old target = the broker's previous target, "
       "not the headline)", ftag="rc")  # fmt: skip
_reg32("cons", "Consensus version: ln(TPmean[t] / TPmean[t-63]) over the brokers live in the "
       "target book (age <= 126 sessions) at both dates", cons=63)  # fmt: skip
_reg32("small", "As main, ranks 1,001-2,000 only (market cap at t-1)", size="small")
_reg32("large", "As main, ranks 1-1,000 only", size="large")
_reg32("muted", "As main on revisions the tape has not confirmed by 15:30 of their known "
       "session k (sign(dT) * z1530[k] < 0.66, AN1's cut)", ftag="mu")  # fmt: skip
_reg32("ctrl_conf", "Contrast: as main on revisions already confirmed by 15:30 of k (sign(dT) "
       "* z1530[k] >= 0.66)", ftag="cf")  # fmt: skip
_reg32("ctrl_mom", "Control: the stock's own 42-session log return through t-1 on the main's "
       "names (is the book price momentum?)", ctrl_mom=True)  # fmt: skip

# Added after batches 1-2 (ex): the main correlates 0.62 with the own-return control on its
# names, and the P&L left after that control is 0.75; minus the own return scores 0.76-0.77.
# The revision orthogonal to the own move (per-session fit on the live names, no fixed slope
# of 1), the own-return plateau over w, and the control for the 21-session form.


def _an32_xown(c: Ctx, w: int = 42, ow: int | None = None) -> np.ndarray:
    """The main's rev_w with the stock's own ``ow``-session (default ``w``) log return through
    t-1 regressed out: per session, an OLS of rev on [1, own] over the live universe names (at
    least 20), the residual kept; NaN without a live item."""
    sc = _an32(c, w=w).astype(np.float64)
    o = _an32_own(c, ow or w).astype(np.float64)
    out = np.full(sc.shape, np.nan, dtype=np.float32)
    m = np.isfinite(sc) & c.univ & np.isfinite(o)
    for t in np.flatnonzero(m.sum(axis=1) >= MIN_LIVE):
        j = m[t]
        x = o[t, j] - o[t, j].mean()
        y = sc[t, j] - sc[t, j].mean()
        den = x @ x
        b = (x @ y) / den if den > 0 else 0.0
        out[t, j] = (y - b * x).astype(np.float32)
    return out


def _reg32x(suffix: str, desc: str, **kw):
    def f(p, c):
        return _an32_xown(c, **kw)

    alpha(B32 + f"__{suffix}", FAMILY, D32, desc, horizon=H32, transform="z", gated=True)(f)


_reg32x("xown", "As main with the stock's own 42-session log return through t-1 regressed out "
        "per session over the live names (the revision orthogonal to the price move)")  # fmt: skip
_reg32x("xown_w21", "As xown over 21 sessions (window and own return)", w=21)
_reg32("own_w10", "As own over 10 sessions", w=10, own=True)
_reg32("own_w63", "As own over 63 sessions", w=63, own=True)
_reg32("ctrl_mom_w21", "Control: the stock's own 21-session log return through t-1 on the "
       "w21 names (the price part of own_w21)", w=21, ctrl_mom=True)  # fmt: skip


# =========================================================================== AN33
# AN33 ``pt_rev_net_of_price``: most target changes only follow the price; the news is the
# change beyond what the price move since the broker's previous target explains. Report:
# docs/alpha_research/reports/analyst_actions/AN33.md.
#
# Events: AN32's item rows (``_an32_rows``: base-chain dT, 0 where |dT| < 0.01, latest-per-broker
# groups) of route (c) (T0 = the same broker's previous valid target, known at row k0), with
# gapP = ln(P[k-1] / P[k0-1]) from ``_targets`` (split-adjusted closes P = close x cum; the
# close before the new item's known session against the close before the old target's known
# session: prices through k-1, so usable at row k). e = dT - gapP (clipped to +-0.7) is the
# change in the broker's stated log upside. Score: the mean of e over the company's live items
# (k in t-w+1 .. t, the latest per broker, as AN32), w = 42; NaN where there is none (gated);
# sessions with fewer than 20 live universe names NaN; transform "z".

D33 = "AN33"
H33 = "1-3 months"
B33 = "r2_an33_pt_rev_net_of_price"
_AN33_FIT = 504  # sessions of items in the monthly pooled fit of dT on gapP
_AN33_MINFIT = 200  # items needed for a fit


def _an33_rows(c: Ctx):
    """AN32 item rows (polars, cached) with ``gap`` (gapP clipped to +-0.7), ``e`` (dT - gapP,
    clipped to +-0.7), ``ma`` (route (a) item whose headline old target is within 2% of the same
    broker's previous valid target, so that gapP dates it) and ``eb`` (dT minus the fitted
    a + b * gap of the pooled OLS of dT on gap over the route (c) items with k in the 504
    sessions to the last month end before k; NaN before the first fit). ``nxt`` (the next item
    of the broker group) is AN32's, computed before any filter."""
    import polars as pl

    key = "r2an33_rows"
    if key in c._cache:
        return c._cache[key]
    r = _an32_rows(c)
    v = (
        _targets(c)
        .filter(pl.col("valid") & (pl.col("broker") != ""))
        .sort("cc", "broker", "k")
        .with_columns(pl.col("T").shift(1).over("cc", "broker").alias("Tp"))
        .select("cc", "broker", "k", "Tp")
    )
    r = r.join(v, on=["cc", "broker", "k"], how="left")
    g = r["gapP"].to_numpy().astype(np.float64)
    d = r["dT"].to_numpy().astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        e = np.clip(d - g, -0.7, 0.7)
        tp = r["Tp"].fill_null(np.nan).to_numpy()
        ma = (r["route"].to_numpy() == 1) & (
            np.abs(np.log(r["T0"].to_numpy() / tp)) <= np.log(1.02)
        )
    gc_ = np.clip(g, -0.7, 0.7)
    # monthly pooled fit on the route (c) items known by each month end
    k = r["k"].to_numpy()
    mon = c.p.dates.astype("datetime64[M]").astype(np.int64)
    me = np.flatnonzero(np.r_[mon[1:] != mon[:-1], True])  # month-end rows
    rc = (r["route"].to_numpy() == 3) & np.isfinite(g)
    eb = np.full(len(k), np.nan)
    for i, m in enumerate(me):
        f = rc & (k <= m) & (k > m - _AN33_FIT)
        if f.sum() < _AN33_MINFIT:
            continue
        b, a = np.polyfit(gc_[f], d[f], 1)
        nxt = me[i + 1] if i + 1 < len(me) else 10**9
        j = (k > m) & (k <= nxt)
        eb[j] = d[j] - a - b * gc_[j]
    r = r.with_columns(
        pl.Series("gap", gc_),
        pl.Series("e", e),
        pl.Series("ma", ma),
        pl.Series("eb", np.clip(eb, -0.7, 0.7)),
    ).drop("Tp")
    c._cache[key] = r
    return r


def _an33_val(r, val: str) -> np.ndarray:
    """Item value: "e" (dT - gapP), "dT" (raw revision), "gap" (gapP, the price part), "eb"
    (residual of the monthly pooled fit of dT on gapP) or "evol" (e / (sigma[k] * sqrt(n0)),
    n0 = sessions since the broker's previous target, clipped 5 .. 400)."""
    if val in ("e", "dT", "gap", "eb"):
        return r[val].to_numpy().astype(np.float64)
    if val == "evol":
        n0 = np.clip(np.nan_to_num(r["n0"].to_numpy(), nan=_AN32_N0), 5, 400)
        with np.errstate(invalid="ignore", divide="ignore"):
            return r["e"].to_numpy() / (r["sig"].to_numpy() * np.sqrt(n0))
    raise ValueError(val)


def _an33_filt(tag: str):
    """Item filter (always gapP finite): "" route (c); "chg" route (c) with a changed target
    (dT != 0); "rac" route (c) plus route (a) items dated by a matching previous target."""
    import polars as pl

    base = pl.col("gapP").is_finite()
    rc = pl.col("route") == 3
    return {
        "": base & rc,
        "chg": base & rc & (pl.col("dT") != 0),
        "rac": base & (rc | pl.col("ma")),
    }[tag]


def _an33_win(c: Ctx, w: int, val: str = "e", ftag: str = "") -> tuple[np.ndarray, np.ndarray]:
    """Seedable (T, N) arrays ``r2an33_s{w}_{val}_{ftag}`` (sum of the item values) and
    ``r2an33_n{w}_{val}_{ftag}`` (number of items) over the company's live items at row t (as
    ``_an32_win``: live on rows k .. min(k + w, next item of the broker group) - 1). Items with a
    non-finite value are dropped after the latest-per-broker rule."""
    import polars as pl

    T = c.p.T

    def live(vals: bool):
        r = _an33_rows(c).filter(_an33_filt(ftag))
        v = _an33_val(r, val)
        ok = np.isfinite(v)
        r, v = r.filter(pl.Series(ok)), v[ok]
        if not vals:
            v = np.ones(r.height)
        k = r["k"].to_numpy()
        end = np.minimum(k + w, r["nxt"].to_numpy())
        d = _spread(c, r, v, dtype=np.float64)
        ok = end < T
        d -= _spread(c, r.filter(pl.Series(ok)).with_columns(pl.Series("k", end[ok])), v[ok],
                     np.float64, at=k[ok])  # fmt: skip
        out = np.cumsum(d, axis=0)
        out[np.abs(out) < 1e-9] = 0.0
        return out.astype(np.float32)

    s = c.get(f"r2an33_s{w}_{val}_{ftag}", lambda: live(True))
    n = c.get(f"r2an33_n{w}_{val}_{ftag}", lambda: live(False))
    return s, n


def _an33_resid(c: Ctx, sc: np.ndarray, o: np.ndarray) -> np.ndarray:
    """Per session, the residual of an OLS of ``sc`` on [1, o] over the live universe names (at
    least 20); NaN elsewhere."""
    out = np.full(sc.shape, np.nan, dtype=np.float32)
    m = np.isfinite(sc) & c.univ & np.isfinite(o)
    for t in np.flatnonzero(m.sum(axis=1) >= MIN_LIVE):
        j = m[t]
        x = o[t, j].astype(np.float64)
        y = sc[t, j].astype(np.float64)
        x, y = x - x.mean(), y - y.mean()
        den = x @ x
        b = (x @ y) / den if den > 0 else 0.0
        out[t, j] = (y - b * x).astype(np.float32)
    return out


def _an33(
    c: Ctx,
    *,
    w: int = 42,
    val: str = "e",
    ftag: str = "",
    xown: bool = False,
    ctrl_mom: bool = False,
    size: str | None = None,
) -> np.ndarray:
    """AN33 score at row t: the mean of ``val`` over the company's live items (``_an33_win``);
    ``xown``: the stock's own w-session log return through t-1 regressed out per session;
    ``ctrl_mom``: control, the own w-session return on the same names; ``size`` "small" /
    "large": ranks 1,001-2,000 / 1-1,000 at t. NaN without a live item; fewer than 20 live
    names -> NaN."""
    s, n = _an33_win(c, w, val, ftag)
    with np.errstate(invalid="ignore", divide="ignore"):
        sc = np.where(n > 0, s / n, np.nan).astype(np.float32)
    if ctrl_mom:
        sc = np.where(np.isfinite(sc), _an32_own(c, w), np.nan).astype(np.float32)
    if size is not None:
        sm = _small(c)
        sc = np.where(sm if size == "small" else (~sm & c.univ), sc, np.float32(np.nan))
    sc = _min_live(c, sc)
    if xown:
        sc = _min_live(c, _an33_resid(c, sc, _an32_own(c, w)))
    return sc


def _reg33(suffix: str, desc: str, *, transform: str = "z", gated: bool = True, **kw):
    name = B33 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an33(c, **kw)

    alpha(name, FAMILY, D33, desc, horizon=H33, transform=transform, gated=gated)(f)


_reg33(
    "",
    "Target change beyond the price move (Benzinga analyst items, route (c): old target = the "
    "same broker's previous valid target within 400 days): e = ln(T / T0) - ln(P[k-1] / "
    "P[k0-1]), the change in the broker's stated upside; mean of e over the company's items "
    "known in the last 42 sessions, latest per broker; no position without one; gated z",
)
_reg33("w10", "As main over the last 10 sessions (short hold)", w=10)
_reg33("w21", "As main over the last 21 sessions", w=21)
_reg33("w63", "As main over the last 63 sessions", w=63)
_reg33(
    "slope",
    "As main with e = the residual of dT on gapP from a pooled OLS refitted each month end on "
    "the items of the trailing 504 sessions (estimated, not unit, pass-through of the price)",
    val="eb",
)
_reg33(
    "vol",
    "As main with e divided by sigma[k] * sqrt(sessions since the broker's previous target)",
    val="evol",
)
_reg33(
    "chg",
    "As main on changed targets only (dT != 0): an unchanged target makes e = -gapP, a pure "
    "price-reversal bet",
    ftag="chg",
)
_reg33(
    "rac",
    "As main plus route (a) items whose headline old target matches the broker's previous "
    "target (within 2%), so that gapP dates it (more 2012 items)",
    ftag="rac",
)
_reg33(
    "xown",
    "As main with the stock's own 42-session log return through t-1 regressed out per session",
    xown=True,
)
_reg33("large", "As main, ranks 1-1,000 only (market cap at t-1)", size="large")
_reg33("small", "As main, ranks 1,001-2,000 only", size="small")
_reg33(
    "ctrl_dT",
    "Control (doubt test): the raw revision dT on the main's items (route (c) with gapP), no "
    "price adjustment",
    val="dT",
)
_reg33(
    "ctrl_gap",
    "Control: gapP alone on the main's items (the price move since the broker's previous "
    "target: the stale part of the revision)",
    val="gap",
)
_reg33(
    "ctrl_mom",
    "Control: the stock's own 42-session log return through t-1 on the main's names",
    ctrl_mom=True,
)

# Added after batches 1-2 (ex): dividing e by sigma[k] * sqrt(n0) (``__vol``, 1.04) and the
# 21-session window (``__w21``, 1.04) were the two levers that lifted the main (0.83); the
# plateau of the scaled form over the window.
_reg33("vol_w10", "As vol over the last 10 sessions", w=10, val="evol")
_reg33("vol_w21", "As vol over the last 21 sessions", w=21, val="evol")
_reg33("vol_w63", "As vol over the last 63 sessions", w=63, val="evol")


# =========================================================================== AN34
# AN34 ``pt_against_price``: a target raised after the stock has fallen, or cut after it has risen,
# cannot be price-chasing; it is the analyst's cleanest statement. Report:
# docs/alpha_research/reports/analyst_actions/AN34.md.
#
# Events (base): AN33's item rows (route (c): T0 = the same broker's previous valid target, known
# at row k0; gapP = ln(P[k-1] / P[k0-1]), prices through k-1) with |dT| >= 0.03, |gapP| >= 0.05 and
# sign(dT) != sign(gapP): +1 leg "raise after a fall", -1 leg "cut after a rise". Item value
# x = sign(dT) * (1 + min(|gapP|, 0.5) / 0.25), summed per company and known session k (G4),
# placed with DECAY(x, k, 42) from row k (traded at the close of k); overlaps summed; NaN where
# nothing is live; sessions with fewer than 20 live universe names NaN. Gated, transform "z".
# The no-old-target version reads every IT row with a parsed target direction pt_dir and the
# tagged column's own 63-session log return through k-1 (closes k-64 .. k-1).

D34 = "AN34"
H34 = "1-3 months"
B34 = "r2_an34_pt_against_price"
_AN34_DT = 0.03  # minimum |dT| of an event
_AN34_GAP = 0.05  # minimum |gapP| of an event (base)
_AN34_MOVE = 0.10  # minimum |own 63-session return| (no-old-target version)


def _an34_mag(m: np.ndarray) -> np.ndarray:
    """The catalogue's weight 1 + min(|move|, 0.5) / 0.25 (1 to 3)."""
    return 1.0 + np.minimum(np.abs(m), 0.5) / 0.25


def _an34_x(c: Ctx, mode: str = "ag", ftag: str = "", g: float = _AN34_GAP) -> np.ndarray:
    """(T, N) seedable ``ctx.get`` array ``r2an34_x_{mode}_{ftag}_{g}``: the sum of the item
    values x at row k (known by 15:30 of k) on every column of the company. Items: AN33's rows
    with ``_an33_filt(ftag)`` ("" route (c); "rac" plus dated route (a) items), |dT| >= 0.03 and
    |gapP| >= ``g``. ``mode``: "ag" against the price (sign(dT) != sign(gapP)), x = sign(dT) *
    (1 + min(|gapP|, 0.5) / 0.25); "ags" the same events, x = sign(dT); "wi" control, with the
    price (sign(dT) = sign(gapP)), x as "ag"; "rev" control, every such item, x = -sign(gapP) *
    (1 + min(|gapP|, 0.5) / 0.25) (the reversal of the move, target direction ignored); "np" the
    no-old-target version on every IT row with pt_dir != 0: x = pt_dir * (1 + min(|o|, 0.5) /
    0.25) where pt_dir * o < 0 and |o| >= 0.10, o = the tagged column's own 63-session log
    return through k-1; "npw" its with-the-price contrast (pt_dir * o > 0, |o| >= 0.10)."""
    import polars as pl

    def f():
        if mode in ("np", "npw"):
            it = _it(c).filter(pl.col("pt_dir") != 0)
            o = _an32_own(c, 63)[it["k"].to_numpy(), it["col"].to_numpy()].astype(np.float64)
            d = it["pt_dir"].to_numpy().astype(np.float64)
            ok = (np.abs(o) >= _AN34_MOVE) & ((d * o < 0) if mode == "np" else (d * o > 0))
            return _spread(c, it.filter(pl.Series(ok)), (d * _an34_mag(o))[ok])
        r = _an33_rows(c).filter(_an33_filt(ftag))
        d = r["dT"].to_numpy().astype(np.float64)
        gp = r["gapP"].to_numpy().astype(np.float64)
        big = (np.abs(d) >= _AN34_DT) & (np.abs(gp) >= g)
        same = np.sign(d) == np.sign(gp)
        if mode in ("ag", "ags"):
            ok = big & ~same
        elif mode == "wi":
            ok = big & same
        elif mode == "rev":
            ok = big
        else:
            raise ValueError(mode)
        if mode == "ags":
            v = np.sign(d)
        elif mode == "rev":
            v = -np.sign(gp) * _an34_mag(gp)
        else:
            v = np.sign(d) * _an34_mag(gp)
        return _spread(c, r.filter(pl.Series(ok)), v[ok])

    return c.get(f"r2an34_x_{mode}_{ftag}_{g:g}", f)


def _an34(
    c: Ctx,
    *,
    mode: str = "ag",
    ftag: str = "",
    g: float = _AN34_GAP,
    H: int = 42,
    shape: str = "decay",
    leg: str | None = None,
    size: str | None = None,
    ungated: bool = False,
    ctrl_rev63: bool = False,
) -> np.ndarray:
    """AN34 score: x = ``_an34_x(mode, ftag, g)`` placed with DECAY / HOLD over ``H`` from row k;
    ``leg`` "up" / "dn": one side only; ``size`` "small" / "large": ranks 1,001-2,000 / 1-1,000
    at row t; ``ctrl_rev63``: control, minus the stock's own 63-session log return through t-1
    on the names live in the book (is it 3-month reversal?). Fewer than 20 live universe names
    -> NaN. ``leg`` or ``ungated``: every other universe name of a live session at 0 (register
    ungated: the event names against the rest of the universe)."""
    x = _an34_x(c, mode, ftag, g)
    if leg == "up":
        x = np.where(x > 0, x, 0).astype(np.float32)
    elif leg == "dn":
        x = np.where(x < 0, x, 0).astype(np.float32)
    s = _place(x, H, shape)
    if ctrl_rev63:
        s = np.where(np.isfinite(s), -_an32_own(c, 63), np.nan).astype(np.float32)
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if leg is not None or ungated:
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _reg34(
    suffix: str,
    desc: str,
    *,
    transform: str = "z",
    gated: bool = True,
    neutral: str | None = None,
    **kw,
):
    name = B34 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an34(c, **kw)

    reg = alpha(name, FAMILY, D34, desc, neutral, H34, transform=transform, gated=gated)
    reg(f)


_reg34(
    "",
    "Target moved against the price (Benzinga analyst items, route (c): old target = the same "
    "broker's previous valid target within 400 days): |dT| >= 0.03, |gapP| >= 0.05 and sign(dT) "
    "!= sign(gapP), gapP = ln(P[k-1] / P[k0-1]) the move since that target; x = sign(dT) * (1 + "
    "min(|gapP|, 0.5) / 0.25), DECAY(x, k, 42) from row k; overlaps summed; gated z",
)
_reg34("h10", "As main, DECAY over 10 sessions (short hold)", H=10)
_reg34("h21", "As main, DECAY over 21 sessions", H=21)
_reg34("h63", "As main, DECAY over 63 sessions", H=63)
_reg34("sign", "As main with x = sign(dT) (no weight on the size of the price move)", mode="ags")
_reg34(
    "rac",
    "As main plus route (a) items whose headline old target matches the broker's previous "
    "target (within 2%), so that gapP dates it (more 2012 items)",
    ftag="rac",
)
_reg34("g10", "As main with |gapP| >= 0.10 (a larger move against the target)", g=0.10)
_reg34(
    "up",
    "Raise-after-fall leg only (dT > 0 after gapP < 0) against every other universe name at 0 "
    "(ungated z), DECAY 42",
    leg="up",
    gated=False,
)
_reg34(
    "dn",
    "Cut-after-rise leg only (dT < 0 after gapP > 0) against every other universe name at 0 "
    "(ungated z), DECAY 42",
    leg="dn",
    gated=False,
)
_reg34(
    "ug",
    "As main, ungated: both legs against every other universe name at 0 (a thin event book "
    "keeps its weights under industry neutralisation)",
    ungated=True,
    gated=False,
)
_reg34(
    "mkt",
    "As main, neutralised to market + style instead of industry + style (a thin event book "
    "loses names alone in their industry)",
    neutral="market+style",
)
_reg34(
    "nopt",
    "No-old-target version (every item with a parsed target direction pt_dir): pt_dir * own63 < "
    "0 with |own63| >= 0.10, own63 = the stock's own 63-session log return through k-1; x = "
    "pt_dir * (1 + min(|own63|, 0.5) / 0.25), DECAY(x, k, 42); gated z",
    mode="np",
)
_reg34(
    "nopt_up",
    "No-old-target raise-after-fall leg (pt_dir > 0, own63 <= -0.10) against every other "
    "universe name at 0 (ungated z), DECAY 42",
    mode="np",
    leg="up",
    gated=False,
)
_reg34(
    "nopt_dn",
    "No-old-target cut-after-rise leg (pt_dir < 0, own63 >= 0.10) against every other universe "
    "name at 0 (ungated z), DECAY 42",
    mode="np",
    leg="dn",
    gated=False,
)
_reg34("large", "As main, ranks 1-1,000 only (market cap at t-1)", size="large")
_reg34("small", "As main, ranks 1,001-2,000 only", size="small")
_reg34(
    "ctrl_with",
    "Contrast (doubt test): targets moved with the price (sign(dT) = sign(gapP), same "
    "thresholds), x = sign(dT) * (1 + min(|gapP|, 0.5) / 0.25), DECAY 42",
    mode="wi",
)
_reg34(
    "ctrl_rev",
    "Control: every revision with |dT| >= 0.03 and |gapP| >= 0.05, x = -sign(gapP) * (1 + "
    "min(|gapP|, 0.5) / 0.25) (reversal of the move since the old target, target direction "
    "ignored), DECAY 42",
    mode="rev",
)
_reg34(
    "ctrl_rev63",
    "Control: minus the stock's own 63-session log return through t-1 on the main's names (is "
    "the book 3-month reversal?)",
    ctrl_rev63=True,
)
_reg34(
    "ctrl_nopt_with",
    "Contrast: the no-old-target version with the price (pt_dir * own63 > 0, |own63| >= 0.10), "
    "x = pt_dir * (1 + min(|own63|, 0.5) / 0.25), DECAY 42",
    mode="npw",
)

# Added after batches 1-2 (ex): the gated book is thin (median 30-50 event names a day), and the
# industry neutralisation among its names zeroes every name alone in its industry (27% of the
# event names; the traded weights correlate 0.71 with the score). Market + style (``__mkt``,
# 0.87) and the ungated book against the rest of the universe (``__ug``, 0.76, still industry
# neutral) keep the events. Plateau of both over the hold, the weight, size, the no-old-target
# version, and the 3-month-reversal control on the same names under the same neutralisation.
_MS = "market+style"
_reg34("mkt_h10", "As mkt, DECAY over 10 sessions", H=10, neutral=_MS)
_reg34("mkt_h21", "As mkt, DECAY over 21 sessions", H=21, neutral=_MS)
_reg34("mkt_h63", "As mkt, DECAY over 63 sessions", H=63, neutral=_MS)
_reg34("mkt_sign", "As mkt with x = sign(dT)", mode="ags", neutral=_MS)
_reg34("mkt_rac", "As mkt plus the dated route (a) items (rac)", ftag="rac", neutral=_MS)
_reg34("mkt_large", "As mkt, ranks 1-1,000 only (market cap at t-1)", size="large", neutral=_MS)
_reg34("mkt_small", "As mkt, ranks 1,001-2,000 only", size="small", neutral=_MS)
_reg34("ug_h21", "As ug, DECAY over 21 sessions", H=21, ungated=True, gated=False)
_reg34("ug_h63", "As ug, DECAY over 63 sessions", H=63, ungated=True, gated=False)
_reg34("nopt_mkt", "As nopt (no old target), market + style neutralisation", mode="np", neutral=_MS)
_reg34(
    "nopt_ug",
    "As nopt (no old target), ungated: both legs against every other universe name at 0",
    mode="np",
    ungated=True,
    gated=False,
)
_reg34(
    "ctrl_rev63_mkt",
    "Control: minus the own 63-session log return through t-1 on the mkt book's names, market + "
    "style",
    ctrl_rev63=True,
    neutral=_MS,
)
_reg34(
    "ctrl_rev63_ug",
    "Control: minus the own 63-session log return through t-1 on the ug book's names, every "
    "other universe name at 0 (ungated)",
    ctrl_rev63=True,
    ungated=True,
    gated=False,
)
_reg34(
    "ctrl_with_mkt",
    "Contrast: as ctrl_with (targets moved with the price), market + style",
    mode="wi",
    neutral=_MS,
)
_reg34(
    "ctrl_rev_mkt",
    "Control: as ctrl_rev (reversal of the move since the old target on every big revision), "
    "market + style",
    mode="rev",
    neutral=_MS,
)

# Added after batches 3-6 (ex): the raise-after-fall leg is the one the event study supports
# (drift to k+63, both eras); its plateau over the hold.
_reg34("up_h21", "As up (raise-after-fall leg, ungated z), DECAY 21", leg="up", H=21, gated=False)
_reg34("up_h63", "As up (raise-after-fall leg, ungated z), DECAY 63", leg="up", H=63, gated=False)


# =========================================================================== AN35
# AN35 ``pt_breadth``: how many brokers raise their target against how many cut it, over the
# last w sessions. Direction only (``pt_dir``), so no old target and no parsed dollar amount is
# needed. Report: docs/alpha_research/reports/analyst_actions/AN35.md.
#
# Items: every IT row (G1). A named broker (broker != "") counts with its latest item on the
# company with k in t-w+1 .. t (a later item of the same broker replaces the earlier one, whatever
# its direction); the anonymous rows of a company-session (broker "") count as one anonymous
# broker for that session, with direction sign(sum of pt_dir) (G1: at most one per
# company-session). R = live brokers whose item has direction +1, C = -1, N = live brokers.
# Score: breadth = (R - C) / (R + C + 2) on the names with a live item (N > 0; 0 when none of
# them has a direction), NaN elsewhere (gated); sessions with fewer than 20 live universe names
# NaN; transform "z". An item enters at row k (known by 15:30 of k, traded at the close of k).

D35 = "AN35"
H35 = "1-3 months"
B35 = "r2_an35_pt_breadth"
_AN35_EWL = 126  # sessions: cut-off of the exponentially weighted (EW) version's kernel


def _an35_rows(c: Ctx):
    """IT rows for breadth (polars, cached): named-broker rows as they are, plus one row per
    company-session for its anonymous rows; columns ``cc``, ``k``, ``col``, ``named``, the
    direction sources ``pt`` (pt_dir), ``e`` (G1 signed item: the rating change, else pt_dir) and
    ``xd`` (pt_dir, else the sign of the base-chain target change dT when |dT| >= 0.01), the
    broker group ``gb`` (company x broker; each anonymous company-session its own group) and
    ``nxt`` (the next row k of the group, 10**9 if none)."""
    import polars as pl

    key = "r2an35_rows"
    if key in c._cache:
        return c._cache[key]
    it = _it(c).select("id", "cc", "broker", "k", "col", "pt_dir", "e")
    tg = _targets(c).select("id", "dT")
    it = it.join(tg, on="id", how="left").with_columns(pl.col("dT").fill_null(np.nan))
    d = pl.col("dT")
    xd = (
        pl.when(pl.col("pt_dir") != 0).then(pl.col("pt_dir").cast(pl.Float64))
        .when(d.is_finite() & (d.abs() >= 0.01)).then(d.sign())
        .otherwise(0.0)
    )  # fmt: skip
    it = it.with_columns(
        pl.col("pt_dir").cast(pl.Float64).alias("pt"), pl.col("e").cast(pl.Float64), xd.alias("xd")
    ).select("cc", "broker", "k", "col", "pt", "e", "xd")
    nm = it.filter(pl.col("broker") != "").with_columns(pl.lit(True).alias("named"))
    an = (
        it.filter(pl.col("broker") == "")
        .group_by("cc", "k")
        .agg(pl.col("col").min(), pl.col("pt").sum().sign(), pl.col("e").sum().sign(),
             pl.col("xd").sum().sign(), pl.col("broker").first())
        .with_columns(pl.lit(False).alias("named"))
        .select(nm.columns)
    )  # fmt: skip
    r = pl.concat([nm, an], how="vertical_relaxed").sort("cc", "broker", "k", "col")
    gb = r.select(pl.struct("cc", "broker").rank("dense").cast(pl.Int64)).to_series().to_numpy()
    anon = ~r["named"].to_numpy()
    gb = np.where(anon, -1 - np.arange(r.height), gb).astype(np.int64)
    r = r.with_columns(pl.Series("gb", gb))
    r = r.with_columns(pl.col("k").shift(-1).over("gb").fill_null(10**9).alias("nxt"))
    c._cache[key] = r
    return r


def _an35_win(
    c: Ctx, w: int, src: str = "pt", ftag: str = "", hl: int | None = None
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Seedable (T, N) arrays ``r2an35_{R,C,N}{w}_{src}_{ftag}`` (``hl``: ``..e{hl}_..``): the
    number of live brokers whose latest item has direction ``src`` = +1 (R), -1 (C), and of all
    live brokers (N). An item with known row k is live on rows k .. min(k + w, the group's next
    item) - 1. ``hl``: exponentially weighted counts instead, weight 2^(-(t - k) / hl), live up
    to ``_AN35_EWL`` sessions (w is ignored). ``ftag`` "named": named brokers only."""
    import polars as pl

    T = c.p.T
    L = _AN35_EWL if hl else w

    def live(which: str):
        r = _an35_rows(c)
        if ftag == "named":
            r = r.filter(pl.col("named"))
        if which in ("R", "C"):
            r = r.filter(pl.col(src) == (1.0 if which == "R" else -1.0))
        k = r["k"].to_numpy()
        end = np.minimum(k + L, r["nxt"].to_numpy())
        v = np.exp2(k / hl) if hl else np.ones(r.height)
        d = _spread(c, r, v, dtype=np.float64)
        ok = end < T
        d -= _spread(c, r.filter(pl.Series(ok)).with_columns(pl.Series("k", end[ok])), v[ok],
                     dtype=np.float64, at=k[ok])  # fmt: skip
        out = np.cumsum(d, axis=0)
        del d
        if hl:
            out *= np.exp2(-np.arange(T, dtype=np.float64) / hl)[:, None]
        out[np.abs(out) < 1e-9] = 0.0
        return out.astype(np.float32)

    tag = f"e{hl}" if hl else f"{w}"
    R = c.get(f"r2an35_R{tag}_{src}_{ftag}", lambda: live("R"))
    C = c.get(f"r2an35_C{tag}_{src}_{ftag}", lambda: live("C"))
    N = c.get(f"r2an35_N{tag}__{ftag}", lambda: live("N"))
    return R, C, N


def _an35(
    c: Ctx,
    *,
    w: int = 42,
    src: str = "pt",
    ftag: str = "",
    hl: int | None = None,
    den: str = "rc",
    gate: str = "any",
    xown: bool = False,
    ctrl_mom: bool = False,
    size: str | None = None,
    ungated: bool = False,
) -> np.ndarray:
    """AN35 score at row t from ``_an35_win``: ``den`` "rc" (R - C) / (R + C + 2) (catalogue),
    "nb" (R - C) / (NB + 2) (NB: distinct named brokers over the last 252 sessions, G5), "frac"
    (R - C) / (R + C) (0 when R + C = 0), "net" R - C; ``gate`` "any": names with a live item,
    "dir": names with a live directional item (R + C > 0); ``ctrl_mom``: control, the own
    w-session log return through t-1 on the same names; ``size`` "small" / "large": ranks
    1,001-2,000 / 1-1,000 at t; ``xown``: the own w-session (42 for the EW version) log return
    through t-1 regressed out per session over the live names; ``ungated``: every other universe
    name of a live session at 0. Fewer than 20 live universe names -> NaN."""
    R, C, N = _an35_win(c, w, src, ftag, hl)
    R = R.astype(np.float64)
    C = C.astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        if den == "rc":
            sc = (R - C) / (R + C + 2)
        elif den == "nb":
            sc = (R - C) / (_nb(c).astype(np.float64) + 2)
        elif den == "frac":
            sc = np.where(R + C > 0, (R - C) / (R + C), 0.0)
        elif den == "net":
            sc = R - C
        else:
            raise ValueError(den)
    has = N > 0 if gate == "any" else (R + C) > 0
    sc = np.where(has, sc, np.nan).astype(np.float32)
    del R, C
    ow = 42 if hl else w
    if ctrl_mom:
        sc = np.where(np.isfinite(sc), _an32_own(c, ow), np.nan).astype(np.float32)
    if size is not None:
        sm = _small(c)
        sc = np.where(sm if size == "small" else (~sm & c.univ), sc, np.float32(np.nan))
    sc = _min_live(c, sc)
    if xown:
        sc = _min_live(c, _an33_resid(c, sc, _an32_own(c, ow)))
    if ungated:
        day = np.isfinite(sc).any(axis=1)[:, None]
        sc = np.where(np.isfinite(sc), sc, np.where(day & c.univ, np.float32(0), np.nan))
    return sc.astype(np.float32)


def _reg35(
    suffix: str,
    desc: str,
    *,
    transform: str = "z",
    gated: bool = True,
    neutral: str | None = None,
    **kw,
):
    name = B35 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an35(c, **kw)

    reg = alpha(name, FAMILY, D35, desc, neutral, H35, transform=transform, gated=gated)
    reg(f)


_reg35(
    "",
    "Target-direction breadth (Benzinga analyst items, every row; anonymous rows count as one "
    "broker per company-session): over the last 42 sessions, R = brokers whose latest item "
    "raised the target (pt_dir +1), C = those whose latest item cut it; (R - C) / (R + C + 2) "
    "on the names with a live item; no position without one; gated z",
)
_reg35("w10", "As main over the last 10 sessions (short hold)", w=10)
_reg35("w21", "As main over the last 21 sessions", w=21)
_reg35("w63", "As main over the last 63 sessions", w=63)
_reg35("w126", "As main over the last 126 sessions", w=126)
_reg35("nb", "As main with the denominator NB + 2 (NB: distinct named brokers with any item on "
       "the company over the last 252 sessions)", den="nb")  # fmt: skip
_reg35("ew", "As main with exponentially weighted counts (half-life 21 sessions, each broker's "
       "latest item, kernel cut at 126 sessions)", hl=21)  # fmt: skip
_reg35("frac", "As main with (R - C) / (R + C), no +2 shrinkage (0 when no live item has a "
       "direction)", den="frac")  # fmt: skip
_reg35("dir", "As main on the names with a live directional item only (R + C > 0)", gate="dir")
_reg35("rank", "As main with the rank transform", transform="rank")
_reg35("named", "As main on named brokers only (anonymous rows dropped: the 2021-Q2 format "
       "change)", ftag="named")  # fmt: skip
_reg35("e", "As main with each item's signed direction e: the rating change (upgrade +1, "
       "downgrade -1), else pt_dir", src="e")  # fmt: skip
_reg35("xd", "As main with the direction pt_dir, else the sign of the base-chain target change "
       "(new target against the broker's previous one, |ln ratio| >= 0.01)", src="xd")  # fmt: skip
_reg35("large", "As main, ranks 1-1,000 only (market cap at t-1)", size="large")
_reg35("small", "As main, ranks 1,001-2,000 only", size="small")
_reg35("ug", "As main with every other universe name of a live session at 0 (ungated: 0 if "
       "none)", ungated=True, gated=False)  # fmt: skip
_reg35("mkt", "As main, market + style neutralisation", neutral="market+style")
_reg35("xown", "As main with the stock's own 42-session log return through t-1 regressed out "
       "per session over the live names (the doubt test: the chase removed)", xown=True)  # fmt: skip
_reg35("ctrl_mom", "Control: the stock's own 42-session log return through t-1 on the main's "
       "names (is breadth price momentum?)", ctrl_mom=True)  # fmt: skip

# Added after batches 1-4 (ex): regressing the stock's own 42-session return out of breadth per
# session (``__xown``, 0.84) lifts the main (0.51), and the directional-names gate (``__dir``,
# 0.71) beats the any-item gate: the own return on the same names loses at h0 (``__ctrl_mom``
# -0.51), and the names with a live item but no direction dilute the book. The plateau of the
# residualised form over the window, with the own-return window separated from the breadth
# window, both levers together, the rating-change source, size halves, and a coverage-intensity
# control (are the P&L's names direction or attention?).


def _an35_xo(c: Ctx, *, ow: int, **kw) -> np.ndarray:
    """``_an35`` with the stock's own ``ow``-session log return through t-1 regressed out per
    session over the live names (the breadth window and the own-return window set apart)."""
    sc = _an35(c, **kw)
    return _min_live(c, _an33_resid(c, sc, _an32_own(c, ow)))


def _an35_n(c: Ctx, w: int = 42) -> np.ndarray:
    """Control: the number of live brokers N (any direction) on the names with a live item."""
    _, _, N = _an35_win(c, w)
    return _min_live(c, np.where(N > 0, N, np.nan).astype(np.float32))


def _reg35f(suffix: str, desc: str, fn, *, transform: str = "z", neutral: str | None = None, **kw):
    def f(p, c):
        return fn(c, **kw)

    reg = alpha(B35 + f"__{suffix}", FAMILY, D35, desc, neutral, H35, transform=transform,
                gated=True)  # fmt: skip
    reg(f)


_reg35("xown_w21", "As xown over 21 sessions (breadth window and own return)", w=21, xown=True)
_reg35("xown_w63", "As xown over 63 sessions (breadth window and own return)", w=63, xown=True)
_reg35("xown_w126", "As xown over 126 sessions (breadth window and own return)", w=126,
       xown=True)  # fmt: skip
_reg35("dir_xown", "As xown on the names with a live directional item only (R + C > 0)",
       gate="dir", xown=True)  # fmt: skip
_reg35("e_xown", "As xown with each item's signed direction e (rating change, else pt_dir)",
       src="e", xown=True)  # fmt: skip
_reg35("xown_mkt", "As xown, market + style neutralisation", xown=True, neutral="market+style")
_reg35("xown_large", "As xown, ranks 1-1,000 only (market cap at t-1)", size="large", xown=True)
_reg35("xown_small", "As xown, ranks 1,001-2,000 only", size="small", xown=True)
_reg35f("xown_o21", "As main (42-session breadth) with the own 21-session log return through t-1 "
        "regressed out per session", _an35_xo, ow=21)  # fmt: skip
_reg35f("ctrl_n", "Control: the number of live brokers (any direction, latest item in the last "
        "42 sessions) on the main's names, rank transform (attention, not direction)", _an35_n,
        transform="rank")  # fmt: skip

# Added after the post-hoc batches (ex): the P&L of xown still correlates 0.62 with 12-1 month
# momentum (``mom_12_1``; the main 0.76). Breadth with both the own 42-session return and the
# 12-1 month return regressed out: what is left beyond price momentum at both horizons.


def _an35_xm(c: Ctx, **kw) -> np.ndarray:
    """``_an35`` with the own 42-session log return (t-42 .. t-1) and the 12-1 month log return
    (t-252 .. t-22) regressed out together per session (OLS with intercept over the live
    universe names, at least 20)."""
    sc = _an35(c, **kw)
    o42 = _an32_own(c, 42)
    m12 = c.get(
        "r2an35_mom12_1",
        lambda: np.nan_to_num(ops.delay(ops.ts_sum(c.lr, 231, 115), 22)),
    )
    out = np.full(sc.shape, np.nan, dtype=np.float32)
    m = np.isfinite(sc) & c.univ
    for t in np.flatnonzero(m.sum(axis=1) >= MIN_LIVE):
        j = m[t]
        X = np.column_stack([np.ones(j.sum()), o42[t, j], m12[t, j]]).astype(np.float64)
        y = sc[t, j].astype(np.float64)
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        out[t, j] = (y - X[:, 1:] @ b[1:] - b[0]).astype(np.float32)
    return _min_live(c, out)


_reg35f("xmom", "As main with the own 42-session return and the 12-1 month return (sessions "
        "t-252 .. t-22) regressed out together per session over the live names", _an35_xm)  # fmt: skip
_reg35f("e_xmom", "As xmom with each item's signed direction e (rating change, else pt_dir)",
        _an35_xm, src="e")  # fmt: skip


# =========================================================================== AN52
# AN52 ``pt_batch_relative``: brokers often refresh a whole sector at once. The common part of such
# a batch is the broker's sector view, which industry neutralisation removes anyway; who was
# raised more than its batch-mates is the analyst's stock selection. Report:
# docs/alpha_research/reports/analyst_actions/AN52.md.
#
# Events: AN32's item rows (G6 base-chain dT, 0 where |dT| < 0.01) with a named broker. A batch is
# one broker's items of one known session k on companies of one 2-digit SIC (``Ctx.sic`` of the
# tagged column at k), with at least 4 companies. x = (dT - batch mean) / max(batch sd, 0.02),
# clipped to +-3, placed with DECAY(x, k, 42) from row k (known by 15:30 of k, traded at the close
# of k) on every column of the company; overlaps summed; NaN where nothing is live; sessions with
# fewer than 20 live universe names NaN. Gated, transform "z", industry + style (the evaluator's
# industry is the same 2-digit SIC, so batch-mates are hedged against each other).

D52 = "AN52"
H52 = "1-3 months"
B52 = "r2_an52_pt_batch_relative"
_AN52_FLOOR = 0.02  # floor of the batch sd


def _an52_items(c: Ctx, src: str = "dT"):
    """Named-broker item rows for the batches (polars, cached per ``src``): ``cc``, ``col``,
    ``k``, ``broker``, ``s2`` (2-digit SIC of the tagged column at k; rows without one dropped)
    and the item value ``v``:

    - "dT": AN32's rows, v = base-chain dT (0 where |dT| < 0.01);
    - "e": AN33's route (c) rows with gapP, v = e = dT - gapP (clipped to +-0.7);
    - "gap": the same rows, v = gapP clipped to +-0.7 (control: the price part of dT);
    - "dir": every IT row with a target direction: v = pt_dir, else the sign of the base-chain dT
      (unchanged = 0); rows with neither dropped;
    - "init": initiations (action 2) with a valid target, v = U (upside at issue);
    - "U": every item with a valid target, v = U (no old target needed);
    - "Unoinit": the same without initiations (action 2)."""
    import polars as pl

    key = f"r2an52_items_{src}"
    if key in c._cache:
        return c._cache[key]
    nb = pl.col("broker") != ""
    if src == "dT":
        r = _an32_rows(c).filter(nb).with_columns(pl.col("dT").alias("v"))
    elif src in ("e", "gap"):
        r = _an33_rows(c).filter(nb & _an33_filt("")).with_columns(pl.col(src).alias("v"))
    elif src == "dir":
        d = _an32_rows(c).filter(nb).select("cc", "broker", "k", "dT")
        r = _it(c).filter(nb).join(d, on=["cc", "broker", "k"], how="left")
        r = r.with_columns(
            pl.when(pl.col("pt_dir") != 0)
            .then(pl.col("pt_dir").cast(pl.Float64))
            .otherwise(pl.col("dT").sign())
            .alias("v")
        )
    elif src == "init":
        r = _targets(c).filter(nb & pl.col("valid") & (pl.col("action") == 2))
        r = r.with_columns(pl.col("U").alias("v"))
    elif src == "U":
        r = _targets(c).filter(nb & pl.col("valid")).with_columns(pl.col("U").alias("v"))
    elif src == "Unoinit":
        r = _targets(c).filter(nb & pl.col("valid") & (pl.col("action").fill_null(-9) != 2))
        r = r.with_columns(pl.col("U").alias("v"))
    else:
        raise ValueError(src)
    r = r.select("cc", "col", "k", "broker", pl.col("v").cast(pl.Float64)).filter(
        pl.col("v").is_not_null() & pl.col("v").is_finite()
    )
    s2 = c.sic[r["k"].to_numpy(), r["col"].to_numpy()].astype(np.int64)
    r = r.with_columns(pl.Series("s2", s2)).filter(pl.col("s2") >= 0).sort("k", "cc", "broker")
    c._cache[key] = r
    return r


def _an52_roll(r, W: int):
    """Rolling batches: for each item, the same broker's items in the same 2-digit SIC with known
    row in k-W+1 .. k (the item itself and same-session items included; nothing later). Adds
    ``n``, ``mu``, ``sd`` (sample sd, 0 for one item), ``m_up`` and ``m_dn`` over that set."""
    import polars as pl

    g = r.select(pl.struct("broker", "s2").rank("dense").cast(pl.Int64)).to_series().to_numpy()
    k = r["k"].to_numpy().astype(np.int64)
    v = r["v"].to_numpy().astype(np.float64)
    key = g * 1_000_000 + k
    o = np.argsort(key, kind="stable")
    ks, vs = key[o], v[o]
    lo = np.searchsorted(ks, ks - W + 1, side="left")
    hi = np.searchsorted(ks, ks, side="right")
    cs = [np.r_[0.0, np.cumsum(a)] for a in (np.ones_like(vs), vs, vs * vs, vs > 0, vs < 0)]
    n, s1, s2, up, dn = (a[hi] - a[lo] for a in cs)
    with np.errstate(invalid="ignore", divide="ignore"):
        sd = np.sqrt(np.maximum(s2 - s1 * s1 / n, 0.0) / np.maximum(n - 1, 1))
    out = {}
    for nm, a in (("n", n), ("mu", s1 / n), ("sd", np.where(n > 1, sd, 0.0)), ("m_up", up),
                  ("m_dn", dn)):  # fmt: skip
        b = np.empty_like(a)
        b[o] = a
        out[nm] = b
    return r.with_columns(
        pl.Series("n", np.rint(out["n"]).astype(np.int64)),
        pl.Series("mu", out["mu"]),
        pl.Series("sd", out["sd"]),
        pl.Series("m_up", np.rint(out["m_up"]).astype(np.int64)),
        pl.Series("m_dn", np.rint(out["m_dn"]).astype(np.int64)),
    )


def _an52_batch(c: Ctx, src: str = "dT", grp: str = "sic", nmin: int = 4):
    """Batch rows (polars, cached): ``_an52_items(src)`` grouped by broker and k, and by ``s2``
    when ``grp`` is "sic" ("all": the broker-session across industries; "sicw{W}": rolling, the
    broker's items in the same SIC known in k-W+1 .. k, ``_an52_roll``; "none": no batching,
    every item kept). Batches with at least ``nmin`` companies are kept. Added columns: ``n``
    (batch size), ``mu`` (batch mean of v), ``x`` (relative value: (v - mu) / max(sd, 0.02)
    clipped to +-3; for "dir" +1/m on the m raised and -1/n on the n cut items of a batch with
    both, 0 for unchanged items and for batches without both)."""
    import polars as pl

    key = f"r2an52_batch_{src}_{grp}_{nmin}"
    if key in c._cache:
        return c._cache[key]
    r = _an52_items(c, src)
    if grp == "none":
        out = r.with_columns(pl.lit(1).alias("n"), pl.lit(0.0).alias("mu"), pl.col("v").alias("x"))
        c._cache[key] = out
        return out
    v = pl.col("v")
    if grp.startswith("sicw"):
        r = _an52_roll(r, int(grp[4:])).filter(pl.col("n") >= nmin)
    else:
        g = ["broker", "k"] + (["s2"] if grp == "sic" else [])
        r = r.with_columns(
            pl.len().over(g).alias("n"),
            v.mean().over(g).alias("mu"),
            v.std().over(g).fill_null(0.0).alias("sd"),
            (v > 0).sum().over(g).alias("m_up"),
            (v < 0).sum().over(g).alias("m_dn"),
        ).filter(pl.col("n") >= nmin)
    if src == "dir":
        mixed = (pl.col("m_up") > 0) & (pl.col("m_dn") > 0)
        x = (
            pl.when(mixed & (v > 0))
            .then(1.0 / pl.col("m_up"))
            .when(mixed & (v < 0))
            .then(-1.0 / pl.col("m_dn"))
            .otherwise(0.0)
        )
    else:
        x = ((v - pl.col("mu")) / pl.max_horizontal(pl.col("sd"), pl.lit(_AN52_FLOOR))).clip(-3, 3)
    out = r.with_columns(x.alias("x")).drop("sd", "m_up", "m_dn")
    c._cache[key] = out
    return out


def _an52_x(c: Ctx, src: str = "dT", grp: str = "sic", nmin: int = 4, val: str = "x") -> np.ndarray:
    """(T, N) seedable ``ctx.get`` array ``r2an52_{val}_{src}_{grp}_{nmin}``: the sum of the batch
    rows' ``val`` ("x" relative, "v" raw item value, "mu" batch mean) at row k (known by 15:30 of
    k) on every column of the company."""

    def f():
        b = _an52_batch(c, src, grp, nmin)
        return _spread(c, b, b[val].to_numpy())

    return c.get(f"r2an52_{val}_{src}_{grp}_{nmin}", f)


def _an52(
    c: Ctx,
    *,
    src: str = "dT",
    grp: str = "sic",
    nmin: int = 4,
    val: str = "x",
    H: int = 42,
    size: str | None = None,
    xown: bool = False,
    ctrl_mom: bool = False,
    ungated: bool = False,
) -> np.ndarray:
    """AN52 score: DECAY(``_an52_x``, k, ``H``) from row k (overlaps summed, NaN where nothing is
    live); ``ctrl_mom``: control, the stock's own 42-session log return through t-1 on the live
    names; ``size`` "small" / "large": ranks 1,001-2,000 / 1-1,000 at t; ``xown``: the own
    42-session return regressed out per session over the live names; ``ungated``: every other
    universe name of a live session at 0. Fewer than 20 live universe names -> NaN."""
    s = _place(_an52_x(c, src, grp, nmin, val), H, "decay")
    if ctrl_mom:
        s = np.where(np.isfinite(s), _an32_own(c, 42), np.nan).astype(np.float32)
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if xown:
        s = _min_live(c, _an33_resid(c, s, _an32_own(c, 42)))
    if ungated:
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _reg52(
    suffix: str,
    desc: str,
    *,
    transform: str = "z",
    gated: bool = True,
    neutral: str | None = None,
    **kw,
):
    name = B52 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an52(c, **kw)

    reg = alpha(name, FAMILY, D52, desc, neutral, H52, transform=transform, gated=gated)
    reg(f)


_reg52(
    "",
    "Who was raised more than its batch-mates (Benzinga analyst items, G6 base chain): a batch is "
    "one named broker's target changes in one known session on companies of one 2-digit SIC, at "
    "least 4 companies; x = (dT - batch mean) / max(batch sd, 0.02) clipped to +-3, DECAY(x, k, 42) "
    "from row k; overlaps summed; gated z",
)
_reg52("h21", "As main, DECAY over 21 sessions", H=21)
_reg52("h63", "As main, DECAY over 63 sessions", H=63)
_reg52("n3", "As main with batches of at least 3 companies", nmin=3)
_reg52("n6", "As main with batches of at least 6 companies", nmin=6)
_reg52(
    "xind",
    "Batches across all industries: one broker's target changes in one session, at least 6 "
    "companies, x relative to the broker-session mean and sd",
    grp="all",
    nmin=6,
)
_reg52(
    "xind_mkt",
    "As xind, market + style neutralisation",
    grp="all",
    nmin=6,
    neutral="market+style",
)
_reg52(
    "e",
    "As main with e = dT - gapP (route (c) items: the change in the broker's stated upside since "
    "its previous target) in place of dT",
    src="e",
)
_reg52(
    "dir",
    "Direction only, in a mixed batch (at least one raise and one cut): +1/m on the m raised, "
    "-1/n on the n cut companies (pt_dir, else the sign of dT), DECAY 42",
    src="dir",
)
_reg52(
    "init",
    "Sector launch: at least 4 initiations by one broker in one 2-digit SIC and session, x = the "
    "upside at issue U relative to the launch's mean and sd, DECAY 42",
    src="init",
)
_reg52("mkt", "As main, market + style neutralisation", neutral="market+style")
_reg52("large", "As main, ranks 1-1,000 only (market cap at t-1)", size="large")
_reg52("small", "As main, ranks 1,001-2,000 only", size="small")
_reg52(
    "xown",
    "As main with the stock's own 42-session log return through t-1 regressed out per session "
    "over the live names",
    xown=True,
)
_reg52(
    "ctrl_raw",
    "Control: the raw dT (not relative) of the main's batch items, DECAY 42 (is relative better "
    "than raw on the same names?)",
    val="v",
)
_reg52(
    "ctrl_mu",
    "Control: the batch mean dT (the broker's sector view) on the batch items, DECAY 42, market + "
    "style (industry neutralisation removes it by construction)",
    val="mu",
    neutral="market+style",
)
_reg52(
    "ctrl_unb",
    "Control: unbatched dT, every named-broker target change, DECAY(dT, k, 42); overlaps summed",
    grp="none",
    val="v",
)
_reg52(
    "ctrl_gap",
    "Control: the batch-relative price move since each broker's previous target (gapP in place "
    "of dT, route (c) items): is the relative raise relative momentum?",
    src="gap",
)
_reg52(
    "ctrl_mom",
    "Control: the stock's own 42-session log return through t-1 on the main's live names",
    ctrl_mom=True,
)

# Added after the counts, before any evaluation: same-session batches are rare in 2014-2018
# (2-14 a year; the main book has a session with 20+ live names on none of 2015-2017). Two
# broader forms of the same idea: rolling batches (the broker's same-industry changes of the last
# 5 or 21 sessions) and the upside at issue U in place of dT (every item with a valid target, so
# no old target is needed; the broker's relative upside across a sector refresh).
_reg52(
    "w5",
    "As main with rolling batches: the broker's target changes in the same 2-digit SIC known in "
    "the last 5 sessions (through k), at least 4",
    grp="sicw5",
)
_reg52(
    "w21",
    "As w5 over the last 21 sessions",
    grp="sicw21",
)
_reg52(
    "u",
    "As main with the upside at issue U = T / P[k-1] - 1 in place of dT, on every item with a "
    "valid target (no old target needed): batch = one broker, one session, one 2-digit SIC, at "
    "least 4 companies",
    src="U",
)

# Added after batches 1-5 (ex): the dT batch book is flat (main 0.02 at h0): the batch-relative
# price move since each broker's previous target loses (``__ctrl_gap`` -0.51), and the part of
# the relative change beyond it wins (``__e`` 0.88), as in AN33. The upside at issue (``__u``,
# 0.85, every session, about 180 names a day) is the broad form. Its plateau over hold and batch
# size, both neutralisations, size halves, the own return out, cross-industry batches, and its
# controls (raw U on the same items; unbatched U); e with rolling and cross-industry batches.
_reg52("u_h21", "As u, DECAY over 21 sessions", src="U", H=21)
_reg52("u_h63", "As u, DECAY over 63 sessions", src="U", H=63)
_reg52("u_n3", "As u with batches of at least 3 companies", src="U", nmin=3)
_reg52("u_n6", "As u with batches of at least 6 companies", src="U", nmin=6)
_reg52("u_mkt", "As u, market + style neutralisation", src="U", neutral="market+style")
_reg52("u_large", "As u, ranks 1-1,000 only (market cap at t-1)", src="U", size="large")
_reg52("u_small", "As u, ranks 1,001-2,000 only", src="U", size="small")
_reg52(
    "u_xown",
    "As u with the stock's own 42-session log return through t-1 regressed out per session over "
    "the live names",
    src="U",
    xown=True,
)
_reg52(
    "u_xind",
    "As u with batches across all industries: one broker's targets in one session, at least 6 "
    "companies",
    src="U",
    grp="all",
    nmin=6,
)
_reg52(
    "u_ctrl_raw",
    "Control: the raw upside at issue U (not relative) of u's batch items, DECAY 42",
    src="U",
    val="v",
)
_reg52(
    "u_ctrl_unb",
    "Control: unbatched U, every named-broker item with a valid target, DECAY(U, k, 42); "
    "overlaps summed",
    src="U",
    grp="none",
    val="v",
)
_reg52(
    "e_w21",
    "As e with rolling batches: the broker's route (c) changes in the same 2-digit SIC known in "
    "the last 21 sessions (through k), at least 4",
    src="e",
    grp="sicw21",
)
_reg52(
    "e_xind",
    "As e with batches across all industries (one broker-session, at least 6 companies)",
    src="e",
    grp="all",
    nmin=6,
)

# Added after the post-hoc batches (ex): u's P&L correlates 0.74 with the sector-launch book
# (``__init``). The same batches without initiations: is the relative upside of a sector refresh
# informative on its own?
_reg52(
    "u_noinit",
    "As u without initiations: batches of one broker's non-initiation items with a valid target "
    "in one session and 2-digit SIC, at least 4 companies",
    src="Unoinit",
)


# =========================================================================== G8 broker statistics
# Catalogue G8: broker statistics as of row t, from events fully realised by t-1. Built for AN57
# (the first broker thesis) and meant for the later ones (AN58-AN61, AN78, AN79, ...): give
# ``_g8_stat`` any event frame with a broker code, a known row, a value and a realisation row.
#
# - Brokers (``_g8_it``): the named-broker IT rows (broker != ""), coded densely over the sorted
#   broker keys of the panel's IT. Codes belong to one context (a cut build has fewer keys):
#   compare builds on (T, N) panels or per-event values, never on codes.
# - Eligibility (``_g8_elig``): broker b is eligible at row t when at least 30 of its
#   deduplicated items have k in t-504 .. t-1 (all known before the decision of t). Parse-noise
#   keys never reach it.
# - Both the eligibility and the statistics count only items on securities that were in the
#   universe at k: the panel's other columns are there because they joined it later, which no
#   one knew at k.
# - Statistics (``_g8_stat``): every event has a known row ``k``, a value ``y`` and a
#   realisation row ``r``: the first row whose 15:30 decision may use y (y's last input is the
#   close of session r-1). It enters its broker's running sums at row r and leaves at row
#   k+W+1 (the window is k >= t-W). For SK_rc (``_g8_skill``) with horizon h,
#   y = a * CAR(k+1, k+h) on the tagged column (G3 ``ar``: industry-adjusted simple returns, a
#   missing day counts 0); its last return is session k+h, so r = k+h+1 ("k+h <= t-1"). For
#   IM_rc, y = a * ar[k] and r = k+1.
# - Percentiles (``_g8_pct``): at row t over the brokers eligible at t with a finite statistic,
#   ties averaged, (rank - 1) / (m - 1) in [0, 1]; NaN on rows with fewer than 10 such brokers.
# The (T, B) arrays live in ``Ctx._cache``, not under seedable ``ctx.get`` keys: a leak check
# seeds the item table itself (synthetic Benzinga tables in ``_MEMO``; see the AN57 report).

_G8_ELIG_W = 504  # eligibility window (sessions)
_G8_ELIG_N = 30  # items needed in it
_G8_W = 756  # statistics window: events with k >= t - 756
_G8_SHRINK = 30.0  # SK = mean * n / (n + 30)
_G8_MIN_B = 10  # fewer ranked brokers on a row -> no percentile


def _g8_it(c: Ctx):
    """(frame, keys): the named-broker IT rows (broker != "") with ``bc``, the broker's index in
    ``keys`` (numpy array of the sorted broker keys of this panel's IT). Cached in the context."""
    import polars as pl

    key = "r2an_g8_it"
    if key not in c._cache:
        it = _it(c).filter(pl.col("broker") != "")
        names = it["broker"].to_list()
        keys = np.array(sorted(set(names)), dtype=str)
        bc = np.searchsorted(keys, np.array(names, dtype=keys.dtype)) if names else np.zeros(0)
        c._cache[key] = (it.with_columns(pl.Series("bc", bc.astype(np.int32))), keys)
    return c._cache[key]


def _g8_elig(c: Ctx, W: int = _G8_ELIG_W, nmin: int = _G8_ELIG_N) -> np.ndarray:
    """(T, B) bool: broker b is eligible at row t (at least ``nmin`` of its deduplicated items
    on universe members have k in t-W .. t-1). Cached in the context."""
    key = f"r2an_g8_elig_{W}_{nmin}"
    if key not in c._cache:
        it, keys = _g8_it(c)
        T = c.p.T
        k = it["k"].to_numpy().astype(np.int64)
        b = it["bc"].to_numpy().astype(np.int64)
        mem = c.p.member[k, it["col"].to_numpy().astype(np.int64)]
        k, b = k[mem], b[mem]
        d = np.zeros((T + 1, len(keys)), dtype=np.int32)
        np.add.at(d, (np.minimum(k + 1, T), b), 1)
        np.add.at(d, (np.minimum(k + W + 1, T), b), -1)
        c._cache[key] = np.cumsum(d[:T], axis=0, dtype=np.int32) >= nmin
    return c._cache[key]


def _g8_stat(c: Ctx, ev, W: int = _G8_W) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Running sums per broker of the realised events of ``ev`` (polars: ``bc``, ``k``, ``r``,
    ``y``): (n, s1, s2), each (T, B) float64, at row t over the events with r <= t and
    k >= t - W (an event enters at row r and leaves at row k + W + 1). Events with y not finite
    or r beyond the panel never count."""
    T, B = c.p.T, len(_g8_it(c)[1])
    k = ev["k"].to_numpy().astype(np.int64)
    r = ev["r"].to_numpy().astype(np.int64)
    b = ev["bc"].to_numpy().astype(np.int64)
    y = ev["y"].to_numpy().astype(np.float64)
    ok = (r <= k + W) & (r < T) & np.isfinite(y)
    k, r, b, y = k[ok], r[ok], b[ok], y[ok]
    out = []
    for v in (np.ones_like(y), y, y * y):
        d = np.zeros((T + 1, B), dtype=np.float64)
        np.add.at(d, (r, b), v)
        np.add.at(d, (np.minimum(k + W + 1, T), b), -v)
        out.append(np.cumsum(d[:T], axis=0))
        del d
    return out[0], out[1], out[2]


def _g8_rc_events(c: Ctx, h: int = 21, imp: bool = False, yf: str = "car"):
    """G8 rating-change events (polars, cached): the RC rows (a = +-1) of named brokers with
    ``bc``, ``k``, ``col``, ``cc``, ``a``, the value ``y`` and its realisation row ``r``:
    skill (``imp`` False): y = a * CAR(k+1, k+h) of the tagged column (G3 ``ar``, a missing day
    counts 0), r = k + h + 1; impact (``imp`` True, IM_rc): y = a * ar[k], r = k + 1. ``yf``
    "vol": y / (sigma[k] * sqrt(h)) (sigma[k]: G3, std of ar over k-63 .. k-1; impact: y /
    sigma[k]), events without sigma dropped; "hit": sign(y). y is NaN when the window runs past
    the panel or the security was not in the universe at k."""
    import polars as pl

    key = f"r2an_g8_rc_{'im' if imp else h}_{yf}"
    if key in c._cache:
        return c._cache[key]
    it, _ = _g8_it(c)
    ev = it.filter(pl.col("a") != 0).select("bc", "k", "col", "cc", "a")
    T = c.p.T
    k = ev["k"].to_numpy().astype(np.int64)
    j = ev["col"].to_numpy().astype(np.int64)
    a = ev["a"].to_numpy().astype(np.float64)
    ar = _ar(c)
    if imp:
        y = a * np.nan_to_num(ar[k, j].astype(np.float64), nan=0.0)
        r = k + 1
    else:
        car = np.zeros(len(k), dtype=np.float64)
        for d in range(1, h + 1):
            kd = np.minimum(k + d, T - 1)
            car += np.nan_to_num(ar[kd, j].astype(np.float64), nan=0.0)
        y = np.where(k + h < T, a * car, np.nan)
        r = k + h + 1
    if yf == "vol":
        y = y / (_sig(c)[k, j].astype(np.float64) * np.sqrt(1 if imp else h))
    elif yf == "hit":
        y = np.sign(y)
    elif yf != "car":
        raise ValueError(yf)
    y = np.where(c.p.member[k, j], y, np.nan)
    out = ev.with_columns(pl.Series("y", y), pl.Series("r", r))
    c._cache[key] = out
    return out


def _g8_skill(c: Ctx, h: int = 21, *, W: int = _G8_W, shrink: float = _G8_SHRINK, side: int = 0,
              stat: str = "shrunk", imp: bool = False, yf: str = "car") -> np.ndarray:  # fmt: skip
    """(T, B) float32 rating-change statistic of each broker at row t from its events realised
    by t-1 with k >= t - W (G8); NaN where it has none. ``stat`` "shrunk": SK_rc = mean(y) *
    n / (n + shrink); "mean": mean(y); "t": mean / (sd / sqrt(n)), needs n >= 3 (precision-aware
    skill). ``side`` +1 / -1: the broker's upgrades / downgrades only. ``imp``: IM_rc's values
    (y = a * ar[k]). ``yf``: the event value (``_g8_rc_events``). Cached in the context."""
    import polars as pl

    key = f"r2an_g8_sk_{'im' if imp else h}_{yf}_{W}_{shrink}_{side}_{stat}"
    if key in c._cache:
        return c._cache[key]
    ev = _g8_rc_events(c, h, imp, yf)
    if side:
        ev = ev.filter(pl.col("a") == side)
    n, s1, s2 = _g8_stat(c, ev, W)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = s1 / n
        if stat == "shrunk":
            v = m * n / (n + shrink)
        elif stat == "mean":
            v = m
        elif stat == "t":
            sd = np.sqrt(np.maximum(s2 / n - m * m, 0.0) * n / np.maximum(n - 1, 1))
            v = np.where(n >= 2.5, m / (sd / np.sqrt(n)), np.nan)
        else:
            raise ValueError(stat)
    out = np.where(n > 0.5, v, np.nan).astype(np.float32)
    del n, s1, s2, m, v
    c._cache[key] = out
    return out


def _g8_pct(c: Ctx, v: np.ndarray, W: int = _G8_ELIG_W, nmin: int = _G8_ELIG_N,
            min_b: int = _G8_MIN_B) -> np.ndarray:  # fmt: skip
    """(T, B) float32 percentile of the broker statistic ``v`` at row t among the brokers
    eligible at t (``_g8_elig(W, nmin)``) with a finite value: (rank - 1) / (m - 1), ties
    averaged, in [0, 1]; NaN elsewhere and on rows with fewer than ``min_b`` such brokers."""
    from scipy.stats import rankdata

    ok = _g8_elig(c, W, nmin) & np.isfinite(v)
    out = np.full(v.shape, np.nan, dtype=np.float32)
    for t in np.flatnonzero(ok.sum(axis=1) >= min_b):
        j = np.flatnonzero(ok[t])
        out[t, j] = ((rankdata(v[t, j], method="average") - 1.0) / (len(j) - 1)).astype(np.float32)
    return out


# =========================================================================== AN57
# AN57 ``bk_skill_rc``: brokers differ persistently in stock-picking skill; the market reacts more
# to the good ones, but not enough. Follow the rating changes of brokers whose past changes were
# followed by drift. Report: docs/alpha_research/reports/analyst_actions/AN57.md.
#
# Events: RC rows (UP +1 / DN -1) of named brokers. For an event of broker b with known row k,
# p = the percentile at row k of b's skill SK_rc (G8: mean of a * CAR(k'+1, k'+h) over b's RC
# events with k'+h <= k-1 and k' >= k-756, times n / (n + 30); h = 21) among the brokers
# eligible at k (30+ items in k-504 .. k-1) with a realised event; no p (no event) if b is not
# eligible or has none. x = a * max(0, 2p - 1), summed per company and known session k (G4),
# placed with DECAY(x, k, 42) from row k (traded at the close of k); overlaps summed; NaN where
# nothing is live; sessions with fewer than 20 live universe names NaN. Gated, transform "z".

D57 = "AN57"
H57 = "1-3 months"
B57 = "r2_an57_bk_skill_rc"


def _an57_p(c: Ctx, h: int = 21, W: int = _G8_W, stat: str = "shrunk", side: bool = False,
            yf: str = "car", imp: bool = False):  # fmt: skip
    """Per RC event of a named broker (polars, cached): ``bc``, ``k``, ``col``, ``cc``, ``a``
    and ``p``, the percentile at row k of the broker's skill (``_g8_skill``: events realised by
    k-1) among the brokers eligible at k; with ``side`` the skill on the broker's events of
    the event's own side (upgrades for an UP, downgrades for a DN); ``yf`` the event value of
    the skill ("car", "vol", "hit"); ``imp``: the broker's day-0 impact IM_rc in place of the
    skill (a control). NaN if the broker is not eligible at k or has no realised event."""
    import polars as pl

    key = f"r2an57_p_{h}_{W}_{stat}_{int(side)}_{yf}_{int(imp)}"
    if key in c._cache:
        return c._cache[key]
    ev = _g8_rc_events(c, h).select("bc", "k", "col", "cc", "a")
    k = ev["k"].to_numpy().astype(np.int64)
    b = ev["bc"].to_numpy().astype(np.int64)
    a = ev["a"].to_numpy()
    kw = dict(W=W, stat=stat, yf=yf, imp=imp)
    if side:
        pu = _g8_pct(c, _g8_skill(c, h, side=1, **kw))[k, b]
        pd = _g8_pct(c, _g8_skill(c, h, side=-1, **kw))[k, b]
        p = np.where(a > 0, pu, pd)
    else:
        p = _g8_pct(c, _g8_skill(c, h, **kw))[k, b]
    out = ev.with_columns(pl.Series("p", p.astype(np.float64)))
    c._cache[key] = out
    return out


def _an57_x(c: Ctx, form: str = "top", h: int = 21, W: int = _G8_W, stat: str = "shrunk",
            side: bool = False, yf: str = "car", imp: bool = False,
            leg: int = 0) -> np.ndarray:  # fmt: skip
    """(T, N) seedable ``ctx.get`` array ``r2an57_x_{form}_{h}_{W}_{stat}_{side}_{yf}_{imp}_{leg}``
    (the last three only when not "car" / False / 0): the sum of the
    events' x at row k on every column of the company. ``form`` "top": a * max(0, 2p - 1) (the
    catalogue); "ls": a * (2p - 1) (fades the bottom half); "bot": a * max(0, 1 - 2p) (the
    bottom half followed: the doubt contrast); "t3": a where p >= 2/3 (top third); "eq": a on
    every event with a p (the same events unweighted); "ls3": a * (+1 top third, -1 bottom
    third, 0 between). ``leg`` +1 / -1: upgrades / downgrades only."""

    def f():
        e = _an57_p(c, h, W, stat, side, yf, imp)
        a = e["a"].to_numpy().astype(np.float64)
        p = e["p"].to_numpy()
        ok = np.isfinite(p)
        p0 = np.where(ok, p, 0.5)
        x = {
            "top": a * np.maximum(0.0, 2 * p0 - 1),
            "ls": a * (2 * p0 - 1),
            "bot": a * np.maximum(0.0, 1 - 2 * p0),
            "t3": a * (p0 >= 2.0 / 3.0),
            "eq": a,
            "ls3": a * ((p0 >= 2.0 / 3.0).astype(float) - (p0 < 1.0 / 3.0)),
        }[form]
        if leg:
            ok &= a == leg
        return _spread(c, e, np.where(ok, x, 0.0))

    tail = ("" if yf == "car" else f"_{yf}") + ("_im" if imp else "") + (f"_l{leg}" if leg else "")
    return c.get(f"r2an57_x_{form}_{h}_{W}_{stat}_{int(side)}{tail}", f)


def _an57(
    c: Ctx,
    *,
    form: str = "top",
    h: int = 21,
    W: int = _G8_W,
    stat: str = "shrunk",
    side: bool = False,
    yf: str = "car",
    imp: bool = False,
    leg: int = 0,
    H: int = 42,
    react: tuple[float, float] | None = None,
    size: str | None = None,
    ungated: bool = False,
) -> np.ndarray:
    """AN57 score: DECAY(``_an57_x``, k, ``H``) from row k (overlaps summed, NaN where nothing is
    live). ``react`` (lo, hi): company-sessions whose 15:30 reaction sign(x) * z1530[k] lies in
    [lo, hi) only (AN1's tape verdict); ``size`` "small" / "large": ranks 1,001-2,000 / 1-1,000
    at t; ``ungated``: every other universe name of a live session at 0. Fewer than 20 live
    universe names -> NaN."""
    x = _an57_x(c, form, h, W, stat, side, yf, imp, leg)
    if react is not None:
        ax = np.sign(x) * np.nan_to_num(_z1530(c), nan=0.0)
        x = np.where((ax >= react[0]) & (ax < react[1]), x, 0).astype(np.float32)
    s = _place(x, H, "decay")
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if ungated:
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _reg57(
    suffix: str,
    desc: str,
    *,
    transform: str = "z",
    gated: bool = True,
    neutral: str | None = None,
    **kw,
):
    name = B57 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an57(c, **kw)

    alpha(name, FAMILY, D57, desc, neutral, H57, transform=transform, gated=gated)(f)


_MUTED = (-99.0, 0.66)  # AN1: changes the tape has not confirmed by 15:30 of k

_reg57(
    "",
    "Rating changes of skilled brokers (Benzinga analyst items, UP +1 / DN -1, named brokers): p = "
    "percentile at k of the broker's skill (mean a * CAR(k'+1, k'+21) over its rating changes "
    "realised by k-1 within 756 sessions, shrunk n / (n + 30)) among eligible brokers (30+ items "
    "in the last 504 sessions); x = a * max(0, 2p - 1), DECAY(x, k, 42) from row k; gated z",
)
_reg57("h5", "As main with the skill measured over k'+1 .. k'+5", h=5)
_reg57("h63", "As main with the skill measured over k'+1 .. k'+63", h=63)
_reg57("ls", "Long-short in skill: x = a * (2p - 1), following the top half and fading the "
       "bottom half", form="ls")  # fmt: skip
_reg57("side", "As main with the skill measured separately on the broker's upgrades and on its "
       "downgrades (an UP uses the upgrade skill, a DN the downgrade skill)", side=True)  # fmt: skip
_reg57("w966", "As main with the skill window 966 sessions (the catalogue's longer-memory "
       "variant: the longest window that keeps the score, with its 42-session decay, inside the "
       "1,008-session cap)", W=966)  # fmt: skip
_reg57("t3", "Top third of brokers only: x = a where p >= 2/3, DECAY 42", form="t3")
_reg57("tstat", "As main with the skill as a t-statistic (mean / standard error over the "
       "realised events, 3+ events) in place of the shrunk mean", stat="t")  # fmt: skip
_reg57("d21", "As main, DECAY over 21 sessions", H=21)
_reg57("d63", "As main, DECAY over 63 sessions", H=63)
_reg57("muted", "As main on the changes the tape has not confirmed by 15:30 of k (sign(x) * "
       "z1530[k] < 0.66, AN1), DECAY 21", react=_MUTED, H=21)  # fmt: skip
_reg57("small", "As main, ranks 1,001-2,000 only (market cap at t-1)", size="small")
_reg57("large", "As main, ranks 1-1,000 only", size="large")
_reg57("mkt", "As main, market + style neutralisation", neutral="market+style")
_reg57("ctrl_eq", "Control: the same events (eligible brokers with a skill) unweighted, x = a, "
       "DECAY 42", form="eq")  # fmt: skip
_reg57("ctrl_bot", "Doubt contrast: the bottom half of brokers followed, x = a * max(0, 1 - 2p), "
       "DECAY 42", form="bot")  # fmt: skip
_reg57("ctrl_muted_eq", "Control: muted's events unweighted (x = a, sign(x) * z1530[k] < 0.66), "
       "DECAY 21", form="eq", react=_MUTED, H=21)  # fmt: skip

# Added after the doubt test (scratch event study, before any evaluation): the broker's mean
# a * CAR does not persist (rank correlation between three-year blocks 0.13 / -0.21, split-half
# reliability near 0), while its day-0 impact does (0.7). Noisier-tailed events may swamp the
# mean: skill on volatility-scaled drift and on the hit rate; and the impact-ranked control.
_reg57("vol", "As main with the skill on volatility-scaled drift: a * CAR(k'+1, k'+21) / "
       "(sigma[k'] * sqrt(21)), sigma: std of ar over the 63 sessions before k'", yf="vol")  # fmt: skip
_reg57("hit", "As main with the skill as the hit rate: the mean of sign(a * CAR(k'+1, k'+21))",
       yf="hit")  # fmt: skip
_reg57("ctrl_im", "Control: brokers ranked by their day-0 impact IM_rc (mean a * ar[k'] over "
       "their rating changes realised by k-1) in place of the skill, x = a * max(0, 2p - 1)",
       imp=True)  # fmt: skip

# Added after batches 1-4 (ex): the catalogue form (0.54) is close to the same events unweighted
# (``__ctrl_eq`` 0.50, P&L correlation 0.71), while the long-short form ``__ls`` (0.59), which
# cancels the common drift of rating changes, is uncorrelated with every control and positive in
# both eras. Volatility-scaled skill (``__vol`` 0.68) and side-specific skill (``__side`` 0.66)
# lift the catalogue form. The plateau of ``__ls`` over the skill measure, horizon and hold, a
# thirds version, size halves, market + style, its upgrade and downgrade legs, and the two
# levers of the catalogue form together.
_reg57("ls_h5", "As ls with the skill over k'+1 .. k'+5", form="ls", h=5)
_reg57("ls_h63", "As ls with the skill over k'+1 .. k'+63", form="ls", h=63)
_reg57("ls_vol", "As ls with the volatility-scaled skill", form="ls", yf="vol")
_reg57("ls_side", "As ls with the side-specific skill", form="ls", side=True)
_reg57("ls_tstat", "As ls with the skill as a t-statistic", form="ls", stat="t")
_reg57("ls_d21", "As ls, DECAY over 21 sessions", form="ls", H=21)
_reg57("ls_d63", "As ls, DECAY over 63 sessions", form="ls", H=63)
_reg57("ls3", "Thirds: x = a for the top third of brokers, -a for the bottom third, 0 between, "
       "DECAY 42", form="ls3")  # fmt: skip
_reg57("ls_large", "As ls, ranks 1-1,000 only", form="ls", size="large")
_reg57("ls_small", "As ls, ranks 1,001-2,000 only", form="ls", size="small")
_reg57("ls_mkt", "As ls, market + style neutralisation", form="ls", neutral="market+style")
_reg57("ls_up", "As ls on upgrades only: long the good brokers' upgrades, short the poor "
       "brokers' upgrades", form="ls", leg=1)  # fmt: skip
_reg57("ls_dn", "As ls on downgrades only: short the good brokers' downgrades, long the poor "
       "brokers' downgrades", form="ls", leg=-1)  # fmt: skip
_reg57("vol_side", "As main with the volatility-scaled skill measured separately per side",
       yf="vol", side=True)  # fmt: skip


# =========================================================================== AN78
# AN78 ``sr_defended_drop``: after a sharp fall, brokers either defend the stock (an upgrade, or a
# maintained rating or target held or raised) or capitulate (a downgrade or a large target cut).
# A defence says those who know the company best think the market overreacted. Report:
# docs/alpha_research/reports/analyst_actions/AN78.md.
#
# Shock day d: z[d] = ar[d] / sigma[d] <= -3 (G3: a full-day move, known after the close of d) on
# a universe line at d. Responses: IT items on the company with k in d .. d+w (w = 2; each known
# by 15:30 of its k <= d+w). Per distinct broker (anonymous rows: one broker per company-session),
# the broker is in D if any of its items is a DN, has dT <= -0.15 (G6 base chain) or has pt_dir =
# -1 with dT missing, and in F if any is an UP or a MAINT / NOACT item with pt_dir >= 0 (a broker
# can be in both). def = (F - D) / (F + D + 1), needs F + D >= 1, placed on the shocked column
# with DECAY(def, d+w+1, 21): first traded at the close of d+3, so no input is later than 15:30 of
# d+2. Overlaps summed; NaN where nothing is live; sessions with fewer than 20 live universe names
# NaN. Gated, transform "z". New helpers only (``_an78_*``); the shared ones are used unchanged.

D78 = "AN78"
H78 = "weeks"
B78 = "r2_an78_sr_defended_drop"
_AN78_CUT = -0.15  # a target cut of at least 15% (ln) is a capitulation


def _an78_items(c: Ctx):
    """IT rows with their AN78 response class (polars, cached): ``cc``, ``k``, ``slot``,
    ``broker``, ``bkey`` (the broker, or "~<k>" for the one anonymous broker of a
    company-session), ``a``, ``dT`` (G6 base chain, NaN if none), ``isD`` (DN, or dT <= -0.15, or
    pt_dir = -1 with dT missing), ``isF`` (UP, or MAINT / NOACT with pt_dir >= 0) and ``cut``
    (MAINT / NOACT with dT < 0: a cut that the half-fall variant may count as a defence)."""
    import polars as pl

    key = "r2an78_items"
    if key in c._cache:
        return c._cache[key]
    it = _it(c).join(_targets(c).select("id", "dT"), on="id", how="left")
    mn = pl.col("action").is_null() | (pl.col("action") == 0)
    dt = pl.col("dT")
    out = it.with_columns(dt.fill_null(float("nan"))).with_columns(
        ((pl.col("a") == -1) | (dt <= _AN78_CUT) | ((pl.col("pt_dir") == -1) & dt.is_nan()))
        .alias("isD"),
        ((pl.col("a") == 1) | (mn & (pl.col("pt_dir") >= 0))).alias("isF"),
        (mn & (dt < 0)).alias("cut"),
        pl.when(pl.col("broker") != "").then(pl.col("broker"))
        .otherwise(pl.lit("~") + pl.col("k").cast(pl.String)).alias("bkey"),
    ).select("cc", "k", "slot", "broker", "bkey", "a", "dT", "isD", "isF", "cut")  # fmt: skip
    c._cache[key] = out
    return out


def _an78_shocks(c: Ctx, thr: float = -3.0):
    """Shock days (polars, cached): one row per universe line and session d with z[d] <= ``thr``
    (z: G3, clipped at -6): ``sid``, ``d``, ``col``, ``cc``, ``z``, ``ar`` (ar[d]) and ``nb``
    (NB[d-1]: distinct brokers with an item over the 252 sessions to d-1)."""
    import polars as pl

    key = f"r2an78_shocks_{thr:g}"
    if key in c._cache:
        return c._cache[key]
    z = _z(c)
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero((z <= thr) & c.univ)
    nb = _nb(c)
    out = pl.DataFrame({
        "sid": np.arange(len(d), dtype=np.int64), "d": d.astype(np.int64),
        "col": j.astype(np.int64), "cc": _company(c.p, d, j),
        "z": z[d, j].astype(np.float64), "ar": _ar(c)[d, j].astype(np.float64),
        "nb": np.where(d >= 1, nb[np.maximum(d - 1, 0), j], 0).astype(np.float64),
    })  # fmt: skip
    c._cache[key] = out
    return out


def _an78_resp(c: Ctx, thr: float = -3.0, w: int = 2, post: bool = False, named: bool = False,
               half: bool = False):  # fmt: skip
    """Per shock (``_an78_shocks``): ``F`` and ``D`` (distinct brokers defending / capitulating
    with an item on the company with k in d .. d+``w``) and ``nbk`` (distinct brokers with any
    item there). ``post``: items published before the open of d (k = d, slot PRE or LATE) are
    left out, so only responses to the fall count. ``named``: named brokers only. ``half``: a
    MAINT / NOACT cut smaller than half the fall (dT > 0.5 ar[d]) counts as a defence."""
    import polars as pl

    key = f"r2an78_resp_{thr:g}_{w}_{int(post)}_{int(named)}_{int(half)}"
    if key in c._cache:
        return c._cache[key]
    S = _an78_shocks(c, thr)
    it = _an78_items(c)
    if named:
        it = it.filter(pl.col("broker") != "")
    e = (
        S.select("sid", "d", "cc", "ar")
        .with_columns(pl.int_ranges(pl.col("d"), pl.col("d") + w + 1).alias("k"))
        .explode("k")
    )
    j = e.join(it, on=["cc", "k"], how="inner")
    if post:
        j = j.filter((pl.col("k") > pl.col("d")) | (pl.col("slot") == 1))
    if half:
        sm = pl.col("cut") & (pl.col("dT") > 0.5 * pl.col("ar")) & (pl.col("a") != -1)
        j = j.with_columns((pl.col("isD") & ~sm).alias("isD"), (pl.col("isF") | sm).alias("isF"))
    g = j.group_by("sid", "bkey").agg(pl.col("isD").any(), pl.col("isF").any())
    r = g.group_by("sid").agg(
        pl.col("isF").sum().cast(pl.Int64).alias("F"), pl.col("isD").sum().cast(pl.Int64).alias("D"),
        pl.len().cast(pl.Int64).alias("nbk"),
    )  # fmt: skip
    out = (
        S.join(r, on="sid", how="left")
        .with_columns(pl.col("F", "D", "nbk").fill_null(0))
        .sort("sid")
    )
    c._cache[key] = out
    return out


def _an78_x(c: Ctx, thr: float = -3.0, w: int = 2, form: str = "def", post: bool = False,
            named: bool = False, half: bool = False, lag: int = 1,
            nbmin: float = 3.0) -> np.ndarray:  # fmt: skip
    """(T, N) seedable ``ctx.get`` array ``r2an78_x_...``: the event value at the start row
    s = d + w + ``lag`` on the shocked column; NaN where no event starts (an event value may be
    0). ``form``: "def" (F - D) / (F + D + 1) where F + D >= 1 (the catalogue); "sign" sign(F -
    D); "nr3" def, plus 0 for covered shocks (NB[d-1] >= ``nbmin``) with no item at all in the
    window (a third state); "defleg" / "capleg" def where def > 0 / < 0 only; controls: "shock"
    1 on every shock (short-term reversal after a large fall), "noresp" 1 on covered shocks with
    no item, "resp" 1 on shocks with F + D >= 1, "mag" -z[d] on shocks with F + D >= 1 (the fall's
    size on the main's events)."""

    def f():
        S = _an78_resp(c, thr, w, post, named, half)
        F = S["F"].to_numpy().astype(np.float64)
        D = S["D"].to_numpy().astype(np.float64)
        nbk = S["nbk"].to_numpy()
        resp = (F + D) >= 1
        dv = (F - D) / (F + D + 1)
        cov = (nbk == 0) & (S["nb"].to_numpy() >= nbmin)
        one = np.ones(len(F))
        v, ok = {
            "def": (dv, resp),
            "sign": (np.sign(F - D), resp),
            "nr3": (np.where(resp, dv, 0.0), resp | cov),
            "defleg": (dv, resp & (dv > 0)),
            "capleg": (dv, resp & (dv < 0)),
            "shock": (one, np.ones(len(F), dtype=bool)),
            "noresp": (one, cov),
            "resp": (one, resp),
            "mag": (-S["z"].to_numpy(), resp),
        }[form]
        s = S["d"].to_numpy() + w + lag
        ok = ok & (s < c.p.T)
        out = np.full(c.p.ret.shape, np.nan, dtype=np.float32)
        out[s[ok], S["col"].to_numpy()[ok]] = v[ok]
        return out

    key = f"r2an78_x_{thr:g}_{w}_{form}_{int(post)}_{int(named)}_{int(half)}_{lag}_{nbmin:g}"
    return c.get(key, f)


def _an78_place(x: np.ndarray, H: int, zero_live: bool = False) -> np.ndarray:
    """``DECAY(x, s, H)`` of the event values ``x`` (NaN = no event; overlaps summed). With
    ``zero_live`` an event of value 0 is live (finite 0, e.g. the third state); otherwise it is
    no event, as in ``_place``. NaN where nothing is live."""
    ev = np.isfinite(x) if zero_live else (np.isfinite(x) & (x != 0))
    xv = np.where(ev, x, 0).astype(np.float32)
    out = np.zeros(x.shape, dtype=np.float32)
    live = np.zeros(x.shape, dtype=bool)
    for a in range(H):
        wt = np.float32(1.0 - a / H)
        if a == 0:
            out += wt * xv
            live |= ev
        else:
            out[a:] += wt * xv[:-a]
            live[a:] |= ev[:-a]
    return np.where(live, out, np.float32(np.nan)).astype(np.float32)


def _an78(
    c: Ctx,
    *,
    H: int = 21,
    size: str | None = None,
    ungated: bool = False,
    **kw,
) -> np.ndarray:
    """AN78 score: DECAY(``_an78_x(**kw)``, s, ``H``) (s = d + w + lag); the third state
    ("nr3") keeps its 0 events live. ``size`` "small" / "large": ranks 1,001-2,000 / 1-1,000 at
    row t; fewer than 20 live universe names -> NaN; ``ungated``: every other universe name of a
    live session at 0 (register ungated)."""
    x = _an78_x(c, **kw)
    s = _an78_place(x, H, zero_live=kw.get("form") == "nr3")
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if ungated:
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _reg78(
    suffix: str,
    desc: str,
    *,
    transform: str = "z",
    gated: bool = True,
    neutral: str | None = None,
    **kw,
):
    name = B78 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an78(c, **kw)

    alpha(name, FAMILY, D78, desc, neutral, H78, transform=transform, gated=gated)(f)


_reg78(
    "",
    "Analysts defend a stock after a sharp fall (Benzinga analyst items): shock day d with z[d] = "
    "ar[d] / sigma[d] <= -3; per distinct broker with an item on the company known in d .. d+2, "
    "D = a downgrade, a target cut of 15%+ or a cut of unknown size, F = an upgrade or a "
    "maintained / no-action item with the target held or raised; def = (F - D) / (F + D + 1), "
    "DECAY(def, d+3, 21) on the shocked line; gated z",
)
_reg78("z25", "As main with the shock threshold z[d] <= -2.5", thr=-2.5)
_reg78("z4", "As main with the shock threshold z[d] <= -4", thr=-4.0)
_reg78("w1", "As main with the response window d .. d+1, DECAY from d+2", w=1)
_reg78("w5", "As main with the response window d .. d+5, DECAY from d+6", w=5)
_reg78("half", "As main with a maintained / no-action target cut smaller than half the fall (dT "
       "> 0.5 ar[d]) counted as a defence", half=True)  # fmt: skip
_reg78("nr3", "As main plus covered shocks (NB[d-1] >= 3 brokers) with no analyst item in "
       "d .. d+2 as a third state at 0 (live, between defended and capitulated)", form="nr3")  # fmt: skip
_reg78("sign", "As main with x = sign(F - D) (direction of the verdict only)", form="sign")
_reg78("post", "As main on responses only: items published before the open of d (the news that "
       "may have caused the fall) left out", post=True)  # fmt: skip
_reg78("named", "As main on named brokers only (anonymous items left out)", named=True)
_reg78("s2", "As main started one session earlier, DECAY(def, d+2, 21): items known by 15:30 of "
       "d+2 are usable at the close of d+2", lag=0)  # fmt: skip
_reg78("h10", "As main, DECAY over 10 sessions", H=10)
_reg78("h42", "As main, DECAY over 42 sessions", H=42)
_reg78("large", "As main, ranks 1-1,000 only (market cap at t-1)", size="large")
_reg78("small", "As main, ranks 1,001-2,000 only", size="small")
_reg78("mkt", "As main, market + style neutralisation (a thin event book keeps names alone in "
       "their industry)", neutral="market+style")  # fmt: skip
_reg78("ug", "As main, ungated: the shocked names against every other universe name at 0",
       ungated=True, gated=False)  # fmt: skip
_reg78("defleg", "Defended leg: shocks with def > 0 only, against every other universe name at 0 "
       "(ungated z), DECAY 21", form="defleg", ungated=True, gated=False)  # fmt: skip
_reg78("capleg", "Capitulated leg: shocks with def < 0 only, against every other universe name "
       "at 0 (ungated z), DECAY 21", form="capleg", ungated=True, gated=False)  # fmt: skip
_reg78("ctrl_shock", "Control: every shock (z[d] <= -3) at +1, DECAY(1, d+3, 21), against every "
       "other universe name at 0 (short-term reversal after a large fall)", form="shock",
       ungated=True, gated=False)  # fmt: skip
_reg78("ctrl_noresp", "Control: covered shocks (NB[d-1] >= 3) with no analyst item in d .. d+2 at "
       "+1, against every other universe name at 0", form="noresp", ungated=True,
       gated=False)  # fmt: skip
_reg78("ctrl_resp", "Control: shocks with a defending or capitulating broker at +1 whatever the "
       "verdict, against every other universe name at 0", form="resp", ungated=True,
       gated=False)  # fmt: skip
_reg78("ctrl_mag", "Control: the main's events scored by the size of the fall (-z[d]) instead of "
       "the verdict, gated z (is the verdict a proxy for the fall?)", form="mag")  # fmt: skip

# Added after the doubt test (scratch event study, before any evaluation): the verdict is priced on
# d+1 (defended minus capitulated +0.92%, t 9.9) and d+2 (+0.30%, t 2.8), then nothing (d+3 -0.03%;
# d+4 .. d+24 -0.24%, t -1.0). The earliest legal start: responses known by 15:30 of d+1 (k in
# d .. d+1), traded from the close of d+1, so that d+2 is earned; and its short-hold twin.
_reg78("w1s", "As main with the response window d .. d+1 and the start at d+1: DECAY(def, d+1, 21) "
       "(items known by 15:30 of d+1)", w=1, lag=0)  # fmt: skip
_reg78("w1s_h5", "As w1s, DECAY over 5 sessions", w=1, lag=0, H=5)

# Added after batches 1-5 (ex) and a second event study: the catalogue form is negative (-0.36;
# defended falls do worse than capitulated ones after d+3), while shocks with any verdict rebound
# against the universe (``__ctrl_resp`` 0.69; no response 0.00). Within responders, verdicts the
# price has already followed by 15:30 of d+2 reverse (FM slope on def -0.73, t -2.2, d+3 .. d+23)
# and the others do not (+0.30, t 0.6): AN1's tape verdict. The verdict book split by the price's
# reaction, and the plateau of the responded-fall reversal.


def _an78_move(c: Ctx, back: int) -> np.ndarray:
    """(T, N) seedable ``ctx.get`` array ``r2an78_move_{back}``: the industry-adjusted move from
    the close of t-``back`` to 15:30 of t (G3 ar of sessions t-back+1 .. t-1 plus the 15:30
    move of t), over sigma[t]; known at the decision of t."""

    def f():
        cs = np.cumsum(np.nan_to_num(_ar(c)).astype(np.float64), axis=0)
        mv = np.zeros(cs.shape, dtype=np.float64)
        if back >= 2:
            mv[back:] = cs[back - 1 : -1] - cs[:-back]
        sg = _sig(c).astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            out = mv / sg + np.nan_to_num(_z1530(c), nan=0.0)
        return np.where(np.isfinite(out), out, 0.0).astype(np.float32)

    return c.get(f"r2an78_move_{back}", f)


def _an78m(c: Ctx, *, react: tuple[float, float], H: int = 21, **kw) -> np.ndarray:
    """AN78 score on the events whose verdict the price has (not) followed: sign(x) * the move
    from the close of d to 15:30 of the start row s (``_an78_move(s - d)``) in [lo, hi); then
    as ``_an78`` (DECAY over ``H``, gated, fewer than 20 live names -> NaN)."""
    x = _an78_x(c, **kw)
    back = kw.get("w", 2) + kw.get("lag", 1)
    vm = np.sign(x) * _an78_move(c, back)
    x = np.where((vm >= react[0]) & (vm < react[1]), x, np.float32(np.nan)).astype(np.float32)
    return _min_live(c, _an78_place(x, H)).astype(np.float32)


def _reg78m(suffix: str, desc: str, **kw):
    name = B78 + f"__{suffix}"

    def f(p, c):
        return _an78m(c, **kw)

    alpha(name, FAMILY, D78, desc, None, H78, transform="z", gated=True)(f)


_reg78m("muted", "As main started at d+2 (items known by 15:30 of d+2) on the verdicts the price has "
        "not followed: sign(def) * (ar[d+1] + the 15:30 move of d+2) / sigma[d+2] < 0, DECAY 21",
        w=2, lag=0, react=(-99.0, 0.0))  # fmt: skip
_reg78m("ctrl_conf", "Contrast: as muted on the verdicts the price has already followed (sign(def) * "
        "move >= 0), DECAY 21", w=2, lag=0, react=(0.0, 99.0))  # fmt: skip
_reg78("resp_post", "As ctrl_resp on responses only (items published before the open of d left "
       "out): shocks with a defending or capitulating broker at +1, ungated", form="resp",
       post=True, ungated=True, gated=False)  # fmt: skip
_reg78("resp_mkt", "As ctrl_resp, market + style neutralisation", form="resp", ungated=True,
       gated=False, neutral="market+style")  # fmt: skip
_reg78("resp_h10", "As ctrl_resp, DECAY over 10 sessions", form="resp", ungated=True,
       gated=False, H=10)  # fmt: skip
_reg78("resp_h42", "As ctrl_resp, DECAY over 42 sessions", form="resp", ungated=True,
       gated=False, H=42)  # fmt: skip
_reg78("resp_large", "As ctrl_resp, ranks 1-1,000 only", form="resp", ungated=True, gated=False,
       size="large")  # fmt: skip
_reg78("resp_small", "As ctrl_resp, ranks 1,001-2,000 only", form="resp", ungated=True,
       gated=False, size="small")  # fmt: skip


# =========================================================================== AN79
# AN79 ``sr_confirmed_move``: a large move that analysts confirm (several brokers' signed items the
# same way within two days) is about fundamentals and continues; a large move no analyst reacts
# to, in a stock they cover, is more likely liquidity or sentiment, and reverts. Report:
# docs/alpha_research/reports/analyst_actions/AN79.md.
#
# Shock day d: |z[d]| >= 2.5 (G3 z = ar[d] / sigma[d], a full-day move known after the close of d)
# on a universe line at d; s = sign(z[d]). Responses: IT items on the company with k in d .. d+2
# (each known by 15:30 of its k <= d+2). Per distinct broker (anonymous rows: one broker per
# company-session, as AN78), the broker is in Cs if any of its items has e = s and in Co if any has
# e = -s (G1 signed item); conf = |Cs| - |Co|. x = s * min(conf, 5) / 2 if conf >= 2 (confirmed);
# x = -0.5 s if NB[d-1] >= 4 and the company has no item at all in d .. d+2 (unconfirmed,
# covered); otherwise no event. DECAY(x, d+3, 21) on the shocked line: first traded at the close
# of d+3, so no input is later than 15:30 of d+2. Overlaps summed; NaN where nothing is live;
# sessions with fewer than 20 live universe names NaN. Gated, transform "z". New helpers only
# (``_an79_*``); the shared ones (``_it``, ``_z``, ``_nb``, ``_company``, ``_art_first``,
# ``_place``, ``_small``, ``_min_live``) are used unchanged.

D79 = "AN79"
H79 = "weeks"
B79 = "r2_an79_sr_confirmed_move"


def _an79_items(c: Ctx):
    """IT rows for AN79 (polars, cached): ``cc``, ``k``, ``slot``, ``broker``, ``bkey`` (the
    broker, or "~<k>" for the one anonymous broker of a company-session) and ``e`` (G1 signed
    item: a for a rating change, else pt_dir)."""
    import polars as pl

    key = "r2an79_items"
    if key in c._cache:
        return c._cache[key]
    out = _it(c).with_columns(
        pl.when(pl.col("broker") != "").then(pl.col("broker"))
        .otherwise(pl.lit("~") + pl.col("k").cast(pl.String)).alias("bkey"),
    ).select("cc", "k", "slot", "broker", "bkey", "e")  # fmt: skip
    c._cache[key] = out
    return out


def _an79_shocks(c: Ctx, thr: float = 2.5):
    """Shock days (polars, cached): one row per universe line and session d with |z[d]| >=
    ``thr`` (z: G3, clipped at +-6): ``sid``, ``d``, ``col``, ``cc``, ``z``, ``s`` (sign of z),
    ``nb`` (NB[d-1]: distinct brokers with an item over the 252 sessions to d-1), and the shock's
    news flags from non-analyst articles (at most two tickers) on the company with known row in
    d-1 .. d (published from 15:30 of d-2 to 15:30 of d): ``news`` (any such article) and ``ern``
    (one in the earnings / guidance channels: G7's proxy for a results day)."""
    import polars as pl

    key = f"r2an79_shocks_{thr:g}"
    if key in c._cache:
        return c._cache[key]
    z = _z(c)
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero((np.abs(z) >= thr) & c.univ)
    nb = _nb(c)
    S = pl.DataFrame({
        "sid": np.arange(len(d), dtype=np.int64), "d": d.astype(np.int64),
        "col": j.astype(np.int64), "cc": _company(c.p, d, j),
        "z": z[d, j].astype(np.float64),
        "nb": np.where(d >= 1, nb[np.maximum(d - 1, 0), j], 0).astype(np.float64),
    }).with_columns(pl.col("z").sign().cast(pl.Int8).alias("s"))  # fmt: skip
    g = _art_first(c).select(
        "cc", "kr", pl.lit(True).alias("nw"), pl.col("n_ern").is_not_null().alias("er")
    )
    fl = (
        S.select("sid", "cc", "d")
        .with_columns(pl.int_ranges(pl.col("d") - 1, pl.col("d") + 1).alias("kr"))
        .explode("kr")
        .join(g, on=["cc", "kr"], how="inner")
        .group_by("sid")
        .agg(pl.col("nw").any().alias("news"), pl.col("er").any().alias("ern"))
    )
    out = (
        S.join(fl, on="sid", how="left")
        .with_columns(pl.col("news", "ern").fill_null(False))
        .sort("sid")
    )
    c._cache[key] = out
    return out


def _an79_resp(c: Ctx, thr: float = 2.5, w: int = 2, sub: str = "all", named: bool = False):
    """Per shock (``_an79_shocks``): ``Cs`` / ``Co`` (distinct brokers with an item of signed
    value e = s / e = -s on the company with k in d .. d+``w``), ``conf`` = Cs - Co, and ``nbk``
    (distinct brokers with any item there; always all items, whatever ``sub`` / ``named``).
    ``sub`` selects the items that count for Cs / Co: "all"; "post" (items published before the
    open of d, i.e. k = d with slot PRE or LATE, left out: responses to the move only); "pre"
    (those items only: news that may have caused the move). ``named``: named brokers only for
    Cs / Co."""
    import polars as pl

    key = f"r2an79_resp_{thr:g}_{w}_{sub}_{int(named)}"
    if key in c._cache:
        return c._cache[key]
    S = _an79_shocks(c, thr)
    it = _an79_items(c)
    e = (
        S.select("sid", "d", "cc", "s")
        .with_columns(pl.int_ranges(pl.col("d"), pl.col("d") + w + 1).alias("k"))
        .explode("k")
    )
    j = e.join(it, on=["cc", "k"], how="inner")
    nbk = j.group_by("sid").agg(pl.col("bkey").n_unique().cast(pl.Int64).alias("nbk"))
    pre = (pl.col("k") == pl.col("d")) & (pl.col("slot") != 1)
    if sub == "post":
        j = j.filter(~pre)
    elif sub == "pre":
        j = j.filter(pre)
    if named:
        j = j.filter(pl.col("broker") != "")
    g = j.group_by("sid", "bkey").agg(
        (pl.col("e") == pl.col("s")).any().alias("cs"),
        (pl.col("e") == -pl.col("s")).any().alias("co"),
    )
    r = g.group_by("sid").agg(
        pl.col("cs").sum().cast(pl.Int64).alias("Cs"), pl.col("co").sum().cast(pl.Int64).alias("Co")
    )
    out = (
        S.join(nbk, on="sid", how="left")
        .join(r, on="sid", how="left")
        .with_columns(pl.col("nbk", "Cs", "Co").fill_null(0))
        .with_columns((pl.col("Cs") - pl.col("Co")).alias("conf"))
        .sort("sid")
    )
    c._cache[key] = out
    return out


def _an79_x(
    c: Ctx,
    thr: float = 2.5,
    w: int = 2,
    form: str = "cat",
    sub: str = "all",
    named: bool = False,
    ern: bool | None = None,
    news: bool | None = None,
    cmin: int = 2,
    nbmin: float = 4.0,
    lag: int = 1,
    side: int = 0,
) -> np.ndarray:
    """(T, N) seedable ``ctx.get`` array ``r2an79_x_...``: the event value at the start row
    s = d + w + ``lag`` on the shocked column; NaN where no event starts. Confirmed: conf >=
    ``cmin``; unconfirmed: no item at all in d .. d+w and NB[d-1] >= ``nbmin``. ``form``: "cat"
    (catalogue: s min(conf, 5) / 2 confirmed, -0.5 s unconfirmed); "conf" / "unc" (one leg);
    "sign" (s / -s); "nbdiv" (confirmed 2.5 s min(conf / max(NB[d-1], 1), 1)); "net" (|conf| >=
    cmin: s clip(conf, -5, 5) / 2, so analysts against the move count too); controls: "att"
    (the brokers with any item, nbk >= cmin, in place of conf: attention, not direction) and
    "shock" (s on every shock: does a large move continue at all?). ``ern`` / ``news``: shocks
    with (True) or without (False) the flag only. ``side`` +1 / -1: up / down moves only."""

    def f():
        S = _an79_resp(c, thr, w, sub, named)
        s = S["s"].to_numpy().astype(np.float64)
        conf = S["conf"].to_numpy().astype(np.float64)
        nbk = S["nbk"].to_numpy().astype(np.float64)
        nb = S["nb"].to_numpy()
        cf = conf >= cmin
        unc = (nbk == 0) & (nb >= nbmin)
        xc = s * np.minimum(conf, 5) / 2
        xu = -0.5 * s
        if form == "cat":
            v, ok = np.where(cf, xc, xu), cf | unc
        elif form == "conf":
            v, ok = xc, cf
        elif form == "unc":
            v, ok = xu, unc
        elif form == "sign":
            v, ok = np.where(cf, s, -s), cf | unc
        elif form == "nbdiv":
            v, ok = np.where(cf, 2.5 * s * np.minimum(conf / np.maximum(nb, 1), 1), xu), cf | unc
        elif form == "net":
            a = np.abs(conf) >= cmin
            v, ok = np.where(a, s * np.clip(conf, -5, 5) / 2, xu), a | unc
        elif form == "att":
            a = nbk >= cmin
            v, ok = np.where(a, s * np.minimum(nbk, 5) / 2, xu), a | unc
        elif form == "shock":
            v, ok = s, np.ones(len(s), dtype=bool)
        else:
            raise ValueError(form)
        if ern is not None:
            ok = ok & (S["ern"].to_numpy() == ern)
        if news is not None:
            ok = ok & (S["news"].to_numpy() == news)
        if side:
            ok = ok & (s == side)
        st = S["d"].to_numpy() + w + lag
        ok = ok & (st < c.p.T)
        out = np.full(c.p.ret.shape, np.nan, dtype=np.float32)
        out[st[ok], S["col"].to_numpy()[ok]] = v[ok]
        return out

    key = (
        f"r2an79_x_{thr:g}_{w}_{form}_{sub}_{int(named)}_{ern}_{news}_{cmin}_{nbmin:g}_{lag}_{side}"
    )
    return c.get(key, f)


def _an79(
    c: Ctx,
    *,
    H: int = 21,
    size: str | None = None,
    ungated: bool = False,
    **kw,
) -> np.ndarray:
    """AN79 score: DECAY(``_an79_x(**kw)``, s, ``H``) (s = d + w + lag). ``size`` "small" /
    "large": ranks 1,001-2,000 / 1-1,000 at row t; fewer than 20 live universe names -> NaN;
    ``ungated``: every other universe name of a live session at 0 (register ungated)."""
    s = _place(_an79_x(c, **kw), H)
    if size is not None:
        sm = _small(c)
        s = np.where(sm if size == "small" else (~sm & c.univ), s, np.float32(np.nan))
    s = _min_live(c, s)
    if ungated:
        day = np.isfinite(s).any(axis=1)[:, None]
        s = np.where(np.isfinite(s), s, np.where(day & c.univ, np.float32(0), np.nan))
    return s.astype(np.float32)


def _reg79(
    suffix: str,
    desc: str,
    *,
    transform: str = "z",
    gated: bool = True,
    neutral: str | None = None,
    **kw,
):
    name = B79 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _an79(c, **kw)

    alpha(name, FAMILY, D79, desc, neutral, H79, transform=transform, gated=gated)(f)


_reg79(
    "",
    "Large moves that analysts confirm continue, those they ignore revert (Benzinga analyst "
    "items): shock day d with |z[d]| = |ar[d]| / sigma[d] >= 2.5, s = sign(z[d]); conf = distinct "
    "brokers with a signed item (rating change, else target direction) equal to s minus those "
    "with -s, items known in d .. d+2; x = s min(conf, 5) / 2 if conf >= 2, x = -0.5 s if "
    "NB[d-1] >= 4 brokers and no item at all in d .. d+2; DECAY(x, d+3, 21) on the shocked line; "
    "gated z",
)
_reg79("z2", "As main with the shock threshold |z[d]| >= 2", thr=2.0)
_reg79("z3", "As main with the shock threshold |z[d]| >= 3", thr=3.0)
_reg79("conf", "Confirmed leg only: x = s min(conf, 5) / 2 where conf >= 2", form="conf")
_reg79("unc", "Unconfirmed leg only: x = -0.5 s on covered shocks with no item", form="unc")
_reg79("nbdiv", "As main with the confirmed weight 2.5 s min(conf / NB[d-1], 1) (the share of "
       "the stock's brokers that confirm)", form="nbdiv")  # fmt: skip
_reg79("sign", "As main with equal weights: s confirmed, -s unconfirmed", form="sign")
_reg79("net", "As main with brokers against the move counted: x = s clip(conf, -5, 5) / 2 where "
       "|conf| >= 2", form="net")  # fmt: skip
_reg79("c1", "As main with one net confirming broker enough (conf >= 1: x = 0.5 s)", cmin=1)
_reg79("post", "As main with conf counted on responses only: items published before the open "
       "of d (the news that may have caused the move) left out", sub="post")  # fmt: skip
_reg79("pre", "Contrast: as main with conf counted on the items published before the open of d "
       "only (the likely cause of the move, not a response)", sub="pre")  # fmt: skip
_reg79("named", "As main with conf counted on named brokers only", named=True)
_reg79("noern", "As main on shocks without an earnings / guidance article known in d-1 .. d",
       ern=False)  # fmt: skip
_reg79("ern", "As main on shocks with an earnings / guidance article known in d-1 .. d only "
       "(overlaps post-earnings drift)", ern=True)  # fmt: skip
_reg79("unc_nonews", "Unconfirmed leg on shocks without any non-analyst article known in d-1 .. "
       "d (no news, no analyst: liquidity or sentiment)", form="unc", news=False)  # fmt: skip
_reg79("unc_news", "Contrast: unconfirmed leg on shocks with a non-analyst article known in "
       "d-1 .. d", form="unc", news=True)  # fmt: skip
_reg79("s2", "As main started one session earlier, DECAY(x, d+2, 21): items known by 15:30 of "
       "d+2 are usable at the close of d+2", lag=0)  # fmt: skip
_reg79("h10", "As main, DECAY over 10 sessions", H=10)
_reg79("h42", "As main, DECAY over 42 sessions", H=42)
_reg79("large", "As main, ranks 1-1,000 only (market cap at t-1)", size="large")
_reg79("small", "As main, ranks 1,001-2,000 only", size="small")
_reg79("mkt", "As main, market + style neutralisation (a thin event book keeps names alone in "
       "their industry)", neutral="market+style")  # fmt: skip
_reg79("ug", "As main, ungated: the shocked names against every other universe name at 0",
       ungated=True, gated=False)  # fmt: skip
_reg79("ctrl_att", "Control: as main with the brokers with any item (attention) in place of the "
       "net confirming brokers: x = s min(nbk, 5) / 2 where nbk >= 2", form="att")  # fmt: skip
_reg79("ctrl_shock", "Control: x = s on every shock (|z[d]| >= 2.5), DECAY(x, d+3, 21), gated z: "
       "does a large move continue or revert without analysts?", form="shock")  # fmt: skip

# Added after the doubt test (scratch event study, before any evaluation): confirmation is priced on
# d+1 .. d+3 (CONF - UNC +0.94%, t 8.6; d+1 +0.74%, t 9.3), then nothing (d+4 .. d+24 -0.07%).
# Confirmed up moves keep drifting against uncovered ones (d+4 .. d+45 +1.02%, t 3.1), while
# confirmed down moves rebound (-0.92%, t -1.9). The two sides separately, and the confirmed up
# leg against the universe over the 42-session horizon the event study shows.
_reg79("up", "As main on up moves only (z[d] >= 2.5)", side=1)
_reg79("dn", "As main on down moves only (z[d] <= -2.5)", side=-1)
_reg79("conf_up_ug", "Confirmed up moves only (conf >= 2, x = min(conf, 5) / 2), DECAY 42, against "
       "every other universe name at 0 (ungated z)", form="conf", side=1, H=42, ungated=True,
       gated=False)  # fmt: skip

# Added after batches 1-6 (ex): the main is 0.86 correlated with the direction-free attention control
# (``__ctrl_att``) and has no residual after 1-day, 5-day and 1-month reversal; the expressions
# that keep something are the earlier start (``__s2``, which earns d+3: CONF - UNC +0.09%, t 2.0,
# UNC -0.06% that day) and the lower threshold (``__z2``). Their combination, the earliest legal
# start (responses known by 15:30 of d+1, earning d+2 and d+3), and the plateau around them.
_reg79("z2_s2", "As main with |z[d]| >= 2 and the start at d+2 (DECAY(x, d+2, 21))", thr=2.0, lag=0)
_reg79("z175_s2", "As z2_s2 with |z[d]| >= 1.75", thr=1.75, lag=0)
_reg79("w1s", "As main with the response window d .. d+1 and the start at d+1: DECAY(x, d+1, 21) "
       "(items known by 15:30 of d+1)", w=1, lag=0)  # fmt: skip
_reg79("z2_w1s", "As w1s with |z[d]| >= 2", thr=2.0, w=1, lag=0)
_reg79("s2_h42", "As s2, DECAY over 42 sessions", lag=0, H=42)
_reg79("z2_s2_h42", "As z2_s2, DECAY over 42 sessions", thr=2.0, lag=0, H=42)
_reg79("z2_s2_large", "As z2_s2, ranks 1-1,000 only (market cap at t-1)", thr=2.0, lag=0,
       size="large")  # fmt: skip
_reg79("z2_s2_mkt", "As z2_s2, market + style neutralisation", thr=2.0, lag=0,
       neutral="market+style")  # fmt: skip

# Added after the post-hoc batch and a third event study: at the windows a d+2 start earns, the
# confirmed-minus-unconfirmed sort is flat (|z| >= 2: d+3 .. d+23 +0.07%, t 0.4) and unconfirmed
# moves revert no more than uncovered ones, yet ``__z2_s2`` earns 0.88. Its legs and its two
# direction-free controls at the same threshold and timing: where does the P&L come from?
_reg79("z2_s2_unc", "Unconfirmed leg of z2_s2: x = -0.5 s on covered shocks (|z[d]| >= 2) with no "
       "item, DECAY(x, d+2, 21)", form="unc", thr=2.0, lag=0)  # fmt: skip
_reg79("z2_s2_conf", "Confirmed leg of z2_s2: x = s min(conf, 5) / 2 where conf >= 2 (|z[d]| >= 2), "
       "DECAY(x, d+2, 21)", form="conf", thr=2.0, lag=0)  # fmt: skip
_reg79("z2_s2_ctrl_shock", "Control for z2_s2: x = s on every shock (|z[d]| >= 2), DECAY(x, d+2, 21), "
       "gated z", form="shock", thr=2.0, lag=0)  # fmt: skip
_reg79("z2_s2_ctrl_att", "Control for z2_s2: the brokers with any item (attention) in place of conf, "
       "x = s min(nbk, 5) / 2 where nbk >= 2, -0.5 s unconfirmed (|z[d]| >= 2), DECAY(x, d+2, 21)",
       form="att", thr=2.0, lag=0)  # fmt: skip
