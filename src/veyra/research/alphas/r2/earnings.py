"""Round-2 alphas from the earnings catalogue (docs/alpha_research/ideas/earnings.md).

EA1 ``surp_firmz``: a two-cent beat is news for a firm that always lands on consensus and
noise for one whose surprises swing widely. The consensus surprise over the previous close,
scaled by the firm's own surprise volatility (SUE scaling applied to the consensus surprise),
measures how unusual the news is; investors under-react to unusual news and the price drifts.
Report: docs/alpha_research/reports/earnings/EA1.md.

Timing (decision 1): a release counts from its known session ``a`` (catalogue S1): Benzinga's
``known_best`` from 2015 when the time is known; otherwise the ``known`` of an 8-K item 2.02
accepted within a calendar day of the release date (the current filing index, joined through
the security's CIKs, so the smaller half is covered); otherwise Benzinga's ``known``. Row a
of a score may use the release (public by 15:30 of a), the close of a-1 (the price that
scales the surprise) and the 15:30 snapshot of a; every close-based panel is delayed one
session. The position taken at the close of a earns from a+1 on.

Look-back (decision 12): a score at row t reads a release at most ``HMAX`` - 1 = 62 sessions
back; that release's surprise volatility reads the previous releases whose own price (the
close before them) is at most ``LB8`` = 690 sessions (8 releases) or ``LB12`` = 944 sessions
(12 releases) before it; the fallback scale is the median of the 8-release volatilities over
the trailing 252 sessions. The longest chain is 62 + 251 + 690 = 1,003 sessions (and
62 + 944 + 1 = 1,007 for the 12-release scale), inside the cap of 1,008.

Benzinga data is licensed for individual use: only numeric fields are read here.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "EA"

# --------------------------------------------------------------------------- shared: releases

_BZ = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
HMAX = 63  # the longest hold of any EA1 expression (sessions)
LB8 = 690  # 8-release volatility: previous releases' prices at most this far back
LB12 = 1008 - HMAX - 1  # 12-release volatility (no fallback chain on top of it)
MIN_LIVE = 30  # catalogue S5: fewer live names on a session -> no score that session
_EV: dict[tuple, pl.DataFrame] = {}  # release table per panel, built once per process


def _panel_key(p) -> tuple:
    from veyra.research.alphas.base import price_tag

    return (p.T, p.N, str(p.dates[0]), str(p.dates[-1]), p.ids[0], p.ids[-1], price_tag(p))


def _rows(p, dates) -> np.ndarray:
    """Panel row of the first session on or after each date (T when after the panel)."""
    d = np.asarray(dates).astype("datetime64[D]")
    return np.searchsorted(p.dates.astype("datetime64[D]"), d, side="left")


def _cols(p, sids) -> np.ndarray:
    pos = {s: i for i, s in enumerate(p.ids)}
    return np.array([pos.get(s, -1) for s in sids], dtype=np.int64)


def _eight_k(sids: list[str]) -> pl.DataFrame:
    """8-K item 2.02 filings of the given securities: (security_id, acc_date (New York
    calendar date of acceptance), known8)."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.sec import filings

    f = filings._per_cik(columns=["accn", "cik", "form", "items", "accepted"])
    ann = filings.announcements(f)
    ann = ann.with_columns(
        pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date().alias("acc_date")
    )
    ann = E.with_security(ann, "cik")
    return (
        ann.filter(pl.col("security_id").is_in(sids))
        .select("security_id", "acc_date", pl.col("known").alias("known8"))
        .unique()
    )


def _prev_std(sp: np.ndarray, r: np.ndarray, c: np.ndarray, n: int, lb: int,
              min_n: int = 4) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Per release (sorted by column, then row): the sample std of the previous ``n``
    finite ``sp`` of the same column whose price row (row - 1) is at least ``r - lb`` (NaN
    with fewer than ``min_n``), and their count."""
    m = len(sp)
    vals = np.full((m, n), np.nan)
    for k in range(1, n + 1):
        idx = np.arange(m) - k
        ok = idx >= 0
        j = np.where(ok, idx, 0)
        same = ok & (c[j] == c) & (r[j] - 1 >= r - lb)
        vals[:, k - 1] = np.where(same, sp[j], np.nan)
    cnt = np.isfinite(vals).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        sd = np.nanstd(vals, axis=1, ddof=1)
    return np.where(cnt >= min_n, sd, np.nan), cnt


def _trailing_median(r: np.ndarray, v: np.ndarray, w: int = 252) -> np.ndarray:
    """Per release row r: the median of the finite ``v`` of all releases with rows in
    [r - w + 1, r]."""
    ok = np.isfinite(v)
    rr, vv = r[ok], v[ok]
    o = np.argsort(rr, kind="stable")
    rr, vv = rr[o], vv[o]
    out = np.full(len(r), np.nan)
    for u in np.unique(r):
        lo, hi = np.searchsorted(rr, u - w + 1, "left"), np.searchsorted(rr, u, "right")
        if hi > lo:
            out[r == u] = np.median(vv[lo:hi])
    return out


def releases(p) -> pl.DataFrame:
    """The EA1 release table on panel ``p`` (catalogue S1, S4), one row per release:

    - ``row`` (known session a), ``col``; ``fy``, ``fp``; ``upd`` (``updated_after_days``,
      diagnosis only); ``has_est`` (an EPS consensus), ``has_rev_est`` (a revenue consensus);
    - ``sp`` = (actual - consensus EPS, release-date share basis) / close[a-1], clipped at
      +-0.10; ``beat`` = its sign, 0 within half a cent;
    - ``sd8`` / ``sd12``: std of the previous 8 / 12 ``sp`` (at least 4; look-back above);
    - ``sz`` = sp / max(sd8, 0.0005), clipped at +-6; with fewer than 4 previous values the
      scale is the median ``sd8`` of all releases in the trailing 252 sessions (of the
      stds over at least 2 previous surprises where none has 4: 2012 to early 2013);
      ``sz12`` the same with ``sd12``;
    - ``szs``: sp over a shrunk scale, sqrt((n sd^2 + 4 fb^2) / (n + 4)), where sd is the std
      of the n previous surprises (n >= 2, else n = 0) and fb the fallback scale above.
    """
    key = _panel_key(p)
    if key in _EV:
        return _EV[key]
    end = p.dates[-1].astype("datetime64[D]").item()
    bz = (
        pl.scan_parquet(_BZ)
        .filter(
            pl.col("security_id").is_not_null()
            & pl.col("fiscal_period").is_in(["Q1", "Q2", "Q3", "Q4"])
            & (pl.col("date") <= end)
            & (pl.col("actual_eps_raw").is_not_null() | pl.col("actual_revenue").is_not_null())
            & pl.col("security_id").is_in(list(p.ids))
        )
        .select(
            "benzinga_id", "security_id", "date", "time_known", "known", "known_best",
            pl.col("fiscal_year").alias("fy"), pl.col("fiscal_period").alias("fp"),
            "actual_eps_raw", "estimated_eps_raw", "estimated_revenue",
            pl.col("updated_after_days").alias("upd"),
        )
        .collect()
    )  # fmt: skip
    if bz.height:
        k8 = _eight_k(bz["security_id"].unique().to_list())
        m = (
            bz.select("benzinga_id", "security_id", "date")
            .join(k8, on="security_id")
            .filter((pl.col("acc_date") - pl.col("date")).dt.total_days().abs() <= 1)
            .group_by("benzinga_id")
            .agg(pl.col("known8").min())
        )
        bz = bz.join(m, on="benzinga_id", how="left")
    else:
        bz = bz.with_columns(pl.lit(None, pl.Date).alias("known8"))
    use_bz = (pl.col("date").dt.year() >= 2015) & pl.col("time_known").fill_null(False)
    bz = bz.with_columns(
        pl.when(use_bz).then(pl.col("known_best"))
        .otherwise(pl.coalesce("known8", "known"))
        .alias("a")
    ).drop_nulls("a")  # fmt: skip
    r = _rows(p, bz["a"].to_numpy())
    r0 = _rows(p, bz["date"].to_numpy())
    c = _cols(p, bz["security_id"].to_list())
    ok = (r >= 1) & (r < p.T) & (c >= 0) & (r >= r0) & (r - r0 <= 3)
    bz = bz.filter(pl.Series(ok)).with_columns(pl.Series("row", r[ok]), pl.Series("col", c[ok]))
    bz = bz.sort("row").unique(["col", "fy", "fp"], keep="first").sort("col", "row", "fy", "fp")
    rr, cc = bz["row"].to_numpy(), bz["col"].to_numpy()
    prev = p.close[rr - 1, cc].astype(np.float64) if len(rr) else np.zeros(0)
    act = bz["actual_eps_raw"].to_numpy().astype(np.float64)
    est = bz["estimated_eps_raw"].to_numpy().astype(np.float64)
    d = act - est
    with np.errstate(invalid="ignore", divide="ignore"):
        sp = np.where(prev > 0, np.clip(d / prev, -0.1, 0.1), np.nan)
    beat = np.where(np.abs(d) < 0.005, 0.0, np.sign(d))
    beat = np.where(np.isfinite(sp), beat, np.nan)
    # the volatility of the previous surprises: over the releases with a surprise only
    has = np.isfinite(sp)
    sd8, sd12, sd2, n2 = (np.full(len(sp), np.nan) for _ in range(4))
    if has.any():
        sd8[has] = _prev_std(sp[has], rr[has], cc[has], 8, LB8)[0]
        sd12[has] = _prev_std(sp[has], rr[has], cc[has], 12, LB12)[0]
        sd2[has], n2[has] = _prev_std(sp[has], rr[has], cc[has], 8, LB8, min_n=2)
    # fallback scale; where no release of the trailing year has 4 previous surprises (2012
    # and early 2013: the table starts in 2011), the median of those with at least 2
    fb = _trailing_median(rr, sd8)
    fb = np.where(np.isfinite(fb), fb, _trailing_median(rr, sd2))

    def z(sd):
        s = np.where(np.isfinite(sd), sd, fb)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(sp / np.maximum(s, 0.0005), -6, 6)

    # shrunk scale: the own std (at least 2 previous surprises) pooled with the fallback
    # scale as if it were 4 more observations
    n_own = np.where(np.isfinite(sd2), n2, 0.0)
    sd_own = np.where(np.isfinite(sd2), sd2, 0.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        sd_shr = np.sqrt((n_own * sd_own**2 + 4 * fb**2) / (n_own + 4))
        szs = np.clip(sp / np.maximum(sd_shr, 0.0005), -6, 6)
    est_rev = bz["estimated_revenue"].to_numpy().astype(np.float64)
    out = bz.select("row", "col", "fy", "fp", "upd").with_columns(
        pl.Series("sp", sp), pl.Series("beat", beat), pl.Series("sd8", sd8),
        pl.Series("sd12", sd12), pl.Series("sz", z(sd8)), pl.Series("sz12", z(sd12)),
        pl.Series("szs", szs),
        pl.Series("has_est", np.isfinite(est)),
        pl.Series("has_rev_est", np.isfinite(est_rev) & (est_rev > 0)),
    )  # fmt: skip
    _EV[key] = out
    return out


def _lay(p, field: str, where: pl.Expr | None = None) -> np.ndarray:
    """(T, N) float32 NaN with each release's ``field`` at (row, col) (``where``: only those
    releases; of two releases on one row the later fiscal period wins). ``field`` "rel" lays
    1 at every release."""
    ev = releases(p)
    if where is not None:
        ev = ev.filter(where)
    ev = ev.sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = np.ones(ev.height) if field == "rel" else ev[field].to_numpy().astype(np.float64)
    r, c = ev["row"].to_numpy(), ev["col"].to_numpy()
    ok = np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def _ev(p, c: Ctx, field: str) -> np.ndarray:
    """A laid release field, cached in the context (``r2ea1_ev_<field>``; the leak checks
    seed these keys)."""
    return c.get(f"r2ea1_ev_{field}", lambda: _lay(p, field))


def _ev_where(p, c: Ctx, field: str, name: str, where: pl.Expr) -> np.ndarray:
    return c.get(f"r2ea1_ev_{field}__{name}", lambda: _lay(p, field, where))


def _carry(ev: np.ndarray, rel: np.ndarray, h: int, decay: bool) -> np.ndarray:
    """Catalogue S5: the value of the latest release, live for ``h`` sessions from its row
    (HOLD, or DECAY: x * (1 - age / h)), replaced by the next release (a release without a
    value ends it). NaN where no release is live; NaN on every name on sessions with fewer
    than ``MIN_LIVE`` live names."""
    T = ev.shape[0]
    rows = np.arange(T, dtype=np.float32)[:, None]
    last_rel = ops.ffill(np.where(np.isfinite(rel) | np.isfinite(ev), rows, np.float32(np.nan)))
    last_val = ops.ffill(np.where(np.isfinite(ev), rows, np.float32(np.nan)))
    val = ops.ffill(ev)
    age = rows - last_val
    live = np.isfinite(last_val) & (last_val == last_rel) & (age <= h - 1)
    x = val * (1 - age / np.float32(h)) if decay else val
    out = np.where(live, x, np.float32(np.nan)).astype(np.float32)
    few = live.sum(axis=1) < MIN_LIVE
    out[few] = np.nan
    return out


# --------------------------------------------------------------------------- EA1 surp_firmz

_N = "r2_ea1_surp_firmz"
_DESC = (
    "EA1: consensus EPS surprise over the close before the release, scaled by the std of the "
    "firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 "
    "sessions), clipped at +-6, from the release's known session"
)


def _sz(p, c: Ctx, field: str = "sz", h: int = 42, decay: bool = True) -> np.ndarray:
    return _carry(_ev(p, c, field), _ev(p, c, "rel"), h, decay)


def _reaction(p, c: Ctx) -> np.ndarray:
    """(T, N) at each release's row a: the move from the close of a-1 to 15:30 of a, less
    the same move's 2-digit-SIC member mean (market mean where the industry has fewer than 3
    members), over the 63-session volatility through a-1; clipped at +-10. NaN elsewhere."""

    def f():
        lr = np.log1p(c.r_1530.astype(np.float32))
        ind = c.group_mean(lr)
        mkt = np.nanmean(np.where(c.p.member, lr, np.nan), axis=1, keepdims=True)
        ab = lr - np.where(np.isfinite(ind), ind, mkt)
        sd = ops.delay(c.vol63, 1)
        rel = np.isfinite(_ev(p, c, "rel"))
        with np.errstate(invalid="ignore", divide="ignore"):
            z = np.clip(ab / sd, -10, 10)
        return np.where(rel & np.isfinite(z), z, np.nan).astype(np.float32)

    return c.get("r2ea1_reaction", f)


@alpha(_N, FAMILY, "EA1", _DESC + "; linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea1_main(p, c):
    return _sz(p, c)


@alpha(f"{_N}__hold21", FAMILY, "EA1", _DESC + "; held 21 sessions (variant b)",
       horizon="1m", gated=True)  # fmt: skip
def ea1_hold21(p, c):
    return _sz(p, c, h=21, decay=False)


@alpha(f"{_N}__hold63", FAMILY, "EA1", _DESC + "; held 63 sessions (variant c)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_hold63(p, c):
    return _sz(p, c, h=63, decay=False)


@alpha(f"{_N}__cap2", FAMILY, "EA1",
       _DESC + "; capped at +-2 (variant d), linear decay over 42 sessions, z-scored",
       horizon="1-3m", transform="z", gated=True)  # fmt: skip
def ea1_cap2(p, c):
    s = _sz(p, c)
    return np.clip(s, -2, 2)


@alpha(f"{_N}__z", FAMILY, "EA1", _DESC + "; linear decay over 42 sessions, z-scored",
       horizon="1-3m", transform="z", gated=True)  # fmt: skip
def ea1_z(p, c):
    return _sz(p, c)


@alpha(f"{_N}__q12", FAMILY, "EA1",
       "EA1 with the scale over the previous 12 surprises (variant e, at least 4); linear "
       "decay over 42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea1_q12(p, c):
    return _sz(p, c, field="sz12")


@alpha(f"{_N}__ctrl_sp", FAMILY, "EA1",
       "EA1 control: the price-scaled consensus surprise (no firm scaling; old "
       "dx_ea_cons_surprise), clipped at +-10%, linear decay over 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_ctrl_sp(p, c):
    return _sz(p, c, field="sp")


@alpha(f"{_N}__sign", FAMILY, "EA1",
       "EA1 sign only: beat +1, miss -1, within half a cent 0; linear decay over 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_sign(p, c):
    return _sz(p, c, field="beat")


@alpha(f"{_N}__ctrl_sue", FAMILY, "EA1",
       "EA1 consensus-free pair (decision 2): SEC seasonal EPS surprise eps_sue, from the "
       "session it changes, linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea1_ctrl_sue(p, c):
    x = c.fund("eps_sue")
    prev = ops.delay(x, 1)
    new = np.isfinite(x) & ~(np.isfinite(prev) & (prev == x))
    ev = np.where(new, x, np.nan).astype(np.float32)
    return _carry(ev, ev, 42, True)


@alpha(f"{_N}__ctrl_ear", FAMILY, "EA1",
       "EA1 consensus-free pair (decision 2): the announcement reaction, close of a-1 to "
       "15:30 of a less the industry, over the 63-session volatility; linear decay over 42 "
       "sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea1_ctrl_ear(p, c):
    return _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True)


def _sz_subset(p, c: Ctx, name: str, where: pl.Expr) -> np.ndarray:
    """EA1's main score (decay 42) on the releases matching ``where`` only; any release
    still ends the previous one."""
    ev = _ev_where(p, c, "sz", name, where)
    return _carry(ev, _ev(p, c, "rel"), 42, True)


def _liq_at_release(p, c: Ctx) -> np.ndarray:
    """Liquidity rank (63-session dollar volume, through a-1) at each release row, carried
    like the score (decay window 42): the subset is fixed at entry."""
    lq = ops.delay(c.liq_rank(63), 1)
    rel = _ev(p, c, "rel")
    ev = np.where(np.isfinite(rel), lq, np.nan).astype(np.float32)
    return _carry(ev, rel, 42, False)


@alpha(f"{_N}__small", FAMILY, "EA1",
       "EA1 main score on releases by the less liquid half of the universe (63-session dollar "
       "volume rank through a-1, fixed at the release)", horizon="1-3m", gated=True)  # fmt: skip
def ea1_small(p, c):
    s = _sz(p, c)
    return ops.gate(s, _liq_at_release(p, c) < 0)


@alpha(f"{_N}__large", FAMILY, "EA1",
       "EA1 main score on releases by the more liquid half of the universe (63-session dollar "
       "volume rank through a-1, fixed at the release)", horizon="1-3m", gated=True)  # fmt: skip
def ea1_large(p, c):
    s = _sz(p, c)
    return ops.gate(s, _liq_at_release(p, c) >= 0)


@alpha(f"{_N}__norev", FAMILY, "EA1",
       "EA1 main score on releases with no revenue consensus (catalogue: stronger there)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_norev(p, c):
    return _sz_subset(p, c, "norev", ~pl.col("has_rev_est"))


@alpha(f"{_N}__rev", FAMILY, "EA1",
       "EA1 main score on releases with a revenue consensus (the complement of __norev)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_rev(p, c):
    return _sz_subset(p, c, "rev", pl.col("has_rev_est"))


@alpha(f"{_N}__ed30", FAMILY, "EA1",
       "EA1 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): main "
       "score on records last edited within 30 days of the release", horizon="1-3m",
       gated=True)  # fmt: skip
def ea1_ed30(p, c):
    return _sz_subset(p, c, "ed30", pl.col("upd") <= 30)


@alpha(f"{_N}__edlate", FAMILY, "EA1",
       "EA1 DIAGNOSTIC (decision 2, not tradable): main score on records last edited more "
       "than two years after the release", horizon="1-3m", gated=True)  # fmt: skip
def ea1_edlate(p, c):
    return _sz_subset(p, c, "edlate", pl.col("upd") > 730)


@alpha(f"{_N}__vs", FAMILY, "EA1", _DESC + "; linear decay over 42 sessions; inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea1_vs(p, c):
    return _sz(p, c)


@alpha(f"{_N}__blend_ear", FAMILY, "EA1",
       "EA1 main score blended with the 15:30 announcement reaction (equal-weight mean of "
       "their cross-sectional ranks, both decayed over 42 sessions)", horizon="1-3m",
       gated=True)  # fmt: skip
def ea1_blend_ear(p, c):
    s = _sz(p, c)
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True)
    ok = np.isfinite(s) & np.isfinite(e)
    a = ops.cs_rank(np.where(ok, s, np.nan), c.univ)
    b = ops.cs_rank(np.where(ok, e, np.nan), c.univ)
    return np.where(ok, 0.5 * (a + b), np.nan).astype(np.float32)


@alpha(f"{_N}__conf", FAMILY, "EA1",
       "EA1 main score on releases whose 15:30 announcement reaction has the surprise's sign "
       "(the market agreed but has not finished)", horizon="1-3m", gated=True)  # fmt: skip
def ea1_conf(p, c):
    sz = _ev(p, c, "sz")
    ea = _reaction(p, c)
    ev = np.where(np.sign(sz) * np.sign(ea) > 0, sz, np.nan).astype(np.float32)
    return _carry(ev, _ev(p, c, "rel"), 42, True)


# ---- second round, after the first 19 (report section 3)


@alpha(f"{_N}__beats", FAMILY, "EA1",
       "EA1 main score among beats only (scaled surprise > 0): does the size of a beat "
       "rank returns?", horizon="1-3m", gated=True)  # fmt: skip
def ea1_beats(p, c):
    return _sz_subset(p, c, "beats", pl.col("sz") > 0)


@alpha(f"{_N}__misses", FAMILY, "EA1",
       "EA1 main score among misses only (scaled surprise < 0): does the size of a miss "
       "rank returns?", horizon="1-3m", gated=True)  # fmt: skip
def ea1_misses(p, c):
    return _sz_subset(p, c, "misses", pl.col("sz") < 0)


@alpha(f"{_N}__own", FAMILY, "EA1",
       "EA1 main score only on releases with their own scale (at least 4 previous surprises; "
       "no fallback)", horizon="1-3m", gated=True)  # fmt: skip
def ea1_own(p, c):
    return _sz_subset(p, c, "own", pl.col("sd8").is_finite())


@alpha(f"{_N}__shrink", FAMILY, "EA1",
       "EA1 with the firm's surprise std shrunk toward the trailing-year median scale (4 "
       "pseudo-observations; own std from at least 2 previous surprises); linear decay over "
       "42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea1_shrink(p, c):
    return _sz(p, c, field="szs")


@alpha(f"{_N}__d63", FAMILY, "EA1", _DESC + "; linear decay over 63 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_d63(p, c):
    return _sz(p, c, h=63)


@alpha(f"{_N}__hold63_vs", FAMILY, "EA1",
       _DESC + "; held 63 sessions; inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea1_hold63_vs(p, c):
    return _sz(p, c, h=63, decay=False)


def _sue_carried(c: Ctx, h: int = 42) -> np.ndarray:
    x = c.fund("eps_sue")
    prev = ops.delay(x, 1)
    new = np.isfinite(x) & ~(np.isfinite(prev) & (prev == x))
    ev = np.where(new, x, np.nan).astype(np.float32)
    return _carry(ev, ev, h, True)


@alpha(f"{_N}__blend_sue", FAMILY, "EA1",
       "EA1 main score blended with the SEC seasonal surprise eps_sue (equal-weight mean of "
       "their cross-sectional ranks, both decayed over 42 sessions)", horizon="1-3m",
       gated=True)  # fmt: skip
def ea1_blend_sue(p, c):
    s = _sz(p, c)
    e = _sue_carried(c)
    ok = np.isfinite(s) & np.isfinite(e)
    a = ops.cs_rank(np.where(ok, s, np.nan), c.univ)
    b = ops.cs_rank(np.where(ok, e, np.nan), c.univ)
    return np.where(ok, 0.5 * (a + b), np.nan).astype(np.float32)


def _resid_on(s: np.ndarray, e: np.ndarray, univ: np.ndarray) -> np.ndarray:
    """Per session, ``s`` less its least-squares fit (with intercept) on ``e`` over the
    universe names where both are finite (NaN elsewhere)."""
    ok = np.isfinite(s) & np.isfinite(e) & univ
    s64 = np.where(ok, s, np.nan).astype(np.float64)
    e64 = np.where(ok, e, np.nan).astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        ds = s64 - np.nanmean(s64, axis=1, keepdims=True)
        de = e64 - np.nanmean(e64, axis=1, keepdims=True)
        b = np.nansum(ds * de, axis=1, keepdims=True) / np.nansum(de * de, axis=1, keepdims=True)
    b = np.nan_to_num(b)
    return np.where(ok, ds - b * de, np.nan).astype(np.float32)


@alpha(f"{_N}__xear", FAMILY, "EA1",
       "EA1 main score less its cross-sectional fit on the 15:30 announcement reaction (both "
       "decayed over 42 sessions): the part of the surprise the first reaction did not "
       "price", horizon="1-3m", gated=True)  # fmt: skip
def ea1_xear(p, c):
    s = _sz(p, c)
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True)
    return _resid_on(s, e, c.univ)


@alpha(f"{_N}__sue_same", FAMILY, "EA1",
       "EA1 control: the SEC seasonal surprise eps_sue (decayed over 42 sessions) on exactly "
       "the names where the main score is live: is its lead the measure or the sample?",
       horizon="1-3m", gated=True)  # fmt: skip
def ea1_sue_same(p, c):
    s = _sz(p, c)
    e = _sue_carried(c)
    return np.where(np.isfinite(s), e, np.nan).astype(np.float32)


@alpha(f"{_N}__own63_vs", FAMILY, "EA1",
       "EA1 on releases with their own scale (at least 4 previous surprises), held 63 "
       "sessions, inverse-volatility sizing: the three levers that helped together",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea1_own63_vs(p, c):
    ev = _ev_where(p, c, "sz", "own", pl.col("sd8").is_finite())
    return _carry(ev, _ev(p, c, "rel"), 63, False)
