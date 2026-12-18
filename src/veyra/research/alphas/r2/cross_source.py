"""Round-2 alphas from the cross-source catalogue (docs/alpha_research/ideas/cross_source.md).

One section per thesis; each keeps its own helpers and ``ctx.get`` keys (prefix ``r2xs<id>_``).

Benzinga news is licensed for individual use: nothing here reads or keeps headline or article
text. Only article ids, timestamps, ticker links and channel labels are used (counts).
"""

from __future__ import annotations

import datetime as _dt

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "XS"
_LAST = _dt.date(2023, 12, 31)  # never read 2024+ (decision 9)


# =========================================================================== XS11
# XS11 ``filing_without_news_and_news_without_filing``: attention and materiality checked
# against each other. Report: docs/alpha_research/reports/cross_source/XS11.md.
# (i) A hard non-earnings 8-K that no article covered is unattended: its reaction is
#     incomplete and drifts (DellaVigna-Pollet in spirit).
# (ii) A hard-channel article with a large move that no 8-K follows within the four-business-
#     day deadline was, by the firm's own judgement, not material: the move fades.
#
# Data (both ready): the SEC filing index (``filings.parquet``, per CIK, 8-K items and EDGAR
# acceptance time; CIK -> security through ``veyra.sec.insider.with_security``) and Benzinga
# article x ticker links with channels (``news_tickers.parquet`` / ``news.parquet``: ids,
# timestamps, tickers, channels only). Both read only up to min(panel end, 2023-12-31).
#
# Timing (decision 1, catalogue X0/X2). Two alignments, both from the item's own timestamp:
# - K rows ("known"): the first session whose 15:30 cut-off (12:30 on early closes) is at or
#   after the item; usable in that row. Filings: ``events.known_expr``.
# - R rows: the session whose close-to-close return window (16:00 of t-1, 16:00 of t] holds
#   the item (13:00 on early closes). An R-row array at row k holds items published after the
#   15:30 cut-off of k, so it is only ever used delayed: row k from row k+1.
# Every table-built array is a ``ctx.get`` key, so a leak test can seed it: R-row arrays as
# post-cut-off inputs, K-row arrays as known inputs (see the report for the seeded checks).
#
# Returns (catalogue X1): ar = ret (``ret_suspect`` bars dropped) minus the equal-weighted mean
# of members of the same 2-digit SIC (8+ names, else all members); sigma63 = std of ar over the
# 63 sessions before; z = ar / sigma63 (an event-row quantity: z[k] is usable from row k+1).
# The FL convention clips the filing reaction z0 at +-3; the article move of (ii) at +-6.
#
# Painting (X12): DECAY(x, s, H) = x (1 - (t - s)/H) in rows s .. s+H-1, HOLD(x, s, H) = x in
# the same rows; a newer event of a security replaces the older one. Names with no live event
# are outside the gate (neutral 0 with ``gated=True``); sessions with fewer than 30 live names
# have no score. Look-back: at most 63 (sigma) + 5 (windows) + 63 (hold) sessions.

D11 = "XS11"
H11 = "weeks"
_F8H = (
    "1.01", "1.02", "1.03", "2.01", "2.03", "2.04", "2.05", "2.06", "3.01", "3.02", "3.03",
    "4.01", "4.02", "5.01", "5.02",
)  # fmt: skip
_WRAP = ("markets", "movers", "pre-market outlook", "after-hours center")
_CORP = (
    "earnings", "guidance", "m&a", "m\\u0026a", "asset sales", "offerings", "financing",
    "buybacks", "dividends", "stock split", "management", "contracts", "fda", "legal",
)  # fmt: skip
_XS11_DATA: dict[tuple, dict] = {}


def _panel_key(p) -> tuple:
    from veyra.research.alphas.base import price_tag

    return (p.T, p.N, str(p.dates[0]), str(p.dates[-1]), p.ids[0], p.ids[-1], price_tag(p))


def _cut_rows(p, ts) -> tuple[np.ndarray, np.ndarray]:
    """(K row, R row) of New York timestamps ``ts`` (a polars datetime series in UTC): the K
    row is the first session whose cut-off (15:30, 12:30 on early closes) is at or after the
    item, the R row the first session whose close (16:00, 13:00) is at or after it."""
    import polars as pl

    from veyra.qa.nyse_calendar import early_closes

    dts = p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    ny = ts.dt.convert_time_zone("America/New_York")
    pdate = ny.dt.date().to_numpy().astype("datetime64[D]")
    mins = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    early = early_closes(d0.year - 1, d1.year + 1)
    is_early = np.isin(pdate, np.array(sorted(early), dtype="datetime64[D]"))
    cut = np.where(is_early, 12 * 60 + 30, 15 * 60 + 30)
    close = np.where(is_early, 13 * 60, 16 * 60)
    one = np.timedelta64(1, "D")
    kr = np.searchsorted(dts, np.where(mins >= cut, pdate + one, pdate), side="left")
    rr = np.searchsorted(dts, np.where(mins >= close, pdate + one, pdate), side="left")
    return kr.astype(np.int64), rr.astype(np.int64)


def _lay(p, rows: np.ndarray, cols: np.ndarray) -> np.ndarray:
    ok = (rows >= 0) & (rows < p.T) & (cols >= 0)
    out = np.zeros((p.T, p.N), dtype=np.float32)
    np.add.at(out, (rows[ok], cols[ok]), np.float32(1.0))
    return out


def _xs11_filings(p) -> dict[str, np.ndarray]:
    """8-K panels (T, N) float32, counts of distinct filings (``accn``) per security:
    - ``h_k``: original 8-Ks with an item in the hard set f8H and no item 2.02, at the K row;
    - ``h502_k``: the same whose only hard item is 5.02 (officer or director change);
    - ``e_r``: 8-Ks with item 2.02 (earnings release), at the R row;
    - ``any_r``: every 8-K and 8-K/A, at the R row.
    An 8-K's known session is ``veyra.sec.events.known_expr`` (acceptance before 15:30, never
    before the filing date); its R row is the session whose return window holds the
    acceptance time (never before the filing date either)."""
    import polars as pl

    from veyra.sec import filings as sec_filings
    from veyra.sec.events import known_expr
    from veyra.sec.insider import with_security

    key = _panel_key(p)
    if key in _XS11_DATA and "h_k" in _XS11_DATA[key]:
        return _XS11_DATA[key]
    d0 = p.dates[0].astype("datetime64[D]").item() - _dt.timedelta(days=10)
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    f = (
        sec_filings.load(per_cik=True, columns=["cik", "accn", "filed", "accepted", "form", "items"])
        .filter(pl.col("form").is_in(["8-K", "8-K/A"]) & (pl.col("filed") <= end)
                & (pl.col("filed") >= d0) & pl.col("accepted").is_not_null())
        .with_columns(known_expr().alias("known"))
        .filter(pl.col("known") <= end)
        .rename({"cik": "issuer_cik"})
    )  # fmt: skip
    f = with_security(f).unique(["security_id", "accn"])
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in f["security_id"].to_list()], dtype=np.int64)
    _, rr = _cut_rows(p, f["accepted"])
    # never before the filing date (a few filings are accepted days before dissemination)
    rfl = np.searchsorted(p.dates.astype("datetime64[D]"),
                          f["filed"].to_numpy().astype("datetime64[D]"), side="left")  # fmt: skip
    rr = np.maximum(rr, rfl)
    kr = np.searchsorted(p.dates.astype("datetime64[D]"),
                         f["known"].to_numpy().astype("datetime64[D]"), side="left")  # fmt: skip
    items = f["items"].fill_null("").str.split(",")
    hard_set = set(_F8H)
    hard = np.array([bool(hard_set.intersection(x)) for x in items.to_list()])
    h502 = np.array([hard_set.intersection(x) == {"5.02"} for x in items.to_list()])
    earn = f["items"].fill_null("").str.contains("2.02", literal=True).to_numpy()
    orig = (f["form"] == "8-K").to_numpy()
    out = {
        "h_k": _lay(p, kr[orig & hard & ~earn], col[orig & hard & ~earn]),
        "h502_k": _lay(p, kr[orig & h502 & ~earn], col[orig & h502 & ~earn]),
        "e_r": _lay(p, rr[orig & earn], col[orig & earn]),
        "any_r": _lay(p, rr, col),
    }
    _XS11_DATA.setdefault(key, {}).update(out)
    return _XS11_DATA[key]


def _xs11_news(p) -> dict[str, np.ndarray]:
    """Benzinga article panels (T, N) float32, counts of articles per security (an article on
    one share class counts for every line of the same CIK; ``id_lag_days`` > 7 dropped; LIST
    = 6+ tickers or a WRAP channel):
    - ``x_r``: non-LIST articles at the R row; ``all_r``: every article at the R row;
    - ``c_r``: non-LIST articles in a CORP (hard corporate) channel at the R row (``nHARD``);
    - ``ern_r``: NARROW (1-2 tickers) articles in the earnings channel at the R row;
    - ``x_k``: non-LIST articles at the K row (never before Benzinga's own ``known``)."""
    import polars as pl

    from veyra import config

    key = _panel_key(p)
    if key in _XS11_DATA and "x_r" in _XS11_DATA[key]:
        return _XS11_DATA[key]
    dts = p.dates.astype("datetime64[D]")
    d0 = dts[0].item()
    d1 = min(dts[-1].item(), _LAST)
    root = config.DATA_DIR / "clean" / "benzinga"
    hi = _dt.datetime.combine(d1 + _dt.timedelta(days=1), _dt.time(), tzinfo=_dt.UTC)
    lo = _dt.datetime.combine(d0, _dt.time(), tzinfo=_dt.UTC)
    nt = (
        pl.scan_parquet(root / "news_tickers.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("published") < hi)
                & (pl.col("published") >= lo))
        .select("id", "security_id", "published", "known", "n_tickers")
        .unique(["id", "security_id"])
        .collect()
    )  # fmt: skip
    ch = (
        pl.scan_parquet(root / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select(
            "id", "id_lag_days",
            pl.col("channels").list.eval(pl.element().is_in(list(_WRAP))).list.any().alias("wrap"),
            pl.col("channels").list.eval(pl.element().is_in(list(_CORP))).list.any().alias("corp"),
            pl.col("channels").list.contains("earnings").alias("ern"),
        )
        .collect()
    )  # fmt: skip
    nt = nt.join(ch, on="id", how="inner").filter(pl.col("id_lag_days").fill_null(0) <= 7)
    kr, rr = _cut_rows(p, nt["published"])
    kr_bz = np.searchsorted(dts, nt["known"].to_numpy().astype("datetime64[D]"), side="left")
    kr = np.maximum(kr, kr_bz)
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in nt["security_id"].to_list()], dtype=np.int64)
    n = nt["n_tickers"].cast(pl.Int64).to_numpy()
    df = pl.DataFrame({
        "id": nt["id"], "kr": kr, "rr": rr, "col": col, "n": n,
        "lst": (n >= 6) | nt["wrap"].to_numpy(), "corp": nt["corp"].to_numpy(),
        "ern": nt["ern"].to_numpy(),
    }).filter(pl.col("col") >= 0)  # fmt: skip
    # share classes: an article on one line counts for every line of the same CIK
    ciks = [x if x else f"_none_{i}" for i, x in enumerate(p.cik)]
    code: dict[str, int] = {}
    cc = np.array([code.setdefault(x, len(code)) for x in ciks], dtype=np.int64)
    m = pl.DataFrame({"col": np.arange(p.N, dtype=np.int64), "cc": cc})
    df = (
        df.join(m, on="col").drop("col")
        .join(m.rename({"col": "col2"}), on="cc")
        .rename({"col2": "col"}).drop("cc")
        .unique(["id", "col"])
    )  # fmt: skip

    def lay(sel, w):
        d = df.filter(sel)
        return _lay(p, d[w].to_numpy(), d["col"].to_numpy())

    out = {
        "x_r": lay(~pl.col("lst"), "rr"),
        "all_r": lay(pl.lit(True), "rr"),
        "c_r": lay(~pl.col("lst") & pl.col("corp"), "rr"),
        "ern_r": lay((pl.col("n") <= 2) & pl.col("ern"), "rr"),
        "x_k": lay(~pl.col("lst"), "kr"),
    }
    _XS11_DATA.setdefault(key, {}).update(out)
    return _XS11_DATA[key]


def _f11(c: Ctx, k: str) -> np.ndarray:
    """Filing panel ``k`` (see ``_xs11_filings``) under the ``ctx.get`` key r2xs11_<k>."""
    return c.get(f"r2xs11_{k}", lambda: _xs11_filings(c.p)[k])


def _n11(c: Ctx, k: str) -> np.ndarray:
    """News panel ``k`` (see ``_xs11_news``) under the ``ctx.get`` key r2xs11_<k>."""
    return c.get(f"r2xs11_{k}", lambda: _xs11_news(c.p)[k])


def _grp_demean(c: Ctx, r: np.ndarray, mask: np.ndarray, min_n: int = 8) -> np.ndarray:
    """r minus the equal-weighted mean of the ``mask`` names of its 2-digit SIC that session
    (groups of ``min_n``+; otherwise the mean of all ``mask`` names). float32 out."""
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


def _ar11(c: Ctx) -> np.ndarray:
    """Industry-adjusted return of session k at row k (event row: use from k+1)."""

    def f():
        p = c.p
        return _grp_demean(c, np.where(p.suspect, np.nan, p.ret), p.member)

    return c.get("r2xs11_ar", f)


def _sig11(c: Ctx) -> np.ndarray:
    """sigma63 of row k: std of ``ar`` over k-63 .. k-1."""
    return c.get("r2xs11_sig", lambda: ops.delay(ops.ts_std(_ar11(c), 63, 40), 1))


def _z11(c: Ctx) -> np.ndarray:
    """z[k] = ar[k] / sigma63[k], clipped at +-6, at row k (event row: use from k+1)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(_ar11(c) / _sig11(c), -6, 6).astype(np.float32)

    return c.get("r2xs11_z", f)


def _z1530_11(c: Ctx) -> np.ndarray:
    """Industry-adjusted close(t-1) -> 15:30 move of t over sigma63 (through t-1), clipped at
    +-6; usable at row t."""

    def f():
        a = _grp_demean(c, c.r_1530, c.p.member)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / _sig11(c), -6, 6).astype(np.float32)

    return c.get("r2xs11_z1530", f)


def _small11(c: Ctx) -> np.ndarray:
    """Small half at row t: market-cap rank among universe names at the close of t-1 above
    1,000 (half the names on a smaller panel)."""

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

    return c.get("r2xs11_small", f)


def _win(x: np.ndarray, lo: int, hi: int) -> np.ndarray:
    """Row t: sum of the event array ``x`` over rows t-hi .. t-lo (inclusive, lo >= 0; rows
    before 0 count 0), float32. Reads only rows <= t - lo."""
    c = np.cumsum(np.nan_to_num(x), axis=0, dtype=np.float64)
    T = x.shape[0]
    out = np.zeros_like(c)
    if lo < T:
        out[lo:] = c[: T - lo]
    if hi + 1 < T:
        out[hi + 1 :] -= c[: T - hi - 1]
    out[np.abs(out) < 1e-6] = 0.0
    return out.astype(np.float32)


def _shift(x: np.ndarray, k: int) -> np.ndarray:
    """``x`` delayed ``k`` rows (bool arrays: False in the first rows; float: NaN)."""
    if x.dtype == bool:
        out = np.zeros(x.shape, dtype=bool)
        if k < x.shape[0]:
            out[k:] = x[: x.shape[0] - k]
        return out
    return ops.delay(x, k)


def _paint(start: np.ndarray, H: int, shape: str = "decay", min_live: int = 30) -> np.ndarray:
    """Event values placed at their start rows (``start``, NaN where none) painted over the
    next ``H`` rows: "decay" x (1 - age/H), "hold" x; a newer event of a name replaces its
    older one. NaN where no event is live; rows with fewer than ``min_live`` live names are
    all NaN (catalogue X12). Reads only rows <= t."""
    T, N = start.shape
    out = np.full((T, N), np.nan, dtype=np.float32)
    val = np.full(N, np.nan, dtype=np.float32)
    age = np.full(N, 10**6, dtype=np.int64)
    for t in range(T):
        age += 1
        new = np.isfinite(start[t])
        val[new] = start[t, new]
        age[new] = 0
        live = age < H
        if live.sum() < min_live:
            continue
        w = (1.0 - age[live] / H) if shape == "decay" else 1.0
        out[t, live] = val[live] * np.float32(1.0) * w
    return out


# ---- (i) hard 8-K with and without press coverage


def _xs11_i(c: Ctx, *, cover: str = "none", news: str = "x", react: str = "z0", H: int = 15,
            shape: str = "decay", items: str = "h", zmin: float = 0.0, sign: bool = False,
            small: bool | None = None, neg: bool = False) -> np.ndarray:  # fmt: skip
    """Score of part (i). Events: original non-earnings 8-Ks known on t0 with a hard item
    (``items`` "h": any f8H item; "h502": 5.02 the only hard item; "x502": hard, not 5.02
    alone), no 2.02 8-K in the return windows t0-1 .. t0+1. Coverage U: no ``news`` article
    ("x" non-LIST, "all" any) in the R-windows of t0-1 .. t0+1. ``cover``: "none" uncovered
    only (U = 1, the catalogue), "covered" covered only (the complement), "any" both (the
    base), "spread" uncovered x z0 and covered x -z0. Reaction ``react``: "z0" = z[t0] clipped
    +-3 (FL), "zc" = CAR(t0, t0+1) / (sigma63 sqrt 2) clipped +-3. Start row t0+2 (the last
    coverage window, t0+1, closes at 16:00 of t0+1), painted ``shape`` over ``H`` rows.
    ``zmin``: |reaction| floor; ``sign``: sign of the reaction only; ``small``: True small
    half only, False large half only (at the start row); ``neg``: negative reactions only."""
    ev = _f11(c, "h_k" if items == "x502" else f"{items}_k")
    if items == "x502":
        ev = ev - _f11(c, "h502_k")
    ev = ev > 0
    # at row s = t0 + 2: event on t0 = s-2; earnings in R rows t0-1 .. t0+1 = s-3 .. s-1
    ev = _shift(ev, 2) & (_win(_f11(c, "e_r"), 1, 3) == 0)
    art = _win(_n11(c, f"{news}_r"), 1, 3)
    z = _z11(c)
    if react == "z0":
        r = np.clip(ops.delay(z, 2), -3, 3)
    else:
        ar, sg = _ar11(c), _sig11(c)
        with np.errstate(invalid="ignore", divide="ignore"):
            car = ops.delay(ar, 2) + ops.delay(ar, 1)
            r = np.clip(car / (ops.delay(sg, 2) * np.float32(np.sqrt(2.0))), -3, 3)
    r = r.astype(np.float32)
    if sign:
        r = np.sign(r).astype(np.float32)
    ok = ev & np.isfinite(r)
    if zmin > 0:
        ok &= np.abs(r) >= zmin
    if neg:
        ok &= r < 0
    if small is not None:
        sm = _small11(c)
        ok &= sm if small else ~sm
    unc = art == 0
    if cover == "none":
        x = np.where(ok & unc, r, np.nan)
    elif cover == "covered":
        x = np.where(ok & ~unc, r, np.nan)
    elif cover == "spread":
        x = np.where(ok, np.where(unc, r, -r), np.nan)
    else:
        x = np.where(ok, r, np.nan)
    return _paint(x.astype(np.float32), H, shape)


def _reg_i(suffix: str, desc: str, *, transform: str = "z", **kw):
    name = "r2_xs11_uncovered_filing" + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs11_i(c, **kw)

    alpha(name, FAMILY, D11, desc, horizon=H11, transform=transform, gated=True)(f)


_reg_i("", "Part (i): a hard (f8H) non-earnings 8-K known on t0 with no non-LIST Benzinga "
       "article in the return windows of t0-1 .. t0+1; score = the day-0 reaction z0 (FL "
       "convention, clipped +-3) decayed linearly over 15 sessions from t0+2 (catalogue)")  # fmt: skip
_reg_i("covered", "Complement of (i): the same filings that had a non-LIST article in t0-1 .. "
       "t0+1; z0 decayed over 15 sessions from t0+2", cover="covered")  # fmt: skip
_reg_i("base", "Base of (i): every hard non-earnings 8-K, covered or not; z0 decayed over 15 "
       "sessions from t0+2", cover="any")  # fmt: skip
_reg_i("spread", "Uncovered filings follow z0, covered ones fade it (-z0); decayed over 15 "
       "sessions from t0+2", cover="spread")  # fmt: skip
_reg_i("nolist", "As main with U = no article of any kind (LIST articles count as coverage)",
       news="all")  # fmt: skip
_reg_i("d42", "As main, decayed over 42 sessions (a longer drift)", H=42)
_reg_i("hold21", "As main, held flat for 21 sessions", H=21, shape="hold")
_reg_i("zc", "As main with the two-day reaction CAR(t0, t0+1) / (sigma63 sqrt 2), clipped +-3",
       react="zc")  # fmt: skip
_reg_i("small", "As main, small half only (market-cap rank > 1,000 at the start row)",
       small=True)  # fmt: skip
_reg_i("large", "As main, large half only (market-cap rank <= 1,000 at the start row)",
       small=False)  # fmt: skip
_reg_i("x502", "As main without filings whose only hard item is 5.02 (officer changes)",
       items="x502")  # fmt: skip
_reg_i("only502", "As main, only filings whose only hard item is 5.02", items="h502")
_reg_i("rank", "As main with the rank transform (equal bets per live filing)",
       transform="rank")  # fmt: skip
_reg_i("sign", "As main with the sign of z0 only (direction of the reaction, not its size)",
       sign=True)  # fmt: skip
_reg_i("z1", "As main, only filings with |z0| >= 1", zmin=1.0)


@alpha("r2_xs11_uncovered_filing__early", FAMILY, D11,
       "[1530] Part (i) entered one session earlier: hard non-earnings 8-K known on t0, no "
       "2.02 in t0-1 .. t0, no non-LIST article in the return windows of t0-1 .. t0 nor known "
       "by 15:30 of t0+1; score z0 + the 15:30 move of t0+1 (clipped +-3), decayed over 15 "
       "sessions from t0+1", horizon=H11, transform="z", gated=True)  # fmt: skip
def xs11_early(p, c):
    ev = _shift(_f11(c, "h_k") > 0, 1) & (_win(_f11(c, "e_r"), 1, 2) == 0)
    unc = (_win(_n11(c, "x_r"), 1, 2) == 0) & (_n11(c, "x_k") == 0)
    r = np.clip(ops.delay(_z11(c), 1) + _z1530_11(c), -3, 3).astype(np.float32)
    x = np.where(ev & unc & np.isfinite(r), r, np.nan).astype(np.float32)
    return _paint(x, 15, "decay")


# ---- (ii) hard article with a large move and no 8-K by the deadline


def _xs11_ii(c: Ctx, *, filed: str = "none", zmin: float = 1.5, H: int = 10, lag: int = 5,
             pre: int = 0, small: bool | None = None, live: int = 30,
             hard: bool = True) -> np.ndarray:  # fmt: skip
    """Score of part (ii). Events on session k: a non-LIST CORP article in the R-window of k
    (``nHARD``), |z[k]| >= ``zmin``, not an earnings day (no 2.02 8-K and no NARROW earnings
    article in the R-windows of k-1 .. k). ``filed``: "none" no 8-K (any, amendments too)
    accepted in the R-windows of k-``pre`` .. k+``lag``-1 (the catalogue: lag 5 = by the
    fourth business day after k); "filed" at least one (the complement); "any" both (the
    base). Score -z[k] held ``H`` rows from k+``lag`` (when the filing window has closed).
    ``live``: fewest live names for a session to have a score; ``hard`` False: any move,
    with or without an article (the plain large-move reversal control)."""
    s = lag  # start row offset: event on k = t - lag
    z = ops.delay(_z11(c), s)
    hard = _shift(_n11(c, "c_r") > 0, s) if hard else np.ones(z.shape, dtype=bool)
    earn = _shift((_win(_f11(c, "e_r"), 0, 1) + _win(_n11(c, "ern_r"), 0, 1)) > 0, s)
    ok = hard & ~earn & np.isfinite(z) & (np.abs(z) >= zmin)
    if small is not None:
        sm = _small11(c)
        ok &= sm if small else ~sm
    k8 = _win(_f11(c, "any_r"), 1, s + pre) > 0  # R rows k-pre .. k+lag-1 = t-lag-pre .. t-1
    if filed == "none":
        ok &= ~k8
    elif filed == "filed":
        ok &= k8
    return _paint(np.where(ok, -z, np.nan).astype(np.float32), H, "hold", min_live=live)


def _reg_ii(suffix: str, desc: str, *, transform: str = "z", **kw):
    name = "r2_xs11_unfiled_news_move" + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs11_ii(c, **kw)

    alpha(name, FAMILY, D11, desc, horizon=H11, transform=transform, gated=True)(f)


_reg_ii("", "Part (ii): a non-LIST hard-channel (CORP) article on session k, |z[k]| >= 1.5, not "
        "an earnings day, and no 8-K accepted from k through the fourth session after k: "
        "-z[k] held 10 sessions from k+5 (catalogue)")  # fmt: skip
_reg_ii("filed", "Complement of (ii): the same moves where an 8-K was accepted by k+4; -z[k] "
        "held 10 sessions from k+5", filed="filed")  # fmt: skip
_reg_ii("base", "Base of (ii): every such hard-article move, 8-K or not; -z[k] held 10 "
        "sessions from k+5", filed="any")  # fmt: skip
_reg_ii("z1", "As (ii) with |z[k]| >= 1", zmin=1.0)
_reg_ii("z25", "As (ii) with |z[k]| >= 2.5", zmin=2.5)
_reg_ii("h20", "As (ii), held 20 sessions", H=20)
_reg_ii("pre2", "As (ii), also no 8-K in the two sessions before k (the article is not about "
        "a filing just made)", pre=2)  # fmt: skip
_reg_ii("early", "No 8-K yet: the same moves with no 8-K in the return windows of k-2 .. k, "
        "-z[k] held 10 sessions from k+1 (knowable at k+1; not the catalogue's deadline "
        "test)", lag=1, pre=2)  # fmt: skip
_reg_ii("early_base", "Every such hard-article move, -z[k] held 10 sessions from k+1 (the base "
        "of __early)", lag=1, filed="any")  # fmt: skip
_reg_ii("small", "As (ii), small half only (market-cap rank > 1,000)", small=True)
_reg_ii("large", "As (ii), large half only (market-cap rank <= 1,000)", small=False)
# batch 2 (after the diagnosis: no-8-K-before-the-article helps; the reversal runs past 10
# sessions; the large half carries it; uncovered bad news drifts while covered bad news
# reverts, and the uncovered drift sits in filings other than bare 5.02s)
_reg_ii("pre2_h20", "As __pre2 (no 8-K from k-2 through k+4), held 20 sessions", pre=2, H=20)
_reg_ii("pre5", "As (ii) with no 8-K from k-5 through k+4", pre=5)
_reg_ii("pre2_z1", "As __pre2 with |z[k]| >= 1", pre=2, zmin=1.0)
_reg_ii("pre2_live10", "As __pre2, a session needs 10 live names (not 30)", pre=2, live=10)
_reg_ii("pre2_small10", "As __pre2, small half only, 10 live names suffice", pre=2, small=True,
        live=10)  # fmt: skip
_reg_ii("pre2_large", "As __pre2, large half only", pre=2, small=False)
_reg_ii("pre2_rank", "As __pre2 with the rank transform", pre=2, transform="rank")
_reg_ii("pre2_lag3", "As __pre2 but decided at k+3: no 8-K from k-2 through k+2 (before the "
        "deadline), held 10 from k+3", pre=2, lag=3)  # fmt: skip
_reg_ii("pre2_lag8", "As __pre2 but decided at k+8: no 8-K from k-2 through k+7, held 10 from "
        "k+8", pre=2, lag=8)  # fmt: skip
_reg_ii("allmoves", "Control: every non-earnings |z[k]| >= 1.5 move with no 8-K from k-2 "
        "through k+4, article or not; -z[k] held 10 from k+5", pre=2, hard=False)  # fmt: skip
_reg_ii("allmoves_any", "Control: every non-earnings |z[k]| >= 1.5 move, -z[k] held 10 from "
        "k+5 (no article or filing condition)", filed="any", hard=False)  # fmt: skip
_reg_i("x502_hold21", "As __x502 (hard items other than a bare 5.02), held flat 21 sessions",
       items="x502", H=21, shape="hold")  # fmt: skip
_reg_i("x502_hold42", "As __x502, held flat 42 sessions", items="x502", H=42, shape="hold")
_reg_i("hold42", "As main, held flat 42 sessions", H=42, shape="hold")
_reg_i("negspread", "Negative reactions only: uncovered filings follow z0 (short), covered "
       "ones fade it (long); decayed over 15 sessions from t0+2", cover="spread",
       neg=True)  # fmt: skip
_reg_i("negspread_hold21", "As __negspread, held flat 21 sessions", cover="spread", neg=True,
       H=21, shape="hold")  # fmt: skip
_reg_i("x502_z1_hold21", "As __x502_hold21, only |z0| >= 1", items="x502", H=21,
       shape="hold", zmin=1.0)  # fmt: skip
_reg_i("covered_hold21", "Complement of __hold21: covered filings, z0 held flat 21 sessions",
       cover="covered", H=21, shape="hold")  # fmt: skip
# batch 3 (plateau and coverage checks around __x502_hold21; the filing split at the level of
# every large move)
_reg_i("x502_covered_hold21", "Complement of __x502_hold21: covered filings (hard items other "
       "than a bare 5.02), z0 held flat 21 sessions", cover="covered", items="x502", H=21,
       shape="hold")  # fmt: skip
_reg_i("x502_base_hold21", "Base of __x502_hold21: covered or not, z0 held flat 21 sessions",
       cover="any", items="x502", H=21, shape="hold")  # fmt: skip
_reg_i("x502_hold15", "As __x502_hold21, held flat 15 sessions", items="x502", H=15,
       shape="hold")  # fmt: skip
_reg_i("x502_hold30", "As __x502_hold21, held flat 30 sessions", items="x502", H=30,
       shape="hold")  # fmt: skip
_reg_ii("allmoves_filed", "Control: every non-earnings |z[k]| >= 1.5 move with an 8-K from "
        "k-2 through k+4, article or not; -z[k] held 10 from k+5", filed="filed", pre=2,
        hard=False)  # fmt: skip
