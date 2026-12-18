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


# =========================================================================== XS18
# XS18 ``ea_drift_news_silence``: a release nobody wrote about (Peress 2008 in spirit).
# Report: docs/alpha_research/reports/cross_source/XS18.md.
# The 8-K item 2.02 dates the release and XBRL gives the seasonal surprise in both halves. A
# release that no Benzinga article covered (and that has no consensus) is absorbed slowly, so
# its surprise should drift most.
#
# Events: session a where the SEC seasonal surprise ``eps_sue`` or ``revenue_sue`` takes a new
# value (``Ctx.fund``: usable from the 8-K 2.02 release, accepted before 15:30 of a, else the
# next session; quarters without a release before the 10-Q wait for it; 97% of `ex` events
# are release-dated). S = mean of the fresh components' cross-sectional z among members that
# day (clipped +-3).
# SIL: no non-LIST Benzinga article (XS11's news panels: ids, times, tickers and channels only)
# in the R rows a and a+1, so usable from a+2. NOC: no Benzinga earnings record with an EPS
# consensus whose known session is in a-5 .. a+1 (presence only, no numbers read; presence may
# have been filled in later: decision 2, see the report).
# Score from the start row s = a+2: DECAY(S (1 + SIL + 0.5 NOC), s, 40) (catalogue). Every new
# event of a name ends its older one, in the variant's subset or not. Sessions with fewer than
# 30 live names have no score (NaN). Look-back: the release history (``__neglect``, ``__abn``)
# reads at most 504 sessions before s; everything else at most 63 + 7 + the hold.

D18 = "XS18"
H18 = "1-3m"
_N18 = "r2_xs18_ea_drift_news_silence"
_XS18_BZ: dict[tuple, np.ndarray] = {}


def _cik_spread(p, rows: np.ndarray, cols: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(rows, cols) repeated on every panel line of the same CIK (share classes)."""
    ciks = [x if x else f"_none_{i}" for i, x in enumerate(p.cik)]
    code: dict[str, int] = {}
    cc = np.array([code.setdefault(x, len(code)) for x in ciks], dtype=np.int64)
    groups: dict[int, np.ndarray] = {}
    for g in np.unique(cc):
        groups[int(g)] = np.flatnonzero(cc == g)
    rr, oo = [], []
    for r, c in zip(rows, cols, strict=True):
        if c < 0:
            continue
        for c2 in groups[int(cc[c])]:
            rr.append(r)
            oo.append(c2)
    return np.array(rr, dtype=np.int64), np.array(oo, dtype=np.int64)


def _xs18_est(p) -> np.ndarray:
    """(T, N) float32: Benzinga earnings records (Q1-Q4, mapped) that carry an EPS consensus,
    counted at the session they are known (``known_best``, else ``known``), on every line of
    the security's CIK. Release dates <= min(panel end, 2023-12-31). Only the presence of the
    consensus is read."""
    import polars as pl

    from veyra import config

    key = _panel_key(p)
    if key in _XS18_BZ:
        return _XS18_BZ[key]
    dts = p.dates.astype("datetime64[D]")
    end = min(dts[-1].item(), _LAST)
    bz = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("date") <= end)
                & pl.col("fiscal_period").is_in(["Q1", "Q2", "Q3", "Q4"])
                & pl.col("estimated_eps_raw").is_not_null())
        .select("security_id", pl.coalesce("known_best", "known").alias("k"))
        .drop_nulls("k")
        .filter(pl.col("k") <= end)
        .collect()
    )  # fmt: skip
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in bz["security_id"].to_list()], dtype=np.int64)
    row = np.searchsorted(dts, bz["k"].to_numpy().astype("datetime64[D]"), side="left")
    row, col = _cik_spread(p, row, col)
    out = np.minimum(_lay(p, row, col), np.float32(1.0))
    _XS18_BZ[key] = out
    return out


def _e18(c: Ctx) -> np.ndarray:
    """Consensus records at their known row, under the ``ctx.get`` key r2xs18_est_k."""
    return c.get("r2xs18_est_k", lambda: _xs18_est(c.p))


def _chg18(x: np.ndarray) -> np.ndarray:
    """True where ``x`` takes a new finite value (differs from row t-1)."""
    prev = ops.delay(x, 1)
    return np.isfinite(x) & ~(np.isfinite(prev) & (prev == x))


def _zs18(c: Ctx, x: np.ndarray) -> np.ndarray:
    """Cross-sectional z of ``x`` among members with a value each session, clipped +-3
    (NaN off the members, and on sessions with fewer than 10 values). float32."""
    m = c.p.member & np.isfinite(x)
    xm = np.where(m, x, np.nan).astype(np.float64)
    n = m.sum(axis=1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = np.nanmean(xm, axis=1, keepdims=True)
        sd = np.nanstd(xm, axis=1, keepdims=True)
        z = np.clip((xm - mu) / sd, -3, 3)
    z = np.where((n >= 10) & m, z, np.nan)
    return z.astype(np.float32)


def _s18(c: Ctx, comp: str = "both") -> np.ndarray:
    """S at the event row a (NaN elsewhere): ``comp`` "both" the mean of the fresh
    components' z (eps_sue and revenue_sue), "eps" or "rev" one of them."""

    def f():
        e, r = c.fund("eps_sue"), c.fund("revenue_sue")
        ce, cr = _chg18(e), _chg18(r)
        if comp == "eps":
            return np.where(ce, _zs18(c, e), np.nan).astype(np.float32)
        if comp == "rev":
            return np.where(cr, _zs18(c, r), np.nan).astype(np.float32)
        a = np.where(ce, _zs18(c, e), np.nan)
        b = np.where(cr, _zs18(c, r), np.nan)
        n = np.isfinite(a).astype(np.float32) + np.isfinite(b).astype(np.float32)
        with np.errstate(invalid="ignore", divide="ignore"):
            s = (np.nan_to_num(a) + np.nan_to_num(b)) / np.where(n > 0, n, np.nan)
        return s.astype(np.float32)

    return c.get(f"r2xs18_s_{comp}", f)


def _any18(c: Ctx) -> np.ndarray:
    """True at every event row a (a new eps_sue or revenue_sue)."""
    return c.get("r2xs18_any",
                 lambda: _chg18(c.fund("eps_sue")) | _chg18(c.fund("revenue_sue")))  # fmt: skip


def _sil18(c: Ctx, news: str = "x", win: int = 2) -> np.ndarray:
    """Article count over the R rows a+2-``win`` .. a+1 at the start row s = a+2 (``news``
    "x" non-LIST, "all" any article, "xern" non-LIST articles less the NARROW earnings-
    channel ones, floored at 0: coverage beyond the earnings note); reads rows <= s-1."""
    if news == "xern":
        n = _win(_n11(c, "x_r"), 1, win) - _win(_n11(c, "ern_r"), 1, win)
        return np.maximum(n, np.float32(0.0))
    return _win(_n11(c, f"{news}_r"), 1, win)


def _cnorm18(c: Ctx, n: np.ndarray, win: int) -> np.ndarray:
    """Catalogue variant (b), NW N8: the count ``n`` (at start row s) over the expected count
    of an average member in ``win`` sessions, where the per-member rate is the universe's
    non-LIST total over s-63 .. s-1 per session per member at s-1."""
    x = _n11(c, "x_r")
    tot = np.where(c.p.member, x, 0).sum(axis=1, dtype=np.float64)[:, None].astype(np.float32)
    g = _win(tot, 1, 63) / np.float32(63)
    nm = _shift(c.p.member.sum(axis=1, keepdims=True).astype(np.float32), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        rate = g / nm
        return (n / (win * rate)).astype(np.float32)


def _hist18(c: Ctx, news: str, win: int) -> np.ndarray:
    """At each start row s with an event: the share of the name's previous (up to 4) events
    whose release was silent, over events with start rows in s-504 .. s-1 (NaN with fewer
    than 2). Reads rows <= s-1."""

    def f():
        ev = _shift(_any18(c), 2)
        sil = _sil18(c, news, win) == 0
        T, N = ev.shape
        out = np.full((T, N), np.nan, dtype=np.float32)
        for j in range(N):
            r = np.flatnonzero(ev[:, j])
            if len(r) < 3:
                continue
            v = sil[r, j].astype(np.float32)
            for k in range(2, len(r)):
                lo = max(0, k - 4)
                ok = r[lo:k] >= r[k] - 504
                if ok.sum() >= 2:
                    out[r[k], j] = v[lo:k][ok].mean()
        return out

    return c.get(f"r2xs18_hist_{news}{win}", f)


def _paint18(x: np.ndarray, ends: np.ndarray, H: int, shape: str = "decay",
             min_live: int = 30) -> np.ndarray:  # fmt: skip
    """``_paint`` where every row of ``ends`` (any event of the name, kept or not) ends the
    name's older event. NaN where no event is live and on rows with fewer than ``min_live``
    live names."""
    T, N = x.shape
    out = np.full((T, N), np.nan, dtype=np.float32)
    val = np.full(N, np.nan, dtype=np.float32)
    age = np.full(N, 10**6, dtype=np.int64)
    for t in range(T):
        age += 1
        e = ends[t]
        val[e] = np.nan
        age[e] = 10**6
        new = np.isfinite(x[t])
        val[new] = x[t, new]
        age[new] = 0
        live = (age < H) & np.isfinite(val)
        if live.sum() < min_live:
            continue
        w = (1.0 - age[live] / H) if shape == "decay" else 1.0
        out[t, live] = (val[live] * w).astype(np.float32)
    return out


def _xs18(c: Ctx, *, mult: str = "cat", subset: str | None = None, H: int = 40,
          shape: str = "decay", comp: str = "both", news: str = "x", win: int = 2,
          half: str | None = None, live: int = 30, lag: int = 2,
          gap: float = 0.0) -> np.ndarray:  # fmt: skip
    """XS18 score. At the start row s = a+``lag``: S (``comp``) times a multiplier ``mult``:
    "cat" 1 + SIL + 0.5 NOC (catalogue); "none" 1; "sil" 1 + SIL; "sil2" 1 + 2 SIL; "noc"
    1 + NOC; "noc2" 1 + 2 NOC; "count" 1 + 1/(1 + normalised count) + 0.5 NOC (variant b);
    "neglect" 1 + the share of the previous (up to 4) releases that were silent; "abn" 1 +
    SIL (1 - that share) (silent now though usually covered).
    SIL: no ``news`` article in the R rows a+2-``win`` .. a+1 (``lag`` 2); with ``lag`` 1 in
    the R row a and the K row a+1 (non-LIST); with ``lag`` 0 in the K row a (by 15:30 of a).
    NOC: no consensus record known in a-5 .. min(a+1, s).
    ``subset`` "silent" / "covered" / "noc": only those releases; "asym": covered releases
    with S > 0 and silent ones with S < 0. ``half`` "small" / "large": market-cap half at s.
    ``gap`` g > 0 (``lag`` 2 only): S - g x the reaction z (CAR(a, a+1) / (sigma63 sqrt 2),
    clipped +-3) in place of S. Painted ``shape`` over ``H`` rows; ``live``: fewest live
    names a session."""
    s = ops.delay(_s18(c, comp), lag)
    ends = _shift(_any18(c), lag)
    if lag == 2:
        n = _sil18(c, news, win)
    elif lag == 1:
        n = _win(_n11(c, "x_r"), 1, 1) + _n11(c, "x_k")
    else:
        n = _n11(c, "x_k")
    sil = (n == 0).astype(np.float32)
    noc = (_win(_e18(c), 1 if lag == 2 else 0, 5 + lag) == 0).astype(np.float32)
    if gap > 0:
        if lag != 2:
            raise ValueError("gap needs lag 2")
        ar, sg = _ar11(c), _sig11(c)
        with np.errstate(invalid="ignore", divide="ignore"):
            car = ops.delay(ar, 2) + ops.delay(ar, 1)
            rea = np.clip(car / (ops.delay(sg, 2) * np.float32(np.sqrt(2.0))), -3, 3)
        s = (s - np.float32(gap) * rea).astype(np.float32)
    if mult == "cat":
        m = 1 + sil + 0.5 * noc
    elif mult == "none":
        m = np.ones_like(sil)
    elif mult == "sil":
        m = 1 + sil
    elif mult == "sil2":
        m = 1 + 2 * sil
    elif mult == "noc":
        m = 1 + noc
    elif mult == "noc2":
        m = 1 + 2 * noc
    elif mult == "count":
        m = 1 + 1 / (1 + _cnorm18(c, n, win)) + 0.5 * noc
    elif mult == "neglect":
        m = 1 + np.nan_to_num(_hist18(c, news, win))
    elif mult == "abn":
        m = 1 + sil * (1 - np.nan_to_num(_hist18(c, news, win), nan=1.0))
    else:
        raise ValueError(mult)
    ok = np.isfinite(s)
    if subset == "silent":
        ok &= sil > 0
    elif subset == "covered":
        ok &= sil == 0
    elif subset == "noc":
        ok &= noc > 0
    elif subset == "asym":
        ok &= ((sil > 0) & (s < 0)) | ((sil == 0) & (s > 0))
    if half is not None:
        sm = _small11(c)
        ok &= sm if half == "small" else ~sm
    x = np.where(ok, s * m, np.nan).astype(np.float32)
    return _paint18(x, ends, H, shape, live)


def _reg18(suffix: str, desc: str, *, transform: str = "z", **kw):
    name = _N18 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs18(c, **kw)

    alpha(name, FAMILY, D18, desc, horizon=H18, transform=transform, gated=True)(f)


_D18 = ("SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, "
        "release-dated) from two sessions after the release")  # fmt: skip
_reg18("", _D18 + ", times 1 + SIL + 0.5 NOC (SIL: no non-LIST Benzinga article in the return "
       "windows of a and a+1; NOC: no Benzinga consensus), decayed over 40 sessions "
       "(catalogue (a))")  # fmt: skip
_reg18("base", _D18 + ", no multiplier (the base: plain SUE drift), decayed over 40 sessions",
       mult="none")  # fmt: skip
_reg18("silent", _D18 + ", silent releases only (no non-LIST article in a, a+1), no "
       "multiplier; decayed over 40 sessions", mult="none", subset="silent")  # fmt: skip
_reg18("covered", _D18 + ", covered releases only (the complement of __silent), no "
       "multiplier; decayed over 40 sessions", mult="none", subset="covered")  # fmt: skip
_reg18("sil", _D18 + ", times 1 + SIL (no consensus term); decayed over 40 sessions",
       mult="sil")  # fmt: skip
_reg18("noc", _D18 + ", times 1 + NOC (no silence term); decayed over 40 sessions",
       mult="noc")  # fmt: skip
_reg18("count", _D18 + ", times 1 + 1/(1 + article count over a, a+1 normalised by the "
       "universe's trailing 63-session rate, NW N8) + 0.5 NOC (catalogue (b)); decayed over "
       "40 sessions", mult="count")  # fmt: skip
_reg18("small", "Catalogue (c): as main, small half only (market-cap rank > 1,000 at the "
       "start row)", half="small")  # fmt: skip
_reg18("large", "As main, large half only (market-cap rank <= 1,000 at the start row)",
       half="large")  # fmt: skip
_reg18("neglect", _D18 + ", times 1 + the share of the name's previous (up to 4, within 504 "
       "sessions) releases that were silent (structural neglect); decayed over 40 sessions",
       mult="neglect")  # fmt: skip
_reg18("abn", _D18 + ", times 1 + SIL x (1 - the share of the previous releases that were "
       "silent): silent now though usually covered; decayed over 40 sessions",
       mult="abn")  # fmt: skip
_reg18("eps", "As main with eps_sue only", comp="eps")
_reg18("rev", "As main with revenue_sue only", comp="rev")
_reg18("hold63", "As main, held flat 63 sessions", H=63, shape="hold")
_reg18("d20", "As main, decayed over 20 sessions", H=20)
_reg18("w3", "As main with silence over the return windows of a-1 .. a+1", win=3)
_reg18("nolist", "As main with silence = no article of any kind (LIST articles count)",
       news="all")  # fmt: skip
_reg18("rank", "As main with the rank transform", transform="rank")
# batch 2 (after the diagnosis: silent releases react less at a, a+1 but do not drift after
# a+2; consensus-free releases drift more; the large half and revenue_sue carry the drift;
# eps_sue's drift sits mostly in a+1, which a+2 entry misses)
_reg18("a1", "Entry at a+1: S times 1 + SIL + 0.5 NOC with SIL = no non-LIST article in the "
       "return window of a nor known by 15:30 of a+1; decayed over 40 sessions", lag=1)  # fmt: skip
_reg18("a1_base", "Entry at a+1, no multiplier; decayed over 40 sessions", lag=1,
       mult="none")  # fmt: skip
_reg18("a0", "Entry at a (the release session): S times 1 + SIL + 0.5 NOC with SIL = no "
       "non-LIST article known by 15:30 of a; decayed over 40 sessions", lag=0)  # fmt: skip
_reg18("a0_base", "Entry at a, no multiplier; decayed over 40 sessions", lag=0, mult="none")
_reg18("eps_a0_base", "Control: eps_sue only, entry at a, no multiplier (EA1's SUE pair in "
       "this frame); decayed over 40 sessions", lag=0, mult="none", comp="eps")  # fmt: skip
_reg18("rev_base", "revenue_sue only, no multiplier; decayed over 40 sessions from a+2",
       comp="rev", mult="none")  # fmt: skip
_reg18("rev_large", "revenue_sue only, catalogue multiplier, large half only", comp="rev",
       half="large")  # fmt: skip
_reg18("large_base", "Large half only, no multiplier", half="large", mult="none")
_reg18("large_sil2", "Large half only, times 1 + 2 SIL (a silent release by a large firm is "
       "unusual)", half="large", mult="sil2")  # fmt: skip
_reg18("large_silent", "Large half, silent releases only, no multiplier; 10 live names "
       "suffice", half="large", subset="silent", mult="none", live=10)  # fmt: skip
_reg18("noc2", _D18 + ", times 1 + 2 NOC (the consensus term only, stronger); decayed over "
       "40 sessions", mult="noc2")  # fmt: skip
_reg18("noconly", _D18 + ", releases without a Benzinga consensus only, no multiplier",
       subset="noc", mult="none")  # fmt: skip
_reg18("asym", "Diagnosis-driven: covered releases with S > 0 and silent releases with S < 0 "
       "only (the subsets that drifted), no multiplier", subset="asym", mult="none")  # fmt: skip
_reg18("gap", "As main with S - 0.5 x the reaction z over a, a+1 (the part of the surprise the "
       "first two days did not price)", gap=0.5)  # fmt: skip
# batch 3 (silence adds nothing in batches 1-2; revenue surprise, the large half and entry at
# a carry the drift: combine them, check plateaus, and try silence beyond the earnings note)
_reg18("rev_large_base", "revenue_sue only, large half, no multiplier", comp="rev",
       half="large", mult="none")  # fmt: skip
_reg18("rev_a0", "revenue_sue only, entry at a, catalogue multiplier (SIL by 15:30 of a)",
       comp="rev", lag=0)  # fmt: skip
_reg18("large_a0", "Large half, entry at a, catalogue multiplier (SIL by 15:30 of a)",
       half="large", lag=0)  # fmt: skip
_reg18("rev_large_a0", "revenue_sue only, large half, entry at a, catalogue multiplier",
       comp="rev", half="large", lag=0)  # fmt: skip
_reg18("xern", "As main with SIL = no non-LIST article other than NARROW earnings-channel "
       "ones in a, a+1 (nothing beyond the earnings note)", news="xern")  # fmt: skip
_reg18("xern_silent", "Releases with nothing beyond the earnings note in a, a+1 only, no "
       "multiplier", news="xern", subset="silent", mult="none")  # fmt: skip
_reg18("xern_covered", "Complement of __xern_silent: releases with coverage beyond the "
       "earnings note, no multiplier", news="xern", subset="covered", mult="none")  # fmt: skip
_reg18("rev_large_d20", "As __rev_large, decayed over 20 sessions", comp="rev", half="large",
       H=20)  # fmt: skip
_reg18("rev_large_hold63", "As __rev_large, held flat 63 sessions", comp="rev", half="large",
       H=63, shape="hold")  # fmt: skip
_reg18("large_hold63", "As __large, held flat 63 sessions", half="large", H=63, shape="hold")
# batch 4 (diag: revenue_sue drifts in the small half too, eps_sue does not after a+2)
_reg18("rev_small", "revenue_sue only, catalogue multiplier, small half only (catalogue (c) "
       "on the component that drifts there)", comp="rev", half="small")  # fmt: skip
_reg18("rev_small_base", "revenue_sue only, small half only, no multiplier", comp="rev",
       half="small", mult="none")  # fmt: skip
_reg18("rev_hold63", "revenue_sue only, catalogue multiplier, held flat 63 sessions",
       comp="rev", H=63, shape="hold")  # fmt: skip


# =========================================================================== XS19
# XS19 ``ea_drift_short_response``: what short sellers did with the release (Engelberg, Reed
# & Ringgenberg 2012 in spirit). Report: docs/alpha_research/reports/cross_source/XS19.md.
# Short sellers read public news well: their off-exchange flow in the sessions from the
# release sorts surprises into those that drift and those that fade.
#
# Surprise: XS18's SEC seasonal surprise S at the release row a (``_s18``: the mean cross-
# sectional z of a new eps_sue / revenue_sue, clipped +-3; consensus-free, decision 2).
# Short flow (short_selling catalogue): q* = logit of FINRA's daily SV / TV minus its median
# over members (``short_selling._q_daily``, valid days only); the abnormal ratio a = Z_63(q*)
# = (q*_d - mean) / max(sd, s0) over d-63 .. d-1 (32+ values), s0 the 20th percentile of the
# sd across members that day, clipped +-5. AS = mean of a over the trade dates a+lo .. a+hi
# (2/3 of them valid); FINRA's file for trade date d is known on d+1, so AS is usable from
# a+hi+1. rk(AS) = cross-sectional rank among members on the trade date a+hi, in [-0.5, 0.5].
# Score from the start row s = a+lag (lag > hi): conf = -sign(S) rk(AS) (positive when shorts
# act with the surprise: light shorting after a beat, heavy after a miss), x = S (1 + 2 conf)
# (catalogue (a)), DECAY(x, s, 30). Events without AS get conf = 0 (same event set as the
# base). Each new event of a name ends its older one; sessions with fewer than 30 live names
# have no score (NaN). Look-back: 63 + 1 (Z_63) + 5 (pre-release window) + the hold (at most
# 63) sessions; dsv adds 64 (SH3).

D19 = "XS19"
H19 = "weeks"
_N19 = "r2_xs19_ea_drift_short_response"


def _floor19(p, s: np.ndarray) -> np.ndarray:
    """``max(sd, s0)``, s0 the 20th percentile of ``sd`` across members that row."""
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        fl = np.nanquantile(np.where(p.member, s, np.nan), 0.2, axis=1, keepdims=True)
    return np.maximum(s, fl.astype(s.dtype))


def _a19(c: Ctx, src: str = "q") -> np.ndarray:
    """Abnormal short ratio ``a = Z_63(x)`` on the as-of (trade-date) row d, x = q*
    (``src="q"``) or SH26's de-retailed ratio dsv (``"dsv"``). Full-day data of d: use from
    d+1."""
    from veyra.research.alphas.r2 import short_selling as sh

    def f():
        p = c.p
        x = sh._q_daily(p, c) if src == "q" else sh._dsv(p, c)
        m = ops.delay(ops.ts_mean(x, 63, 32), 1)
        s = _floor19(p, ops.delay(ops.ts_std(x, 63, 32), 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip((x - m) / s, -5, 5).astype(np.float32)

    return c.get(f"r2xs19_a_{src}", f)


def _as19(c: Ctx, lo: int, hi: int, src: str = "q", kind: str = "rank") -> np.ndarray:
    """AS over the trade dates a+lo .. a+hi, on the as-of row a+hi (full-day data: use from
    a+hi+1): ``kind`` "rank" rk among members, "raw" the mean itself."""

    def f():
        w = hi - lo + 1
        m = ops.ts_mean(_a19(c, src), w, max(1, int(np.ceil(2 * w / 3))))
        if kind == "raw":
            return m
        return ops.cs_rank(m, c.p.member).astype(np.float32)

    return c.get(f"r2xs19_as_{src}_{lo}_{hi}_{kind}", f)


def _at19(x: np.ndarray, hi: int, lag: int) -> np.ndarray:
    """An as-of array on row a+hi, moved to the start row a+lag (lag > hi)."""
    if lag <= hi:
        raise ValueError("the trade date a+hi is known only from a+hi+1")
    return ops.delay(x, lag - hi)


def _xs19(c: Ctx, *, form: str = "cat", lo: int = 0, hi: int = 2, lag: int = 3,
          src: str = "q", pre: tuple[int, int] | None = None, H: int = 30,
          shape: str = "decay", comp: str = "both", half: str | None = None,
          subset: str | None = None, k: float = 2.0, live: int = 30) -> np.ndarray:  # fmt: skip
    """XS19 score at the start row s = a+``lag``. ``form``:
    "cat" S (1 + k conf), conf = -sign(S) rk(AS) (catalogue (a), k = 2);
    "base" S (the plain surprise drift: control);
    "as" -rk(AS) on the event names (the plain short response, no surprise: control);
    "add" S - k rk(AS) (additive: surprise plus short response, no interaction);
    "chg" as "cat" with rk(AS - AS_pre), the response net of the flow over a-5 .. a-1;
    ``pre`` (lo, hi) in place of (lo, hi) gives catalogue (c) (pre-release flow, e.g. (-5, -1)).
    ``subset`` "agree" (conf > 0) / "disagree" (conf < 0) keeps those events with x = S;
    ``half`` "small" / "large" (market-cap half at s); ``comp`` S from "both" / "eps" / "rev".
    Painted ``shape`` over ``H`` rows."""
    if pre is not None:
        lo, hi = pre
    s = ops.delay(_s18(c, comp), lag)
    ends = _shift(_any18(c), lag)
    if form == "chg":
        d = _as19(c, lo, hi, src, "raw") - ops.delay(_as19(c, -5, -1, src, "raw"), hi + 1)
        rk = _at19(ops.cs_rank(d, c.p.member).astype(np.float32), hi, lag)
    else:
        rk = _at19(_as19(c, lo, hi, src), hi, lag)
    rk0 = np.nan_to_num(rk)
    conf = -np.sign(s) * rk0
    if form in ("cat", "chg"):
        x = s * (1 + np.float32(k) * conf)
    elif form == "base":
        x = s
    elif form == "as":
        x = np.where(np.isfinite(s) & np.isfinite(rk), -rk, np.nan)
    elif form == "add":
        x = s - np.float32(k) * rk0
    else:
        raise ValueError(form)
    ok = np.isfinite(x)
    if subset == "agree":
        ok &= np.isfinite(rk) & (conf > 0)
        x = s
    elif subset == "disagree":
        ok &= np.isfinite(rk) & (conf < 0)
        x = s
    if half is not None:
        sm = _small11(c)
        ok &= sm if half == "small" else ~sm
    x = np.where(ok, x, np.nan).astype(np.float32)
    return _paint18(x, ends, H, shape, live)


def _reg19(suffix: str, desc: str, *, transform: str = "z", gated: bool = True, **kw):
    name = _N19 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs19(c, **kw)

    alpha(name, FAMILY, D19, desc, horizon=H19, transform=transform, gated=gated)(f)


_D19 = ("SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, "
        "conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade "
        "dates a .. a+2")  # fmt: skip
_reg19("", _D19 + "; S (1 + 2 conf), decayed over 30 sessions (catalogue (a))")
_reg19("base", "Control: the plain surprise drift, S from a+3 decayed over 30 sessions (no "
       "short-volume conditioning)", form="base")  # fmt: skip
_reg19("ctrl_as", "Control: the plain short response, -rk(AS) on release names from a+3 (AS "
       "over a .. a+2), decayed over 30 sessions (no surprise)", form="as")  # fmt: skip
_reg19("agree", _D19 + "; releases with conf > 0 only (shorts acted with the surprise), S "
       "decayed over 30 sessions", subset="agree")  # fmt: skip
_reg19("disagree", _D19 + "; releases with conf < 0 only (shorts acted against the surprise), "
       "S decayed over 30 sessions", subset="disagree")  # fmt: skip
_reg19("add", _D19 + "; additive S - 2 rk(AS) (no interaction), decayed over 30 sessions",
       form="add")  # fmt: skip


def _xs19_as_all(p, c):
    """Control: -rk(M_3(a)) for every member, the abnormal short ratio over the last three
    trade dates (t-3 .. t-1), no event."""
    return -_at19(_as19(c, 0, 2), 0, 1)


alpha(_N19 + "__ctrl_as_all", FAMILY, D19, "Control: the plain short-volume change for every "
      "member, -rk of the mean abnormal FINRA short ratio Z_63(q*) over the trade dates t-3 .. "
      "t-1 (no release, no surprise)", horizon="1-4w")(_xs19_as_all)  # fmt: skip
# batch 2 (planned with batch 1): the catalogue's variants (b) and (c), the response net of the
# pre-release flow, and the earliest entry (the release session's flow only, from a+1)
_reg19("pre", "Catalogue (c): as main with AS over the pre-release trade dates a-5 .. a-1 "
       "(anticipation, not reading); entry at a+3", pre=(-5, -1))  # fmt: skip
_reg19("chg", "As main with conf from rk(AS - AS_pre): the abnormal short ratio over a .. a+2 "
       "minus its mean over a-5 .. a-1 (the response net of the pre-release flow)",
       form="chg")  # fmt: skip
_reg19("dsv", "Catalogue (b): as main with AS from SH26's de-retailed short ratio dsv "
       "(Z_63 of dsv) over a .. a+2", src="dsv")  # fmt: skip
_reg19("a1", "As main with AS = the release session's abnormal short ratio only (trade date "
       "a), entry at a+1", lo=0, hi=0, lag=1)  # fmt: skip
_reg19("a1_base", "Control for __a1: the plain surprise drift from a+1, decayed over 30 "
       "sessions", form="base", lo=0, hi=0, lag=1)  # fmt: skip
# batch 3 (after batches 1-2 and the event study: post-release abnormal shorting is nearly
# uncorrelated with S and the reaction; it predicts higher, not lower, returns; misses with
# light shorting drift down most and misses with heavy shorting do not, so the releases where
# shorts acted against the surprise drift, the opposite of the catalogue's prediction)
_reg19("flip", _D19 + "; S (1 - 2 conf): the catalogue's weight with the sign the data show "
       "(the continuous form of __disagree)", k=-2.0)  # fmt: skip
_reg19("flip_k1", _D19 + "; S (1 - conf) (plateau of __flip's weight)", k=-1.0)
_reg19("flip_dsv", "As __flip with AS from SH26's de-retailed short ratio dsv (is the flipped "
       "sign retail facilitation?)", k=-2.0, src="dsv")  # fmt: skip
_reg19("addflip", _D19 + "; additive S + 2 rk(AS) (base plus the negated short control)",
       form="add", k=-2.0)  # fmt: skip
_reg19("disagree_dsv", "As __disagree with AS from the de-retailed short ratio dsv",
       subset="disagree", src="dsv")  # fmt: skip
# batch 4: robustness of __disagree (horizon, halves, component, earliest flow)
_reg19("disagree_hold63", "As __disagree, held flat 63 sessions", subset="disagree", H=63,
       shape="hold")  # fmt: skip
_reg19("base_hold63", "Control for __disagree_hold63: the plain surprise drift from a+3, held "
       "flat 63 sessions", form="base", H=63, shape="hold")  # fmt: skip
_reg19("disagree_large", "As __disagree, large half only (market-cap rank <= 1,000 at a+3)",
       subset="disagree", half="large")  # fmt: skip
_reg19("disagree_small", "As __disagree, small half only (market-cap rank > 1,000 at a+3)",
       subset="disagree", half="small")  # fmt: skip
_reg19("disagree_rev", "As __disagree with S from revenue_sue only", subset="disagree",
       comp="rev")  # fmt: skip
_reg19("rev_base", "Control for __disagree_rev: revenue_sue surprise drift from a+3, decayed "
       "over 30 sessions", form="base", comp="rev")  # fmt: skip
_reg19("disagree_a1", "As __disagree with AS = the release session's abnormal short ratio only "
       "(trade date a), entry at a+1", subset="disagree", lo=0, hi=0, lag=1)  # fmt: skip
# batch 5: __disagree on revenue_sue (0.96) - its complement, continuous forms, plateau
_reg19("agree_rev", "Complement of __disagree_rev: revenue_sue releases with conf > 0",
       subset="agree", comp="rev")  # fmt: skip
_reg19("flip_rev", "As __flip with S from revenue_sue only", k=-2.0, comp="rev")
_reg19("addflip_rev", "As __addflip with S from revenue_sue only", form="add", k=-2.0,
       comp="rev")  # fmt: skip
_reg19("disagree_rev_hold63", "As __disagree_rev, held flat 63 sessions", subset="disagree",
       comp="rev", H=63, shape="hold")  # fmt: skip
_reg19("disagree_rev_d15", "As __disagree_rev, decayed over 15 sessions", subset="disagree",
       comp="rev", H=15)  # fmt: skip
_reg19("disagree_rev_large", "As __disagree_rev, large half only", subset="disagree",
       comp="rev", half="large")  # fmt: skip
_reg19("disagree_rev_small", "As __disagree_rev, small half only", subset="disagree",
       comp="rev", half="small")  # fmt: skip
_reg19("disagree_rev_a1", "As __disagree_rev with AS = trade date a only, entry at a+1",
       subset="disagree", comp="rev", lo=0, hi=0, lag=1)  # fmt: skip
_reg19("disagree_rev_dsv", "As __disagree_rev with AS from the de-retailed ratio dsv",
       subset="disagree", comp="rev", src="dsv")  # fmt: skip
_reg19("disagree_eps", "As __disagree with S from eps_sue only", subset="disagree",
       comp="eps")  # fmt: skip

# =========================================================================== XS21
# XS21 ``ea_insider_contra_response``: insiders trade against the reaction when the window
# opens (Kolasinski & Li 2010 in spirit). Report: docs/alpha_research/reports/cross_source/XS21.md.
# The trading window opens about two sessions after the release. A purchase after a miss, or
# unusual selling after a beat, is an insider's view that the market read the quarter wrongly.
#
# Releases: XS18's SEC events a (a new eps_sue / revenue_sue, release-dated, known by 15:30 of
# a; ``_any18``) and S, XS18's consensus-free surprise (``_s18``); ``rel="ea1"`` uses EA1's
# release table (Benzinga / 8-K 2.02 known session) and its consensus surprise sz instead.
# EAR2 = ar[a] + ar[a+1] (IN10's ``_ar``: log return less the 2-digit SIC mean), over sigma63[a]
# (IN10's ``_sig63``): usable from a+2. R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SURP).
# Insiders (catalogue X7, I3-I5, I13): EV_BUY = IN1's purchase owner-days (``_ev5``: code P, no
# 10b5-1 flag, priced within 20% of the reference close, officers and directors who are
# people, >= $10,000). EV_SELL = the same for discretionary sales (code S, no plan flag, not
# linked to an exercise in the 3 calendar days before (XLINK) nor to a tax withholding or a
# zero-strike unit conversion in the 5 days before (VLINK), link lines known by the sale's own
# known date), >= $10,000. IS_15 = distinct sellers with K in (t-15, t]; SEAS = the mean of
# IS_15 252, 504 and 756 sessions before; an abnormal sale is an EV_SELL at K with
# IS_15 - SEAS > 0 (IABS_15). Events whose first trade is more than 63 sessions before K are
# dropped. An event is in the post-release window when the name's latest release a has
# K - a in [2, 15] (K in (a+1, a+15]).
# Catalogue score: contra buy (R < 0) x = LB(dpV) (1 + |EAR2| / sigma63 / 3); abnormal sale
# with R > 0 x = -LB(dsV) / 2; DEC(x, 40) summed over owners (insider catalogue I7, IN1's
# ``_dec``: names with no live event 0, sessions with fewer than 20 live names NaN).
# Timing: an insider event counts from K (public by 15:30) and is traded at the close of K;
# EAR2 reads closes through a+1 <= K-1; market cap at K-1. Look-back: DEC 40 + the window 15
# + the trade 63 + price bars 63 sessions; the seasonal baseline reads sales 756 + 15 sessions
# back (each reading 63 more): at most 40 + 756 + 15 + 63 + 1 < 1,008.

D21 = "XS21"
H21 = "1-3m"
_N21 = "r2_xs21_ea_insider_contra_response"
STALE21 = 63  # sessions from the first trade date to K at most
SEAS21 = (252, 504, 756)  # catalogue I13


def _sell_lines21():
    """Discretionary sale lines (catalogue I5's DS before the price band) of officers and
    directors who are people, mapped to securities: ``security_id``, ``owner_cik``, ``known``,
    ``trans_date``, ``shares``, ``price``. Cached per process (``_SELL21``)."""
    import polars as pl

    if "x" in _SELL21:
        return _SELL21["x"]
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.r2 import insider_trades as IT
    from veyra.sec import insider as INS

    base = pl.scan_parquet(INS.TRADES_PATH).filter(
        pl.col("form").is_in(["4", "5"]), ~pl.col("amendment"), pl.col("in_universe"),
        pl.col("known") <= _LAST, pl.col("trans_date").is_not_null(),
        pl.col("trans_date") <= pl.col("filed"),
        pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
    )  # fmt: skip
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(IT._ENTITY)
    inside = person & (
        pl.col("is_officer").fill_null(False) | pl.col("is_director").fill_null(False)
    )
    plan = pl.col("plan_fn").fill_null(False) | pl.col("aff10b5one").fill_null(False)
    s = (
        base.filter(pl.col("code") == "S", ~pl.col("derivative"), pl.col("acq_disp") == "D",
                    pl.col("shares") > 0, pl.col("price") > 0, inside, ~plan)
        .select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price")
        .collect()
    )  # fmt: skip
    # related owners (I3): the same line reported by two owners counts once (lowest CIK)
    key = ["issuer_cik", "trans_date", "shares", "price"]
    s = s.filter(pl.col("owner_cik") == pl.col("owner_cik").min().over(key))
    xl = base.filter(~pl.col("derivative"), pl.col("code").is_in(["M", "X"]),
                     pl.col("acq_disp") == "A")  # fmt: skip
    zero = pl.col("exercise_price").is_null() | (pl.col("exercise_price") == 0)
    vl = base.filter(
        (pl.col("code") == "F") | (pl.col("derivative") & (pl.col("code") == "M") & zero)
    )
    s = s.with_row_index("i").sort("trans_date")
    linked = []
    for lf, days in ((xl, 3), (vl, 5)):
        lk = (
            lf.group_by("issuer_cik", "owner_cik", "trans_date")
            .agg(pl.col("known").min().alias("lk"))
            .rename({"trans_date": "ld"})
            .collect()
            .sort("ld")
        )
        j = s.join_asof(lk, left_on="trans_date", right_on="ld", by=["issuer_cik", "owner_cik"],
                        strategy="backward")  # fmt: skip
        hit = (
            pl.col("ld").is_not_null()
            & ((pl.col("trans_date") - pl.col("ld")).dt.total_days() <= days)
            & (pl.col("lk") <= pl.col("known"))
        )
        linked.append(j.filter(hit)["i"])
    drop = pl.concat(linked).unique()
    s = s.filter(~pl.col("i").is_in(drop)).drop("i")
    out = E.with_security(s, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "shares", "price"
    )
    _SELL21["x"] = out
    return out


_SELL21: dict = {}  # the sale lines, read once per process


def _ev_sell21(p, c: Ctx):
    """EV_SELL owner-days on panel ``p``: (``r`` = row of K, ``c``, ``owner_cik``) with ``dsv``
    (lines priced within 20% of the close of the trade session, or of K-1 when the trade is on
    K), ``td0`` (row of the first trade) and ``lb`` = LB(dsV) on the market cap of K-1;
    >= $10,000, first trade at most 63 sessions before K."""
    import polars as pl

    from veyra.research.alphas.r2 import insider_trades as IT

    lines = _sell_lines21()
    col, rk, rtd = IT._cols_rows(p, lines)
    ok = (col >= 0) & (rk >= 1) & (rk < p.T)
    col, rk, rtd = col[ok], rk[ok], rtd[ok]
    lines = lines.filter(pl.Series(ok))
    rpx = np.minimum(rtd, rk - 1)
    good = rpx >= 0
    px = np.full(len(rk), np.nan)
    px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        band = np.abs(lines["price"].to_numpy() / px - 1.0) <= 0.2
    lines = lines.with_columns(
        pl.Series("r", rk), pl.Series("c", col), pl.Series("td", rtd),
        (pl.col("shares") * pl.col("price")).alias("v"),
    ).filter(pl.Series(band))  # fmt: skip
    ev = lines.group_by("r", "c", "owner_cik").agg(
        pl.col("v").sum().alias("dsv"), pl.col("td").min().alias("td0")
    )
    ev = ev.filter((pl.col("dsv") >= IT.MIN_VALUE) & (pl.col("r") - pl.col("td0") <= STALE21))
    ev = ev.sort("r", "c", "owner_cik")
    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    mcap = np.asarray(c.fund("mcap")[r - 1, cc], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        bps = 1e4 * ev["dsv"].to_numpy() / np.where(mcap > 0, mcap, np.nan)
    return ev.with_columns(pl.Series("bps", bps),
                           pl.Series("lb", np.minimum(np.log1p(bps), IT.LB_CAP)))  # fmt: skip


def _iabs21(p, c: Ctx, ev, w: int = 15) -> np.ndarray:
    """(T, N) IABS_w = max(IS_w - SEAS(IS_w), 0): IS_w = distinct sellers with K in (t-w, t];
    SEAS the mean of IS_w at t-252, t-504, t-756 (at least two inside the panel, else NaN)."""
    from veyra.research.alphas.r2 import insider_trades as IT

    is_w = IT._live_owners(p, ev, w).astype(np.float32)
    acc = np.zeros_like(is_w)
    n = np.zeros((p.T, 1), dtype=np.float32)
    for lag in SEAS21:
        if lag < p.T:
            acc[lag:] += is_w[:-lag]
            n[lag:] += 1
    with np.errstate(invalid="ignore", divide="ignore"):
        seas = np.where(n >= 2, acc / n, np.nan)
    return np.maximum(is_w - seas, np.float32(0.0)).astype(np.float32)


def _rel21(c: Ctx, rel: str) -> tuple[np.ndarray, np.ndarray]:
    """(last release row within 15 sessions, NaN if none; SURP at release rows): ``rel``
    "sec" XS18's SEC events and S; "ea1" EA1's release rows and consensus surprise sz."""
    if rel == "sec":
        ev, s = _any18(c), _s18(c)
    else:
        from veyra.research.alphas.r2 import earnings as EA

        ev = np.isfinite(EA._ev(c.p, c, "rel"))
        s = EA._ev(c.p, c, "sz")
    rows = np.arange(c.p.T, dtype=np.float32)[:, None]
    last = ops.ffill(np.where(ev, rows, np.float32(np.nan)), limit=15)
    return last, s


def _tag21(p, c: Ctx, ev, rel: str = "sec", wout: int = 14):
    """Per insider event (``r`` = K, ``c``): ``d`` = K - a of the latest release within 15
    sessions (NaN if none), ``earz`` = EAR2 / sigma63[a] (NaN out of window), ``surp`` (S at a),
    ``R`` (catalogue), and ``zout`` = Z(K - wout, K - 1) (IN10's ``_zev``: the abnormal move
    over the wout sessions before K, through K-1)."""
    import polars as pl

    from veyra.research.alphas.r2 import insider_trades as IT

    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    last, s = _rel21(c, rel)
    a = np.asarray(last[r, cc], dtype=np.float64)
    inw = np.isfinite(a) & (r - a >= 2)
    ai = np.where(inw, a, 1).astype(np.int64)
    cs, sig = IT._ar_cs(c), IT._sig63(c)
    with np.errstate(invalid="ignore", divide="ignore"):
        sg = np.asarray(sig[ai, cc], dtype=np.float64)
        earz = (cs[ai + 1, cc] - cs[ai - 1, cc]) / np.where(sg > 0, sg, np.nan)
        su = np.asarray(s[ai, cc], dtype=np.float64)
    earz = np.where(inw & (ai >= 1), earz, np.nan)
    su = np.where(inw, su, np.nan)
    with np.errstate(invalid="ignore"):
        R = np.where(np.abs(earz) >= 1, np.sign(earz), np.sign(np.nan_to_num(su)))
    R = np.where(np.isfinite(earz), R, np.nan)
    zout = IT._zev(c, r - wout, r - 1, cc)
    return ev.with_columns(
        pl.Series("d", np.where(np.isfinite(a), r - a, np.nan)), pl.Series("earz", earz),
        pl.Series("surp", su), pl.Series("R", R), pl.Series("zout", zout),
    )  # fmt: skip


def _xs21(p, c: Ctx, *, legs: str = "both", form: str = "cat", subset: str = "contra",
          H: int = 40, rel: str = "sec", win: tuple[int, int] = (2, 15), out: bool = False,
          thr: float = 1.0, wout: int = 14, sform: str = "cat",
          emax: float | None = None) -> np.ndarray:  # fmt: skip
    """XS21 score: DEC(x, H) over insider events (IN1's ``_dec``).
    ``legs`` "buy" / "sell" / "both". ``subset`` "contra" (buys with R < 0, abnormal sales with
    R > 0), "conf" (buys with R > 0, abnormal sales with R < 0) or "all" (in-window, any R).
    Buy ``form``: "cat" LB (1 + |e| / 3); "ctr" IN1's signed size ln((1 + bps) / 2) (1 + |e| / 3);
    "ctr1" the signed size alone; "ear" -EAR2 / sigma63 (the reaction's reversal at the event).
    Sale x = -LB(dsV) / 2 (``sform`` "cat"). ``win``: K - a in [lo, hi]. ``out``: events with
    no release a in K-15 .. K (K - a > 15), R = sign(Z(K - wout, K - 1)) where |Z| >= ``thr``,
    e = Z in place of EAR2 / sigma63. ``emax``: in-window events with |EAR2| / sigma63 < emax
    only."""
    import polars as pl

    from veyra.research.alphas.r2 import insider_trades as IT

    parts, xs = [], []
    lo, hi = win
    for side in ("buy", "sell"):
        if legs not in (side, "both"):
            continue
        if side == "buy":
            ev = IT._ev5(p, c).filter(pl.col("r") - pl.col("td0") <= STALE21)
            ev = ev.with_columns(
                pl.Series("lb", np.minimum(np.log1p(ev["bps"].to_numpy()), IT.LB_CAP))
            )
        else:
            ev = _ev_sell21(p, c)
        ev = _tag21(p, c, ev, rel, wout)
        d, earz, R = ev["d"].to_numpy(), ev["earz"].to_numpy(), ev["R"].to_numpy()
        if out:
            z = ev["zout"].to_numpy()
            with np.errstate(invalid="ignore"):
                keep = ~(np.isfinite(d) & (d <= hi)) & (np.abs(z) >= thr)
                R = np.where(keep, np.sign(z), np.nan)
            e = z
        else:
            with np.errstate(invalid="ignore"):
                keep = np.isfinite(d) & (d >= lo) & (d <= hi) & np.isfinite(R)
                if emax is not None:
                    keep &= np.abs(earz) < emax
            e = earz
        if side == "sell":
            iabs = _iabs21(p, c, ev)
            r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
            keep &= iabs[r, cc] > 0
        want = {"contra": -1.0 if side == "buy" else 1.0,
                "conf": 1.0 if side == "buy" else -1.0}.get(subset)  # fmt: skip
        if want is not None:
            keep &= want == R
        with np.errstate(invalid="ignore"):
            amp = 1.0 + np.abs(e) / 3.0
            if side == "sell":
                x = -ev["lb"].to_numpy() / 2.0
            elif form == "cat":
                x = ev["lb"].to_numpy() * amp
            elif form == "ctr":
                x = (ev["lb"].to_numpy() - np.log(2.0)) * amp
            elif form == "ctr1":
                x = ev["lb"].to_numpy() - np.log(2.0)
            elif form == "ear":
                x = -e
            else:
                raise ValueError(form)
        x = np.where(keep, x, np.nan)
        parts.append(ev.select("r", "c"))
        xs.append(x)
    ev = pl.concat(parts)
    return IT._dec(p, c, ev, np.concatenate(xs), H)


def _ctrl_ear21(c: Ctx, H: int = 40, rel: str = "sec") -> np.ndarray:
    """Control: the earnings reaction alone, -EAR2 / sigma63[a] from a+2 on every release,
    decayed over H sessions (XS18's painting: a new release ends the old one; fewer than 30
    live names -> NaN)."""
    from veyra.research.alphas.r2 import insider_trades as IT

    if rel == "sec":
        ev = _any18(c)
    else:
        from veyra.research.alphas.r2 import earnings as EA

        ev = np.isfinite(EA._ev(c.p, c, "rel"))
    cs, sig = IT._ar_cs(c), IT._sig63(c)
    T = c.p.T
    e = np.full(cs.shape, np.nan, dtype=np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.asarray(sig[1 : T - 1], dtype=np.float64)
        v = (cs[2:] - cs[: T - 2]) / np.where(s > 0, s, np.nan)  # rows a = 1 .. T-2
    e[1 : T - 1] = np.where(ev[1 : T - 1], -v, np.nan)
    x = _shift(e, 2)
    return _paint18(x, _shift(ev, 2), H, "decay", 30)


def _reg21(suffix: str, desc: str, *, transform: str = "rank", **kw):
    name = _N21 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs21(p, c, **kw)

    alpha(name, FAMILY, D21, desc, horizon=H21, transform=transform)(f)


_D21 = ("Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) "
        "known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) "
        "if |EAR2| / sigma63 >= 1, else sign(SEC surprise S)")  # fmt: skip
_CB = "; contra buys (R < 0) x = ln(1 + bps of mcap) (1 + |EAR2| / sigma63 / 3)"
_CS = "; abnormal sales (IS_15 above its seasonal mean) after R > 0, x = -ln(1 + bps) / 2"
_CTR = "; contra buys (R < 0) x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3) (IN1's signed size)"
# batch 1: the catalogue form and its variants (a)-(d), planned before any result
_reg21("", _D21 + _CB + _CS + "; DEC(x, 40) summed over owners (catalogue (b))")
_reg21("buy", _D21 + _CB + "; DEC(x, 40) (catalogue (a), buys only)", legs="buy")
_reg21("buy_k2", _D21 + _CB + "; only K - a in [2, 3], DEC(x, 40) (catalogue (c))", legs="buy",
       win=(2, 3))  # fmt: skip
_reg21("conf", _D21 + "; confirming buys (R > 0) x = ln(1 + bps) (1 + |EAR2| / sigma63 / 3), "
       "DEC(x, 40) (catalogue (d), the comparison)", legs="buy", subset="conf")  # fmt: skip
_reg21("sell", _D21 + _CS + "; DEC(x, 40) (the sale leg alone)", legs="sell")
_reg21("buy_ea1", "As __buy with EA1's release table (Benzinga / 8-K 2.02 known session) and "
       "its consensus surprise sz in place of the SEC events and S", legs="buy",
       rel="ea1")  # fmt: skip
# batch 2: IN1's size sign (purchases above 1 bp of market cap for, smaller against; IN10's
# lesson), planned with batch 1
_reg21("ctr", _D21 + _CTR + "; DEC(x, 40)", legs="buy", form="ctr")
_reg21("ctr_z", _D21 + _CTR + "; DEC(x, 40), z-scored", legs="buy", form="ctr", transform="z")
_reg21("ctr_h10", _D21 + _CTR + "; DEC(x, 10) (short hold)", legs="buy", form="ctr", H=10)
_reg21("ctr_all", _D21 + "; every in-window buy (any R), x = ln((1 + bps) / 2) (1 + |EAR2| / "
       "sigma63 / 3), DEC(x, 40) (does the contra condition add to the size sign?)", legs="buy",
       form="ctr", subset="all")  # fmt: skip
_reg21("ctr_conf", _D21 + "; confirming buys (R > 0), x = ln((1 + bps) / 2) (1 + |EAR2| / "
       "sigma63 / 3), DEC(x, 40)", legs="buy", form="ctr", subset="conf")  # fmt: skip
_reg21("ctr_both", _D21 + _CTR + _CS + "; DEC(x, 40)", form="ctr")
# batch 3: controls
_reg21("out", "Control: the same contra buys outside the post-release window (no release in "
       "K-15 .. K), R = sign(Z(K-14, K-1)) where |Z| >= 1 (abnormal move over the 14 sessions "
       "before K), x = ln(1 + bps) (1 + |Z| / 3), DEC(x, 40)", legs="buy", out=True)  # fmt: skip
_reg21("out_ctr", "Control: as __out with IN1's signed size, x = ln((1 + bps) / 2) (1 + |Z| / 3), "
       "DEC(x, 40)", legs="buy", out=True, form="ctr")  # fmt: skip
_reg21("ctrl_ear_ins", "Control: the reaction's reversal on the same name-days, x = -EAR2 / "
       "sigma63 at every in-window buy (any R), DEC(x, 40)", legs="buy", subset="all",
       form="ear")  # fmt: skip
for _h in (40, 10):
    alpha(_N21 + ("__ctrl_ear" if _h == 40 else f"__ctrl_ear_h{_h}"), FAMILY, D21,
          f"Control: the earnings reaction alone, -EAR2 / sigma63[a] from a+2 on every SEC "
          f"release event, decayed over {_h} sessions (XS18's painting)", horizon=H21,
          transform="z", gated=True)(lambda p, c, _h=_h: _ctrl_ear21(c, _h))  # fmt: skip
# batch 4 (after the event study, `evstudy.py`; batches 1-3 were planned before it): in the
# window the size sign carries purchases, contra and confirming alike (>= 1 bp minus smaller:
# +43 / +71 bp over 10 / 20 sessions after a negative reaction); large purchases after a mild
# miss carry most of it, those after a large negative reaction do not, so the catalogue's
# 1 + |EAR2| / sigma63 / 3 weight leans the wrong way; the spread builds over 20-40 sessions
_reg21("ctr1", _D21 + "; contra buys (R < 0) x = ln((1 + bps) / 2) (signed size alone, no "
       "reaction weight), DEC(x, 40)", legs="buy", form="ctr1")  # fmt: skip
_reg21("ctr1_z", _D21 + "; as __ctr1, z-scored", legs="buy", form="ctr1", transform="z")
_reg21("ctr1_h20", _D21 + "; as __ctr1, DEC(x, 20) (short hold)", legs="buy", form="ctr1", H=20)
_reg21("ctr1_mild", _D21 + "; as __ctr1, only reactions |EAR2| / sigma63 < 2", legs="buy",
       form="ctr1", emax=2.0)  # fmt: skip
_reg21("ctr1_allin", _D21 + "; every in-window buy (any R), x = ln((1 + bps) / 2), DEC(x, 40) "
       "(the size sign in the window, no contra condition)", legs="buy", form="ctr1",
       subset="all")  # fmt: skip
_reg21("ctr1_d8", _D21 + "; as __ctr1, only K - a in [8, 15] (late in the window)", legs="buy",
       form="ctr1", win=(8, 15))  # fmt: skip
_reg21("ctr1_ea1", "As __ctr1 with EA1's release table and consensus surprise sz in place of "
       "the SEC events and S", legs="buy", form="ctr1", rel="ea1")  # fmt: skip
# batch 5 (after batches 1-4: the size sign carries it, the reaction weight adds nothing (__ctr
# 0.71 = __ctr1 0.71), and every in-window buy does as well as the contra ones; the controls'
# P&L leaves 0.4 at h0): the same size sign on every purchase outside the window, the short
# hold z-scored, and the main's size halves
_reg21("out_ctr1_all", "Control: every buy outside the post-release window (no release in "
       "K-15 .. K), x = ln((1 + bps) / 2) (signed size alone), DEC(x, 40)", legs="buy",
       out=True, thr=0.0, form="ctr1", subset="all")  # fmt: skip
_reg21("ctr1_z_h20", _D21 + "; as __ctr1, DEC(x, 20) (short hold), z-scored", legs="buy",
       form="ctr1", H=20, transform="z")  # fmt: skip
_reg21("ctr1_allin_z", _D21 + "; as __ctr1_allin (every in-window buy), z-scored", legs="buy",
       form="ctr1", subset="all", transform="z")  # fmt: skip
for _sm in (True, False):
    alpha(
        _N21 + ("__ctr1_z_small" if _sm else "__ctr1_z_large"),
        FAMILY,
        D21,
        _D21 + "; as __ctr1_z, traded in the " + ("less" if _sm else "more") + " liquid half "
        "of the universe only (63-session dollar volume through t-1)",
        horizon=H21,
        transform="z",
        gated=True,
    )(lambda p, c, _sm=_sm: ops.gate(_xs21(p, c, legs="buy", form="ctr1"), _half21(c, _sm)))


def _half21(c: Ctx, small: bool) -> np.ndarray:
    from veyra.research.alphas.r2 import insider_trades as IT

    return IT._half(c, small)


# =========================================================================== XS23
# XS23 ``ea_surprise_x_cgo``: holders' paper gains slow the response to matching news
# (Frazzini 2006). Report: docs/alpha_research/reports/cross_source/XS23.md.
# Holders with gains sell into good news and holders with losses refuse to sell on bad news,
# so the drift after an earnings surprise should be largest when the sign of the surprise
# matches the sign of the holders' unrealised gain.
#
# Events: EA1's release table and known session a (EA4's table with the revenue surprise,
# joined to EA1's on the same keys; no new dating). SURP = the mean of the available EA1 SZ
# (EPS surprise over the firm's own surprise std) and EA4 RZ (revenue surprise over its own
# std), catalogue X5; a release with neither has no event but still ends the name's older one.
# CGO: OW38's institutional cost-basis gain, 1 - RP(a) / P(a-1) (ACT 13F filers, 13-quarter
# average cost, ROLL clock), read at the release row a (``institutional_holdings``, unchanged).
# m = 1[sign(CGO) = sign(SURP)]; catalogue score DECAY(SURP (0.5 + m (1 + 2 |rk(CGO)|)), a+1,
# 60). Every release of a name ends its older event; sessions with fewer than 30 live names
# have no score (NaN), names without a live event are outside the gate.
#
# Timing: row a uses the release (public by 15:30 of a, EA1's rule), RP(a) (13F reports known
# by a) and the close of a-1. Entry at a+1 (catalogue) or a (``__a0``).
# Look-back (decision 12): OW38's CGO at row a reads prices back to the first session of the
# 13th quarter before the report quarter, at most 956 sessions before any row it is live
# (checked on the panel dates). A score row reads CGO(a) at most ``_K23`` = 50 sessions after
# a, so every DECAY kernel is truncated at a+50 (956 + 50 < 1,008; the catalogue's 60-session
# kernel loses its last 10 rows, weights <= 0.17). The surprise scales read EA1's chain
# (251 + 690 sessions before a). OW38's price-path controls (``__xlt``) read at most 828.

D23 = "XS23"
H23 = "1-3m"
_N23 = "r2_xs23_ea_surprise_x_cgo"
_K23 = 50  # sessions after a: CGO(a) reads <= 956 sessions, 956 + 50 < 1,008
_XS23_TAB: dict[tuple, object] = {}


def _tab23(p):
    """Release table: (row, col, fy, fp) with ``surp`` (mean of the available sz, rz),
    ``surp_own`` (the same over the components with their own scale only: sz with EA1's sd8,
    rz with EA4's rown), ``sz``, ``rz``."""
    import polars as pl

    from veyra.research.alphas.r2 import earnings as EA

    key = _panel_key(p)
    if key in _XS23_TAB:
        return _XS23_TAB[key]
    t4 = EA.releases_ea4(p).select("row", "col", "fy", "fp", "rz", "rown", "sz")
    t1 = EA.releases(p).select("row", "col", "fy", "fp", "sd8")
    t = t4.join(t1, on=["row", "col", "fy", "fp"], how="left")
    sz = t["sz"].cast(pl.Float64).to_numpy()
    rz = t["rz"].cast(pl.Float64).to_numpy()
    sd8 = t["sd8"].cast(pl.Float64).to_numpy()
    rown = t["rown"].fill_null(False).to_numpy()

    def mean2(a, b):
        n = np.isfinite(a).astype(float) + np.isfinite(b).astype(float)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(n > 0, (np.nan_to_num(a) + np.nan_to_num(b)) / n, np.nan)

    out = t.select("row", "col", "fy", "fp").with_columns(
        pl.Series("surp", mean2(sz, rz)),
        pl.Series("surp_own", mean2(np.where(np.isfinite(sd8), sz, np.nan),
                                    np.where(rown, rz, np.nan))),
        pl.Series("sz", sz), pl.Series("rz", rz),
    )  # fmt: skip
    _XS23_TAB[key] = out
    return out


def _ev23(c: Ctx, field: str) -> np.ndarray:
    """(T, N) float32 NaN with each release's ``field`` at (row, col) (of two releases on one
    row the later fiscal period wins); ``ctx.get`` key r2xs23_ev_<field> (the leak checks
    seed it)."""

    import polars as pl

    def f():
        ev = _tab23(c.p).sort("row", "fy", "fp")
        out = np.full((c.p.T, c.p.N), np.nan, dtype=np.float32)
        v = ev[field].cast(pl.Float64).to_numpy()
        r, cc = ev["row"].to_numpy(), ev["col"].to_numpy()
        ok = np.isfinite(v)
        out[r[ok], cc[ok]] = v[ok]
        return out

    return c.get(f"r2xs23_ev_{field}", f)


def _rel23(c: Ctx) -> np.ndarray:
    """EA1's release marker (1 at every release row), key r2ea1_ev_rel."""
    from veyra.research.alphas.r2 import earnings as EA

    return EA._ev(c.p, c, "rel")


def _cgo23(c: Ctx, kind: str = "raw") -> np.ndarray:
    """CGO(t) per row, key r2xs23_cgo_<kind>: "raw" OW38's 1 - RP(t) / P(t-1) (ACT, 13-quarter
    average cost, ROLL); "mf" the same over mutual-fund advisers (variant b); "p22" against
    P(t-22); "fifo" first-in-first-out cost; "xlt" OW38's main score (z(CGO) residualised on
    12-1 momentum, the 21-session return, PR46's price CGO, the 3-year return and the 3-year
    mean-price ratio)."""
    from veyra.research.alphas.r2 import institutional_holdings as IH

    agg = {"cost": "avg13", "grp": "act", "clock": "roll", "meas": "rp", "minh": 1}

    def f():
        if kind == "xlt":
            return IH._ow38(IH._ow1_key({"ctrl": "xlt"}), ctrl="xlt")(c.p, c)
        if kind == "mf":
            return IH._ow38_cgo(c.p, c, **{**agg, "grp": "mf"})
        if kind == "fifo":
            return IH._ow38_cgo(c.p, c, **{**agg, "cost": "fifo13"})
        if kind == "p22":
            return IH._ow38_cgo(c.p, c, lag=22, **agg)
        return IH._ow38_cgo(c.p, c, **agg)

    return c.get(f"r2xs23_cgo_{kind}", f)


def _cz23(c: Ctx, kind: str) -> tuple[np.ndarray, np.ndarray]:
    """(zc, rk) per row: CGO z-scored over the universe (clipped at 3; OW38's main score is
    already a z) and its rank in [-0.5, 0.5]."""

    def fz():
        x = _cgo23(c, kind)
        if kind == "xlt":
            return x
        return ops.cs_zscore(np.where(c.univ, x, np.nan).astype(np.float32), c.univ, clip=3.0)

    zc = c.get(f"r2xs23_cz_{kind}", fz)
    rk = c.get(f"r2xs23_crk_{kind}", lambda: ops.cs_rank(_cgo23(c, kind), c.univ))
    return zc, rk


def _carry23(ev: np.ndarray, rel: np.ndarray, H: int, lag: int, shape: str = "decay",
             min_live: int = 30, kmax: int = _K23) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Catalogue X12 on a release at row a: live in rows a+lag .. a+lag+H-1, truncated at
    a+``kmax`` (default ``_K23``), ended by any later release of the name (``rel`` or a new ``ev``). Returns
    (value, weight): the event's value carried, and 1 - (t - a - lag) / H for "decay" (1 for
    "hold"); NaN where no event is live and on rows with fewer than ``min_live`` live
    names."""
    T = ev.shape[0]
    rows = np.arange(T, dtype=np.float32)[:, None]
    nan = np.float32(np.nan)
    last_rel = ops.ffill(np.where(np.isfinite(rel) | np.isfinite(ev), rows, nan))
    last_val = ops.ffill(np.where(np.isfinite(ev), rows, nan))
    val = ops.ffill(ev)
    age = rows - last_val
    live = (np.isfinite(last_val) & (last_val == last_rel) & (age >= lag)
            & (age <= min(lag + H - 1, kmax)))  # fmt: skip
    w = (1 - (age - lag) / np.float32(H)) if shape == "decay" else np.ones_like(val)
    few = live.sum(axis=1) < min_live
    live[few] = False
    v = np.where(live, val, nan).astype(np.float32)
    w = np.where(live, w, nan).astype(np.float32)
    return v, w


def _xs23(c: Ctx, *, form: str = "cat", kind: str = "raw", surp: str = "surp", lag: int = 1,
          H: int = 60, shape: str = "decay", subset: str | None = None) -> np.ndarray:  # fmt: skip
    """XS23 score. At the release row a: S = ``surp`` ("surp", "surp_own", "sz", "rz"), CGO
    of ``kind`` (``_cgo23``), m = 1[sign(CGO) = sign(S)], g = 1 + 2 |rk(CGO)|. ``form``:
    "cat" S (0.5 + m g) (catalogue a); "surp" S alone; "cgo" zc alone (CGO's level on the
    release names); "add" zs(S) + zs(zc) among the live names each session (variant d);
    "inter" the catalogue's interaction term S m g residualised on S and zc among the live
    names; "absint" |S| zc residualised on S, zc and |S|. ``subset`` "match" / "unmatch":
    only releases with m = 1 / m = 0 (score S). Painted from a+``lag`` over ``H`` rows
    (``shape`` "decay" or "hold"), truncated at a+50; a release without CGO has m = 0,
    rk = 0 and zc missing."""
    s = _ev23(c, surp)
    rel = _rel23(c)
    cg = _cgo23(c, kind)
    zc, rk = _cz23(c, kind)
    ok = np.isfinite(s)
    with np.errstate(invalid="ignore"):
        m = (np.sign(cg) == np.sign(s)) & (s != 0) & np.isfinite(cg)
    g = 1 + 2 * np.abs(np.nan_to_num(rk))
    if subset == "match":
        ok &= m
    elif subset == "unmatch":
        ok &= ~m
    if form in ("cat", "surp", "cgo"):
        if form == "cat":
            x = s * (0.5 + m * g)
        elif form == "surp":
            x = s
        else:
            x = np.where(np.isfinite(s), zc, np.nan)
        x = np.where(ok, x, np.nan).astype(np.float32)
        v, w = _carry23(x, rel, H, lag, shape)
        return (v * w).astype(np.float32)
    # forms combined among the live names each session: carry S, zc and the product
    sv, w = _carry23(np.where(ok, s, np.nan).astype(np.float32), rel, H, lag, shape)
    live = np.isfinite(sv)

    def carried(x):
        # the event's value of x at a, on the same live set as S (x NaN where missing)
        z = np.where(ok, np.where(np.isfinite(x), x, np.float32(1e30)), np.nan)
        v = _carry23(z.astype(np.float32), rel, H, lag, shape)[0]
        return np.where(live & (v < 1e29), v, np.nan).astype(np.float32)

    cv = carried(zc)
    if form == "add":
        out = ops.cs_zscore(sv, live, clip=3.0) + ops.cs_zscore(cv, live, clip=3.0)
    elif form == "inter":
        iv = carried(s * (m * g))
        out = ops.cs_neutralize(iv, [sv, cv], live)
    elif form == "absint":
        iv = carried(np.abs(s) * zc)
        out = ops.cs_neutralize(iv, [sv, cv, np.abs(sv)], live)
    else:
        raise ValueError(form)
    return (out * w).astype(np.float32)


def _reg23(suffix: str, desc: str, *, transform: str = "z", scale: str = "rank", **kw):
    name = _N23 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs23(c, **kw)

    alpha(name, FAMILY, D23, desc, horizon=H23, transform=transform, scale=scale,
          gated=True)(f)  # fmt: skip


_D23 = ("SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at "
        "the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F "
        "filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]")  # fmt: skip
_DK = "; decayed over 60 sessions from a+1, truncated at a+50 (decision 12)"
# batch 1, planned before any result: the catalogue, its variants, the controls and timing
_reg23("", _D23 + "; SURP (0.5 + m (1 + 2 |rk CGO|))" + _DK + " (catalogue a)")
_reg23("surp", "Control: SURP alone" + _DK, form="surp")
_reg23("cgo_ev", "Control: z(CGO) at the release alone, on the same release names" + _DK,
       form="cgo")  # fmt: skip
_reg23("match", _D23 + "; SURP on matched releases only (m = 1)" + _DK, form="surp",
       subset="match")  # fmt: skip
_reg23("unmatch", _D23 + "; SURP on unmatched releases only (m = 0, the complement)" + _DK,
       form="surp", subset="unmatch")  # fmt: skip
_reg23("rank", _D23 + "; catalogue score, rank transform" + _DK, transform="rank")
_reg23("add", _D23 + "; zs(SURP) + zs(z CGO), each z-scored among the live release names "
       "each session (variant d, the additive comparison)" + _DK, form="add")  # fmt: skip
_reg23("inter", _D23 + "; pure interaction: SURP m (1 + 2 |rk CGO|) residualised on SURP and "
       "z(CGO) among the live release names each session" + _DK, form="inter")  # fmt: skip
_reg23("absint", _D23 + "; pure interaction, linear form: |SURP| z(CGO) residualised on SURP, "
       "z(CGO) and |SURP| among the live release names" + _DK, form="absint")  # fmt: skip
_reg23("mf", _D23 + "; CGO of mutual-fund advisers' cost basis only (variant b)" + _DK,
       kind="mf")  # fmt: skip
_reg23("xlt", _D23 + "; sign and rank from OW38's main score (CGO residualised on every "
       "price path) in place of the raw CGO" + _DK, kind="xlt")  # fmt: skip
_reg23("p22", _D23 + "; CGO against the close of a-22 (without the pre-release month)" + _DK,
       kind="p22")  # fmt: skip
_reg23("d21", _D23 + "; catalogue score decayed over 21 sessions from a+1 (short hold)", H=21)
_reg23("a0", _D23 + "; catalogue score decayed over 60 sessions from a (entry at the release "
       "session), truncated at a+50", lag=0)  # fmt: skip
_reg23("own", _D23 + "; SURP over the components with their own scale only (EA5's lever)"
       + _DK, surp="surp_own")  # fmt: skip
# batch 2 (after batch 1 and the event study: no interaction. The additive form (d) does as
# well as the catalogue, the pure interaction is flat, matched surprises drift no more per
# unit than unmatched ones, and the raw CGO is mostly momentum (beta 0.6) and the pre-release
# run-up. OW38's clean CGO (``xlt``) carries a level effect after releases; the surprise
# drifts on a+1 and in months two and three, which entry at a, the own scale and a flat hold
# capture (EA1/EA4's levers)): the comparisons with the clean CGO, the levers, variant (c)
_DH = "; held flat from a to a+50 (51 sessions: the drift window the event study shows), "
_reg23("xlt_add", _D23 + "; additive with the clean CGO: zs(SURP) + zs(OW38 main score) among "
       "the live release names" + _DK, form="add", kind="xlt")  # fmt: skip
_reg23("xlt_inter", _D23 + "; pure interaction with the clean CGO: SURP m (1 + 2 |rk|) "
       "residualised on SURP and the OW38 main score among the live release names" + _DK,
       form="inter", kind="xlt")  # fmt: skip
_reg23("xlt_cgo_ev", "Control: OW38's main score at the release alone, on the release names"
       + _DK, form="cgo", kind="xlt")  # fmt: skip
_reg23("xlt_match", _D23 + "; SURP on releases whose sign matches OW38's main score only"
       + _DK, form="surp", subset="match", kind="xlt")  # fmt: skip
_reg23("xlt_unmatch", _D23 + "; SURP on releases whose sign does not match OW38's main score "
       "(the complement of __xlt_match)" + _DK, form="surp", subset="unmatch",
       kind="xlt")  # fmt: skip
_reg23("xlt_a0", _D23 + "; sign and rank from OW38's main score; decayed over 60 sessions from "
       "a (entry at the release session), truncated at a+50", kind="xlt", lag=0)  # fmt: skip
_reg23("xlt_a0_d21", _D23 + "; sign and rank from OW38's main score; decayed over 21 sessions "
       "from a (short hold)", kind="xlt", lag=0, H=21)  # fmt: skip
_reg23("o50vs", _D23 + "; own-scale SURP" + _DH + "inverse-volatility sizing (EA1/EA4's "
       "levers)", surp="surp_own", lag=0, H=51, shape="hold", scale="vol")  # fmt: skip
_reg23("surp_o50vs", "Control: own-scale SURP alone" + _DH + "inverse-volatility sizing",
       form="surp", surp="surp_own", lag=0, H=51, shape="hold", scale="vol")  # fmt: skip
_reg23("xlt_o50vs", _D23 + "; sign and rank from OW38's main score; own-scale SURP" + _DH
       + "inverse-volatility sizing", kind="xlt", surp="surp_own", lag=0, H=51, shape="hold",
       scale="vol")  # fmt: skip
_reg23("xlt_add_o50vs", _D23 + "; zs(own-scale SURP) + zs(OW38 main score) among the live "
       "release names" + _DH + "inverse-volatility sizing", form="add", kind="xlt",
       surp="surp_own", lag=0, H=51, shape="hold", scale="vol")  # fmt: skip
_reg23("xlt_inter_o50vs", _D23 + "; pure interaction with the clean CGO (as __xlt_inter) on "
       "own-scale SURP" + _DH + "inverse-volatility sizing", form="inter", kind="xlt",
       surp="surp_own", lag=0, H=51, shape="hold", scale="vol")  # fmt: skip


def _xs23_8k(c: Ctx, *, form: str = "cat", kind: str = "raw", H: int = 60) -> np.ndarray:
    """Variant (c): hard non-earnings 8-Ks (XS11's ``h_k``: an original 8-K with an f8H item
    and no item 2.02, known on t0), with no 2.02 8-K in the return windows of t0-1 and t0.
    z0 = z[t0] clipped at +-3 (XS11's reaction: the industry-adjusted return of t0 over
    sigma63), so the event starts at t0+1. CGO, its sign and rank are read at t0 (P(t0-1)).
    ``form`` "cat": z0 (0.5 + m (1 + 2 |rk|)); "base": z0 alone. Every new hard 8-K ends the
    name's older event. DECAY over ``H`` rows from t0+1, truncated at t0+50."""
    ev = (_f11(c, "h_k") > 0) & np.isfinite(_z11(c))
    ev = _shift(ev, 1) & (_win(_f11(c, "e_r"), 1, 2) == 0)
    z0 = np.clip(ops.delay(_z11(c), 1), -3, 3)
    cg = ops.delay(_cgo23(c, kind), 1)
    rk = ops.delay(_cz23(c, kind)[1], 1)
    with np.errstate(invalid="ignore"):
        m = (np.sign(cg) == np.sign(z0)) & (z0 != 0) & np.isfinite(cg)
    x = z0 * (0.5 + m * (1 + 2 * np.abs(np.nan_to_num(rk)))) if form == "cat" else z0
    x = np.where(ev, x, np.nan).astype(np.float32)
    rel = np.where(ev, np.float32(1.0), np.float32(np.nan))
    v, w = _carry23(x, rel, H, 0, kmax=_K23 - 1)
    return (v * w).astype(np.float32)


for _suf, _form, _desc in (
    ("8k", "cat", "z0 (0.5 + m (1 + 2 |rk CGO|)), m = 1[sign CGO = sign z0] (variant c)"),
    ("8k_base", "base", "z0 alone (the base of variant c)"),
):
    alpha(_N23 + "__" + _suf, FAMILY, D23, "Hard non-earnings 8-Ks (XS11's f8H, no 2.02 "
          "nearby): reaction z0 = the industry-adjusted return of the filing session over "
          "sigma63, clipped +-3; " + _desc + "; decayed over 60 sessions from the next "
          "session, truncated at 50 sessions after the filing", horizon=H23, transform="z",
          gated=True)(lambda p, c, _form=_form: _xs23_8k(c, form=_form))  # fmt: skip
# batch 3 (after batch 2: the clean CGO alone on the release names, decay-weighted, earns 1.01
# at h0 with a P&L correlation of only 0.55 with OW38's main; the surprise adds nothing to it
# and the pure interaction with the clean CGO is flat or negative). Is the clean CGO stronger
# in the weeks after a release than outside them (news timing, not the surprise's sign)?


def _xs23_win(c: Ctx, inside: bool, kind: str = "xlt") -> np.ndarray:
    """The CGO score of ``kind`` (OW38's main score for "xlt") on universe names with an EA1
    release in the last 51 sessions (a .. a+50; ``inside``), or on the other universe names
    (the complement), flat; NaN elsewhere."""
    rel = _rel23(c)
    v = _carry23(rel, rel, 51, 0, "hold", min_live=0)[0]
    live = np.isfinite(v)
    zc = _cz23(c, kind)[0]
    m = (live if inside else ~live) & c.univ
    return np.where(m, zc, np.nan).astype(np.float32)


for _suf, _ins, _desc in (
    ("xlt_in", True, "on names with an earnings release in the last 51 sessions (a .. a+50)"),
    (
        "xlt_out",
        False,
        "on names without an earnings release in the last 51 sessions (the complement of __xlt_in)",
    ),
):
    alpha(_N23 + "__" + _suf, FAMILY, D23, "Control for the news timing: OW38's main score "
          "(clean CGO), held flat " + _desc, horizon=H23, transform="z",
          gated=True)(lambda p, c, _ins=_ins: _xs23_win(c, _ins))  # fmt: skip
_reg23("xlt_absint", _D23 + "; pure interaction, linear form, with the clean CGO: |SURP| x OW38 "
       "main score residualised on SURP, the score and |SURP| among the live release names"
       + _DK, form="absint", kind="xlt")  # fmt: skip
# the decomposition in the levers' form (own-scale SURP, a .. a+50 flat, inverse-volatility)
_reg23("xlt_cgo_o50vs", "Control: OW38's main score alone on the own-scale release names"
       + _DH + "inverse-volatility sizing", form="cgo", kind="xlt", surp="surp_own", lag=0,
       H=51, shape="hold", scale="vol")  # fmt: skip
_reg23("xlt_absint_o50vs", _D23 + "; linear pure interaction with the clean CGO (as "
       "__xlt_absint) on own-scale SURP" + _DH + "inverse-volatility sizing", form="absint",
       kind="xlt", surp="surp_own", lag=0, H=51, shape="hold", scale="vol")  # fmt: skip
_reg23("xlt_match_o50vs", _D23 + "; own-scale SURP on releases whose sign matches OW38's main "
       "score only" + _DH + "inverse-volatility sizing", form="surp", subset="match",
       kind="xlt", surp="surp_own", lag=0, H=51, shape="hold", scale="vol")  # fmt: skip
_reg23("xlt_unmatch_o50vs", _D23 + "; own-scale SURP on the other releases (complement of "
       "__xlt_match_o50vs)" + _DH + "inverse-volatility sizing", form="surp",
       subset="unmatch", kind="xlt", surp="surp_own", lag=0, H=51, shape="hold",
       scale="vol")  # fmt: skip
# batch 4: plateau of the levers' form around __xlt_o50vs (hold length, sizing, SURP scale,
# entry row, transform)
_LV = {"kind": "xlt", "surp": "surp_own", "lag": 0, "shape": "hold"}
for _suf, _kw, _sc, _tr, _desc in (
    ("xlt_o30vs", {"H": 31}, "vol", "z", "held flat a .. a+30, inverse-volatility sizing"),
    ("xlt_o40vs", {"H": 41}, "vol", "z", "held flat a .. a+40, inverse-volatility sizing"),
    ("xlt_o50", {"H": 51}, "rank", "z", "held flat a .. a+50, rank sizing (no volatility scaling)"),
    (
        "xlt_o50vs_rank",
        {"H": 51},
        "vol",
        "rank",
        "held flat a .. a+50, inverse-volatility sizing, rank transform",
    ),
    (
        "xlt_s50vs",
        {"H": 51, "surp": "surp"},
        "vol",
        "z",
        "every SURP (fallback scale included), held flat a .. a+50, inverse-volatility sizing",
    ),
    (
        "xlt_o50vs_a1",
        {"H": 50, "lag": 1},
        "vol",
        "z",
        "held flat a+1 .. a+50 (catalogue entry row), inverse-volatility sizing",
    ),
):
    _reg23(_suf, _D23 + "; sign and rank from OW38's main score; own-scale SURP unless stated; "
           + _desc, transform=_tr, scale=_sc, **{**_LV, **_kw})  # fmt: skip


# =========================================================================== XS51
# XS51 ``insider_vs_short``: insiders and short sellers on the same or opposite sides
# (Massa, Qian, Xu & Zhang 2015 in spirit; the squeeze leg is new). When insiders sell
# abnormally while shorts build, two informed groups agree and the stock falls; when insiders
# buy a heavily shorted stock, the shorts face an informed buyer and a squeeze.
# Report: docs/alpha_research/reports/cross_source/XS51.md.
#
# Insiders (catalogue X7, insider I3-I5, I13): IB_w = distinct officers and directors (people)
# with an EV_BUY owner-day (IN5's ``_ev5``: code P, no 10b5-1 flag, priced within 20% of the
# reference close, >= $10,000) whose K is in (t - w, t]; IS_w the same for XS21's EV_SELL
# (``_ev_sell21``: discretionary sales, not exercise- or withholding-linked); IABS_w =
# max(IS_w - SEAS(IS_w), 0) with IN25's history-covered seasonal mean (windows ending 252, 504
# and 756 sessions before, at least two; IABS = 0 where it has none); INET_w = IB_w - IABS_w.
# Shorts (catalogue X6, short-selling shared definitions):
# - position (2018 on): FINRA short interest per report j (symbols summed), sir = SI / sh(s_j)
#   capped at 1, dsi = (SI - SIprev) / sh(s_j) (on a split flag, or shares moving by more than
#   1.5x between reports, sir_j - sir_{j-1}), u = dsi / sd of the stock's dsi over its previous
#   12 reports (at least 6; floored at the 20th percentile across stocks that settlement date),
#   clipped to +-5; a report's values run from its ``known`` session for at most 25 sessions.
#   sh = SH4's shares known at the settlement row (market cap over the close one session before).
# - flow (whole window): SH2's pseudo short interest PSI (sto = SV / sh against its median over
#   d-252 .. d-64, at least 120 days, recomputed every 5 sessions; winsorised across members at
#   1% / 99%; summed over 252 sessions with half-life 63) and M_21(a) (SH12's mean abnormal
#   short ratio over the 21 sessions to d).
# - SHT = rk(sir) (position) or rk(PSI) (flow) among the universe in [-0.5, 0.5]; short build =
#   u (position) or M_21(a) (flow). "sw" (the catalogue's switch) uses the position inputs on
#   sessions where at least half the universe has a u, the flow inputs before.
# Catalogue score: rk(INET_63) (1 + 2 max(SHT, 0) 1[IB_63 >= 1]) - 1[IABS_63 >= 2 and build > 0]
# (1 + max(SHT, 0)), carried over every universe name.
# Timing: an insider event counts from K (public by 15:30) and is traded at the close of K, its
# price band and market cap from bars through K-1. FINRA's daily file of d and bar d are built on
# the as-of row d and delayed one row (SH1's rule). A short-interest report counts from its
# ``known`` session (the session after FINRA's after-close publication). Look-back: the seasonal
# baseline reads windows ending 756 sessions back (+62, each event +63 of bars); PSI reads
# 252 + 256 + 1 sessions; u reads 12 reports (about 6 months): all within 1,008.

D51 = "XS51"
H51 = "1-3m"
_N51 = "r2_xs51_insider_vs_short"
W51 = 63  # insider window, sessions
SI_AGE51 = 25  # sessions a short-interest report is carried at most
PSI_STEP51 = 5  # sessions between recomputations of PSI's baseline median


def _ib51(p, c: Ctx, w: int = W51) -> np.ndarray:
    """IB_w: distinct EV_BUY owners with K in (t - w, t]; float32."""
    from veyra.research.alphas.r2 import insider_trades as IT

    return c.get(f"r2xs51_ib{w}",
                 lambda: IT._live_owners(p, IT._ev5(p, c), w).astype(np.float32))  # fmt: skip


def _iabs51(p, c: Ctx, w: int = W51) -> np.ndarray:
    """IABS_w = max(IS_w - SEAS(IS_w), 0) (IN25's ``_seas25``); 0 where SEAS has no value."""
    from veyra.research.alphas.r2 import insider_trades as IT

    def f():
        is_w = IT._live_owners(p, _ev_sell21(p, c), w).astype(np.float32)
        b = IT._seas25(p, c, is_w, w)
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(b), np.maximum(is_w - b, 0), 0).astype(np.float32)

    return c.get(f"r2xs51_iabs{w}", f)


def _psi51(p, c: Ctx) -> np.ndarray:
    """SH2's pseudo short interest on the as-of row d (delay one row before use)."""
    import warnings

    from veyra.research.alphas.r2 import short_selling as SS

    def f():
        ok = SS._valid(p, c)
        sv, sh = SS._finra(p, c, "short_volume", SS.K_SV), SS._shares4(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            sto = np.where(ok & (sh > 0), sv / sh, np.nan).astype(np.float32)
        T, N = sto.shape
        base = np.full((T, N), np.nan, dtype=np.float32)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            for g in range(0, T, PSI_STEP51):
                hi = g - 64  # window rows g-252 .. g-64, all at or before d-64 for d >= g
                if hi < 0:
                    continue
                win = sto[max(g - 252, 0) : hi + 1]
                med = np.nanmedian(win, axis=0)
                base[g : g + PSI_STEP51] = np.where(np.isfinite(win).sum(0) >= 120, med, np.nan)
        e = ops.cs_winsorize(sto - base, 0.01, p.member)
        v = np.isfinite(e)
        e0 = np.nan_to_num(e).astype(np.float64)
        lam = 0.5 ** (1.0 / 63.0)
        lamL = lam**252
        out = np.empty((T, N), dtype=np.float64)
        acc = np.zeros(N, dtype=np.float64)
        for d in range(T):
            acc = acc * lam + e0[d]
            if d >= 252:
                acc -= lamL * e0[d - 252]
            out[d] = acc
        cnt = ops.ts_sum(v.astype(np.float32), 252, 1)
        return np.where(cnt >= 126, out, np.nan).astype(np.float32)

    return c.get("r2xs51_psi", f)


def _si51(p, c: Ctx, field: str) -> np.ndarray:
    """``field`` "sir" or "u" of the latest short-interest report known by row t (carried at
    most ``SI_AGE51`` sessions from its ``known`` session); NaN before 2018."""

    def build(which):
        import polars as pl

        from veyra.research.alphas.dx import _fl_data as D
        from veyra.research.alphas.r2 import short_selling as SS

        path = D.config.DATA_DIR / "clean" / "finra" / "short_interest.parquet"
        last = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
        out = np.full((p.T, p.N), np.nan, dtype=np.float32)
        if not path.exists():
            return out
        d = (
            pl.read_parquet(path, columns=["security_id", "settlement_date", "known",
                                           "short_interest", "prev_short_interest",
                                           "split_flag"])
            .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= last))
            .group_by("security_id", "settlement_date")
            .agg(pl.col("known").max(),
                 pl.col("short_interest").cast(pl.Float64).sum().alias("si"),
                 pl.col("prev_short_interest").cast(pl.Float64).sum().alias("prev"),
                 (pl.col("split_flag").fill_null("") == "S").any().alias("spl"))
            .sort("security_id", "settlement_date")
        )  # fmt: skip
        dates = p.dates.astype("datetime64[D]")
        pos = {s: i for i, s in enumerate(p.ids)}
        col = np.array([pos.get(s, -1) for s in d["security_id"].to_list()], dtype=np.int64)
        rs = np.searchsorted(dates, d["settlement_date"].to_numpy().astype("datetime64[D]"),
                             "right") - 1  # fmt: skip
        rk = np.searchsorted(dates, d["known"].to_numpy().astype("datetime64[D]"), "left")
        ok = (col >= 0) & (rs >= 0) & (rk < p.T) & (rk > rs)
        d = d.filter(pl.Series(ok))
        col, rs, rk = col[ok], rs[ok], rk[ok]
        sh = np.asarray(SS._shares4(p, c)[rs, col], dtype=np.float64)
        d = d.with_columns(pl.Series("sh", np.where(sh > 0, sh, np.nan)), pl.Series("r", rk),
                           pl.Series("c", col)).fill_nan(None)  # fmt: skip
        g = "security_id"
        raw = pl.col("si") / pl.col("sh")
        jump = (pl.col("sh") / pl.col("sh").shift(1).over(g)).log().abs() > np.log(1.5)
        d = d.with_columns(
            raw.clip(upper_bound=1.0).alias("sir"),
            pl.when(pl.col("spl") | jump.fill_null(False))
            .then(raw - raw.shift(1).over(g))
            .otherwise((pl.col("si") - pl.col("prev")) / pl.col("sh"))
            .alias("dsi"),
        )
        d = d.with_columns(pl.col("dsi").shift(1).rolling_std(12, min_samples=6).over(g)
                           .alias("sd"))  # fmt: skip
        d = d.with_columns(pl.col("sd").quantile(0.2).over("settlement_date").alias("fl"))
        d = d.with_columns(
            pl.when(pl.col("sd").is_not_null())
            .then((pl.col("dsi") / pl.max_horizontal("sd", "fl")).clip(-5.0, 5.0))
            .alias("u")
        ).sort("r")
        v = d[which].cast(pl.Float64).fill_null(np.nan).to_numpy()
        out[d["r"].to_numpy(), d["c"].to_numpy()] = v
        # a missing value in a newer report blanks the older one, not carried past it
        seen = np.zeros((p.T, p.N), dtype=bool)
        seen[d["r"].to_numpy(), d["c"].to_numpy()] = True
        fill = ops.ffill(np.where(seen, np.where(np.isfinite(out), out, np.inf), np.nan),
                         limit=SI_AGE51 - 1)  # fmt: skip
        return np.where(np.isinf(fill), np.nan, fill).astype(np.float32)

    return c.get(f"r2xs51_{field}", lambda: build(field))


def _posrows51(p, c: Ctx) -> np.ndarray:
    """(T, 1) sessions where at least half the universe has a short-interest surprise u."""
    u = _si51(p, c, "u")
    n = c.univ.sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        frac = (np.isfinite(u) & c.univ).sum(axis=1) / np.maximum(n, 1)
    return (frac >= 0.5)[:, None]


def _sht51(p, c: Ctx, src: str = "sw") -> np.ndarray:
    """SHT in [-0.5, 0.5] among the universe: "pos" rk(sir), "flow" rk(PSI of t-1), "sw" pos on
    the sessions of ``_posrows51``, flow before."""

    def f():
        if src == "pos":
            return ops.cs_rank(_si51(p, c, "sir"), c.univ)
        if src == "flow":
            return ops.cs_rank(ops.delay(_psi51(p, c), 1), c.univ)
        return np.where(_posrows51(p, c), _sht51(p, c, "pos"), _sht51(p, c, "flow"))

    return c.get(f"r2xs51_sht_{src}", f)


def _build51(p, c: Ctx, src: str = "sw") -> np.ndarray:
    """Short build: "pos" u of the latest report, "flow" M_21(a) of t-1 (SH12's ``_A12``),
    "sw" as ``_sht51``."""
    from veyra.research.alphas.r2 import short_selling as SS

    if src == "pos":
        return _si51(p, c, "u")
    if src == "flow":
        return c.get("r2xs51_a21", lambda: ops.delay(SS._A12(p, c, 21), 1))
    return np.where(_posrows51(p, c), _build51(p, c, "pos"), _build51(p, c, "flow"))


def _xs51(p, c: Ctx, *, src: str = "sw", legs: str = "both", w: int = W51, k_sell: int = 2,
          ins: str = "rk", m_sq: float = 2.0) -> np.ndarray:  # fmt: skip
    """XS51 score. ``legs`` "both" (catalogue (a)), "sq" (the first term only: rk(INET) with
    the squeeze multiplier, catalogue (b)), "bear" (the agree-bearish term alone), "ins"
    (rk(INET) alone: the insider base, no short information). ``src`` "sw" / "pos" / "flow"
    (catalogue (c)); "pos" gives no score on sessions before ``_posrows51``. ``ins`` "rk"
    rk(INET_w); "ctr" IN1's signed size DEC(ln((1 + bps) / 2), 40) in place of rk(INET)
    (a sparse event score: NaN where IN1 has none)."""
    from veyra.research.alphas.r2 import insider_trades as IT

    ib, iabs = _ib51(p, c, w), _iabs51(p, c, w)
    ctr = ins == "ctr"
    base = np.nan_to_num(IT._ctr(p, c), nan=0.0) if ctr else ops.cs_rank(ib - iabs, c.univ)
    hi = np.maximum(np.nan_to_num(_sht51(p, c, src)), 0).astype(np.float32)
    first = base * (1 + m_sq * hi * (ib >= 1))
    with np.errstate(invalid="ignore"):
        bear = ((iabs >= k_sell) & (_build51(p, c, src) > 0)) * (1 + hi)
    if legs == "both":
        s = first - bear
    elif legs == "sq":
        s = first
    elif legs == "bear":
        s = -bear
    elif legs == "ins":
        s = base
    else:
        raise ValueError(legs)
    s = np.where(c.univ, s, np.nan).astype(np.float32)
    if src == "pos":
        s = np.where(_posrows51(p, c), s, np.float32(np.nan))
    return s


def _reg51(suffix: str, desc: str, *, transform: str = "rank", gated: bool = False, fn=None,
           **kw):  # fmt: skip
    name = _N51 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _xs51(p, c, **kw)

    alpha(name, FAMILY, D51, desc, horizon=H51, transform=transform, gated=gated)(fn or f)


_D51 = ("Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / "
        "director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank "
        "of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build "
        "= short-interest surprise u or M_21 of the abnormal short ratio a")  # fmt: skip
_CAT51 = ("; score rk(INET) (1 + 2 max(SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] "
          "(1 + max(SHT, 0))")  # fmt: skip
_SW = "; position inputs where at least half the universe has u (2018 on), flow inputs before"
# batch 1: the catalogue form and its variants (a)-(c), the insider base, planned before results
_reg51("", _D51 + _CAT51 + _SW + " (catalogue (a))")
_reg51("pos", _D51 + _CAT51 + "; position inputs only (sir, u): no score before 2018",
       src="pos")  # fmt: skip
_reg51("flow", _D51 + _CAT51 + "; flow inputs throughout (PSI, M_21(a); catalogue (c))",
       src="flow")  # fmt: skip
_reg51("sq", _D51 + "; the squeeze term only, rk(INET) (1 + 2 max(SHT, 0) 1[IB >= 1])" + _SW
       + " (catalogue (b))", legs="sq")  # fmt: skip
_reg51("bear", _D51 + "; the agree-bearish term only, -1[IABS >= 2, build > 0] (1 + max(SHT, "
       "0))" + _SW, legs="bear")  # fmt: skip
_reg51("ins_ctrl", "Control: " + _D51 + "; rk(INET) alone (the insider base, no short "
       "information)", legs="ins")  # fmt: skip
# batch 2 (planned with batch 1): the doubt test (insider buys in heavily shorted names
# against other insider buys), each side alone, the bearish leg's short-only control, and the
# squeeze multiplier on IN1's signed size (IN1: counts are flat, the size against market cap
# carries purchases)


def _buy51(p, c: Ctx, which: str, src: str = "sw") -> np.ndarray:
    """Doubt-test books on the universe: "sht" SHT among names with IB_63 >= 1 (NaN
    elsewhere; register gated); "hi" / "lo" 1 for names with IB_63 >= 1 and SHT > 0 / <= 0,
    0 for the other names; "sell" -build among names with IABS_63 >= 2 (gated)."""
    ib, sht = _ib51(p, c), _sht51(p, c, src)
    if which == "sht":
        s = ops.gate(sht, ib >= 1)
    elif which == "sell":
        s = ops.gate(-_build51(p, c, src), _iabs51(p, c) >= 2)
    else:
        with np.errstate(invalid="ignore"):
            on = (ib >= 1) & ((sht > 0) if which == "hi" else (sht <= 0))
        s = on.astype(np.float32)
    return np.where(c.univ, s, np.nan).astype(np.float32)


def _short51(p, c: Ctx, src: str = "sw") -> np.ndarray:
    """Short-only control: -1[build > 0] (1 + max(SHT, 0)), no insider information."""
    hi = np.maximum(np.nan_to_num(_sht51(p, c, src)), 0)
    with np.errstate(invalid="ignore"):
        s = -((_build51(p, c, src) > 0) * (1 + hi))
    return np.where(c.univ, s, np.nan).astype(np.float32)


def _ctrsq51(p, c: Ctx, src: str = "sw", m_sq: float = 2.0) -> np.ndarray:
    """IN1's signed size DEC(ln((1 + bps) / 2), 40) times (1 + m_sq max(SHT, 0)) (IN1's
    sessions with fewer than 20 live names: no score)."""
    from veyra.research.alphas.r2 import insider_trades as IT

    hi = np.maximum(np.nan_to_num(_sht51(p, c, src)), 0)
    return (IT._ctr(p, c) * (1 + m_sq * hi)).astype(np.float32)


_reg51("buy_sht", "Doubt test: " + _D51 + "; among names with IB >= 1 only, score SHT (do "
       "insider buys in heavily shorted names beat other insider buys?)" + _SW, gated=True,
       fn=lambda p, c: _buy51(p, c, "sht"))  # fmt: skip
_reg51("buy_hi", "Doubt test: " + _D51 + "; 1 for names with IB >= 1 and SHT > 0 (insider buys "
       "in the more shorted half), 0 elsewhere" + _SW,
       fn=lambda p, c: _buy51(p, c, "hi"))  # fmt: skip
_reg51("buy_lo", "Doubt test: " + _D51 + "; 1 for names with IB >= 1 and SHT <= 0 (insider buys "
       "in the less shorted half), 0 elsewhere" + _SW,
       fn=lambda p, c: _buy51(p, c, "lo"))  # fmt: skip
_reg51("sell_build", "Doubt test: " + _D51 + "; among names with IABS >= 2 only, score -build "
       "(do abnormal sellers with shorts building do worse than other abnormal sellers?)" + _SW,
       gated=True, fn=lambda p, c: _buy51(p, c, "sell"))  # fmt: skip
_reg51("short_ctrl", "Control: " + _D51 + "; -1[build > 0] (1 + max(SHT, 0)) on every name "
       "(the bearish leg's short side without insiders)" + _SW,
       fn=lambda p, c: _short51(p, c))  # fmt: skip
_reg51("ctr_sq_z", _D51 + "; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), 40) "
       "times (1 + 2 max(SHT, 0)), z-scored" + _SW, transform="z",
       fn=lambda p, c: _ctrsq51(p, c))  # fmt: skip
# batch 3 (after batches 1-2: the catalogue form, 0.50, is its insider base rk(INET), 0.44; the
# rank transform mutes the squeeze multiplier, and the doubt test fails: among insider buys the
# heavily shorted ones do worse (-0.20), buys in the less shorted half beat those in the more
# shorted half (0.16 / 0.08 styled, 0.51 / 0.13 plain); abnormal sellers with shorts building
# do worse than other abnormal sellers (0.17)): the agreement reading (insider buys where shorts
# are few, the multiplier on -SHT), z transforms so the multiplier sizes the bet, the insider
# half of the bearish leg and its complement, the flow side of the buy leg (shorts covering),
# and IN1's signed size with each leg


def _xs51b(p, c: Ctx, *, src: str = "sw", legs: str = "both", sq_sign: float = 1.0,
           m_sq: float = 2.0, ins: str = "rk", bear_w: float = 1.0) -> np.ndarray:  # fmt: skip
    """XS51 batch-3 scores. ``legs``: "both" ins (1 + m_sq max(sq_sign SHT, 0) 1[IB >= 1]) -
    bear_w bear; "iabs" -1[IABS >= 2] (no short condition); "bear_xb" -1[IABS >= 2, build <= 0]
    (the bearish leg's complement). ``ins`` "rk" rk(INET); "ctr" IN1's DEC(ln((1 + bps) / 2),
    40) (0 where IN1 has no live event; NaN on IN1's thin sessions)."""
    from veyra.research.alphas.r2 import insider_trades as IT

    ib, iabs = _ib51(p, c), _iabs51(p, c)
    b = _build51(p, c, src)
    if legs == "iabs":
        s = -(iabs >= 2).astype(np.float32)
    elif legs == "bear_xb":
        with np.errstate(invalid="ignore"):
            s = -((iabs >= 2) & ~(b > 0)).astype(np.float32)
    else:
        base = IT._ctr(p, c) if ins == "ctr" else ops.cs_rank(ib - iabs, c.univ)
        sht = np.nan_to_num(_sht51(p, c, src))
        m = np.maximum(sq_sign * sht, 0).astype(np.float32)
        on = (ib >= 1) if ins == "rk" else np.float32(1.0)
        with np.errstate(invalid="ignore"):
            bear = ((iabs >= 2) & (b > 0)) * (1 + np.maximum(sht, 0))
        s = base * (1 + m_sq * m * on) - bear_w * bear
    return np.where(c.univ, s, np.nan).astype(np.float32)


_AG = " (the agreement reading: insider buys where shorts are few)"
_reg51("z", _D51 + _CAT51 + _SW + "; z-scored (the multiplier sizes the bet)", transform="z")
_reg51("agree_z", _D51 + "; rk(INET) (1 + 2 max(-SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] "
       "(1 + max(SHT, 0))" + _AG + _SW + "; z-scored", transform="z",
       fn=lambda p, c: _xs51b(p, c, sq_sign=-1.0))  # fmt: skip
_reg51("iabs_ctrl", "Control: " + _D51 + "; -1[IABS >= 2] (the bearish leg's insider side, no "
       "short condition)", fn=lambda p, c: _xs51b(p, c, legs="iabs"))  # fmt: skip
_reg51("bear_xb", _D51 + "; -1[IABS >= 2, build <= 0] (abnormal selling without shorts "
       "building: the bearish leg's complement)" + _SW,
       fn=lambda p, c: _xs51b(p, c, legs="bear_xb"))  # fmt: skip
_reg51("buy_cover", "Doubt test: " + _D51 + "; among names with IB >= 1 only, score -build "
       "(insider buys while shorts cover against buys while shorts build)" + _SW, gated=True,
       fn=lambda p, c: ops.gate(-_build51(p, c), (_ib51(p, c) >= 1) & c.univ))  # fmt: skip
_reg51("ctr_agree_z", _D51 + "; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), 40) "
       "times (1 + 2 max(-SHT, 0))" + _AG + _SW + "; z-scored", transform="z",
       fn=lambda p, c: _xs51b(p, c, legs="both", ins="ctr", sq_sign=-1.0, bear_w=0.0))  # fmt: skip
_reg51("ctr_bear_z", _D51 + "; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), 40) "
       "minus 1[IABS >= 2, build > 0] (1 + max(SHT, 0)) (IN1 with the agree-bearish leg)" + _SW
       + "; z-scored", transform="z",
       fn=lambda p, c: _xs51b(p, c, ins="ctr", m_sq=0.0))  # fmt: skip


# batch 4 (after the sub-windows of batches 1-2: every short-information leg flips sign between
# 2012-17 (flow inputs) and 2018-21 (position inputs): buys in heavily shorted names -0.71 then
# +0.43, the bearish leg 0.84 then -0.22, the short-only control 0.96 then -0.71): is it the
# era or the measure? The doubt test and the bearish leg on each measure throughout (the
# position form has no score before 2018), and SHT among the names insiders did not buy (is the
# 2018-21 gain an insider effect or shorted stocks rising in 2020-21?)
def _pos51(p, c: Ctx, src: str, s: np.ndarray) -> np.ndarray:
    """``s`` with no score before ``_posrows51`` when ``src`` is "pos"."""
    return np.where(_posrows51(p, c), s, np.float32(np.nan)) if src == "pos" else s


for _src, _txt in (("flow", "; flow inputs throughout (PSI, M_21(a))"),
                   ("pos", "; position inputs only (sir, u): no score before 2018")):  # fmt: skip
    _reg51(f"buy_sht_{_src}", "Doubt test: " + _D51 + "; among names with IB >= 1 only, score "
           "SHT" + _txt, gated=True,
           fn=lambda p, c, _s=_src: _pos51(p, c, _s, _buy51(p, c, "sht", _s)))  # fmt: skip
    _reg51(f"bear_{_src}", _D51 + "; the agree-bearish term only, -1[IABS >= 2, build > 0] "
           "(1 + max(SHT, 0))" + _txt, src=_src, legs="bear")  # fmt: skip
_reg51("sht_nobuy_ctrl", "Control: " + _D51 + "; among names with IB = 0 only, score SHT (the "
       "doubt test's shorting effect without insider buys)" + _SW, gated=True,
       fn=lambda p, c: ops.gate(_sht51(p, c), (_ib51(p, c) < 1) & c.univ))  # fmt: skip


# batch 5 (after batch 3: IN1's signed size with the agree-bearish leg is the best so far, 0.80
# at h0 against 0.73 for IN1's main alone; the insider half of the bearish leg alone makes 0.24,
# with shorts building 0.32, without (its complement) 0.01): does the short condition add inside
# the combination (control without it), the leg's weight and threshold, the inputs, IN1's
# shorter decay (its h0 pick, H = 20), and the size halves


def _ctrbear51(p, c: Ctx, *, src: str = "sw", w_b: float = 1.0, k: int = 2, h: int = 40,
               cond: bool = True) -> np.ndarray:  # fmt: skip
    """IN1's DEC(ln((1 + bps) / 2), h) minus w_b 1[IABS_63 >= k, build > 0] (1 + max(SHT, 0));
    ``cond`` False: minus w_b 1[IABS_63 >= k] (no short information)."""
    from veyra.research.alphas.r2 import insider_trades as IT

    iabs = _iabs51(p, c)
    if cond:
        hi = np.maximum(np.nan_to_num(_sht51(p, c, src)), 0)
        with np.errstate(invalid="ignore"):
            bear = ((iabs >= k) & (_build51(p, c, src) > 0)) * (1 + hi)
    else:
        bear = (iabs >= k).astype(np.float32)
    s = IT._ctr(p, c, 1.0, h) - w_b * bear
    return np.where(c.univ, s, np.nan).astype(np.float32)


_CB51 = (_D51 + "; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w "
         "1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored")  # fmt: skip
for _suf, _kw, _txt in (
    (
        "ctr_iabs_z",
        {"cond": False},
        "Control: as __ctr_bear_z without the short condition: minus 1[IABS >= 2]",
    ),
    ("ctr_bear_w2_z", {"w_b": 2.0}, "w = 2, k = 2, H = 40"),
    ("ctr_bear_w05_z", {"w_b": 0.5}, "w = 0.5, k = 2, H = 40"),
    ("ctr_bear_k1_z", {"k": 1}, "w = 1, k = 1, H = 40"),
    ("ctr_bear_flow_z", {"src": "flow"}, "w = 1, k = 2, H = 40; flow inputs throughout"),
    ("ctr20_bear_z", {"h": 20}, "w = 1, k = 2, H = 20 (IN1's shorter decay)"),
):
    _reg51(_suf, (_txt + "; " + _CB51) if _txt.startswith("Control") else (_CB51 + "; " + _txt
           + ("" if "flow" in _txt else _SW)), transform="z",
           fn=lambda p, c, _k=_kw: _ctrbear51(p, c, **_k))  # fmt: skip
for _sm in (True, False):
    _reg51("ctr_bear_z_" + ("small" if _sm else "large"), _CB51 + "; w = 1, k = 2, H = 40" + _SW
           + "; traded in the " + ("less" if _sm else "more") + " liquid half of the universe "
           "only (63-session dollar volume through t-1)", transform="z", gated=True,
           fn=lambda p, c, _sm=_sm: ops.gate(_ctrbear51(p, c), _half21(c, _sm)))  # fmt: skip


# batch 6 (after batch 4: the doubt test turns with the era, not the measure: insider buys in
# heavily shorted names lose to other buys in 2012-17 (-0.71 on PSI) and win in 2018-21 (+0.76
# on PSI, +0.61 on short interest); the agree-bearish leg works on the flow build M_21(a) (0.52,
# both eras positive) and not on the short-interest surprise u (2018-21: -0.18 against +0.18 for
# the flow build): the flow bearish leg's plateau (threshold, build window, the build's size)
# and IN1's signed size with it


def _bearf51(p, c: Ctx, *, k: int = 2, wa: int = 21, mag: bool = False) -> np.ndarray:
    """Flow agree-bearish leg: -1[IABS_63 >= k, M_wa(a) > 0] (1 + max(rk(PSI), 0)) (``mag``:
    -1[IABS_63 >= k] max(M_wa(a), 0), the build's size in place of the crowding weight), on the
    universe; M_wa(a) of t-1 (SH12's ``_A12``)."""
    from veyra.research.alphas.r2 import short_selling as SS

    iabs = _iabs51(p, c)
    b = c.get(f"r2xs51_a{wa}", lambda: ops.delay(SS._A12(p, c, wa), 1))
    with np.errstate(invalid="ignore"):
        if mag:
            s = -((iabs >= k) * np.maximum(np.nan_to_num(b), 0))
        else:
            hi = np.maximum(np.nan_to_num(_sht51(p, c, "flow")), 0)
            s = -(((iabs >= k) & (b > 0)) * (1 + hi))
    return np.where(c.univ, s, np.nan).astype(np.float32)


_BF = (_D51 + "; flow agree-bearish leg -1[IABS >= k, M_w(a) > 0] (1 + max(rk(PSI), 0)) "
       "on every name")  # fmt: skip
_reg51("bear_flow_k1", _BF + "; k = 1, w = 21", fn=lambda p, c: _bearf51(p, c, k=1))
_reg51("bear_flow_k3", _BF + "; k = 3, w = 21", fn=lambda p, c: _bearf51(p, c, k=3))
_reg51("bear_flow_a10", _BF + "; k = 2, w = 10", fn=lambda p, c: _bearf51(p, c, wa=10))
_reg51("bear_flow_a42", _BF + "; k = 2, w = 42", fn=lambda p, c: _bearf51(p, c, wa=42))
_reg51("bear_flow_mag_z", _D51 + "; -1[IABS >= 2] max(M_21(a), 0) (the build's size; flow "
       "inputs), z-scored", transform="z", fn=lambda p, c: _bearf51(p, c, mag=True))  # fmt: skip
_reg51("ctr20_bear_flow_z", _CB51 + "; w = 1, k = 2, H = 20; flow inputs throughout",
       transform="z", fn=lambda p, c: _ctrbear51(p, c, src="flow", h=20))  # fmt: skip
# the flow combination's plateau (leg weight, threshold) and size halves
for _suf, _kw, _txt in (
    ("ctr_bear_flow_w05_z", {"w_b": 0.5}, "w = 0.5, k = 2, H = 40"),
    ("ctr_bear_flow_w2_z", {"w_b": 2.0}, "w = 2, k = 2, H = 40"),
    ("ctr_bear_flow_k1_z", {"k": 1}, "w = 1, k = 1, H = 40"),
):
    _reg51(_suf, _CB51 + "; " + _txt + "; flow inputs throughout", transform="z",
           fn=lambda p, c, _k=_kw: _ctrbear51(p, c, src="flow", **_k))  # fmt: skip
for _sm in (True, False):
    _reg51("ctr_bear_flow_z_" + ("small" if _sm else "large"), _CB51 + "; w = 1, k = 2, H = 40; "
           "flow inputs throughout; traded in the " + ("less" if _sm else "more") + " liquid half "
           "of the universe only (63-session dollar volume through t-1)", transform="z",
           gated=True,
           fn=lambda p, c, _sm=_sm: ops.gate(_ctrbear51(p, c, src="flow"), _half21(c, _sm)))  # fmt: skip
# batch 7 (controls for the threshold-1 forms, the main's choice: does the flow short condition
# add at k = 1 too?)
_reg51("iabs_k1_ctrl", "Control: " + _D51 + "; -1[IABS >= 1] (the k = 1 bearish leg's insider "
       "side, no short condition)",
       fn=lambda p, c: np.where(c.univ, -(_iabs51(p, c) >= 1).astype(np.float32), np.nan))  # fmt: skip
_reg51("ctr_iabs_k1_z", "Control: as __ctr_bear_flow_k1_z without the short condition: minus "
       "1[IABS >= 1]; " + _CB51, transform="z",
       fn=lambda p, c: _ctrbear51(p, c, k=1, cond=False))  # fmt: skip


# =========================================================================== XS110
# XS110 ``hf_pressure_in_funding_stress``: levered holders' pressure when funding tightens
# (Brunnermeier & Pedersen 2009). Report:
# docs/alpha_research/reports/cross_source/XS110.md.
# Holder-pressure moves come from forced selling, strongest when the holders are levered hedge
# funds and funding conditions worsen. Catalogue: score = P (1 + max(S, 0)) - rk(C) max(S - 1, 0).
#
# P: OW46's signal, ORTH(HP[HF, LEV, w]) (``institutional_holdings._ow46``, its cache keys and
#   conventions: 13F reports known by the snapshot S(q), live S(q) .. S(q+1); returns through
#   t-1); w = 21 as the catalogue writes it; ``press`` "w10" the OW46 catalogue form and "main"
#   OW46's main (all HF advisers, winning holders only, w = 10).
# C: OWC5, log(1 + DTL) ranked within market-cap deciles (rk in [-0.5, 0.5]); DTL = sum over
#   HF advisers (OW46's HF set; the snapshot clock) of the position value at the quarter-end
#   close x P(t-1) / P(q) (split-adjusted close) / the 63-session mean dollar volume through
#   t-1; market cap of t-1. Names without an HF holder have DTL = 0.
# S: mean of three z-scores, each against its own trailing 252 rows (126+ values): the
#   21-session change of BAA10Y (the latest observation known at the decision: its first
#   value, from its ``known`` session, or ``known_est`` for observations ALFRED backfilled
#   before its first vintage of 2014-01), the VIX level and VIX / VIX3M (Cboe closes, known the
#   next session: closes through t-1). "nfci": the z-score of the latest first-print NFCI
#   (each weekly observation's first ALFRED vintage, never a revised value, kept only when
#   it is within 21 days of the observation: from 2011-05) against the 52 first prints
#   before it and itself.
# Time-series scaling of a cross-sectional book is removed by the evaluator (scores are
# transformed per row, then scaled to gross 1), so the catalogue's (b) trades exactly as P;
# the stress conditioning is tested by session-gated books (no position = NaN on the other
# sessions) and in the report's scratch diagnostics. Look-back: 252 + 21 rows of macro data,
# 52 NFCI prints (about 260 sessions), OW46's two quarters of holdings, 64 rows of returns.

_N110 = "r2_xs110_hf_pressure_in_funding_stress"
_CUT110: _dt.date | None = None  # leak tests only: read macro rows known by this date
_S110_WIN = 252
_S110_MIN = 126
_REB110 = 20  # sessions of the rebound leg (catalogue d)


def _asof110(dates: np.ndarray, known, obs, val) -> np.ndarray:
    """(T,) value of the latest observation (largest ``obs``) whose ``known`` <= each date."""
    k = np.asarray(known).astype("datetime64[D]")
    o = np.asarray(obs).astype("datetime64[D]").astype(np.int64)
    v = np.asarray(val, dtype=np.float64)
    if v.size == 0:
        return np.full(len(dates), np.nan)
    order = np.lexsort((o, k))
    k, o, v = k[order], o[order], v[order]
    run = np.maximum.accumulate(o)
    best = np.maximum.accumulate(np.where(o == run, np.arange(o.size), 0))
    pos = np.searchsorted(k, dates, side="right") - 1
    return np.where(pos >= 0, v[best[np.maximum(pos, 0)]], np.nan)


def _mac110(p) -> dict[str, np.ndarray]:
    """(T,) float64 inputs known at the 15:30 decision of each row: ``vix``, ``vix3m`` (closes
    of t-1), ``baa`` (latest BAA10Y known), ``nfci`` (latest first print) and ``nfciz`` (its
    z-score against the 52 first prints before it and itself, 26+)."""
    import polars as pl

    from veyra import config

    d = config.DATA_DIR / "clean" / "macro"
    dates = p.dates.astype("datetime64[D]")
    last = min(_LAST, dates[-1].astype(object))
    if _CUT110 is not None:
        last = min(last, _CUT110)
    out = {}
    cb = (
        pl.scan_parquet(d / "cboe.parquet")
        .filter(pl.col("index").is_in(["VIX", "VIX3M"]) & (pl.col("known") <= last))
        .select("index", "date", "close", "known")
        .collect()
    )
    for nm in ("VIX", "VIX3M"):
        v = cb.filter(pl.col("index") == nm)
        out[nm.lower()] = _asof110(dates, v["known"], v["date"], v["close"])
    vt = pl.scan_parquet(d / "vintages.parquet")
    b = (
        vt.filter(pl.col("series_id") == "BAA10Y")
        .with_columns(
            pl.when(pl.col("backfill")).then(pl.col("known_est")).otherwise(pl.col("known"))
            .alias("kn")
        )
        .drop_nulls("kn")
        .sort("date", "realtime_start")
        .group_by("date", maintain_order=True)
        .first()
        .filter((pl.col("kn") <= last) & pl.col("value").is_not_null())
        .collect()
    )  # fmt: skip
    out["baa"] = _asof110(dates, b["kn"], b["date"], b["value"])
    n = (
        vt.filter((pl.col("series_id") == "NFCI") & ~pl.col("backfill").fill_null(False))
        .sort("date", "realtime_start")
        .group_by("date", maintain_order=True)
        .first()
        .filter(
            (pl.col("known") <= last)
            & pl.col("value").is_not_null()
            & ((pl.col("known") - pl.col("date")).dt.total_days() <= 21)
        )
        .sort("date")
        .collect()
    )  # first prints: the observation's first vintage within 21 days of its date (older
    # observations first appear in ALFRED as revised history, not as their own release)
    x = n["value"].to_numpy().astype(np.float64)
    z = np.full(x.size, np.nan)
    for i in range(x.size):
        w = x[max(0, i - 52) : i + 1]
        if w.size >= 26 and w.std() > 0:
            z[i] = (x[i] - w.mean()) / w.std()
    out["nfci"] = _asof110(dates, n["known"], n["date"], x)
    out["nfciz"] = _asof110(dates, n["known"], n["date"], z)
    return out


def _tz110(x: np.ndarray, win: int = _S110_WIN, mn: int = _S110_MIN) -> np.ndarray:
    """(T,) z-score of x[t] against x over rows t-win+1 .. t (``mn``+ finite values)."""
    out = np.full(x.size, np.nan)
    for t in range(x.size):
        w = x[max(0, t - win + 1) : t + 1]
        w = w[np.isfinite(w)]
        if w.size >= mn and np.isfinite(x[t]) and w.std() > 0:
            out[t] = (x[t] - w.mean()) / w.std()
    return out


def _s110(p, c: Ctx, kind: str = "cat") -> np.ndarray:
    """(T,) stress S_t known at the decision of row t. "cat": mean of z(21-session change of
    BAA10Y), z(VIX), z(VIX / VIX3M), all three needed; "nfci": z of the first-print NFCI;
    "baa" / "vix" / "slope": one component alone."""

    def f():
        m = _mac110(p)
        if kind == "nfci":
            return m["nfciz"]
        baa = m["baa"]
        dbaa = baa - np.concatenate([np.full(21, np.nan), baa[:-21]])
        with np.errstate(invalid="ignore", divide="ignore"):
            comp = {"baa": _tz110(dbaa), "vix": _tz110(m["vix"]),
                    "slope": _tz110(m["vix"] / m["vix3m"])}  # fmt: skip
        if kind in comp:
            return comp[kind]
        z = np.vstack(list(comp.values()))
        return np.where(np.isfinite(z).all(axis=0), z.mean(axis=0), np.nan)

    return np.asarray(c.get(f"r2xs110_s_{kind}", lambda: f()[:, None]), dtype=np.float64)[:, 0]


def _crowd110(p, c: Ctx) -> np.ndarray:
    """(T, N) OWC5: log(1 + DTL) ranked within market-cap deciles of t-1, in [-0.5, 0.5]."""
    from veyra.research.alphas.r2 import institutional_holdings as IH

    def f():
        b = IH._ow46_base(p, c)
        T, N = p.T, p.N
        dates = p.dates.astype("datetime64[D]")
        qrow = np.searchsorted(dates, np.array(b.qs, dtype="datetime64[D]"), side="right") - 1
        close = np.asarray(p.close, dtype=np.float64)
        spl = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0).astype(np.float64)
        lspl = np.cumsum(np.log(spl), axis=0)
        del spl
        val = np.full((T, N), np.nan)
        for j, fj in enumerate(b.fil):
            if fj is None or fj.height == 0 or qrow[j] < 0:
                continue
            a, e = IH._ow46_windows(b, p, j, "snap")
            keep = fj["hf"].to_numpy() & (a < e)
            if not keep.any():
                continue
            vs = np.asarray(b.V[j][np.flatnonzero(keep)].sum(axis=0), dtype=np.float64).ravel()
            r0, r1, rq = max(int(a[keep].min()), 1), int(e[keep].max()), int(qrow[j])
            pr = np.arange(r0, r1) - 1  # prices of t-1
            with np.errstate(invalid="ignore", divide="ignore"):
                ratio = close[pr] / close[rq][None, :] * np.exp(lspl[pr] - lspl[rq][None, :])
            val[r0:r1] = np.where(vs[None, :] > 0, vs[None, :] * ratio, 0.0)
        del close, lspl
        dv = ops.delay(np.asarray(c.dv_mean(63), dtype=np.float64), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            x = np.log1p(np.where(dv > 0, val / dv, np.nan))
        del val, dv
        univ = c.univ
        mc = ops.delay(np.asarray(c.fund("mcap"), dtype=np.float64), 1)
        ok = univ & np.isfinite(x) & np.isfinite(mc) & (mc > 0)
        dec = np.floor((ops.cs_rank(mc, ok) + 0.5) * 10)
        dec = np.where(np.isfinite(dec), np.clip(dec, 0, 9), -1)
        out = np.full((T, N), np.nan)
        for k in range(10):
            mk = ok & (dec == k)
            out = np.where(mk, ops.cs_rank(x, mk), out)
        return out.astype(np.float32)

    return c.get("r2xs110_owc5", f)  # not "r2xs110_crowd": the __crowd score's key


def _press110(p, c: Ctx, press: str = "w21") -> np.ndarray:
    """(T, N) the pressure signal P (OW46's score, float32, NaN without an HF holder)."""
    from veyra.research.alphas.r2 import institutional_holdings as IH

    kw = {
        "w21": {"w": 21},
        "w10": {},
        "main": {"g": "one", "pos": True},
        "neg21": {"w": 21, "neg": True},
        "act21": {"grp": "act", "g": "one", "w": 21},
        "neg10": {"neg": True},
        "main21": {"g": "one", "pos": True, "w": 21},
        "actneg21": {"grp": "act", "g": "one", "w": 21, "neg": True},
        "act10": {"grp": "act", "g": "one"},
    }[press]
    return IH._ow46(IH._ow1_key(kw), **kw)(p, c)


def _reb110(s: np.ndarray, hi: float = 1.0, lo: float = 0.5, H: int = _REB110) -> np.ndarray:
    """(T,) bool: rows t0 .. t0+H-1 after S falls below ``lo`` at t0, once S has been above
    ``hi`` since it was last below ``lo`` (catalogue d's rebound window)."""
    out = np.zeros(s.size, dtype=bool)
    armed, until = False, -1
    for t in range(s.size):
        if not np.isfinite(s[t]):
            continue
        if s[t] > hi:
            armed = True
        elif armed and s[t] < lo:
            armed, until = False, t + H
        if t < until:
            out[t] = True
    return out


def _xs110(p, c: Ctx, *, form: str = "cat", press: str = "w21", skind: str = "cat",
           thr: float = 1.0, k: float = 1.0, press2: str = "neg21") -> np.ndarray:  # fmt: skip
    """Score (T, N) float32 on the universe. ``form``:
    "cat" P (1 + max(S, 0)) - rk(C) max(S - thr, 0) (a); "press" P (1 + max(S, 0)) (b);
    "crowd" -rk(C) on sessions with S > thr, NaN elsewhere (c); "reb" +rk(C) in the 20
    sessions after S falls below 0.5 following S > thr, NaN elsewhere (d); "cycle" (c) and (d)
    together; "eq" as "cat" with both terms z-scored (the crowding term weighted k);
    "xc" P (1 + max(S, 0) (1 + 2 rk(C))), stress amplifying pressure in crowded names;
    "hi" / "lo" P on sessions with S > thr / S <= thr only (NaN elsewhere); "crowd_all" -rk(C)
    every session (control); "mix" z(P) + k max(S - thr, 0) z(P2) (stress tilts the book to
    the second pressure, ``press2``)."""
    univ = c.univ
    s = _s110(p, c, skind)
    sp = np.maximum(np.nan_to_num(s), 0.0)[:, None]
    nan = np.float32(np.nan)
    if form in ("cat", "press", "eq", "xc", "hi", "lo"):
        P = _press110(p, c, press)
    if form in ("cat", "crowd", "reb", "cycle", "eq", "xc", "crowd_all"):
        C = _crowd110(p, c)
    if form == "cat":
        sc = np.maximum(np.nan_to_num(s) - thr, 0.0)[:, None]
        x = np.nan_to_num(P) * (1 + sp) - np.nan_to_num(C) * sc
        x = np.where(np.isfinite(P) | ((sc > 0) & np.isfinite(C)), x, nan)
    elif form == "press":
        x = P * (1 + sp)
    elif form == "eq":
        zp = ops.cs_zscore(P, univ, clip=3.0)
        zc = ops.cs_zscore(C, univ, clip=3.0)
        sc = np.maximum(np.nan_to_num(s) - thr, 0.0)[:, None]
        x = np.nan_to_num(zp) * (1 + sp) - k * np.nan_to_num(zc) * sc
        x = np.where(np.isfinite(zp) | ((sc > 0) & np.isfinite(zc)), x, nan)
    elif form == "xc":
        x = P * (1 + sp * (1 + 2 * np.nan_to_num(C)))
    elif form in ("hi", "lo"):
        on = (s > thr) if form == "hi" else (np.isfinite(s) & (s <= thr))
        x = np.where(on[:, None], P, nan)
    elif form == "crowd":
        x = np.where((s > thr)[:, None], -C, nan)
    elif form == "reb":
        x = np.where(_reb110(s, hi=thr)[:, None], C, nan)
    elif form == "cycle":
        x = np.where((s > thr)[:, None], -C, np.where(_reb110(s, hi=thr)[:, None], C, nan))
    elif form == "crowd_all":
        x = -C
    elif form == "mix":
        zp = ops.cs_zscore(_press110(p, c, press), univ, clip=3.0)
        zn = ops.cs_zscore(_press110(p, c, press2), univ, clip=3.0)
        sc = np.maximum(np.nan_to_num(s) - thr, 0.0)[:, None]
        x = np.nan_to_num(zp) + k * sc * np.nan_to_num(zn)
        x = np.where(np.isfinite(zp) | ((sc > 0) & np.isfinite(zn)), x, nan)
    else:
        raise ValueError(form)
    return np.where(univ, x, nan).astype(np.float32)


_D110 = ("Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); "
         "C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked "
         "within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session "
         "change in BAA10Y, VIX and VIX / VIX3M, closes to t-1")  # fmt: skip


def _reg110(suffix: str, desc: str, *, transform: str = "z", **kw):
    name = _N110 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return c.get(f"r2xs110_{suffix or 'cat'}", lambda: _xs110(p, c, **kw))

    alpha(name, FAMILY, "XS110", _D110 + desc, horizon="weeks", transform=transform)(f)


# batch 1 (planned before any result): the catalogue form and its variants, the stress
# definition (NFCI), the session-gated doubt books and the cross-sectional reading
_reg110("", "; catalogue (a): P (1 + max(S, 0)) - rk(C) max(S - 1, 0), w = 21")
_reg110("press", "; (b) pressure term only P (1 + max(S, 0)): trades as P (per-row scaling)",
        form="press")  # fmt: skip
_reg110("crowd", "; (c) crowding term only: -rk(C) on sessions with S > 1, none elsewhere",
        form="crowd")  # fmt: skip
_reg110("reb", "; (d) the rebound: +rk(C) for 20 sessions after S falls below 0.5 following "
        "S > 1, none elsewhere", form="reb")  # fmt: skip
_reg110("cycle", "; (c) and (d) together: -rk(C) while S > 1, +rk(C) in the rebound window",
        form="cycle")  # fmt: skip
_reg110("nfci", "; (a) with S = z of the first-print NFCI against its trailing 52 prints",
        skind="nfci")  # fmt: skip
_reg110("hi", "; P on sessions with S > 0 only (stress above its trailing norm)", form="hi",
        thr=0.0)  # fmt: skip
_reg110("lo_ctrl", "; control: P on sessions with S <= 0 only", form="lo", thr=0.0)
_reg110("xc", "; P (1 + max(S, 0) (1 + 2 rk(C))): stress raises the pressure weight of crowded "
        "names", form="xc")  # fmt: skip
_reg110("eq", "; (a) with P and C both z-scored, so the crowding term is not swamped",
        form="eq")  # fmt: skip
_reg110("main", "; (a) with OW46's main as P (all HF advisers, winning holders, w = 10)",
        press="main")  # fmt: skip
_reg110("crowd_all_ctrl", "; control: -rk(C) on every session", form="crowd_all")

# batch 2 (after batch 1: the S-scaling is flat for the pressure book (tercile Sharpes 1.38 /
# 0.46 / 1.06), but on S > 1 sessions it earns 2.4 and OW46's losing-holder cut, flat overall,
# earns all its P&L there; (a) on OW46's main gains 0.2 over it; the crowding term pays in
# 2020 only. Is the stress pay-off in the losing holders, and is the main's gain a plateau?)
_reg110("neg_s1", "; losing HF holders' pressure (OW46's neg cut, w = 21) on sessions with S > 1 "
        "only: the forced-selling reading", form="hi", press="neg21")  # fmt: skip
_reg110("negw10_s1", "; losing HF holders' pressure, w = 10, on sessions with S > 1 only",
        form="hi", press="neg10")  # fmt: skip
_reg110("neg_s0", "; losing HF holders' pressure (w = 21) on sessions with S > 0 only", form="hi",
        press="neg21", thr=0.0)  # fmt: skip
_reg110("act_neg_s1_ctrl", "; control: losing ACT holders' pressure (w = 21) on sessions with "
        "S > 1 only", form="hi", press="actneg21")  # fmt: skip
_reg110("hi1", "; P on sessions with S > 1 only", form="hi")
_reg110("mix", "; z(P) + max(S, 0) z(P_neg): stress tilts the book to losing HF holders (w = 21)",
        form="mix", thr=0.0)  # fmt: skip
_reg110("w10", "; (a) with OW46's catalogue form as P (w = 10)", press="w10")
_reg110("main_w21", "; (a) with OW46's main at w = 21 (all HF advisers, winning holders)",
        press="main21")  # fmt: skip
_reg110("main_eq", "; (a) on OW46's main with P and C both z-scored", form="eq", press="main")
_reg110("main_nfci", "; (a) on OW46's main, S = z of the first-print NFCI", press="main",
        skind="nfci")  # fmt: skip
_reg110("main_t05", "; (a) on OW46's main, the crowding term from S > 0.5", press="main",
        thr=0.5)  # fmt: skip
_reg110("main_t2", "; (a) on OW46's main, the crowding term from S > 2", press="main", thr=2.0)

# batch 3 (after batch 2: the main's gain over OW46's main sits on S > 1 sessions, mostly
# 2020; is it the crowding leg on any pressure book, and which stress input carries it?)
_reg110("act_ctrl", "; control: (a) with the all-ACT-filer pressure (OW46's __act, w = 10) as P",
        press="act10")  # fmt: skip
_reg110("main_vix", "; (a) on OW46's main, S = z of the VIX level alone", press="main",
        skind="vix")  # fmt: skip
_reg110("main_baa", "; (a) on OW46's main, S = z of the 21-session change in BAA10Y alone",
        press="main", skind="baa")  # fmt: skip
