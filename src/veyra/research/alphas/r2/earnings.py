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
from veyra.research import ahead, ops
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


def _trailing_median(r: np.ndarray, v: np.ndarray, member: np.ndarray, w: int = 252
                     ) -> np.ndarray:  # fmt: skip
    """Per release row r: the median of the finite ``v`` of the releases of universe members
    (``member``, per release, on its row) with rows in [r - w + 1, r]. The panel also holds the
    releases of securities that join only later: they do not count."""
    ok = np.isfinite(v) & member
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
        .otherwise(pl.coalesce("known8", "known_best"))
        .alias("a")
    ).drop_nulls("a")  # fmt: skip
    r = _rows(p, bz["a"].to_numpy())
    r0 = _rows(p, bz["date"].to_numpy())
    c = _cols(p, bz["security_id"].to_list())
    ok = (r >= 1) & (r < p.T) & (c >= 0) & (r >= r0) & (r - r0 <= 3)
    bz = bz.filter(pl.Series(ok)).with_columns(pl.Series("row", r[ok]), pl.Series("col", c[ok]))
    bz = bz.sort("row").unique(["col", "fy", "fp"], keep="first").sort("col", "row", "fy", "fp")
    rr, cc = bz["row"].to_numpy(), bz["col"].to_numpy()
    mem = np.asarray(p.member)[rr, cc]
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
    fb = _trailing_median(rr, sd8, mem)
    fb = np.where(np.isfinite(fb), fb, _trailing_median(rr, sd2, mem))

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


def _carry(ev: np.ndarray, rel: np.ndarray, h: int, decay: bool, univ: np.ndarray) -> np.ndarray:
    """Catalogue S5: the value of the latest release, live for ``h`` sessions from its row
    (HOLD, or DECAY: x * (1 - age / h)), replaced by the next release (a release without a
    value ends it). NaN where no release is live; NaN on every name on sessions with fewer
    than ``MIN_LIVE`` live names of the universe (``univ``; a name that joins it later would
    tell of the future)."""
    T = ev.shape[0]
    rows = np.arange(T, dtype=np.float32)[:, None]
    last_rel = ops.ffill(np.where(np.isfinite(rel) | np.isfinite(ev), rows, np.float32(np.nan)))
    last_val = ops.ffill(np.where(np.isfinite(ev), rows, np.float32(np.nan)))
    val = ops.ffill(ev)
    age = rows - last_val
    live = np.isfinite(last_val) & (last_val == last_rel) & (age <= h - 1)
    x = val * (1 - age / np.float32(h)) if decay else val
    out = np.where(live, x, np.float32(np.nan)).astype(np.float32)
    few = (live & univ).sum(axis=1) < MIN_LIVE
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
    return _carry(_ev(p, c, field), _ev(p, c, "rel"), h, decay, c.univ)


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
    return _carry(ev, ev, 42, True, c.univ)


@alpha(f"{_N}__ctrl_ear", FAMILY, "EA1",
       "EA1 consensus-free pair (decision 2): the announcement reaction, close of a-1 to "
       "15:30 of a less the industry, over the 63-session volatility; linear decay over 42 "
       "sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea1_ctrl_ear(p, c):
    return _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True, c.univ)


def _sz_subset(p, c: Ctx, name: str, where: pl.Expr) -> np.ndarray:
    """EA1's main score (decay 42) on the releases matching ``where`` only; any release
    still ends the previous one."""
    ev = _ev_where(p, c, "sz", name, where)
    return _carry(ev, _ev(p, c, "rel"), 42, True, c.univ)


def _liq_at_release(p, c: Ctx) -> np.ndarray:
    """Liquidity rank (63-session dollar volume, through a-1) at each release row, carried
    like the score (decay window 42): the subset is fixed at entry."""
    lq = ops.delay(c.liq_rank(63), 1)
    rel = _ev(p, c, "rel")
    ev = np.where(np.isfinite(rel), lq, np.nan).astype(np.float32)
    return _carry(ev, rel, 42, False, c.univ)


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
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True, c.univ)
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
    return _carry(ev, _ev(p, c, "rel"), 42, True, c.univ)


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
    return _carry(ev, ev, h, True, c.univ)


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
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True, c.univ)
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
    return _carry(ev, _ev(p, c, "rel"), 63, False, c.univ)


# =========================================================================== EA2
# EA2 ``surp_in_surprise``: investors know which firms always beat; the stored consensus does
# not. The real news is the surprise minus the firm's usual surprise: a habitual five-cent
# beater that beats by one cent has disappointed. Report:
# docs/alpha_research/reports/earnings/EA2.md.
#
# Built on EA1's release table (``releases``: the same known session a, the same SP and the
# same scale), so the timing is EA1's. The usual surprise reads the previous releases whose
# price row is at most ``LB8`` = 690 sessions before the release (``LB12`` = 944 for the
# 12-release median and the exponentially weighted mean); with fewer than 4 previous surprises
# it is the median SP of all releases in the trailing 252 sessions. The longest chain is the
# EA1 scale's (62 + 251 + 690 = 1,003 sessions) or 62 + 944 + 1 = 1,007, inside the cap.

_EV2: dict[tuple, pl.DataFrame] = {}


def _prev_vals(v: np.ndarray, r: np.ndarray, c: np.ndarray, n: int, lb: int) -> np.ndarray:
    """(m, n): for each release (sorted by column, then row) the previous ``n`` values of
    ``v`` of the same column (column k-1 = the k-th previous), NaN where there is none or its
    price row (row - 1) is before ``r - lb``."""
    m = len(v)
    vals = np.full((m, n), np.nan)
    for k in range(1, n + 1):
        idx = np.arange(m) - k
        ok = idx >= 0
        j = np.where(ok, idx, 0)
        same = ok & (c[j] == c) & (r[j] - 1 >= r - lb)
        vals[:, k - 1] = np.where(same, v[j], np.nan)
    return vals


def _nanstat(vals: np.ndarray, how: str, min_n: int) -> np.ndarray:
    cnt = np.isfinite(vals).sum(axis=1)
    out = np.full(len(vals), np.nan)
    ok = cnt >= min_n
    if ok.any():
        with np.errstate(invalid="ignore", divide="ignore"):
            if how == "median":
                out[ok] = np.nanmedian(vals[ok], axis=1)
            elif how == "mean":
                out[ok] = np.nanmean(vals[ok], axis=1)
            elif how == "ewm":  # half-life 4 releases; column k-1 is the k-th previous
                w = 0.5 ** (np.arange(vals.shape[1]) / 4.0)
                fin = np.isfinite(vals[ok])
                out[ok] = (np.where(fin, vals[ok], 0) * w).sum(1) / (fin * w).sum(1)
    return out


def releases_ea2(p) -> pl.DataFrame:
    """EA1's release table plus EA2's fields (catalogue EA2), one row per release:

    - ``e8`` / ``e4`` / ``e12``: median of the previous 8 (at least 4) / 4 (all 4) / 12 (at
      least 4) SP; ``em8``: their mean over 8 (at least 4); ``ew12``: exponentially weighted
      mean of the previous 12 (half-life 4 releases, at least 4). Each falls back to the median
      SP of all releases in the trailing 252 sessions;
    - ``s8``: EA1's scale (std of the previous 8 SP, at least 4; else the trailing median of
      that std);
    - ``uz`` (main) = (sp - e8) / max(s8, 0.0005), clipped at +-6; ``uz4``, ``uz12``,
      ``uzm``, ``uzw`` the same with the other expectations; ``u`` = sp - e8 (unscaled);
    - ``ez`` = e8 / max(s8, 0.0005), clipped at +-6: the usual surprise (sz is about uz + ez);
    - ``pct``: the rank of sp among the previous 8 SP (at least 4), 2 * share below (ties
      half) - 1, in [-1, 1];
    - ``szez`` = EA1's sz + ez, clipped at +-6 (the habit added to the news); ``ez12`` as
      ``ez`` with ``e12``; ``lstab`` = -log(s8) (stability); ``brate`` = (beats - misses) / n
      over the previous 8 releases (at least 4); ``xrow``: the expected row of the next release
      (that of the same fiscal quarter a year earlier + 250 sessions);
    - ``own``: at least 4 previous SP (the firm's own expectation and scale).
    """
    key = _panel_key(p)
    if key in _EV2:
        return _EV2[key]
    ev = releases(p).sort("col", "row", "fy", "fp")
    sp = ev["sp"].to_numpy().astype(np.float64)
    rr, cc = ev["row"].to_numpy(), ev["col"].to_numpy()
    mem = np.asarray(p.member)[rr, cc]
    has = np.isfinite(sp)
    m = len(sp)
    cols = {k: np.full(m, np.nan) for k in ("e8", "e4", "e12", "em8", "ew12", "pct", "n8", "brate")}
    sd2 = np.full(m, np.nan)
    if has.any():
        s, r, c = sp[has], rr[has], cc[has]
        v8 = _prev_vals(s, r, c, 8, LB8)
        v4 = v8[:, :4]
        v12 = _prev_vals(s, r, c, 12, LB12)
        cols["e8"][has] = _nanstat(v8, "median", 4)
        cols["e4"][has] = _nanstat(v4, "median", 4)
        cols["e12"][has] = _nanstat(v12, "median", 4)
        cols["em8"][has] = _nanstat(v8, "mean", 4)
        cols["ew12"][has] = _nanstat(v12, "ewm", 4)
        n8 = np.isfinite(v8).sum(axis=1)
        cols["n8"][has] = n8
        with np.errstate(invalid="ignore"):
            below = np.nansum(v8 < s[:, None], axis=1) + 0.5 * np.nansum(v8 == s[:, None], axis=1)
            cols["pct"][has] = np.where(n8 >= 4, 2 * below / np.maximum(n8, 1) - 1, np.nan)
        sd2[has] = _prev_std(s, r, c, 8, LB8, min_n=2)[0]
        bt = ev["beat"].to_numpy().astype(np.float64)[has]
        cols["brate"][has] = _nanstat(_prev_vals(bt, r, c, 8, LB8), "mean", 4)
    # fallbacks (catalogue EA2; scale as EA1)
    fb_e = _trailing_median(rr, sp, mem)
    sd8 = ev["sd8"].to_numpy().astype(np.float64)
    fb_s = _trailing_median(rr, sd8, mem)
    fb_s = np.where(np.isfinite(fb_s), fb_s, _trailing_median(rr, sd2, mem))
    s8 = np.maximum(np.where(np.isfinite(sd8), sd8, fb_s), 0.0005)

    def e(x):
        return np.where(np.isfinite(x), x, fb_e)

    def uz(x):
        with np.errstate(invalid="ignore"):
            return np.clip((sp - e(x)) / s8, -6, 6)

    with np.errstate(invalid="ignore"):
        ez = np.clip(e(cols["e8"]) / s8, -6, 6)
    out = ev.select("row", "col", "fy", "fp", "upd", "sp", "sz", "sd8").with_columns(
        pl.Series("e8", e(cols["e8"])), pl.Series("s8", s8),
        pl.Series("uz", uz(cols["e8"])), pl.Series("uz4", uz(cols["e4"])),
        pl.Series("uz12", uz(cols["e12"])), pl.Series("uzm", uz(cols["em8"])),
        pl.Series("uzw", uz(cols["ew12"])), pl.Series("u", sp - e(cols["e8"])),
        pl.Series("ez", ez), pl.Series("pct", cols["pct"]),
        pl.Series("szez", np.clip(ev["sz"].to_numpy() + ez, -6, 6)),
        pl.Series("ez12", np.clip(e(cols["e12"]) / s8, -6, 6)),
        pl.Series("lstab", -np.log(s8)), pl.Series("brate", cols["brate"]),
        pl.Series("own", np.isfinite(sd8) & np.isfinite(cols["e8"])),
    )  # fmt: skip
    # the expected next release: the same fiscal quarter a year earlier, + 250 sessions
    nxt = {"Q1": "Q2", "Q2": "Q3", "Q3": "Q4", "Q4": "Q1"}
    lastyr = out.select(
        "col", pl.col("fy").alias("fy0"), pl.col("fp").alias("fp0"), pl.col("row").alias("row0")
    )
    out = (
        out.with_columns(
            pl.col("fp").replace_strict(nxt).alias("fp0"),
            (pl.col("fy") - 1 + (pl.col("fp") == "Q4").cast(pl.Int16)).cast(pl.Int16).alias("fy0"),
        )
        .join(lastyr, on=["col", "fy0", "fp0"], how="left")
        .with_columns(
            pl.when(pl.col("row0") < pl.col("row")).then(pl.col("row0") + 250).alias("xrow")
        )
        .drop("fy0", "fp0", "row0")
    )
    _EV2[key] = out
    return out


def _lay2(p, field: str, where: pl.Expr | None = None) -> np.ndarray:
    """``_lay`` on the EA2 table."""
    ev = releases_ea2(p)
    if where is not None:
        ev = ev.filter(where)
    ev = ev.sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = ev[field].to_numpy().astype(np.float64)
    r, c = ev["row"].to_numpy(), ev["col"].to_numpy()
    ok = np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def _ev2(p, c: Ctx, field: str, name: str = "", where: pl.Expr | None = None) -> np.ndarray:
    """A laid EA2 release field (``where``: only those releases), cached in the context as
    ``r2ea2_ev_<field>[__<name>]`` (the leak checks seed these keys)."""
    k = f"r2ea2_ev_{field}" + (f"__{name}" if name else "")
    return c.get(k, lambda: _lay2(p, field, where))


def _uz(p, c: Ctx, field: str = "uz", h: int = 42, decay: bool = True, name: str = "",
        where: pl.Expr | None = None) -> np.ndarray:  # fmt: skip
    """EA2 score: ``field`` from each release's row, DECAY or HOLD over ``h`` sessions; any
    release (EA1's ``rel``) ends the previous one."""
    return _carry(_ev2(p, c, field, name, where), _ev(p, c, "rel"), h, decay, c.univ)


_N2 = "r2_ea2_surp_in_surprise"
_DESC2 = (
    "EA2: consensus EPS surprise over the close before the release less the firm's usual "
    "surprise (median of its previous 8, at least 4; else the median of all releases in the "
    "trailing 252 sessions), over EA1's scale (std of the previous 8 surprises), clipped at "
    "+-6, from the release's known session"
)


@alpha(_N2, FAMILY, "EA2", _DESC2 + "; linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea2_main(p, c):
    return _uz(p, c)


@alpha(f"{_N2}__m4", FAMILY, "EA2",
       "EA2 with the usual surprise as the median of the previous 4 surprises (all 4); linear "
       "decay over 42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea2_m4(p, c):
    return _uz(p, c, "uz4")


@alpha(f"{_N2}__m12", FAMILY, "EA2",
       "EA2 with the usual surprise as the median of the previous 12 surprises (at least 4); "
       "linear decay over 42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea2_m12(p, c):
    return _uz(p, c, "uz12")


@alpha(f"{_N2}__mean", FAMILY, "EA2",
       "EA2 with the usual surprise as the mean (not median) of the previous 8 surprises; "
       "linear decay over 42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea2_mean(p, c):
    return _uz(p, c, "uzm")


@alpha(f"{_N2}__ewm", FAMILY, "EA2",
       "EA2 with the usual surprise as the exponentially weighted mean of the previous 12 "
       "surprises (half-life 4 releases, at least 4); linear decay over 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea2_ewm(p, c):
    return _uz(p, c, "uzw")


@alpha(f"{_N2}__u", FAMILY, "EA2",
       "EA2 unscaled: price-scaled surprise less the firm's usual price-scaled surprise "
       "(median of the previous 8); linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea2_u(p, c):
    return _uz(p, c, "u")


@alpha(f"{_N2}__pct", FAMILY, "EA2",
       "EA2 as a rank in the firm's own history: where the surprise falls among the previous "
       "8 surprises (at least 4), from -1 to 1; linear decay over 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea2_pct(p, c):
    return _uz(p, c, "pct")


@alpha(f"{_N2}__ez", FAMILY, "EA2",
       "EA2 control: the firm's usual surprise itself (median of the previous 8 surprises "
       "over EA1's scale), from the release; linear decay over 42 sessions. EA1's scaled "
       "surprise is about the main score plus this", horizon="1-3m", gated=True)  # fmt: skip
def ea2_ez(p, c):
    return _uz(p, c, "ez")


_DISAGREE = ((pl.col("sp") > 0) & (pl.col("u") < 0)) | ((pl.col("sp") < 0) & (pl.col("u") > 0))


@alpha(f"{_N2}__disagree", FAMILY, "EA2",
       "EA2 main score on releases where the surprise and the surprise-in-surprise disagree "
       "in sign (a beat below the usual beat, a miss above the usual miss): the catalogue's "
       "key test", horizon="1-3m", gated=True)  # fmt: skip
def ea2_disagree(p, c):
    return _uz(p, c, name="disagree", where=_DISAGREE)


@alpha(f"{_N2}__habit", FAMILY, "EA2",
       "EA2 main score on releases by firms whose usual surprise is large (own history of at "
       "least 4, |median / std| > 1): where the correction matters", horizon="1-3m",
       gated=True)  # fmt: skip
def ea2_habit(p, c):
    return _uz(p, c, name="habit", where=pl.col("own") & (pl.col("ez").abs() > 1))


@alpha(f"{_N2}__own", FAMILY, "EA2",
       "EA2 main score only on releases with their own history (at least 4 previous "
       "surprises; no fallback); linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea2_own(p, c):
    return _uz(p, c, name="own", where=pl.col("own"))


@alpha(f"{_N2}__own63_vs", FAMILY, "EA2",
       "EA2 on releases with their own history (at least 4 previous surprises), held 63 "
       "sessions, inverse-volatility sizing (EA1's three levers)", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea2_own63_vs(p, c):
    return _uz(p, c, h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__ed30", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): main "
       "score on records last edited within 30 days of the release", horizon="1-3m",
       gated=True)  # fmt: skip
def ea2_ed30(p, c):
    return _uz(p, c, name="ed30", where=pl.col("upd") <= 30)


@alpha(f"{_N2}__edlate", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable): main score on records last edited more "
       "than two years after the release", horizon="1-3m", gated=True)  # fmt: skip
def ea2_edlate(p, c):
    return _uz(p, c, name="edlate", where=pl.col("upd") > 730)


# ---- EA2 second round, after the first 14 (report section 3): the market prices the usual
# surprise on the release day; what is left after it is short-lived, and the usual surprise
# itself carries a slow positive drift


@alpha(f"{_N2}__hold5", FAMILY, "EA2", _DESC2 + "; held 5 sessions (the drift is in the "
       "first days)", horizon="1w", gated=True)  # fmt: skip
def ea2_hold5(p, c):
    return _uz(p, c, h=5, decay=False)


@alpha(f"{_N2}__d21", FAMILY, "EA2", _DESC2 + "; linear decay over 21 sessions",
       horizon="1m", gated=True)  # fmt: skip
def ea2_d21(p, c):
    return _uz(p, c, h=21)


@alpha(f"{_N2}__large", FAMILY, "EA2",
       "EA2 main score on releases by the more liquid half of the universe (63-session dollar "
       "volume rank through a-1, fixed at the release)", horizon="1-3m", gated=True)  # fmt: skip
def ea2_large(p, c):
    return ops.gate(_uz(p, c), _liq_at_release(p, c) >= 0)


@alpha(f"{_N2}__xear", FAMILY, "EA2",
       "EA2 main score less its cross-sectional fit on the 15:30 announcement reaction (both "
       "decayed over 42 sessions): the part of the surprise-in-surprise the first reaction "
       "did not price", horizon="1-3m", gated=True)  # fmt: skip
def ea2_xear(p, c):
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True, c.univ)
    return _resid_on(_uz(p, c), e, c.univ)


@alpha(f"{_N2}__rxn_x", FAMILY, "EA2",
       "EA2 reversal reading: minus the 15:30 announcement reaction less its cross-sectional "
       "fit on the surprise-in-surprise (both decayed over 42 sessions): the move the news "
       "does not explain reverts", horizon="1-3m", gated=True)  # fmt: skip
def ea2_rxn_x(p, c):
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 42, True, c.univ)
    return -_resid_on(e, _uz(p, c), c.univ)


@alpha(f"{_N2}__ez_own", FAMILY, "EA2",
       "EA2 control: the firm's usual surprise (median of the previous 8 over their std), on "
       "releases with their own history only (at least 4); linear decay over 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea2_ez_own(p, c):
    return _uz(p, c, "ez", name="own", where=pl.col("own"))


@alpha(f"{_N2}__ez_own63_vs", FAMILY, "EA2",
       "EA2 control: the firm's usual surprise on releases with their own history, held 63 "
       "sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea2_ez_own63_vs(p, c):
    return _uz(p, c, "ez", h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__ez_ed30", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable): the usual surprise (__ez) on records last "
       "edited within 30 days of the release", horizon="1-3m", gated=True)  # fmt: skip
def ea2_ez_ed30(p, c):
    return _uz(p, c, "ez", name="ed30", where=pl.col("upd") <= 30)


@alpha(f"{_N2}__ez_edlate", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable): the usual surprise (__ez) on records last "
       "edited more than two years after the release", horizon="1-3m", gated=True)  # fmt: skip
def ea2_ez_edlate(p, c):
    return _uz(p, c, "ez", name="edlate", where=pl.col("upd") > 730)


@alpha(f"{_N2}__sz_ez", FAMILY, "EA2",
       "EA2 reversed: EA1's scaled surprise plus the firm's usual surprise (sz + ez, clipped "
       "at +-6): the habit adds to the news instead of being priced; linear decay over 42 "
       "sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea2_sz_ez(p, c):
    return _uz(p, c, "szez")


# ---- EA2 third round: what the usual surprise (__ez) carries; plateau of the liquid half


@alpha(f"{_N2}__ez_own63", FAMILY, "EA2",
       "EA2 control: the firm's usual surprise on releases with their own history, held 63 "
       "sessions (rank sizing)", horizon="1-3m", gated=True)  # fmt: skip
def ea2_ez_own63(p, c):
    return _uz(p, c, "ez", h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__ez_own_vs", FAMILY, "EA2",
       "EA2 control: the firm's usual surprise on releases with their own history, linear "
       "decay over 42 sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea2_ez_own_vs(p, c):
    return _uz(p, c, "ez", name="own", where=pl.col("own"))


@alpha(f"{_N2}__ez12_own63_vs", FAMILY, "EA2",
       "EA2 control: the usual surprise as the median of the previous 12 surprises (at least "
       "4) over EA1's scale, own history, held 63 sessions, inverse-volatility sizing",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea2_ez12_own63_vs(p, c):
    return _uz(p, c, "ez12", h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__e8_own63_vs", FAMILY, "EA2",
       "EA2 control: the usual surprise unscaled (median of the previous 8 price-scaled "
       "surprises), own history, held 63 sessions, inverse-volatility sizing",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea2_e8_own63_vs(p, c):
    return _uz(p, c, "e8", h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__stab_own63_vs", FAMILY, "EA2",
       "EA2 control: surprise stability alone (minus the log std of the previous 8 "
       "surprises), own history, held 63 sessions, inverse-volatility sizing: is __ez only "
       "predictability?", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea2_stab_own63_vs(p, c):
    return _uz(p, c, "lstab", h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__brate_own63_vs", FAMILY, "EA2",
       "EA2 control: the beat rate alone ((beats - misses) / n over the previous 8 releases, "
       "at least 4), own history, held 63 sessions, inverse-volatility sizing: is __ez only "
       "habitual beating?", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea2_brate_own63_vs(p, c):
    return _uz(p, c, "brate", h=63, decay=False, name="own", where=pl.col("own"))


@alpha(f"{_N2}__ez_o63vs_ed30", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable): __ez_own63_vs on records last edited "
       "within 30 days of the release", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea2_ez_o63vs_ed30(p, c):
    return _uz(p, c, "ez", h=63, decay=False, name="own_ed30",
               where=pl.col("own") & (pl.col("upd") <= 30))  # fmt: skip


@alpha(f"{_N2}__ez_o63vs_edlate", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable): __ez_own63_vs on records last edited "
       "more than two years after the release", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea2_ez_o63vs_edlate(p, c):
    return _uz(p, c, "ez", h=63, decay=False, name="own_edlate",
               where=pl.col("own") & (pl.col("upd") > 730))  # fmt: skip


@alpha(f"{_N2}__large_hold5", FAMILY, "EA2",
       "EA2 main score on the more liquid half (as __large), held 5 sessions",
       horizon="1w", gated=True)  # fmt: skip
def ea2_large_hold5(p, c):
    return ops.gate(_uz(p, c, h=5, decay=False), _liq_at_release(p, c) >= 0)


@alpha(f"{_N2}__large_m4", FAMILY, "EA2",
       "EA2 with the 4-release median (as __m4) on the more liquid half (as __large)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea2_large_m4(p, c):
    return ops.gate(_uz(p, c, "uz4"), _liq_at_release(p, c) >= 0)


# ---- EA2 fourth round: does the usual surprise earn through the next release or between
# releases? The next release is expected about 250 sessions after the same fiscal quarter a
# year earlier (catalogue S6's X, in sessions; that release is about 3 quarters old at a)


def _xwin(p, c: Ctx) -> np.ndarray:
    """(T, N) bool: rows from 5 sessions before the expected next release on, while the
    current release is live (HOLD 63); False where the expected row is unknown."""

    def f():
        x = _carry(_ev2(p, c, "xrow"), _ev(p, c, "rel"), 63, False, c.univ)
        rows = np.arange(p.T, dtype=np.float32)[:, None]
        return (np.isfinite(x) & (rows >= x - 5)).astype(np.float32)

    return c.get("r2ea2_xwin", f) > 0


@alpha(f"{_N2}__ez12_o63vs_xwin", FAMILY, "EA2",
       "EA2 __ez12_own63_vs outside the next release's window: no position from 5 sessions "
       "before the expected next release (same fiscal quarter a year earlier + 250 sessions)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea2_ez12_o63vs_xwin(p, c):
    s = _uz(p, c, "ez12", h=63, decay=False, name="own", where=pl.col("own"))
    return ops.gate(s, ~_xwin(p, c))


@alpha(f"{_N2}__ez12_o63vs_win", FAMILY, "EA2",
       "EA2 __ez12_own63_vs inside the next release's window only: from 5 sessions before the "
       "expected next release until it comes (at most 63 sessions after the last one)",
       horizon="1-2w", scale="vol", gated=True)  # fmt: skip
def ea2_ez12_o63vs_win(p, c):
    s = _uz(p, c, "ez12", h=63, decay=False, name="own", where=pl.col("own"))
    return ops.gate(s, _xwin(p, c))


def _ez12_prompt(p) -> np.ndarray:
    """(T, N) the usual surprise ``ez12`` rebuilt from records last edited within 30 days of
    their release only (the current one and every one in its history), own history only (at
    least 4 such previous surprises for the median and the std); NaN elsewhere."""
    ev = releases(p).sort("col", "row", "fy", "fp")
    upd = ev["upd"].to_numpy().astype(np.float64)
    sp = np.where(upd <= 30, ev["sp"].to_numpy().astype(np.float64), np.nan)
    rr, cc = ev["row"].to_numpy(), ev["col"].to_numpy()
    has = np.isfinite(sp)
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    if not has.any():
        return out
    s, r, c = sp[has], rr[has], cc[has]
    e12 = _nanstat(_prev_vals(s, r, c, 12, LB12), "median", 4)
    sd8 = _prev_std(s, r, c, 8, LB8)[0]
    with np.errstate(invalid="ignore"):
        ez = np.clip(e12 / np.maximum(sd8, 0.0005), -6, 6)
    ok = np.isfinite(ez)
    out[r[ok], c[ok]] = ez[ok]
    return out


@alpha(f"{_N2}__ez12_o63vs_pe", FAMILY, "EA2",
       "EA2 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): "
       "__ez12_own63_vs rebuilt from records last edited within 30 days of their release only, "
       "the current one and its whole history", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea2_ez12_o63vs_pe(p, c):
    ev = c.get("r2ea2_ev_ez12__prompt", lambda: _ez12_prompt(p))
    return _carry(ev, _ev(p, c, "rel"), 63, False, c.univ)


# =========================================================================== EA4
# EA4 ``rev_surp_z``: revenue is harder to manage than EPS and its surprises persist longer;
# investors under-react to the revenue surprise separately from the EPS surprise. The score is
# the revenue surprise against the consensus, scaled by the firm's own revenue-surprise
# volatility. Report: docs/alpha_research/reports/earnings/EA4.md.
#
# Timing: EA1's release table and known session a (the same Benzinga rows and 8-K dating,
# rebuilt here with the revenue fields; the (row, col, fy, fp) keys are EA1's). Row a uses the
# release (public by 15:30 of a); the revenue surprise needs no price. Close-based panels
# (liquidity rank) are delayed one session.
#
# Look-back (decision 12): a score reads its release at most 62 sessions back; the
# revenue-surprise std reads previous releases at most LB8 = 690 sessions before (EA1's rule,
# row - 1 >= a - 690); the fallback median spans 251 more sessions: 62 + 251 + 690 = 1,003.
# The EPS surprise joined from EA1 has EA1's chain (at most 1,003 for ``sz``).

_EV4: dict[tuple, pl.DataFrame] = {}


def releases_ea4(p) -> pl.DataFrame:
    """EA1's releases with the revenue surprise (catalogue EA4, S4), one row per release:

    - ``rs`` = actual / consensus revenue - 1 (consensus > 0), clipped at +-0.5;
    - ``rsd8``: std of the previous 8 ``rs`` (at least 4; EA1's look-back rule);
    - ``rz`` = rs / max(rsd8, 0.002), clipped at +-6; with fewer than 4 previous values the
      scale is the median ``rsd8`` of all releases in the trailing 252 sessions (of the stds
      over at least 2 previous values where none has 4, as EA1); ``rown``: own scale;
    - ``rm4``: the mean of ``rs`` and the previous 3 (at least 2 of them, same look-back
      rule) over max(rsd8, 0.002), clipped at +-6, own scale only: the persistent part;
    - ``sz``, ``sp``: EA1's scaled and price-scaled EPS surprise of the same release;
    - ``gr`` = actual / year-ago revenue - 1, clipped at [-0.9, 3]; ``loss``: actual EPS < 0;
      ``estrev``: the revenue consensus (dollars); ``fin``: 2-digit SIC 60-64 at a;
    - ``upd`` (diagnosis only, decision 2).
    """
    key = _panel_key(p)
    if key in _EV4:
        return _EV4[key]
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
            "actual_eps_raw", "actual_revenue", "estimated_revenue", "previous_revenue",
            pl.col("updated_after_days").alias("upd"),
        )
        .collect()
    )  # fmt: skip
    # the known session a: EA1's rule, line for line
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
        .otherwise(pl.coalesce("known8", "known_best"))
        .alias("a")
    ).drop_nulls("a")  # fmt: skip
    r = _rows(p, bz["a"].to_numpy())
    r0 = _rows(p, bz["date"].to_numpy())
    c = _cols(p, bz["security_id"].to_list())
    ok = (r >= 1) & (r < p.T) & (c >= 0) & (r >= r0) & (r - r0 <= 3)
    bz = bz.filter(pl.Series(ok)).with_columns(pl.Series("row", r[ok]), pl.Series("col", c[ok]))
    bz = bz.sort("row").unique(["col", "fy", "fp"], keep="first").sort("col", "row", "fy", "fp")
    rr, cc = bz["row"].to_numpy(), bz["col"].to_numpy()
    mem = np.asarray(p.member)[rr, cc]
    act = bz["actual_revenue"].to_numpy().astype(np.float64)
    est = bz["estimated_revenue"].to_numpy().astype(np.float64)
    prv = bz["previous_revenue"].to_numpy().astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        rs = np.where((est > 0) & np.isfinite(act), np.clip(act / est - 1, -0.5, 0.5), np.nan)
        gr = np.where((prv > 0) & np.isfinite(act), np.clip(act / prv - 1, -0.9, 3), np.nan)
    has = np.isfinite(rs)
    sd8, sd2 = np.full(len(rs), np.nan), np.full(len(rs), np.nan)
    if has.any():
        sd8[has] = _prev_std(rs[has], rr[has], cc[has], 8, LB8)[0]
        sd2[has] = _prev_std(rs[has], rr[has], cc[has], 8, LB8, min_n=2)[0]
    fb = _trailing_median(rr, sd8, mem)
    fb = np.where(np.isfinite(fb), fb, _trailing_median(rr, sd2, mem))
    with np.errstate(invalid="ignore", divide="ignore"):
        rz = np.clip(rs / np.maximum(np.where(np.isfinite(sd8), sd8, fb), 0.002), -6, 6)
    rm4 = np.full(len(rs), np.nan)
    if has.any():
        v = np.column_stack([rs[has], _prev_vals(rs[has], rr[has], cc[has], 3, LB8)])
        m4 = _nanstat(v, "mean", 3)
        with np.errstate(invalid="ignore"):
            rm4[has] = np.clip(m4 / np.maximum(sd8[has], 0.002), -6, 6)
    sic = p.sic2[rr, cc].astype(np.int64) if len(rr) else np.zeros(0, np.int64)
    eps = bz["actual_eps_raw"].to_numpy().astype(np.float64)
    out = bz.select("row", "col", "fy", "fp", "upd").with_columns(
        pl.Series("rs", rs), pl.Series("rsd8", sd8), pl.Series("rz", rz),
        pl.Series("rown", np.isfinite(sd8) & has), pl.Series("gr", gr),
        pl.Series("loss", np.isfinite(eps) & (eps < 0)), pl.Series("estrev", est),
        pl.Series("fin", (sic >= 60) & (sic <= 64)), pl.Series("rm4", rm4),
    )  # fmt: skip
    ea1 = releases(p).select("row", "col", "fy", "fp", "sz", "sp")
    out = out.join(ea1, on=["row", "col", "fy", "fp"], how="left")
    # NaN -> null: polars ranks NaN above every number, so a filter like gr >= 0.15 would
    # keep releases without a value
    out = out.with_columns(pl.col(pl.Float64).fill_nan(None))
    _EV4[key] = out
    return out


def _lay4(p, field: str, where: pl.Expr | None = None) -> np.ndarray:
    """``_lay`` on the EA4 table."""
    ev = releases_ea4(p)
    if where is not None:
        ev = ev.filter(where)
    ev = ev.sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = ev[field].cast(pl.Float64).to_numpy()
    r, c = ev["row"].to_numpy(), ev["col"].to_numpy()
    ok = np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def _ev4(p, c: Ctx, field: str, name: str = "", where: pl.Expr | None = None) -> np.ndarray:
    """A laid EA4 release field (``where``: only those releases), cached in the context as
    ``r2ea4_ev_<field>[__<name>]`` (the leak checks seed these keys)."""
    k = f"r2ea4_ev_{field}" + (f"__{name}" if name else "")
    return c.get(k, lambda: _lay4(p, field, where))


def _rz(p, c: Ctx, field: str = "rz", h: int = 42, decay: bool = True, name: str = "",
        where: pl.Expr | None = None) -> np.ndarray:  # fmt: skip
    """EA4 score: ``field`` from each release's row, DECAY or HOLD over ``h`` sessions; any
    release (EA1's ``rel``) ends the previous one."""
    return _carry(_ev4(p, c, field, name, where), _ev(p, c, "rel"), h, decay, c.univ)


_N4 = "r2_ea4_rev_surp_z"
_DESC4 = (
    "EA4: revenue surprise (actual over consensus revenue - 1, clipped at +-0.5) scaled by the "
    "std of the firm's previous 8 revenue surprises (at least 4; else the median scale of the "
    "trailing 252 sessions), clipped at +-6, from the release's known session"
)


@alpha(_N4, FAMILY, "EA4", _DESC4 + "; linear decay over 42 sessions (variant a)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea4_main(p, c):
    return _rz(p, c)


@alpha(f"{_N4}__rs", FAMILY, "EA4",
       "EA4 control (variant b): the raw revenue surprise, actual over consensus revenue - 1, "
       "clipped at +-0.5, unscaled; linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea4_rs(p, c):
    return _rz(p, c, "rs")


@alpha(f"{_N4}__xsz", FAMILY, "EA4",
       "EA4 variant (c): the scaled revenue surprise less its cross-sectional fit on EA1's "
       "scaled EPS surprise (both decayed over 42 sessions, among names where both are live)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea4_xsz(p, c):
    return _resid_on(_rz(p, c), _sz(p, c), c.univ)


@alpha(f"{_N4}__hold63", FAMILY, "EA4", _DESC4 + "; held 63 sessions (variant d)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea4_hold63(p, c):
    return _rz(p, c, h=63, decay=False)


@alpha(f"{_N4}__xfin", FAMILY, "EA4",
       _DESC4 + "; excluding banks and insurers (2-digit SIC 60-64 at the release; variant e)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea4_xfin(p, c):
    return _rz(p, c, name="xfin", where=~pl.col("fin"))


@alpha(f"{_N4}__own", FAMILY, "EA4",
       "EA4 main score only on releases with their own scale (at least 4 previous revenue "
       "surprises; no fallback)", horizon="1-3m", gated=True)  # fmt: skip
def ea4_own(p, c):
    return _rz(p, c, name="own", where=pl.col("rown"))


@alpha(f"{_N4}__vs", FAMILY, "EA4", _DESC4 + "; linear decay over 42 sessions; inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_vs(p, c):
    return _rz(p, c)


@alpha(f"{_N4}__own63_vs", FAMILY, "EA4",
       "EA4 on releases with their own scale (at least 4 previous revenue surprises), held 63 "
       "sessions, inverse-volatility sizing (EA1's three levers)", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea4_own63_vs(p, c):
    return _rz(p, c, h=63, decay=False, name="own", where=pl.col("rown"))


@alpha(f"{_N4}__large", FAMILY, "EA4",
       "EA4 main score on releases by the more liquid half of the universe (63-session dollar "
       "volume rank through a-1, fixed at the release)", horizon="1-3m", gated=True)  # fmt: skip
def ea4_large(p, c):
    return ops.gate(_rz(p, c), _liq_at_release(p, c) >= 0)


@alpha(f"{_N4}__small", FAMILY, "EA4",
       "EA4 main score on releases by the less liquid half of the universe (63-session dollar "
       "volume rank through a-1, fixed at the release)", horizon="1-3m", gated=True)  # fmt: skip
def ea4_small(p, c):
    return ops.gate(_rz(p, c), _liq_at_release(p, c) < 0)


@alpha(f"{_N4}__minrev", FAMILY, "EA4",
       "EA4 main score on releases with a revenue consensus of at least $50M for the quarter "
       "(drops pre-revenue firms, where revenue is lumpy or ill-defined)", horizon="1-3m",
       gated=True)  # fmt: skip
def ea4_minrev(p, c):
    return _rz(p, c, name="minrev", where=pl.col("estrev") >= 5e7)


@alpha(f"{_N4}__growth", FAMILY, "EA4",
       "EA4 main score on releases by fast growers (year-on-year revenue growth of the "
       "reported quarter at least 15%; catalogue: stronger there)", horizon="1-3m",
       gated=True)  # fmt: skip
def ea4_growth(p, c):
    return _rz(p, c, name="growth", where=pl.col("gr") >= 0.15)


@alpha(f"{_N4}__loss", FAMILY, "EA4",
       "EA4 main score on releases with a loss (actual EPS < 0; catalogue: stronger there)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea4_loss(p, c):
    return _rz(p, c, name="loss", where=pl.col("loss"))


@alpha(f"{_N4}__z", FAMILY, "EA4", _DESC4 + "; linear decay over 42 sessions, z-scored",
       horizon="1-3m", transform="z", gated=True)  # fmt: skip
def ea4_z(p, c):
    return _rz(p, c)


def _rsue_carried(c: Ctx, h: int = 42, decay: bool = True) -> np.ndarray:
    x = c.fund("revenue_sue")
    prev = ops.delay(x, 1)
    new = np.isfinite(x) & ~(np.isfinite(prev) & (prev == x))
    ev = np.where(new, x, np.nan).astype(np.float32)
    return _carry(ev, ev, h, decay, c.univ)


@alpha(f"{_N4}__ctrl_rsue", FAMILY, "EA4",
       "EA4 consensus-free pair (decision 2): SEC seasonal revenue surprise revenue_sue, from "
       "the session it changes, linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea4_ctrl_rsue(p, c):
    return _rsue_carried(c)


@alpha(f"{_N4}__ed30", FAMILY, "EA4",
       "EA4 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): main "
       "score on records last edited within 30 days of the release", horizon="1-3m",
       gated=True)  # fmt: skip
def ea4_ed30(p, c):
    return _rz(p, c, name="ed30", where=pl.col("upd") <= 30)


@alpha(f"{_N4}__edlate", FAMILY, "EA4",
       "EA4 DIAGNOSTIC (decision 2, not tradable): main score on records last edited more "
       "than two years after the release", horizon="1-3m", gated=True)  # fmt: skip
def ea4_edlate(p, c):
    return _rz(p, c, name="edlate", where=pl.col("upd") > 730)


# ---- EA4 second round, after the first 17 and the event study (report section 3): the
# revenue drift sits in a+22 ... a+63, not in the first month, and is strongest on releases with
# their own scale. Own-scale scores read no fallback, so a hold of up to 84 sessions stays inside
# the cap: 83 + 690 = 773 sessions (``rm4``: 83 + 690 as well, all of its inputs in one window).

_OWN = pl.col("rown")


def _own_hold(p, c: Ctx, field: str = "rz", h: int = 63, name: str = "own",
              where: pl.Expr = _OWN) -> np.ndarray:  # fmt: skip
    return _rz(p, c, field, h=h, decay=False, name=name, where=where)


def _age4(p, c: Ctx, h: int) -> np.ndarray:
    """(T, N) sessions since the live own-scale release (HOLD ``h``), NaN where none is live."""

    def f():
        rows = np.arange(p.T, dtype=np.float32)[:, None]
        ev = np.where(np.isfinite(_ev4(p, c, "rz", "own", _OWN)), rows, np.float32(np.nan))
        return rows - _carry(ev.astype(np.float32), _ev(p, c, "rel"), h, False, c.univ)

    return c.get(f"r2ea4_age_{h}", f)


@alpha(f"{_N4}__own63", FAMILY, "EA4",
       "EA4 on releases with their own scale, held 63 sessions (rank sizing): lever by lever",
       horizon="1-3m", gated=True)  # fmt: skip
def ea4_own63(p, c):
    return _own_hold(p, c)


@alpha(f"{_N4}__own_vs", FAMILY, "EA4",
       "EA4 on releases with their own scale, linear decay over 42 sessions, inverse-volatility "
       "sizing: lever by lever", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_own_vs(p, c):
    return _rz(p, c, name="own", where=_OWN)


@alpha(f"{_N4}__own42_vs", FAMILY, "EA4",
       "EA4 on releases with their own scale, held 42 sessions, inverse-volatility sizing "
       "(plateau of the hold)", horizon="1-2m", scale="vol", gated=True)  # fmt: skip
def ea4_own42_vs(p, c):
    return _own_hold(p, c, h=42)


@alpha(f"{_N4}__own84_vs", FAMILY, "EA4",
       "EA4 on releases with their own scale, held 84 sessions (in practice until the next "
       "release), inverse-volatility sizing (plateau of the hold)", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea4_own84_vs(p, c):
    return _own_hold(p, c, h=84)


@alpha(f"{_N4}__skip21_o84vs", FAMILY, "EA4",
       "EA4 own scale, inverse-volatility sizing, held from 21 to 83 sessions after the "
       "release only (the event study puts the drift in a+22 ... a+63)", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea4_skip21_o84vs(p, c):
    return ops.gate(_own_hold(p, c, h=84), _age4(p, c, 84) >= 21)


@alpha(f"{_N4}__first21_o84vs", FAMILY, "EA4",
       "EA4 own scale, inverse-volatility sizing, held for the first 21 sessions after the "
       "release only (complement of __skip21_o84vs)", horizon="1m", scale="vol",
       gated=True)  # fmt: skip
def ea4_first21_o84vs(p, c):
    return ops.gate(_own_hold(p, c, h=84), _age4(p, c, 84) < 21)


@alpha(f"{_N4}__sign_o63vs", FAMILY, "EA4",
       "EA4 sign only (revenue beat +1, miss -1) on own-scale releases, held 63 sessions, "
       "inverse-volatility sizing: is it the sign or the size?", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea4_sign_o63vs(p, c):
    return np.sign(_own_hold(p, c)).astype(np.float32)


@alpha(f"{_N4}__rs_o63vs", FAMILY, "EA4",
       "EA4 control: the raw revenue surprise (unscaled) on the same own-scale releases, held "
       "63 sessions, inverse-volatility sizing: does the scaling matter in the best form?",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_rs_o63vs(p, c):
    return _own_hold(p, c, "rs", name="own", where=_OWN)


@alpha(f"{_N4}__xsz_o63vs", FAMILY, "EA4",
       "EA4 variant (c) in the best form: the own-scale revenue score (held 63, vol sizing) "
       "less its cross-sectional fit on EA1's scaled EPS surprise (held 63)", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea4_xsz_o63vs(p, c):
    return _resid_on(_own_hold(p, c), _sz(p, c, h=63, decay=False), c.univ)


@alpha(f"{_N4}__m4_o63vs", FAMILY, "EA4",
       "EA4 persistence: the mean of the latest and the previous 3 revenue surprises (at least "
       "2 previous) over the firm's revenue-surprise std, own scale, held 63 sessions, "
       "inverse-volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_m4_o63vs(p, c):
    return _own_hold(p, c, "rm4", name="own", where=_OWN)


@alpha(f"{_N4}__large_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs on the more liquid half (63-session dollar volume rank through a-1, "
       "fixed at the release)", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_large_o63vs(p, c):
    lq = _carry(
        _ev(p, c, "rel") * ops.delay(c.liq_rank(63), 1), _ev(p, c, "rel"), 63, False, c.univ
    )
    return ops.gate(_own_hold(p, c), lq >= 0)


@alpha(f"{_N4}__small_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs on the less liquid half (63-session dollar volume rank through a-1, "
       "fixed at the release)", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_small_o63vs(p, c):
    lq = _carry(
        _ev(p, c, "rel") * ops.delay(c.liq_rank(63), 1), _ev(p, c, "rel"), 63, False, c.univ
    )
    return ops.gate(_own_hold(p, c), lq < 0)


@alpha(f"{_N4}__xfin_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs excluding banks and insurers (2-digit SIC 60-64 at the release)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_xfin_o63vs(p, c):
    return _own_hold(p, c, name="own_xfin", where=_OWN & ~pl.col("fin"))


@alpha(f"{_N4}__growth_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs on fast growers only (year-on-year revenue growth at least 15%)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_growth_o63vs(p, c):
    return _own_hold(p, c, name="own_growth", where=_OWN & (pl.col("gr") >= 0.15))


@alpha(f"{_N4}__ctrl_rsue63_vs", FAMILY, "EA4",
       "EA4 consensus-free pair in the best form: SEC revenue_sue, held 63 sessions from the "
       "session it changes, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea4_ctrl_rsue63_vs(p, c):
    return _rsue_carried(c, 63, False)


@alpha(f"{_N4}__o63vs_ed30", FAMILY, "EA4",
       "EA4 DIAGNOSTIC (decision 2, not tradable): __own63_vs on records last edited within 30 "
       "days of the release", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_o63vs_ed30(p, c):
    return _own_hold(p, c, name="own_ed30", where=_OWN & (pl.col("upd") <= 30))


@alpha(f"{_N4}__o63vs_edlate", FAMILY, "EA4",
       "EA4 DIAGNOSTIC (decision 2, not tradable): __own63_vs on records last edited more than "
       "two years after the release", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_o63vs_edlate(p, c):
    return _own_hold(p, c, name="own_edlate", where=_OWN & (pl.col("upd") > 730))


# ---- EA4 third round: is the own-scale revenue drift the first reaction continuing, the SEC
# seasonal revenue surprise, or the EPS surprise? Plus the catalogue's conditioners in the best
# form, and a plateau of the residual on the EPS surprise.


@alpha(f"{_N4}__xear_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs less its cross-sectional fit on the 15:30 announcement reaction (close "
       "of a-1 to 15:30 of a, industry-adjusted, over the 63-session volatility; held 63): the "
       "part of the revenue surprise the first reaction did not price", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea4_xear_o63vs(p, c):
    e = _carry(_reaction(p, c), _ev(p, c, "rel"), 63, False, c.univ)
    return _resid_on(_own_hold(p, c), e, c.univ)


@alpha(f"{_N4}__xrsue_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs less its cross-sectional fit on the SEC seasonal revenue surprise "
       "revenue_sue (held 63 from the session it changes): what the consensus surprise adds",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_xrsue_o63vs(p, c):
    return _resid_on(_own_hold(p, c), _rsue_carried(c, 63, False), c.univ)


@alpha(f"{_N4}__z_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs with the z transform instead of rank (does magnitude matter?)",
       horizon="1-3m", scale="vol", transform="z", gated=True)  # fmt: skip
def ea4_z_o63vs(p, c):
    return _own_hold(p, c)


@alpha(f"{_N4}__xsz_o84vs", FAMILY, "EA4",
       "EA4 __xsz_o63vs held 84 sessions (plateau): the own-scale revenue score less its "
       "cross-sectional fit on EA1's scaled EPS surprise, both held 84", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea4_xsz_o84vs(p, c):
    return _resid_on(_own_hold(p, c, h=84), _sz(p, c, h=84, decay=False), c.univ)


@alpha(f"{_N4}__loss_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs on loss-making releases only (actual EPS < 0; catalogue: stronger there)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_loss_o63vs(p, c):
    return _own_hold(p, c, name="own_loss", where=_OWN & pl.col("loss"))


@alpha(f"{_N4}__minrev_o63vs", FAMILY, "EA4",
       "EA4 __own63_vs on releases with a revenue consensus of at least $50M for the quarter",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea4_minrev_o63vs(p, c):
    return _own_hold(p, c, name="own_minrev", where=_OWN & (pl.col("estrev") >= 5e7))


# =========================================================================== EA5
# EA5 ``surp_rev_margin_split``: an EPS surprise comes from more revenue than expected or from
# a wider margin than expected. The revenue part reflects demand and persists; the margin part
# includes cost timing, tax and one-offs and persists less. The first-day reaction treats them
# alike. Report: docs/alpha_research/reports/earnings/EA5.md.
#
# Timing: EA1's release table and known session a (the dating code is EA1's, line for line;
# the (row, col, fy, fp) keys match EA1's table). Row a uses the release (public by 15:30 of a)
# and the close of a-1 (the price that scales both parts). Close-based panels (liquidity rank)
# are delayed one session.
#
# Look-back (decision 12): a score reads its release at most 62 sessions back (125 for the
# ``__mar_lag63`` form, which holds the part from a+63); each part is standardised over the
# releases of the trailing 252 sessions (rows r-251 ... r), each of which reads close[a-1]:
# 125 + 251 + 1 = 377 sessions at most. The controls on EA1's and EA4's scaled surprises keep
# their chains (62 + 251 + 690 = 1,003 at most; own-scale ones 62 + 690).

_EV5: dict[tuple, pl.DataFrame] = {}
ZW = 252  # trailing window of the cross-release z (sessions)
ZMIN = 30  # fewest releases in that window for a z


def _trailing_z(r: np.ndarray, v: np.ndarray, member: np.ndarray, w: int = ZW) -> np.ndarray:
    """Per release at row r: (v - mean) / std over the finite ``v`` of the releases of universe
    members (``member``, as in ``_trailing_median``) with rows in [r - w + 1, r] (at least
    ``ZMIN``), winsorised at +-3 (catalogue S4)."""
    ok = np.isfinite(v)
    out = np.full(len(v), np.nan)
    ref = ok & member
    if ref.sum() < ZMIN:
        return out
    rr, vv = r[ref], v[ref]
    o = np.argsort(rr, kind="stable")
    rr, vv = rr[o], vv[o].astype(np.float64)
    c1 = np.concatenate([[0.0], np.cumsum(vv)])
    c2 = np.concatenate([[0.0], np.cumsum(vv * vv)])
    lo = np.searchsorted(rr, r - w + 1, "left")
    hi = np.searchsorted(rr, r, "right")
    n = (hi - lo).astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = (c1[hi] - c1[lo]) / n
        var = (c2[hi] - c2[lo] - n * m * m) / (n - 1)
        z = (v - m) / np.sqrt(var)
    return np.where(ok & (n >= ZMIN) & (var > 0), np.clip(z, -3, 3), np.nan)


def releases_ea5(p) -> pl.DataFrame:
    """EA1's releases with the revenue / margin split of the EPS surprise (catalogue EA5), one
    row per release. ``P`` = close[a-1]. Only where actual and consensus EPS are both positive
    and both revenues are positive (``ok``):

    - ``rev`` = actual EPS * (1 - consensus / actual revenue) / P: the surprise at the actual
      margin due to extra revenue; ``mar`` = (actual EPS * consensus / actual revenue -
      consensus EPS) / P: the surprise at constant revenue. Each clipped at +-0.1 (they sum
      to SP before the clip);
    - ``zrev``, ``zmar``: each standardised over the releases of the trailing 252 sessions
      (``ok`` ones), winsorised at +-3; ``s25`` = zrev + 0.25 zmar (the catalogue's score),
      ``sneg`` = zrev - 0.5 zmar;
    - ``sp5``: the plain EPS surprise (actual - consensus) / P, clipped at +-0.1, on the same
      releases (the control); ``rs``: actual / consensus revenue - 1; ``ey``: actual EPS / P;
    - the consensus-free pair, with the year-ago quarter (``previous_*``, street basis) in
      place of the consensus, where actual and year-ago EPS and revenues are positive
      (``yok``): ``yrev``, ``ymar``, their z's and ``ys25``;
    - ``sz``, ``sd8`` (EA1) and ``rz``, ``rown`` (EA4) of the same release, for the controls;
    - the split in percent of the consensus: ``ms`` = actual margin (EPS / revenue) over the
      consensus margin - 1, ``msz`` = ms over the firm's own std (previous 8, at least 4);
      where rz and msz both have their own scale: ``rz2``, ``msz2``, ``p25`` = rz + 0.25 msz,
      ``pneg`` = rz - 0.5 msz; ``q25``: the same parts z-scored over the trailing year;
      ``ypct``: the consensus-free pair in percent (own-scaled year-on-year revenue growth +
      0.25 x own-scaled year-on-year margin change);
    - ``upd`` (diagnosis only, decision 2).
    """
    key = _panel_key(p)
    if key in _EV5:
        return _EV5[key]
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
            "actual_eps_raw", "estimated_eps_raw", "previous_eps_raw",
            "actual_revenue", "estimated_revenue", "previous_revenue",
            pl.col("updated_after_days").alias("upd"),
        )
        .collect()
    )  # fmt: skip
    # the known session a: EA1's rule, line for line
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
        .otherwise(pl.coalesce("known8", "known_best"))
        .alias("a")
    ).drop_nulls("a")  # fmt: skip
    r = _rows(p, bz["a"].to_numpy())
    r0 = _rows(p, bz["date"].to_numpy())
    c = _cols(p, bz["security_id"].to_list())
    ok = (r >= 1) & (r < p.T) & (c >= 0) & (r >= r0) & (r - r0 <= 3)
    bz = bz.filter(pl.Series(ok)).with_columns(pl.Series("row", r[ok]), pl.Series("col", c[ok]))
    bz = bz.sort("row").unique(["col", "fy", "fp"], keep="first").sort("col", "row", "fy", "fp")
    rr, cc = bz["row"].to_numpy(), bz["col"].to_numpy()
    mem = np.asarray(p.member)[rr, cc]
    P = p.close[rr - 1, cc].astype(np.float64) if len(rr) else np.zeros(0)

    def col(n):
        return bz[n].to_numpy().astype(np.float64)

    ae, ee, pe = col("actual_eps_raw"), col("estimated_eps_raw"), col("previous_eps_raw")
    ar, er, pr = col("actual_revenue"), col("estimated_revenue"), col("previous_revenue")
    with np.errstate(invalid="ignore", divide="ignore"):
        good = (P > 0) & (ae > 0) & (ar > 0)
        ok5 = good & (ee > 0) & (er > 0)
        rev = np.where(ok5, np.clip(ae * (1 - er / ar) / P, -0.1, 0.1), np.nan)
        mar = np.where(ok5, np.clip((ae * er / ar - ee) / P, -0.1, 0.1), np.nan)
        sp5 = np.where(ok5, np.clip((ae - ee) / P, -0.1, 0.1), np.nan)
        rs = np.where(ok5, ar / er - 1, np.nan)
        ey = np.where(ok5, ae / P, np.nan)
        yok = good & (pe > 0) & (pr > 0)
        yrev = np.where(yok, np.clip(ae * (1 - pr / ar) / P, -0.1, 0.1), np.nan)
        ymar = np.where(yok, np.clip((ae * pr / ar - pe) / P, -0.1, 0.1), np.nan)
    zrev, zmar = _trailing_z(rr, rev, mem), _trailing_z(rr, mar, mem)
    zyrev, zymar = _trailing_z(rr, yrev, mem), _trailing_z(rr, ymar, mem)
    # second round: the split in percent of the consensus, each part over the firm's own
    # history (EA4's lever). ms = the actual margin (EPS / revenue) over the consensus margin
    # - 1, clipped at +-1; msz = ms over the std of the firm's previous 8 ms (at least 4,
    # EA1's look-back rule; own scale only, no fallback), floored at 0.01, clipped at +-6
    with np.errstate(invalid="ignore", divide="ignore"):
        ms = np.where(ok5, np.clip(ae * er / (ar * ee) - 1, -1, 1), np.nan)
    msd8, hm = np.full(len(ms), np.nan), np.isfinite(ms)
    if hm.any():
        msd8[hm] = _prev_std(ms[hm], rr[hm], cc[hm], 8, LB8)[0]
    with np.errstate(invalid="ignore", divide="ignore"):
        msz = np.where(np.isfinite(msd8), np.clip(ms / np.maximum(msd8, 0.01), -6, 6), np.nan)
    # third round: the percent parts z-scored over the trailing year instead of the own history
    # (units against own scale); and the consensus-free pair in percent, own-scaled: year-on-year
    # revenue growth and margin change (year-ago quarter in place of the consensus), each over
    # the std of the firm's previous 8 values (at least 4, EA1's look-back rule)
    with np.errstate(invalid="ignore", divide="ignore"):
        rs5 = np.where(ok5, np.clip(ar / er - 1, -0.5, 0.5), np.nan)
        yg = np.where(yok, np.clip(ar / pr - 1, -0.9, 3), np.nan)
        ym = np.where(yok, np.clip(ae * pr / (ar * pe) - 1, -1, 1), np.nan)
    q25 = _trailing_z(rr, rs5, mem) + 0.25 * _trailing_z(rr, ms, mem)

    def own_z(v, floor):
        sd, h = np.full(len(v), np.nan), np.isfinite(v)
        if h.any():
            sd[h] = _prev_std(v[h], rr[h], cc[h], 8, LB8)[0]
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(np.isfinite(sd), np.clip(v / np.maximum(sd, floor), -6, 6), np.nan)

    ypct = own_z(yg, 0.01) + 0.25 * own_z(ym, 0.01)
    # fourth round: the margin part of the firm's previous release (at most 126 sessions
    # earlier), placed at this release
    i = np.arange(len(rr))
    j = np.maximum(i - 1, 0)
    pv = (i > 0) & (cc[j] == cc) & (rr - rr[j] <= 126) & (rr > rr[j])
    zmar_prev = np.where(pv, zmar[j], np.nan)
    msz_prev = np.where(pv, msz[j], np.nan)
    out = bz.select("row", "col", "fy", "fp", "upd").with_columns(
        pl.Series("zmar_prev", zmar_prev), pl.Series("msz_prev", msz_prev),
        pl.Series("q25", q25), pl.Series("ypct", ypct),
        pl.Series("ms", ms), pl.Series("msd8", msd8), pl.Series("msz", msz),
        pl.Series("ok", ok5), pl.Series("rev", rev), pl.Series("mar", mar),
        pl.Series("zrev", zrev), pl.Series("zmar", zmar),
        pl.Series("s25", zrev + 0.25 * zmar), pl.Series("sneg", zrev - 0.5 * zmar),
        pl.Series("sp5", sp5), pl.Series("rs", rs), pl.Series("ey", ey),
        pl.Series("yok", yok), pl.Series("yrev", yrev), pl.Series("ymar", ymar),
        pl.Series("zyrev", zyrev), pl.Series("zymar", zymar),
        pl.Series("ys25", zyrev + 0.25 * zymar),
    )  # fmt: skip
    ea1 = releases(p).select("row", "col", "fy", "fp", "sz", "sd8")
    ea4 = releases_ea4(p).select("row", "col", "fy", "fp", "rz", "rown")
    out = out.join(ea1, on=["row", "col", "fy", "fp"], how="left")
    out = out.join(ea4, on=["row", "col", "fy", "fp"], how="left")
    # NaN -> null: polars ranks NaN above every number, so a filter like zrev > 0 would keep
    # releases without a value (EA4's trap)
    out = out.with_columns(pl.col(pl.Float64).fill_nan(None))
    # the percent split on releases where both parts have their own scale: EA4's rz and msz
    both = pl.col("ok") & pl.col("rown").fill_null(False) & pl.col("msz").is_not_null()
    out = out.with_columns(
        pl.when(both).then(pl.col("rz")).alias("rz2"),
        pl.when(both).then(pl.col("msz")).alias("msz2"),
        pl.when(both).then(pl.col("rz") + 0.25 * pl.col("msz")).alias("p25"),
        pl.when(both).then(pl.col("rz") - 0.5 * pl.col("msz")).alias("pneg"),
    )
    # fifth round: this release's percent split plus half the previous release's own-scaled
    # margin surprise (0 where the previous one has none)
    out = out.with_columns(
        (pl.col("p25") + 0.5 * pl.col("msz_prev").fill_null(0.0)).alias("pm"),
    )
    _EV5[key] = out
    return out


def _lay5(p, field: str, where: pl.Expr | None = None) -> np.ndarray:
    """``_lay`` on the EA5 table."""
    ev = releases_ea5(p)
    if where is not None:
        ev = ev.filter(where)
    ev = ev.sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = ev[field].cast(pl.Float64).to_numpy()
    r, c = ev["row"].to_numpy(), ev["col"].to_numpy()
    ok = np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def _ev5(p, c: Ctx, field: str, name: str = "", where: pl.Expr | None = None) -> np.ndarray:
    """A laid EA5 release field (``where``: only those releases), cached in the context as
    ``r2ea5_ev_<field>[__<name>]`` (the leak checks seed these keys)."""
    k = f"r2ea5_ev_{field}" + (f"__{name}" if name else "")
    return c.get(k, lambda: _lay5(p, field, where))


def _s5(p, c: Ctx, field: str = "s25", h: int = 42, decay: bool = True, name: str = "",
        where: pl.Expr | None = None) -> np.ndarray:  # fmt: skip
    """EA5 score: ``field`` from each release's row, DECAY or HOLD over ``h`` sessions; any
    release (EA1's ``rel``) ends the previous one, so loss-makers hold no position."""
    return _carry(_ev5(p, c, field, name, where), _ev(p, c, "rel"), h, decay, c.univ)


_N5 = "r2_ea5_surp_rev_margin_split"
_DESC5 = (
    "EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual "
    "revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - "
    "consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the "
    "trailing 252 sessions; only where actual and consensus EPS and revenue are positive; "
    "from the release's known session"
)


@alpha(_N5, FAMILY, "EA5",
       _DESC5 + "; score z(rev) + 0.25 z(margin), linear decay over 42 sessions (catalogue)",
       horizon="1-3m", gated=True)  # fmt: skip
def ea5_main(p, c):
    return _s5(p, c)


@alpha(f"{_N5}__w0", FAMILY, "EA5", _DESC5 + "; score z(rev) alone (weights 1, 0), linear "
       "decay over 42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea5_w0(p, c):
    return _s5(p, c, "zrev")


@alpha(f"{_N5}__wneg", FAMILY, "EA5", _DESC5 + "; score z(rev) - 0.5 z(margin) (weights 1, "
       "-0.5), linear decay over 42 sessions", horizon="1-3m", gated=True)  # fmt: skip
def ea5_wneg(p, c):
    return _s5(p, c, "sneg")


@alpha(f"{_N5}__mar", FAMILY, "EA5", _DESC5 + "; score z(margin) alone, linear decay over "
       "42 sessions (the catalogue's doubt test)", horizon="1-3m", gated=True)  # fmt: skip
def ea5_mar(p, c):
    return _s5(p, c, "zmar")


@alpha(f"{_N5}__ctrl_sp", FAMILY, "EA5",
       "EA5 control: the plain EPS surprise (actual - consensus EPS) / close[a-1], clipped at "
       "+-0.1, on EA5's releases (positive EPS and revenue), linear decay over 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea5_ctrl_sp(p, c):
    return _s5(p, c, "sp5")


@alpha(f"{_N5}__ed30", FAMILY, "EA5",
       "EA5 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): the "
       "catalogue score on records last edited within 30 days of the release", horizon="1-3m",
       gated=True)  # fmt: skip
def ea5_ed30(p, c):
    return _s5(p, c, name="ed30", where=pl.col("upd") <= 30)


# ---- EA5 batch 1b, planned with the first: EA4 found the revenue drift in months two and
# three and a flat 63-session hold with inverse-volatility sizing best; the same holding form
# for each weighting, the controls in the same form, the consensus-free pair, and the margin
# part's predicted reversal (held from a+63).


@alpha(f"{_N5}__h63vs", FAMILY, "EA5", _DESC5 + "; score z(rev) + 0.25 z(margin), held 63 "
       "sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea5_h63vs(p, c):
    return _s5(p, c, h=63, decay=False)


@alpha(f"{_N5}__rev_h63vs", FAMILY, "EA5", _DESC5 + "; score z(rev) alone, held 63 "
       "sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea5_rev_h63vs(p, c):
    return _s5(p, c, "zrev", h=63, decay=False)


@alpha(f"{_N5}__mar_h63vs", FAMILY, "EA5", _DESC5 + "; score z(margin) alone, held 63 "
       "sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea5_mar_h63vs(p, c):
    return _s5(p, c, "zmar", h=63, decay=False)


@alpha(f"{_N5}__wneg_h63vs", FAMILY, "EA5", _DESC5 + "; score z(rev) - 0.5 z(margin), held "
       "63 sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea5_wneg_h63vs(p, c):
    return _s5(p, c, "sneg", h=63, decay=False)


@alpha(f"{_N5}__ctrl_sp_h63vs", FAMILY, "EA5",
       "EA5 control: the plain EPS surprise on EA5's releases, held 63 sessions, inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_ctrl_sp_h63vs(p, c):
    return _s5(p, c, "sp5", h=63, decay=False)


@alpha(f"{_N5}__ctrl_ea1", FAMILY, "EA5",
       "EA5 control: EA1's main (the EPS surprise over the firm's own surprise std, own scale "
       "only, held 63 sessions, inverse-volatility sizing) on EA5's releases", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea5_ctrl_ea1(p, c):
    return _s5(p, c, "sz", h=63, decay=False, name="ok_own",
               where=pl.col("ok") & pl.col("sd8").is_not_null())  # fmt: skip


@alpha(f"{_N5}__ctrl_ea4", FAMILY, "EA5",
       "EA5 control: EA4's main (the revenue surprise over the firm's own revenue-surprise "
       "std, own scale only, held 63 sessions, inverse-volatility sizing) on EA5's releases",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_ctrl_ea4(p, c):
    return _s5(p, c, "rz", h=63, decay=False, name="ok_rown",
               where=pl.col("ok") & pl.col("rown").fill_null(False))  # fmt: skip


@alpha(f"{_N5}__yoy_h63vs", FAMILY, "EA5",
       "EA5 consensus-free pair (decision 2): the same split of the year-on-year EPS change "
       "(year-ago quarter in place of the consensus, street basis), z(rev) + 0.25 z(margin), "
       "where actual and year-ago EPS and revenue are positive; held 63 sessions, inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_yoy_h63vs(p, c):
    return _s5(p, c, "ys25", h=63, decay=False)


@alpha(f"{_N5}__mar_lag63", FAMILY, "EA5",
       _DESC5 + "; score z(margin) of the release 63 sessions earlier, held 63 sessions from "
       "then (months 4-6; the catalogue predicts a reversal, a negative Sharpe)",
       horizon="3-6m", gated=True)  # fmt: skip
def ea5_mar_lag63(p, c):
    ev = ops.delay(_ev5(p, c, "zmar"), 63)
    rel = ops.delay(_ev(p, c, "rel"), 63)
    return _carry(ev, rel, 63, False, c.univ)


# ---- EA5 second round, after batch 1 and the event study (report section 3): the price-scaled
# revenue part (EPS/P x the revenue surprise) has no drift after a+1 and ranks mostly the
# earnings yield; the revenue drift on the same releases lives in EA4's own-scaled revenue
# surprise. So the split in percent of the consensus, each part over the firm's own history;
# and the margin part's timing: early (a+2 ... a+21) and into the next release.

_BOTH = "own2"  # name of the laid subset where both percent parts have their own scale


@alpha(f"{_N5}__pct", FAMILY, "EA5",
       "EA5 in percent, own-scaled: EA4's revenue surprise over the firm's own revenue-surprise "
       "std, plus 0.25 x the margin surprise (actual EPS/revenue over the consensus margin - 1) "
       "over the firm's own margin-surprise std (previous 8, at least 4); releases where both "
       "have their own scale; linear decay over 42 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def ea5_pct(p, c):
    return _s5(p, c, "p25")


@alpha(f"{_N5}__pct_o63vs", FAMILY, "EA5",
       "EA5 in percent, own-scaled: rz + 0.25 msz (see __pct), held 63 sessions, inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_pct_o63vs(p, c):
    return _s5(p, c, "p25", h=63, decay=False)


@alpha(f"{_N5}__pneg_o63vs", FAMILY, "EA5",
       "EA5 in percent, own-scaled: rz - 0.5 msz (weights 1, -0.5), held 63 sessions, inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_pneg_o63vs(p, c):
    return _s5(p, c, "pneg", h=63, decay=False)


@alpha(f"{_N5}__msz_o63vs", FAMILY, "EA5",
       "EA5 margin part alone in percent, own-scaled (msz, see __pct), on the releases of "
       "__pct, held 63 sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea5_msz_o63vs(p, c):
    return _s5(p, c, "msz2", h=63, decay=False)


@alpha(f"{_N5}__rz2_o63vs", FAMILY, "EA5",
       "EA5 revenue part alone in percent, own-scaled (EA4's rz) on the releases of __pct, "
       "held 63 sessions, inverse-volatility sizing (the weights-(1, 0) point)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_rz2_o63vs(p, c):
    return _s5(p, c, "rz2", h=63, decay=False)


def _age5(p, c: Ctx, field: str, h: int) -> np.ndarray:
    """(T, N) sessions since the live release carrying ``field`` (HOLD ``h``), NaN where none
    is live."""

    def f():
        rows = np.arange(p.T, dtype=np.float32)[:, None]
        ev = np.where(np.isfinite(_ev5(p, c, field)), rows, np.float32(np.nan))
        return rows - _carry(ev.astype(np.float32), _ev(p, c, "rel"), h, False, c.univ)

    return c.get(f"r2ea5_age_{field}_{h}", f)


@alpha(f"{_N5}__mar_h21vs", FAMILY, "EA5", _DESC5 + "; score z(margin) alone, held 21 "
       "sessions (the event study puts its drift in a+1 ... a+21), inverse-volatility sizing",
       horizon="1m", scale="vol", gated=True)  # fmt: skip
def ea5_mar_h21vs(p, c):
    return _s5(p, c, "zmar", h=21, decay=False)


@alpha(f"{_N5}__mar_pre", FAMILY, "EA5", _DESC5 + "; score z(margin) alone, held from 42 "
       "sessions after the release until the next release's first session (at most 125): does "
       "a margin surprise carry into the next quarter's release?", horizon="1-3m",
       gated=True)  # fmt: skip
def ea5_mar_pre(p, c):
    return ops.gate(_s5(p, c, "zmar", h=126, decay=False), _age5(p, c, "zmar", 126) >= 42)


@alpha(f"{_N5}__msz_pre", FAMILY, "EA5",
       "EA5 margin part in percent, own-scaled (msz alone, all releases with its own scale), "
       "held from 42 sessions after the release until the next release's first session (at "
       "most 125)", horizon="1-3m", gated=True)  # fmt: skip
def ea5_msz_pre(p, c):
    return ops.gate(_s5(p, c, "msz", h=126, decay=False), _age5(p, c, "msz", 126) >= 42)


@alpha(f"{_N5}__tails_h63vs", FAMILY, "EA5",
       "EA5 DIAGNOSTIC: minus the absolute catalogue score |z(rev) + 0.25 z(margin)|, held 63 "
       "sessions, inverse-volatility sizing (the event study's extreme quintiles lag the "
       "middle ones)", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_tails_h63vs(p, c):
    return -np.abs(_s5(p, c, h=63, decay=False))


# ---- EA5 third round: the percent split (__pct_o63vs) on a plateau of the hold (42 / 84), the
# z transform, units against own scale (trailing-year z of the percent parts), decision 2's
# edit-lag diagnostic and the consensus-free pair in the same form


@alpha(f"{_N5}__pct_o42vs", FAMILY, "EA5",
       "EA5 in percent, own-scaled: rz + 0.25 msz (see __pct), held 42 sessions, inverse-"
       "volatility sizing (plateau of the hold)", horizon="1-2m", scale="vol",
       gated=True)  # fmt: skip
def ea5_pct_o42vs(p, c):
    return _s5(p, c, "p25", h=42, decay=False)


@alpha(f"{_N5}__pct_o84vs", FAMILY, "EA5",
       "EA5 in percent, own-scaled: rz + 0.25 msz (see __pct), held 84 sessions (in practice "
       "until the next release), inverse-volatility sizing (plateau of the hold)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_pct_o84vs(p, c):
    return _s5(p, c, "p25", h=84, decay=False)


@alpha(f"{_N5}__pct_z_o63vs", FAMILY, "EA5",
       "EA5 __pct_o63vs with the z transform instead of rank (does magnitude matter?)",
       horizon="1-3m", scale="vol", transform="z", gated=True)  # fmt: skip
def ea5_pct_z_o63vs(p, c):
    return _s5(p, c, "p25", h=63, decay=False)


@alpha(f"{_N5}__pctz_h63vs", FAMILY, "EA5",
       "EA5 in percent without own scaling: z(revenue surprise, clipped at +-0.5) + 0.25 "
       "z(margin surprise), each z-scored over the releases of the trailing 252 sessions; "
       "held 63 sessions, inverse-volatility sizing (units against own scale)",
       horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_pctz_h63vs(p, c):
    return _s5(p, c, "q25", h=63, decay=False)


@alpha(f"{_N5}__pct_o63vs_ed30", FAMILY, "EA5",
       "EA5 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): "
       "__pct_o63vs on records last edited within 30 days of the release", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea5_pct_o63vs_ed30(p, c):
    return _s5(p, c, "p25", h=63, decay=False, name="ed30", where=pl.col("upd") <= 30)


@alpha(f"{_N5}__ypct_o63vs", FAMILY, "EA5",
       "EA5 consensus-free pair in percent (decision 2): year-on-year revenue growth over the "
       "std of the firm's previous 8 growths, plus 0.25 x the year-on-year margin change over "
       "its own std (year-ago quarter in place of the consensus, street basis; positive EPS "
       "and revenue); held 63 sessions, inverse-volatility sizing", horizon="1-3m",
       scale="vol", gated=True)  # fmt: skip
def ea5_ypct_o63vs(p, c):
    return _s5(p, c, "ypct", h=63, decay=False)


# ---- EA5 fourth round: __mar_lag63 (the margin part held from a+63, months 4-6) earns and is
# not explained by the controls; the catalogue expected a reversal. Its window is mostly the
# quarter after the next release, so the cleaner reading: the previous release's margin part,
# placed at this release and held over this quarter. (Look-back: 62 + 126 + 251 + 1 = 440
# sessions for zmar_prev; 62 + 126 + 690 = 878 for msz_prev.)


@alpha(f"{_N5}__mar_prev_h63vs", FAMILY, "EA5",
       "EA5 margin persistence: z(margin part) of the firm's previous release (at most 126 "
       "sessions earlier), placed at this release's known session, held 63 sessions, inverse-"
       "volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_mar_prev_h63vs(p, c):
    return _s5(p, c, "zmar_prev", h=63, decay=False)


@alpha(f"{_N5}__msz_prev_h63vs", FAMILY, "EA5",
       "EA5 margin persistence in percent: the own-scaled margin surprise (msz) of the firm's "
       "previous release (at most 126 sessions earlier), placed at this release's known "
       "session, held 63 sessions, inverse-volatility sizing", horizon="1-3m", scale="vol",
       gated=True)  # fmt: skip
def ea5_msz_prev_h63vs(p, c):
    return _s5(p, c, "msz_prev", h=63, decay=False)


@alpha(f"{_N5}__mar_lag63_vs", FAMILY, "EA5",
       _DESC5 + "; score z(margin) of the release 63 sessions earlier, held 63 sessions from "
       "then, inverse-volatility sizing (__mar_lag63 in the sizing of the other forms)",
       horizon="3-6m", scale="vol", gated=True)  # fmt: skip
def ea5_mar_lag63_vs(p, c):
    ev = ops.delay(_ev5(p, c, "zmar"), 63)
    rel = ops.delay(_ev(p, c, "rel"), 63)
    return _carry(ev, rel, 63, False, c.univ)


# ---- EA5 fifth round: the previous release's own-scaled margin surprise (__msz_prev_h63vs)
# earns 0.73 at h0 and keeps about 0.4 after the controls. A plateau of its hold, the same part
# on a fixed delay (a+63, independent of when the next release comes), and the blend with this
# release's percent split.


@alpha(f"{_N5}__msz_prev_h42vs", FAMILY, "EA5",
       "EA5 margin persistence in percent (see __msz_prev_h63vs), held 42 sessions from this "
       "release, inverse-volatility sizing (plateau of the hold)", horizon="1-2m",
       scale="vol", gated=True)  # fmt: skip
def ea5_msz_prev_h42vs(p, c):
    return _s5(p, c, "msz_prev", h=42, decay=False)


@alpha(f"{_N5}__msz_lag63_vs", FAMILY, "EA5",
       "EA5 own-scaled margin surprise in percent (msz) of the release 63 sessions earlier, "
       "held 63 sessions from then (fixed delay, not anchored at the next release), inverse-"
       "volatility sizing", horizon="3-6m", scale="vol", gated=True)  # fmt: skip
def ea5_msz_lag63_vs(p, c):
    ev = ops.delay(_ev5(p, c, "msz"), 63)
    rel = ops.delay(_ev(p, c, "rel"), 63)
    return _carry(ev, rel, 63, False, c.univ)


@alpha(f"{_N5}__pm_o63vs", FAMILY, "EA5",
       "EA5 blend: this release's percent split (rz + 0.25 msz, own scales) plus 0.5 x the "
       "previous release's own-scaled margin surprise (0 where it has none), held 63 sessions, "
       "inverse-volatility sizing", horizon="1-3m", scale="vol", gated=True)  # fmt: skip
def ea5_pm_o63vs(p, c):
    return _s5(p, c, "pm", h=63, decay=False)


# =========================================================================== EA19
# EA19 ``streak_break``: the first miss after a long run of beats tells holders that the
# expectations machine has broken; investors who owned the stock for its reliability sell over
# weeks. The first beat after a run of misses marks a turn that sceptics take time to accept.
# Report: docs/alpha_research/reports/earnings/EA19.md.
#
# Built on EA1's release table (the same known session a, BEAT and SZ) and EA4's revenue
# surprise (the same (row, col, fy, fp) keys). ``K`` counts the consecutive earlier releases
# of the security with the same non-zero BEAT, ending at the previous release; a meet, a
# release without a consensus or an earlier release past the look-back ends the run. K reads at
# most 16 earlier releases (decision 12), whose price rows (row - 1) are at least ``LB12`` = 944
# sessions before the release (EA1's rule): with a hold of at most 63 sessions a score reads
# 62 + 944 + 1 = 1,007 sessions back; the SZ weight has EA1's chain (1,003).

_EV19: dict[tuple, pl.DataFrame] = {}
KMAX = 16  # most earlier releases K counts (decision 12)


def _run_len(b: np.ndarray, r: np.ndarray, c: np.ndarray, target: float) -> np.ndarray:
    """Per release (sorted by column, then row): the number of consecutive earlier releases
    of the same column, ending at the previous one, with ``b == target``; at most ``KMAX``,
    each with its price row (row - 1) at least ``r - LB12``."""
    m = len(b)
    k = np.zeros(m)
    alive = np.ones(m, dtype=bool)
    for i in range(1, KMAX + 1):
        idx = np.arange(m) - i
        ok = idx >= 0
        j = np.where(ok, idx, 0)
        alive &= ok & (c[j] == c) & (r[j] - 1 >= r - LB12) & (b[j] == target)
        k += alive
    return k


def releases_ea19(p) -> pl.DataFrame:
    """EA1's releases with EA19's fields, one row per release:

    - ``beat`` (EA1: sign of actual - consensus EPS, 0 within half a cent), ``sz``, ``sd8``;
    - ``kb`` / ``km``: K, the run of beats / misses ending at the previous release (at most 16
      earlier releases, look-back above);
    - ``rbeat``: the revenue beat (sign of EA4's ``rs``, 0 within 0.1%); ``krb`` / ``krm`` its
      runs;
    - ``brate``: (beats - misses) / n over the previous 8 releases with a BEAT (at least 4);
    - ``gr`` (EA4: year-on-year revenue growth); ``xgr`` = consensus revenue / year-ago revenue
      - 1, from EA4's fields as (1 + gr) / (1 + rs) - 1 (NaN where either is at its clip);
    - ``upd`` (diagnosis only, decision 2).
    """
    key = _panel_key(p)
    if key in _EV19:
        return _EV19[key]
    ev = releases(p).select("row", "col", "fy", "fp", "upd", "beat", "sz", "sd8", "sp")
    r4 = releases_ea4(p).select("row", "col", "fy", "fp", "rs", "gr")
    ev = ev.join(r4, on=["row", "col", "fy", "fp"], how="left").sort("col", "row", "fy", "fp")
    rr, cc = ev["row"].to_numpy(), ev["col"].to_numpy()
    b = ev["beat"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    rs = ev["rs"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    gr = ev["gr"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    rb = np.where(np.abs(rs) < 0.001, 0.0, np.sign(rs))
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = np.isfinite(rs) & np.isfinite(gr) & (np.abs(rs) < 0.5) & (gr > -0.9) & (gr < 3)
        xgr = np.where(ok, (1 + gr) / (1 + rs) - 1, np.nan)
    has = np.isfinite(b)
    brate = np.full(len(b), np.nan)
    if has.any():
        brate[has] = _nanstat(_prev_vals(b[has], rr[has], cc[has], 8, LB8), "mean", 4)
    out = ev.with_columns(
        pl.Series("kb", _run_len(b, rr, cc, 1.0)), pl.Series("km", _run_len(b, rr, cc, -1.0)),
        pl.Series("rbeat", rb), pl.Series("krb", _run_len(rb, rr, cc, 1.0)),
        pl.Series("krm", _run_len(rb, rr, cc, -1.0)), pl.Series("brate", brate),
        pl.Series("xgr", xgr),
    )  # fmt: skip
    # catalogue BRK with beat-run threshold kmin (miss-run threshold 3), and its pieces
    for kmin in (4, 6, 8):
        out = out.with_columns(
            pl.when((pl.col("beat") == -1) & (pl.col("kb") >= kmin))
            .then(-pl.min_horizontal("kb", pl.lit(8)) / 8)
            .when((pl.col("beat") == 1) & (pl.col("km") >= 3))
            .then(pl.min_horizontal("km", pl.lit(8)) / 8)
            .otherwise(None)
            .alias(f"brk{kmin}")
        )  # fmt: skip
    asz = pl.col("sz").abs().clip(upper_bound=3)
    out = out.with_columns(
        (pl.col("brk4") * asz).alias("brk4_sz"),
        (pl.col("brk6") * asz).alias("brk6_sz"),
        pl.when((pl.col("rbeat") == -1) & (pl.col("krb") >= 4))
        .then(-pl.min_horizontal("krb", pl.lit(8)) / 8)
        .when((pl.col("rbeat") == 1) & (pl.col("krm") >= 3))
        .then(pl.min_horizontal("krm", pl.lit(8)) / 8)
        .otherwise(None)
        .alias("rbrk4"),
        # the control: a same-sized miss / beat without a streak (the complement of brk4)
        pl.when(((pl.col("beat") == -1) & (pl.col("kb") < 4))
                | ((pl.col("beat") == 1) & (pl.col("km") < 3)))
        .then(pl.col("beat") * asz)
        .otherwise(None)
        .alias("nobrk_sz"),
        # the record reading: a miss weighted by the beat record, a beat by the miss record
        pl.when(pl.col("beat") == -1).then(-pl.col("brate").clip(lower_bound=0))
        .when(pl.col("beat") == 1).then((-pl.col("brate")).clip(lower_bound=0))
        .otherwise(None)
        .alias("rec"),
        # brk4 with 0 for the other releases with a BEAT (the comparison set of the gated forms)
        pl.when(pl.col("beat").is_not_null() & pl.col("beat").is_not_nan())
        .then(pl.col("brk4").fill_null(0))
        .otherwise(None)
        .alias("brk4_0"),
    )  # fmt: skip
    # NaN -> null (polars orders NaN above every number; see EA4)
    out = out.with_columns(pl.col(pl.Float64).fill_nan(None))
    _EV19[key] = out
    return out


def _lay19(p, field: str, where: pl.Expr | None = None) -> np.ndarray:
    """``_lay`` on the EA19 table (a field may be an expression's alias via ``where``)."""
    ev = releases_ea19(p)
    if where is not None:
        ev = ev.filter(where)
    ev = ev.sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = ev[field].cast(pl.Float64).fill_null(np.nan).to_numpy()
    r, c = ev["row"].to_numpy(), ev["col"].to_numpy()
    ok = np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def _ev19(p, c: Ctx, field: str, name: str = "", where: pl.Expr | None = None) -> np.ndarray:
    """A laid EA19 release field, cached as ``r2ea19_ev_<field>[__<name>]`` (the leak checks
    seed these keys)."""
    k = f"r2ea19_ev_{field}" + (f"__{name}" if name else "")
    return c.get(k, lambda: _lay19(p, field, where))


def _brk(p, c: Ctx, field: str = "brk4", h: int = 42, name: str = "",
         where: pl.Expr | None = None) -> np.ndarray:  # fmt: skip
    """``field`` held ``h`` sessions from each release's row; any release (EA1's ``rel``) ends
    the previous one. NaN where no release is live, and on every name on sessions with fewer
    than 30 live names."""
    return _carry(_ev19(p, c, field, name, where), _ev(p, c, "rel"), h, False, c.univ)


def _vs_mkt(x: np.ndarray, c: Ctx) -> np.ndarray:
    """Ungated form: on sessions with a live score, universe names without one get 0 (the
    catalogue's "no position" before neutralisation: the events are ranked against the rest
    of the universe); NaN on dead sessions."""
    live = np.isfinite(x).any(axis=1, keepdims=True)
    return np.where(np.isfinite(x), x, np.where(live & c.univ, 0, np.nan)).astype(np.float32)


_N19 = "r2_ea19_streak_break"
_DESC19 = (
    "EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the "
    "first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from "
    "the release's known session, against 0 for the rest of the universe"
)


@alpha(_N19, FAMILY, "EA19", _DESC19 + "; held 42 sessions (catalogue form)", horizon="1-3m")
def ea19_main(p, c):
    return _vs_mkt(_brk(p, c), c)


@alpha(f"{_N19}__hold21", FAMILY, "EA19", _DESC19 + "; held 21 sessions", horizon="1m")
def ea19_hold21(p, c):
    return _vs_mkt(_brk(p, c, h=21), c)


@alpha(f"{_N19}__hold63", FAMILY, "EA19", _DESC19 + "; held 63 sessions", horizon="1-3m")
def ea19_hold63(p, c):
    return _vs_mkt(_brk(p, c, h=63), c)


@alpha(f"{_N19}__k6", FAMILY, "EA19",
       _DESC19 + "; beat runs of K >= 6 only; held 42 sessions", horizon="1-3m")  # fmt: skip
def ea19_k6(p, c):
    return _vs_mkt(_brk(p, c, "brk6"), c)


@alpha(f"{_N19}__k8", FAMILY, "EA19",
       _DESC19 + "; beat runs of K >= 8 only; held 42 sessions", horizon="1-3m")  # fmt: skip
def ea19_k8(p, c):
    return _vs_mkt(_brk(p, c, "brk8"), c)


@alpha(f"{_N19}__sz", FAMILY, "EA19",
       _DESC19 + "; times min(|SZ|, 3) (EA1's scaled surprise); held 42 sessions",
       horizon="1-3m")  # fmt: skip
def ea19_sz(p, c):
    return _vs_mkt(_brk(p, c, "brk4_sz"), c)


@alpha(f"{_N19}__k6_sz", FAMILY, "EA19",
       _DESC19 + "; beat runs of K >= 6 only, times min(|SZ|, 3); held 42 sessions (the "
       "catalogue's expected best)", horizon="1-3m")  # fmt: skip
def ea19_k6_sz(p, c):
    return _vs_mkt(_brk(p, c, "brk6_sz"), c)


@alpha(f"{_N19}__rev", FAMILY, "EA19",
       "EA19 on revenue beats: the first revenue miss (actual below consensus revenue by "
       "0.1% or more) after K >= 4 revenue beats scores -min(K, 8)/8, the first revenue beat "
       "after K >= 3 misses +min(K, 8)/8; held 42 sessions, against 0 for the rest of the "
       "universe", horizon="1-3m")  # fmt: skip
def ea19_rev(p, c):
    return _vs_mkt(_brk(p, c, "rbrk4"), c)


@alpha(f"{_N19}__miss", FAMILY, "EA19",
       _DESC19 + "; the broken beat runs only (the miss side); held 42 sessions",
       horizon="1-3m")  # fmt: skip
def ea19_miss(p, c):
    return _vs_mkt(_brk(p, c, "brk4", name="miss", where=pl.col("beat") == -1), c)


@alpha(f"{_N19}__beat", FAMILY, "EA19",
       _DESC19 + "; the broken miss runs only (the beat side); held 42 sessions",
       horizon="1-3m")  # fmt: skip
def ea19_beat(p, c):
    return _vs_mkt(_brk(p, c, "brk4", name="beat", where=pl.col("beat") == 1), c)


# ---- EA19 controls and comparisons (planned with the first batch): the thesis says a broken
# streak drifts more than a same-sized miss (beat) without one


@alpha(f"{_N19}__ctrl_nostreak", FAMILY, "EA19",
       "EA19 control: a same-sized miss / beat without a streak (misses after fewer than 4 "
       "beats, beats after fewer than 3 misses), scored BEAT x min(|SZ|, 3); held 42 sessions, "
       "against 0 for the rest of the universe", horizon="1-3m")  # fmt: skip
def ea19_ctrl_nostreak(p, c):
    return _vs_mkt(_brk(p, c, "nobrk_sz"), c)


@alpha(f"{_N19}__miss_sz", FAMILY, "EA19",
       _DESC19 + "; the broken beat runs only, times min(|SZ|, 3); held 42 sessions (pairs "
       "with __ctrl_miss)", horizon="1-3m")  # fmt: skip
def ea19_miss_sz(p, c):
    return _vs_mkt(_brk(p, c, "brk4_sz", name="miss", where=pl.col("beat") == -1), c)


@alpha(f"{_N19}__ctrl_miss", FAMILY, "EA19",
       "EA19 control: misses after fewer than 4 beats (no beat streak), scored -min(|SZ|, 3); "
       "held 42 sessions, against 0 for the rest of the universe (pairs with __miss_sz)",
       horizon="1-3m")  # fmt: skip
def ea19_ctrl_miss(p, c):
    return _vs_mkt(_brk(p, c, "nobrk_sz", name="miss", where=pl.col("beat") == -1), c)


@alpha(f"{_N19}__rel", FAMILY, "EA19",
       _DESC19.replace("against 0 for the rest of the universe", "ranked among the names with "
       "a live release (0 for releases without a break)") + "; held 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea19_rel(p, c):
    return _brk(p, c, "brk4_0")


@alpha(f"{_N19}__inmiss", FAMILY, "EA19",
       "EA19 among misses only: a miss after K >= 4 beats scores -min(K, 8)/8, other misses "
       "0, ranked among the names with a live miss; held 42 sessions: does a broken streak "
       "drift more than a miss without one?", horizon="1-3m", gated=True)  # fmt: skip
def ea19_inmiss(p, c):
    return _brk(p, c, "brk4_0", name="miss", where=pl.col("beat") == -1)


def _szc(p, c: Ctx, h: int = 42) -> np.ndarray:
    """EA1's SZ clipped at +-3, held ``h`` sessions."""
    return np.clip(_carry(_ev(p, c, "sz"), _ev(p, c, "rel"), h, False, c.univ), -3, 3)


@alpha(f"{_N19}__inmiss_xsz", FAMILY, "EA19",
       "EA19 among misses only (see __inmiss), less its cross-sectional fit on the misses' "
       "SZ (clipped at +-3): the break beyond a same-sized miss; held 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea19_inmiss_xsz(p, c):
    s = _brk(p, c, "brk4_0", name="miss", where=pl.col("beat") == -1)
    return _resid_on(s, np.where(np.isfinite(s), _szc(p, c), np.nan), c.univ)


@alpha(f"{_N19}__xsz", FAMILY, "EA19",
       "EA19 among the names with a live release (see __rel), less its cross-sectional fit "
       "on SZ (clipped at +-3): the break beyond a same-sized surprise; held 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea19_xsz(p, c):
    s = _brk(p, c, "brk4_0")
    return _resid_on(s, np.where(np.isfinite(s), _szc(p, c), np.nan), c.univ)


@alpha(f"{_N19}__rec", FAMILY, "EA19",
       "EA19 as a record, not an unbroken run: a miss scores -max(B, 0), a beat "
       "+max(-B, 0), where B = (beats - misses) / n over the previous 8 releases (at least "
       "4); held 42 sessions, against 0 for the rest of the universe", horizon="1-3m")  # fmt: skip
def ea19_rec(p, c):
    return _vs_mkt(_brk(p, c, "rec"), c)


@alpha(f"{_N19}__vs", FAMILY, "EA19", _DESC19 + "; held 42 sessions; inverse-volatility "
       "sizing", horizon="1-3m", scale="vol")  # fmt: skip
def ea19_vs(p, c):
    return _vs_mkt(_brk(p, c), c)


@alpha(f"{_N19}__ed30", FAMILY, "EA19",
       "EA19 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): the "
       "catalogue form on records last edited within 30 days of the release", horizon="1-3m")  # fmt: skip
def ea19_ed30(p, c):
    return _vs_mkt(_brk(p, c, name="ed30", where=pl.col("upd") <= 30), c)


@alpha(f"{_N19}__edlate", FAMILY, "EA19",
       "EA19 DIAGNOSTIC (decision 2, not tradable): the catalogue form on records last edited "
       "more than two years after the release", horizon="1-3m")  # fmt: skip
def ea19_edlate(p, c):
    return _vs_mkt(_brk(p, c, name="edlate", where=pl.col("upd") > 730), c)


# ---- EA19 second round, after the event study (report section 3): the break is priced on the
# release day (the reaction of a miss after K >= 4 beats is 0.8 sd larger than that of a
# same-sized miss without a streak) and does not drift afterwards; misses after the longest
# runs (K >= 8) and beats after miss runs partly reverse over the next month. Fade the
# break for 21 or 42 sessions; and the record reading (beat rate, not an unbroken run), whose
# miss-side coefficient over a+1 ... a+21 has the thesis's sign.


@alpha(f"{_N19}__fade21", FAMILY, "EA19",
       "EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores "
       "+min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's "
       "known session; held 21 sessions, against 0 for the rest of the universe",
       horizon="1m")  # fmt: skip
def ea19_fade21(p, c):
    return _vs_mkt(-_brk(p, c, h=21), c)


@alpha(f"{_N19}__fade42", FAMILY, "EA19",
       "EA19 reversed (see __fade21); held 42 sessions, against 0 for the rest of the "
       "universe", horizon="1-3m")  # fmt: skip
def ea19_fade42(p, c):
    return _vs_mkt(-_brk(p, c), c)


@alpha(f"{_N19}__fade21_k8", FAMILY, "EA19",
       "EA19 reversed (see __fade21) on beat runs of K >= 8 only (where the event study's "
       "rebound is); held 21 sessions, against 0 for the rest of the universe",
       horizon="1m")  # fmt: skip
def ea19_fade21_k8(p, c):
    return _vs_mkt(-_brk(p, c, "brk8", h=21), c)


@alpha(f"{_N19}__fade21_rxn", FAMILY, "EA19",
       "EA19 reversal of the reaction: on a broken streak (as the catalogue form) the score is "
       "minus EA1's 15:30 announcement reaction (close of a-1 to 15:30 of a less the "
       "industry, over the 63-session volatility); held 21 sessions, against 0 for the rest "
       "of the universe", horizon="1m")  # fmt: skip
def ea19_fade21_rxn(p, c):
    brk = _ev19(p, c, "brk4")
    ev = np.where(np.isfinite(brk), -_reaction(p, c), np.nan).astype(np.float32)
    return _vs_mkt(_carry(ev, _ev(p, c, "rel"), 21, False, c.univ), c)


@alpha(f"{_N19}__rec21", FAMILY, "EA19",
       "EA19 as a record (see __rec): a miss scores -max(B, 0), a beat +max(-B, 0), B = "
       "(beats - misses) / n over the previous 8 releases; held 21 sessions, against 0 for "
       "the rest of the universe", horizon="1m")  # fmt: skip
def ea19_rec21(p, c):
    return _vs_mkt(_brk(p, c, "rec", h=21), c)


@alpha(f"{_N19}__rec_inmiss", FAMILY, "EA19",
       "EA19 record reading among misses only: a miss scores -B (B = (beats - misses) / n "
       "over the previous 8 releases, at least 4), ranked among the names with a live miss: "
       "does a habitual beater's miss drift more than another miss? Held 42 sessions",
       horizon="1-3m", gated=True)  # fmt: skip
def ea19_rec_inmiss(p, c):
    return -_brk(p, c, "brate", name="miss", where=pl.col("beat") == -1)


@alpha(f"{_N19}__rec_inmiss21", FAMILY, "EA19",
       "EA19 record reading among misses only (see __rec_inmiss); held 21 sessions",
       horizon="1m", gated=True)  # fmt: skip
def ea19_rec_inmiss21(p, c):
    return -_brk(p, c, "brate", name="miss", where=pl.col("beat") == -1, h=21)


# ---- EA19 third round: the reversed form held 21 sessions (__fade21) earns 0.59 at h0 with
# low P&L correlation to the controls. Its plateau (hold, threshold), sides, sizing and
# magnitude, and its control: fading a same-sized miss / beat without a streak.


def _fade(p, c: Ctx, field: str = "brk4", h: int = 21, name: str = "",
          where: pl.Expr | None = None) -> np.ndarray:  # fmt: skip
    return _vs_mkt(-_brk(p, c, field, h=h, name=name, where=where), c)


_DESC19F = (
    "EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores "
    "+min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known "
    "session, against 0 for the rest of the universe"
)


@alpha(f"{_N19}__fade10", FAMILY, "EA19", _DESC19F + "; held 10 sessions", horizon="2w")
def ea19_fade10(p, c):
    return _fade(p, c, h=10)


@alpha(f"{_N19}__fade15", FAMILY, "EA19", _DESC19F + "; held 15 sessions", horizon="3w")
def ea19_fade15(p, c):
    return _fade(p, c, h=15)


@alpha(f"{_N19}__fade21_k6", FAMILY, "EA19",
       _DESC19F + "; beat runs of K >= 6 only; held 21 sessions", horizon="1m")  # fmt: skip
def ea19_fade21_k6(p, c):
    return _fade(p, c, "brk6")


@alpha(f"{_N19}__fade21_vs", FAMILY, "EA19",
       _DESC19F + "; held 21 sessions; inverse-volatility sizing", horizon="1m",
       scale="vol")  # fmt: skip
def ea19_fade21_vs(p, c):
    return _fade(p, c)


@alpha(f"{_N19}__fade21_miss", FAMILY, "EA19",
       _DESC19F + "; the broken beat runs only (long side); held 21 sessions",
       horizon="1m")  # fmt: skip
def ea19_fade21_miss(p, c):
    return _fade(p, c, name="miss", where=pl.col("beat") == -1)


@alpha(f"{_N19}__fade21_beat", FAMILY, "EA19",
       _DESC19F + "; the broken miss runs only (short side); held 21 sessions",
       horizon="1m")  # fmt: skip
def ea19_fade21_beat(p, c):
    return _fade(p, c, name="beat", where=pl.col("beat") == 1)


@alpha(f"{_N19}__fade21_z", FAMILY, "EA19",
       _DESC19F + "; held 21 sessions; z-scored (the run length sizes the position)",
       horizon="1m", transform="z")  # fmt: skip
def ea19_fade21_z(p, c):
    return _fade(p, c)


@alpha(f"{_N19}__ctrl_fade21", FAMILY, "EA19",
       "EA19 control for __fade21: a same-sized miss / beat without a streak (misses after "
       "fewer than 4 beats, beats after fewer than 3 misses) scored -BEAT x min(|SZ|, 3); "
       "held 21 sessions, against 0 for the rest of the universe", horizon="1m")  # fmt: skip
def ea19_ctrl_fade21(p, c):
    return _fade(p, c, "nobrk_sz")


# ---- EA19 fourth round: __ctrl_fade21 (fading misses / beats without a streak) earns as much
# as __fade21, so the reversed break must be read against the same-sized miss: the miss-side
# control, and the break among misses beyond the size of the miss, both held 21 sessions.


@alpha(f"{_N19}__ctrl_fade21_miss", FAMILY, "EA19",
       "EA19 control for __fade21_miss: misses after fewer than 4 beats (no beat streak) "
       "scored +min(|SZ|, 3); held 21 sessions, against 0 for the rest of the universe",
       horizon="1m")  # fmt: skip
def ea19_ctrl_fade21_miss(p, c):
    return _fade(p, c, "nobrk_sz", name="miss", where=pl.col("beat") == -1)


@alpha(f"{_N19}__fade21_inmiss_xsz", FAMILY, "EA19",
       "EA19 reversed among misses only: a miss after K >= 4 beats scores +min(K, 8)/8, other "
       "misses 0, less the cross-sectional fit on the misses' SZ (clipped at +-3), ranked "
       "among the names with a live miss: the break beyond a same-sized miss; held 21 "
       "sessions", horizon="1m", gated=True)  # fmt: skip
def ea19_fade21_inmiss_xsz(p, c):
    s = -_brk(p, c, "brk4_0", name="miss", where=pl.col("beat") == -1, h=21)
    return _resid_on(s, np.where(np.isfinite(s), _szc(p, c, 21), np.nan), c.univ)


# ---- EA19 decision-2 diagnostics for the reversed form (the event study's rebound of broken
# beat runs is larger on records edited more than two years after the release)


@alpha(f"{_N19}__fade21_ed30", FAMILY, "EA19",
       "EA19 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): "
       "__fade21 on records last edited within 30 days of the release", horizon="1m")  # fmt: skip
def ea19_fade21_ed30(p, c):
    return _fade(p, c, name="ed30", where=pl.col("upd") <= 30)


@alpha(f"{_N19}__fade21_edlate", FAMILY, "EA19",
       "EA19 DIAGNOSTIC (decision 2, not tradable): __fade21 on records last edited more "
       "than two years after the release", horizon="1m")  # fmt: skip
def ea19_fade21_edlate(p, c):
    return _fade(p, c, name="edlate", where=pl.col("upd") > 730)


# =========================================================================== EA24
# EA24 ``surp_carry_next_window``: much of the drift after earnings is earned in the few days
# around the next release, when investors learn that last quarter's surprise persisted
# (Bernard & Thomas 1990). The latest release's surprise is held only in the expected window
# of the next one (catalogue S6's W(k)), so the position is on for a few days a quarter.
# Report: docs/alpha_research/reports/earnings/EA24.md.
#
# Timing: EA1's release table and known session a, with the same (row, col, fy, fp) keys (the
# Benzinga rows are re-read here and dated line for line as EA1, for the release date and the
# year-ago EPS). The expected session X of the next fiscal quarter q is the first session on or
# after (the release date of q one year earlier + 364 days), from a release known before the
# current one, so X is fixed at the current release's row a. Row t is in the window W(k) when
# X - k <= t <= X + 10 and no later release is known by 15:30 of t (a release at row t ends
# it): the position held at the close of the last window row earns the first reaction
# session, for releases before the open and after the close alike. An X fewer than XMIN24
# sessions after a is dropped (a mislabelled fiscal period). Close-based panels (liquidity)
# are delayed one session.
#
# Look-back (decision 12): a score reads its release at most AGE24 - 1 = 99 sessions back
# (catalogue S5's longest carry). Only releases with an own-history scale (at least 4 previous
# values whose price rows are at most LB8 = 690 sessions before a) are scored, so the longest
# chain is 99 + 690 = 789 sessions; X reads a release about 250 sessions before a. EA1's
# fallback scale (a further 251 sessions) is not used: with this carry it would reach 1,040.

AGE24 = 100  # catalogue S5: a release is carried at most 100 sessions
XMIN24 = 20  # an expected next release fewer sessions after a is dropped
_EV24: dict[tuple, pl.DataFrame] = {}
_NEXTQ = {"Q1": "Q2", "Q2": "Q3", "Q3": "Q4", "Q4": "Q1"}


def releases_ea24(p) -> pl.DataFrame:
    """EA1's releases with EA24's fields, one row per release:

    - ``x``: the expected row of the next fiscal quarter's release (catalogue S6's X): the
      first session on or after (the release date of that quarter a year earlier + 364
      days), where that release was known before this one and X is at least ``XMIN24``
      sessions after a; NaN otherwise;
    - ``nxt``: DIAGNOSTIC ONLY, reads the future: the row of the security's next release;
    - ``sz`` (EA1), ``uz`` (EA2), ``rz`` (EA4): on releases with their own-history scale
      only (NaN otherwise); ``beat``: EA1's beat sign on the releases with an own ``sz``;
    - ``srw``: GE = (actual - year-ago EPS, street basis) / close[a-1], clipped at +-0.2, over
      the std of the previous 8 GE (at least 4, EA1's look-back rule), floored at 0.001,
      clipped at +-6; own scale only;
    - ``bt``: (GE + 0.55 GE_1 + 0.2 GE_2 - 0.7 GE_3) over the same std, clipped at +-6, GE_k
      the k-th previous (all needed, the third within 220 sessions): Bernard & Thomas's
      autocorrelations of seasonal surprises (0.34, 0.19, 0.06, -0.24), scaled to the first;
    - ``q4``: the release is of fiscal Q4; ``sz_q4h``, ``uz_q4h``: sz, uz halved after Q4.
    """
    key = _panel_key(p)
    if key in _EV24:
        return _EV24[key]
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
            "actual_eps_raw", "previous_eps_raw",
        )
        .collect()
    )  # fmt: skip
    # the known session a: EA1's rule, line for line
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
        .otherwise(pl.coalesce("known8", "known_best"))
        .alias("a")
    ).drop_nulls("a")  # fmt: skip
    r = _rows(p, bz["a"].to_numpy())
    r0 = _rows(p, bz["date"].to_numpy())
    c = _cols(p, bz["security_id"].to_list())
    ok = (r >= 1) & (r < p.T) & (c >= 0) & (r >= r0) & (r - r0 <= 3)
    bz = bz.filter(pl.Series(ok)).with_columns(pl.Series("row", r[ok]), pl.Series("col", c[ok]))
    # EA1's keys (earliest a per security and fiscal quarter); ties broken by date and id
    bz = (
        bz.sort("row", "date", "benzinga_id")
        .unique(["col", "fy", "fp"], keep="first", maintain_order=True)
        .sort("col", "row", "fy", "fp")
    )
    rr, cc = bz["row"].to_numpy(), bz["col"].to_numpy()
    P = p.close[rr - 1, cc].astype(np.float64) if len(rr) else np.zeros(0)
    ae = bz["actual_eps_raw"].to_numpy().astype(np.float64)
    pe = bz["previous_eps_raw"].to_numpy().astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        ge = np.where(P > 0, np.clip((ae - pe) / P, -0.2, 0.2), np.nan)
    has = np.isfinite(ge)
    srw, bt = np.full(len(ge), np.nan), np.full(len(ge), np.nan)
    if has.any():
        g, r1, c1 = ge[has], rr[has], cc[has]
        sd = np.maximum(_prev_std(g, r1, c1, 8, LB8)[0], 0.001)
        pv = _prev_vals(g, r1, c1, 3, LB8)
        prow = _prev_vals(r1.astype(np.float64), r1, c1, 3, LB8)
        with np.errstate(invalid="ignore"):
            srw[has] = np.clip(g / sd, -6, 6)
            b = g + 0.55 * pv[:, 0] + 0.2 * pv[:, 1] - 0.7 * pv[:, 2]
            bt[has] = np.where(r1 - prow[:, 2] <= 220, np.clip(b / sd, -6, 6), np.nan)
    out = bz.select("row", "col", "fy", "fp", "date").with_columns(
        pl.Series("srw", srw), pl.Series("bt", bt), (pl.col("fp") == "Q4").alias("q4")
    )
    # the expected next release: the next fiscal quarter's release a year earlier + 364 days
    ago = out.select(
        "col", pl.col("fy").alias("fy0"), pl.col("fp").alias("fp0"),
        pl.col("row").alias("row0"), pl.col("date").alias("date0"),
    )  # fmt: skip
    out = out.with_columns(
        pl.col("fp").replace_strict(_NEXTQ).alias("fp0"),
        (pl.col("fy") - 1 + (pl.col("fp") == "Q4").cast(pl.Int16)).cast(pl.Int16).alias("fy0"),
    ).join(ago, on=["col", "fy0", "fp0"], how="left")
    d0 = out["date0"].to_numpy().astype("datetime64[D]")
    xr = ahead.rows(p, d0 + np.timedelta64(364, "D")).astype(np.float64)
    good = (out["row0"].fill_null(p.T).to_numpy() < out["row"].to_numpy()) & ~np.isnat(d0)
    xr = np.where(good & (xr - out["row"].to_numpy() >= XMIN24), xr, np.nan)
    out = out.with_columns(pl.Series("x", xr)).drop("fy0", "fp0", "row0", "date0", "date")
    out = out.sort("col", "row", "fy", "fp").with_columns(
        pl.col("row").shift(-1).over("col").cast(pl.Float64).alias("nxt")
    )
    keys = ["row", "col", "fy", "fp"]
    e1 = releases(p).select(
        *keys, pl.when(pl.col("sd8").is_finite()).then(pl.col("sz")).alias("sz"),
        pl.when(pl.col("sd8").is_finite()).then(pl.col("beat")).alias("beat"),
    )  # fmt: skip
    e2 = releases_ea2(p).select(*keys, pl.when(pl.col("own")).then(pl.col("uz")).alias("uz"))
    e4 = releases_ea4(p).select(*keys, pl.when(pl.col("rown")).then(pl.col("rz")).alias("rz"))
    out = out.join(e1, on=keys, how="left").join(e2, on=keys, how="left")
    out = out.join(e4, on=keys, how="left")
    out = out.with_columns(pl.col(pl.Float64).fill_nan(None))
    h = pl.when(pl.col("q4")).then(0.5).otherwise(1.0)
    out = out.with_columns((pl.col("sz") * h).alias("sz_q4h"), (pl.col("uz") * h).alias("uz_q4h"))
    _EV24[key] = out
    return out


def _lay24(p, field: str, where: pl.Expr | None = None) -> np.ndarray:
    """``_lay`` on the EA24 table."""
    ev = releases_ea24(p)
    if where is not None:
        ev = ev.filter(where)
    ev = ev.sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = ev[field].cast(pl.Float64).fill_null(np.nan).to_numpy()
    r, c = ev["row"].to_numpy(), ev["col"].to_numpy()
    ok = np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def _ev24(p, c: Ctx, field: str, name: str = "", where: pl.Expr | None = None) -> np.ndarray:
    """A laid EA24 release field (``where``: only those releases), cached in the context as
    ``r2ea24_ev_<field>[__<name>]`` (the leak checks seed these keys)."""
    k = f"r2ea24_ev_{field}" + (f"__{name}" if name else "")
    return c.get(k, lambda: _lay24(p, field, where))


def _win24(p, c: Ctx, field: str = "sz", k: int = 3, name: str = "",
           where: pl.Expr | None = None, actual: bool = False) -> np.ndarray:  # fmt: skip
    """EA24 score: the latest release's ``field`` on the rows of the window W(k) of the next
    release (X - k <= t <= X + 10, X fixed at the latest release, which must be at most
    ``AGE24`` - 1 sessions old); any release (EA1's ``rel``) ends the window. NaN elsewhere,
    and on every name on sessions with fewer than ``MIN_LIVE`` universe names in a window.
    ``actual`` (DIAGNOSTIC, reads the future): the window is the k sessions before the actual
    next release."""
    ev = _ev24(p, c, field, name, where)
    rel = _ev(p, c, "rel")
    xr = _ev24(p, c, "nxt" if actual else "x")
    T = ev.shape[0]
    rows = np.arange(T, dtype=np.float32)[:, None]
    anyrel = np.isfinite(rel) | np.isfinite(ev)
    last_rel = ops.ffill(np.where(anyrel, rows, np.float32(np.nan)))
    last_val = ops.ffill(np.where(np.isfinite(ev), rows, np.float32(np.nan)))
    val = ops.ffill(ev)
    # the latest release's X (a release without one: never in a window)
    x = ops.ffill(np.where(anyrel, np.where(np.isfinite(xr), xr, np.float32(-1e7)), np.nan))
    with np.errstate(invalid="ignore"):
        age = rows - last_val
        live = np.isfinite(last_val) & (last_val == last_rel) & (age <= AGE24 - 1)
        hi = x - 1 if actual else x + 10
        on = live & (rows >= x - k) & (rows <= hi)
    out = np.where(on, val, np.float32(np.nan)).astype(np.float32)
    out[(on & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


def _liq24(c: Ctx) -> np.ndarray:
    """Liquidity rank (63-session dollar volume) through t-1, in [-0.5, 0.5]."""
    return c.get("r2ea24_liq", lambda: ops.delay(c.liq_rank(63), 1))


_N24 = "r2_ea24_surp_carry_next_window"
_DESC24 = (
    "EA24: the latest release's surprise held only in the expected window of the next "
    "release, from X - k to X + 10 sessions until a release is known (X: the next fiscal "
    "quarter's release date a year earlier + 364 days); own-history scales only"
)


# ---- EA24 batch 1: the surprise measure (catalogue variants SZ / SRW / RZ / UZ), each under
# rank (ranked among the names in a window) and z (the graded surprise sizes the bet)


@alpha(_N24, FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), ranked", horizon="days",
       gated=True)  # fmt: skip
def ea24_main(p, c):
    return _win24(p, c)


@alpha(f"{_N24}__z", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), z-scored", horizon="days",
       transform="z", gated=True)  # fmt: skip
def ea24_z(p, c):
    return _win24(p, c)


@alpha(f"{_N24}__uz", FAMILY, "EA24", _DESC24 + "; EA2's UZ (surprise less the usual "
       "surprise) in W(3), ranked", horizon="days", gated=True)  # fmt: skip
def ea24_uz(p, c):
    return _win24(p, c, "uz")


@alpha(f"{_N24}__uz_z", FAMILY, "EA24", _DESC24 + "; EA2's UZ in W(3), z-scored",
       horizon="days", transform="z", gated=True)  # fmt: skip
def ea24_uz_z(p, c):
    return _win24(p, c, "uz")


@alpha(f"{_N24}__rz", FAMILY, "EA24", _DESC24 + "; EA4's revenue surprise RZ in W(3), ranked",
       horizon="days", gated=True)  # fmt: skip
def ea24_rz(p, c):
    return _win24(p, c, "rz")


@alpha(f"{_N24}__rz_z", FAMILY, "EA24", _DESC24 + "; EA4's RZ in W(3), z-scored",
       horizon="days", transform="z", gated=True)  # fmt: skip
def ea24_rz_z(p, c):
    return _win24(p, c, "rz")


@alpha(f"{_N24}__srw", FAMILY, "EA24", _DESC24 + "; the seasonal-random-walk surprise SRW "
       "(year-on-year street EPS change over the close before the release, over the std of "
       "the previous 8) in W(3), ranked", horizon="days", gated=True)  # fmt: skip
def ea24_srw(p, c):
    return _win24(p, c, "srw")


@alpha(f"{_N24}__srw_z", FAMILY, "EA24", _DESC24 + "; SRW in W(3), z-scored", horizon="days",
       transform="z", gated=True)  # fmt: skip
def ea24_srw_z(p, c):
    return _win24(p, c, "srw")


# ---- EA24 batch 2 (planned with the first): window width (catalogue W(1) / W(10)), the
# pre-release rows alone, grading (sign only, the fiscal-Q4 halving, inverse-volatility
# sizing), and Bernard & Thomas's lag pattern of seasonal surprises


def _win24x(p, c: Ctx, field: str, lo: int, hi: int, name: str = "",
            where: pl.Expr | None = None) -> np.ndarray:  # fmt: skip
    """As ``_win24`` with the window X + lo <= t <= X + hi (still ended by any release)."""
    ev = _ev24(p, c, field, name, where)
    rel = _ev(p, c, "rel")
    xr = _ev24(p, c, "x")
    rows = np.arange(ev.shape[0], dtype=np.float32)[:, None]
    anyrel = np.isfinite(rel) | np.isfinite(ev)
    last_rel = ops.ffill(np.where(anyrel, rows, np.float32(np.nan)))
    last_val = ops.ffill(np.where(np.isfinite(ev), rows, np.float32(np.nan)))
    val = ops.ffill(ev)
    x = ops.ffill(np.where(anyrel, np.where(np.isfinite(xr), xr, np.float32(-1e7)), np.nan))
    with np.errstate(invalid="ignore"):
        age = rows - last_val
        live = np.isfinite(last_val) & (last_val == last_rel) & (age <= AGE24 - 1)
        on = live & (rows >= x + lo) & (rows <= x + hi)
    out = np.where(on, val, np.float32(np.nan)).astype(np.float32)
    out[(on & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


@alpha(f"{_N24}__w1", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(1), ranked", horizon="days",
       gated=True)  # fmt: skip
def ea24_w1(p, c):
    return _win24(p, c, k=1)


@alpha(f"{_N24}__w10", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(10), ranked",
       horizon="days", gated=True)  # fmt: skip
def ea24_w10(p, c):
    return _win24(p, c, k=10)


@alpha(f"{_N24}__pre", FAMILY, "EA24",
       "EA24: the latest release's SZ (own scale) held from X - 10 to X - 2 only (X: the "
       "next fiscal quarter's release date a year earlier + 364 days), ended by any release: "
       "the run-up before the expected date, mostly without the reaction session; ranked",
       horizon="days", gated=True)  # fmt: skip
def ea24_pre(p, c):
    return _win24x(p, c, "sz", -10, -2)


@alpha(f"{_N24}__sign", FAMILY, "EA24", _DESC24 + "; the sign of the last surprise only "
       "(beat +1, miss -1, meet 0) in W(3)", horizon="days", gated=True)  # fmt: skip
def ea24_sign(p, c):
    return _win24(p, c, "beat")


@alpha(f"{_N24}__q4half_z", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), halved when the "
       "last release was of fiscal Q4 (catalogue variant), z-scored", horizon="days",
       transform="z", gated=True)  # fmt: skip
def ea24_q4half_z(p, c):
    return _win24(p, c, "sz_q4h")


@alpha(f"{_N24}__vs", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), ranked, inverse-"
       "volatility sized", horizon="days", scale="vol", gated=True)  # fmt: skip
def ea24_vs(p, c):
    return _win24(p, c)


@alpha(f"{_N24}__bt_z", FAMILY, "EA24", _DESC24 + "; Bernard & Thomas's lag pattern of the "
       "seasonal surprise (GE + 0.55 GE_1 + 0.2 GE_2 - 0.7 GE_3 over the GE std) in W(3), "
       "z-scored", horizon="days", transform="z", gated=True)  # fmt: skip
def ea24_bt_z(p, c):
    return _win24(p, c, "bt")


# ---- EA24 batch 3 (planned with the first): the catalogue's size prediction and Milian's
# (2015) doubt, by liquidity at t-1 (63-session dollar volume rank); and two DIAGNOSTICS on
# the actual next release date (they read the future: not tradable, never a main)


@alpha(f"{_N24}__small", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), less liquid half of "
       "the universe (63-session dollar volume rank through t-1)", horizon="days",
       gated=True)  # fmt: skip
def ea24_small(p, c):
    return ops.gate(_win24(p, c), _liq24(c) < 0)


@alpha(f"{_N24}__large", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), more liquid half of "
       "the universe (63-session dollar volume rank through t-1)", horizon="days",
       gated=True)  # fmt: skip
def ea24_large(p, c):
    return ops.gate(_win24(p, c), _liq24(c) >= 0)


@alpha(f"{_N24}__liqtop", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), most liquid fifth "
       "of the universe (63-session dollar volume rank through t-1): Milian's doubt",
       horizon="days", gated=True)  # fmt: skip
def ea24_liqtop(p, c):
    return ops.gate(_win24(p, c), _liq24(c) >= 0.3)


@alpha(f"{_N24}__act", FAMILY, "EA24",
       "EA24 DIAGNOSTIC (reads the future, not tradable): EA1's SZ held in the 3 sessions "
       "before the ACTUAL next release (the window W(3) with the true date in place of X)",
       horizon="days", gated=True)  # fmt: skip
def ea24_act(p, c):
    return _win24(p, c, k=3, actual=True)


@alpha(f"{_N24}__act_rx", FAMILY, "EA24",
       "EA24 DIAGNOSTIC (reads the future, not tradable): EA1's SZ held only in the session "
       "before the ACTUAL next release, so the position earns its first reaction only",
       horizon="days", gated=True)  # fmt: skip
def ea24_act_rx(p, c):
    return _win24(p, c, k=1, actual=True)


# ---- EA24 batch 4, after batches 1-3 and the event study (report section 3): the next
# reaction reverses the last surprise (the actual-date diagnostics lose; most in the liquid
# half, Milian 2015), while the rows before the expected date follow it (``__pre``), most in
# the smaller half. The pre-release run-up on a plateau of its start and end, by liquidity
# half and z-scored; the reaction rows by half; and Bernard & Thomas's own measure (the SEC
# seasonal surprise ``eps_sue``, point-in-time from the fundamentals frame) in the same rows.


def _sue_win(p, c: Ctx, lo: int, hi: int) -> np.ndarray:
    """The SEC seasonal surprise ``eps_sue`` known at t, on the rows of the window X + lo <= t
    <= X + hi of every release with an expected date (any scale); NaN elsewhere and on
    sessions with fewer than ``MIN_LIVE`` scored universe names."""
    on = np.isfinite(_win24x(p, c, "x", lo, hi))
    out = np.where(on, c.fund("eps_sue"), np.nan).astype(np.float32)
    out[(np.isfinite(out) & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


_DPRE = ("EA24: the latest release's SZ (own scale) held from X - {a} to X - {b} only (X: the "
         "next fiscal quarter's release date a year earlier + 364 days), ended by any release; "
         "the run-up before the expected date")  # fmt: skip


@alpha(f"{_N24}__pre_small", FAMILY, "EA24", _DPRE.format(a=10, b=2) + "; less liquid half "
       "(63-session dollar volume rank through t-1)", horizon="days", gated=True)  # fmt: skip
def ea24_pre_small(p, c):
    return ops.gate(_win24x(p, c, "sz", -10, -2), _liq24(c) < 0)


@alpha(f"{_N24}__pre_large", FAMILY, "EA24", _DPRE.format(a=10, b=2) + "; more liquid half "
       "(63-session dollar volume rank through t-1)", horizon="days", gated=True)  # fmt: skip
def ea24_pre_large(p, c):
    return ops.gate(_win24x(p, c, "sz", -10, -2), _liq24(c) >= 0)


@alpha(f"{_N24}__pre_z", FAMILY, "EA24", _DPRE.format(a=10, b=2) + "; z-scored",
       horizon="days", transform="z", gated=True)  # fmt: skip
def ea24_pre_z(p, c):
    return _win24x(p, c, "sz", -10, -2)


@alpha(f"{_N24}__pre5", FAMILY, "EA24", _DPRE.format(a=5, b=2) + "; ranked", horizon="days",
       gated=True)  # fmt: skip
def ea24_pre5(p, c):
    return _win24x(p, c, "sz", -5, -2)


@alpha(f"{_N24}__pre20", FAMILY, "EA24", _DPRE.format(a=20, b=2) + "; ranked",
       horizon="days", gated=True)  # fmt: skip
def ea24_pre20(p, c):
    return _win24x(p, c, "sz", -20, -2)


@alpha(f"{_N24}__pre_x4", FAMILY, "EA24", _DPRE.format(a=12, b=4) + " (fewer early reactions "
       "inside the window); ranked", horizon="days", gated=True)  # fmt: skip
def ea24_pre_x4(p, c):
    return _win24x(p, c, "sz", -12, -4)


@alpha(f"{_N24}__small_w1", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(1) (mostly the "
       "reaction rows), less liquid half (63-session dollar volume rank through t-1)",
       horizon="days", gated=True)  # fmt: skip
def ea24_small_w1(p, c):
    return ops.gate(_win24(p, c, k=1), _liq24(c) < 0)


@alpha(f"{_N24}__fade_w1_large", FAMILY, "EA24", _DESC24 + "; minus EA1's SZ in W(1) (mostly "
       "the reaction rows), more liquid half (63-session dollar volume rank through t-1): the "
       "next reaction reverses the last surprise (Milian 2015)", horizon="days",
       gated=True)  # fmt: skip
def ea24_fade_w1_large(p, c):
    return ops.gate(-_win24(p, c, k=1), _liq24(c) >= 0)


@alpha(f"{_N24}__sue", FAMILY, "EA24", "EA24 with Bernard & Thomas's measure: the SEC "
       "seasonal surprise eps_sue known at t, held in W(3) of the next release (X: the next "
       "fiscal quarter's release date a year earlier + 364 days)", horizon="days",
       gated=True)  # fmt: skip
def ea24_sue(p, c):
    return _sue_win(p, c, -3, 10)


@alpha(f"{_N24}__pre_sue", FAMILY, "EA24", "EA24 with Bernard & Thomas's measure: the SEC "
       "seasonal surprise eps_sue known at t, held from X - 10 to X - 2 only (X as in W(3)), "
       "ended by any release", horizon="days", gated=True)  # fmt: skip
def ea24_pre_sue(p, c):
    return _sue_win(p, c, -10, -2)


# ---- EA24 batch 5: robustness of the two readings batch 4 found. The reversal at the next
# reaction in the liquid half (``__fade_w1_large``): the most liquid fifth, z-scored, and EA2's
# UZ (the event study's strongest reversal); the run-up in the smaller half: without early
# reactions, and z-scored.


@alpha(f"{_N24}__fade_w1_liqtop", FAMILY, "EA24", _DESC24 + "; minus EA1's SZ in W(1), most "
       "liquid fifth (63-session dollar volume rank through t-1)", horizon="days",
       gated=True)  # fmt: skip
def ea24_fade_w1_liqtop(p, c):
    return ops.gate(-_win24(p, c, k=1), _liq24(c) >= 0.3)


@alpha(f"{_N24}__fade_w1_large_z", FAMILY, "EA24", _DESC24 + "; minus EA1's SZ in W(1), more "
       "liquid half (63-session dollar volume rank through t-1), z-scored", horizon="days",
       transform="z", gated=True)  # fmt: skip
def ea24_fade_w1_large_z(p, c):
    return ops.gate(-_win24(p, c, k=1), _liq24(c) >= 0)


@alpha(f"{_N24}__fade_uz_w1_large", FAMILY, "EA24", _DESC24 + "; minus EA2's UZ (surprise "
       "less the usual surprise) in W(1), more liquid half (63-session dollar volume rank "
       "through t-1)", horizon="days", gated=True)  # fmt: skip
def ea24_fade_uz_w1_large(p, c):
    return ops.gate(-_win24(p, c, "uz", k=1), _liq24(c) >= 0)


@alpha(f"{_N24}__pre_x4_small", FAMILY, "EA24", _DPRE.format(a=12, b=4) + "; less liquid "
       "half (63-session dollar volume rank through t-1)", horizon="days",
       gated=True)  # fmt: skip
def ea24_pre_x4_small(p, c):
    return ops.gate(_win24x(p, c, "sz", -12, -4), _liq24(c) < 0)


@alpha(f"{_N24}__small_z", FAMILY, "EA24", _DESC24 + "; EA1's SZ in W(3), less liquid half "
       "(63-session dollar volume rank through t-1), z-scored", horizon="days",
       transform="z", gated=True)  # fmt: skip
def ea24_small_z(p, c):
    return ops.gate(_win24(p, c), _liq24(c) < 0)


# =========================================================================== EA71
# EA71 ``runup_reversal_into_release``: market makers do not want to carry inventory into a
# release, so price pressure in the last days before a regular release date is larger than
# usual and reverses at or just after it (So & Wang 2014). The recent industry-relative move
# is faded only in the expected window W(2) of the next release of a regular reporter,
# weighted by how large the name's earnings-day moves are relative to ordinary days (JR).
# Report: docs/alpha_research/reports/earnings/EA71.md.
#
# Timing: the window is EA24's, from predicted dates only (X: the first session on or after
# the release date of the same fiscal quarter a year earlier + 364 days, fixed at the latest
# release a; rows X - k <= t <= X + 10 while no later release is known by 15:30 of t, so the
# position held at the close of the last window row earns the first reaction). ar[t] = ret[t]
# less the equal-weighted mean ret[t] of the universe names (one line per company) in the
# same 2-digit SIC (at least 8, else all of them). RV_k[t] = -(ar[t-k] + ... + ar[t-1]) /
# sigma63[t], sigma63[t] the std of ar over t-63 .. t-1: close to close through the close of
# t-1, traded at the close of t. The ``1530`` variants end the move at 15:30 of t instead:
# ar[t-k+1] + ... + ar[t-1] plus the industry-relative close(t-1) -> 15:30(t) return (the
# snapshot, same industry rule), still traded at the close of t.
# REG (regular reporter): the std of the release's known row minus the X the previous
# release expected for it (sessions), over the latest release and the 7 before it (at least
# 4, release rows at most REGLB71 sessions before a; errors beyond +-40 sessions clipped);
# regular when <= REGMAX71 = 3 sessions (the catalogue's 4 calendar days). JR = ANNVOL /
# sigma63[t], ANNVOL the mean |ar[a]| over the latest release and the 7 before it (at least 4,
# price rows within LB8 sessions), laid at a + 1 (it contains the close of a).
#
# Look-back (decision 12): the window reads its release at most AGE24 - 1 = 99 sessions back;
# REG reads releases at most REGLB71 = 560 sessions before it, each of whose X read the
# release of the same quarter a year before the next (about 190 sessions earlier still):
# 99 + 560 + 260 < 1,008. ANNVOL reads releases within LB8 = 690 sessions (99 + 690 = 789);
# sigma63 and RV read 64 rows.

REGMAX71 = 3  # sessions: a regular reporter's REG (catalogue: 4 calendar days)
REGLB71 = 560  # REG: previous releases at most this many sessions before a
_EV71: dict[tuple, pl.DataFrame] = {}


def _indrel71(c: Ctx, x: np.ndarray) -> np.ndarray:
    """x less the equal-weighted mean of x over the universe names in the same 2-digit SIC
    (at least 8 that session; else over all universe names); float32."""
    out = np.full(x.shape, np.nan, dtype=np.float32)
    sic, uni = c.sic, c.univ
    for t in range(x.shape[0]):
        xt = x[t].astype(np.float64)
        ok = uni[t] & np.isfinite(xt) & (sic[t] >= 0)
        if not ok.any():
            continue
        g = sic[t, ok].astype(np.int64)
        s = np.bincount(g, weights=xt[ok], minlength=100)
        n = np.bincount(g, minlength=100)
        mk = xt[ok].mean()
        gm = np.where(n >= 8, s / np.maximum(n, 1), mk)
        gi = sic[t].astype(np.int64)
        out[t] = xt - np.where(gi >= 0, gm[np.clip(gi, 0, None)], mk)
    return out


def _ar71(c: Ctx) -> np.ndarray:
    """Catalogue S3's ar[t] (close to close of t)."""
    return c.get("r2ea71_ar", lambda: _indrel71(c, c.p.ret))


def _ar1530_71(c: Ctx) -> np.ndarray:
    """ar of the close(t-1) -> 15:30(t) return (``r_1530``), same industry rule."""
    return c.get("r2ea71_ar1530", lambda: _indrel71(c, c.r_1530))


def _sig71(c: Ctx) -> np.ndarray:
    """sigma63[t]: std of ar over t-63 .. t-1."""
    return c.get("r2ea71_sig", lambda: ops.delay(ops.ts_std(_ar71(c), 63), 1))


def releases_ea71(p, c: Ctx) -> pl.DataFrame:
    """EA24's releases (EA1's keys and X) with EA71's fields, one row per release:

    - ``err``: the known row minus the X the previous release (the fiscal quarter before)
      expected for it, clipped at +-40 sessions; NaN without one;
    - ``reg``: the std (ddof 1) of ``err`` over this release and the 7 before it whose rows
      are at most ``REGLB71`` sessions before a (at least 4);
    - ``annvol``: the mean |ar[a]| over this release and the 7 before it (price rows within
      ``LB8``; at least 4): usable from a + 1.
    """
    key = _panel_key(p)
    if key in _EV71:
        return _EV71[key]
    ev = releases_ea24(p).select("row", "col", "fy", "fp", "x").sort("col", "row", "fy", "fp")
    r, cc = ev["row"].to_numpy(), ev["col"].to_numpy()
    x = ev["x"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    fp = np.array(ev["fp"].to_list(), dtype=object)
    m = len(r)
    err = np.full(m, np.nan)
    if m > 1:
        same = cc[1:] == cc[:-1]
        nq = [_NEXTQ.get(a) == b for a, b in zip(fp[:-1], fp[1:], strict=True)]
        nextq = np.array(nq, dtype=bool)
        e = r[1:].astype(np.float64) - x[:-1]
        err[1:] = np.where(same & nextq & np.isfinite(x[:-1]), np.clip(e, -40, 40), np.nan)
    vals = np.column_stack([err, _prev_vals(err, r, cc, 7, REGLB71)])
    cnt = np.isfinite(vals).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        reg = np.where(cnt >= 4, np.nanstd(vals, axis=1, ddof=1), np.nan)
    ar = _ar71(c)
    ear = np.abs(ar[r, cc].astype(np.float64)) if m else np.zeros(0)
    annvol = _nanstat(np.column_stack([ear, _prev_vals(ear, r, cc, 7, LB8)]), "mean", 4)
    out = ev.select("row", "col", "fy", "fp").with_columns(
        pl.Series("err", err), pl.Series("reg", reg), pl.Series("annvol", annvol)
    )
    _EV71[key] = out
    return out


def _lay71(p, c: Ctx, field: str, shift: int, fill: float) -> np.ndarray:
    """(T, N) float32 NaN with each release's ``field`` at (row + shift, col), ``fill`` where
    the release has none (so that the latest release always wins a forward fill)."""
    ev = releases_ea71(p, c).sort("row", "fy", "fp")
    out = np.full((p.T, p.N), np.nan, dtype=np.float32)
    v = ev[field].cast(pl.Float64).fill_null(np.nan).to_numpy()
    v = np.where(np.isfinite(v), v, fill)
    r, cc = ev["row"].to_numpy() + shift, ev["col"].to_numpy()
    ok = r < p.T
    out[r[ok], cc[ok]] = v[ok]
    return out


def _reg71(p, c: Ctx) -> np.ndarray:
    """REG of the latest release known at t (1e3 where it has none)."""
    return c.get("r2ea71_reg", lambda: ops.ffill(c.get(
        "r2ea71_ev_reg", lambda: _lay71(p, c, "reg", 0, 1e3))))  # fmt: skip


def _jr71(p, c: Ctx) -> np.ndarray:
    """JR[t] = ANNVOL of the latest release (known from a + 1) / sigma63[t]; NaN without."""

    def f():
        av = ops.ffill(c.get("r2ea71_ev_annvol", lambda: _lay71(p, c, "annvol", 1, -1.0)))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(av >= 0, av / _sig71(c), np.nan).astype(np.float32)

    return c.get("r2ea71_jr", f)


def _move71(c: Ctx, k: int, at1530: bool = False) -> np.ndarray:
    """The industry-relative move over the k sessions to the close of t-1 (``at1530``: the k
    sessions to 15:30 of t: k-1 full days and the partial day t)."""

    def f():
        ar = _ar71(c)
        if at1530:  # the partial day t and the k - 1 full days before it
            m = _ar1530_71(c).astype(np.float32)
            for j in range(1, k):
                m = m + ops.delay(ar, j)
        else:  # the k full days t-k .. t-1
            m = ops.delay(ar, 1)
            for j in range(2, k + 1):
                m = m + ops.delay(ar, j)
        return m.astype(np.float32)

    return c.get(f"r2ea71_mv{k}" + ("_1530" if at1530 else ""), f)


def _rv71(c: Ctx, k: int = 3, at1530: bool = False) -> np.ndarray:
    """RV_k = -move / sigma63[t]."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return (-_move71(c, k, at1530) / _sig71(c)).astype(np.float32)


def _w71(p, c: Ctx, k: int = 2) -> np.ndarray:
    """Rows of W(k) of the latest release (EA24's window, predicted dates only)."""
    return np.isfinite(_win24x(p, c, "x", -k, 10))


def _ea71(p, c: Ctx, k: int = 3, w: int = 2, reg: bool = True, jr: bool = True,
          at1530: bool = False, rv: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """EA71 score: RV_k (or ``rv``) on the rows of W(w) (regular reporters only when ``reg``),
    times 0.5 + the percentile rank of JR among the scored members when ``jr`` (names without
    JR are dropped); NaN elsewhere and on sessions with fewer than ``MIN_LIVE`` names."""
    on = _w71(p, c, w)
    if reg:
        on &= _reg71(p, c) <= REGMAX71
    s = np.where(on, _rv71(c, k, at1530) if rv is None else rv, np.float32(np.nan))
    if jr:
        j = np.where(np.isfinite(s), _jr71(p, c), np.float32(np.nan))
        s = s * (np.float32(1.0) + ops.cs_rank(j, c.univ))  # 0.5 + pct, pct = rank + 0.5
    s = s.astype(np.float32)
    s[(np.isfinite(s) & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return s


_N71 = "r2_ea71_runup_reversal_into_release"
_DESC71 = (
    "EA71: minus the industry-relative move over the last k sessions over its 63-session "
    "std, only in the expected window W(w) of the next release (X - w .. X + 10 until a "
    "release is known; X: the next fiscal quarter's release date a year earlier + 364 days)"
)


# ---- EA71 batch 1: the catalogue form (k = 3, W(2), regular reporters, JR weight) and its
# catalogue variants (look-back 1 / 5, all reporters, no JR weight, W(1)), z against rank,
# and the size halves (catalogue: stronger in the smaller half)


@alpha(_N71, FAMILY, "EA71", _DESC71 + "; k = 3, W(2), regular reporters, weighted by 0.5 + "
       "the percentile rank of JR (earnings-day moves over ordinary days); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_main(p, c):
    return _ea71(p, c)


@alpha(f"{_N71}__z", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), regular reporters, JR "
       "weight; z-scored", horizon="days", transform="z", gated=True)  # fmt: skip
def ea71_z(p, c):
    return _ea71(p, c)


@alpha(f"{_N71}__lb1", FAMILY, "EA71", _DESC71 + "; k = 1, W(2), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1(p, c):
    return _ea71(p, c, k=1)


@alpha(f"{_N71}__lb5", FAMILY, "EA71", _DESC71 + "; k = 5, W(2), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb5(p, c):
    return _ea71(p, c, k=5)


@alpha(f"{_N71}__allrep", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), all reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_allrep(p, c):
    return _ea71(p, c, reg=False)


@alpha(f"{_N71}__nojr", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), regular reporters, no JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_nojr(p, c):
    return _ea71(p, c, jr=False)


@alpha(f"{_N71}__w1", FAMILY, "EA71", _DESC71 + "; k = 3, W(1), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_w1(p, c):
    return _ea71(p, c, w=1)


@alpha(f"{_N71}__small", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), regular reporters, JR "
       "weight, less liquid half (63-session dollar volume rank through t-1); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_small(p, c):
    return ops.gate(_ea71(p, c), _liq24(c) < 0)


@alpha(f"{_N71}__large", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), regular reporters, JR "
       "weight, more liquid half (63-session dollar volume rank through t-1); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_large(p, c):
    return ops.gate(_ea71(p, c), _liq24(c) >= 0)


# ---- EA71 batch 2 (planned with the first): the 15:30 timing (the move to 15:30 of t, as the
# px_short reversals that worked best), the plain reversal in the window (all reporters, no
# JR weight), a wider window W(5), the run-up accumulated since X - 5, the run-up on heavy
# volume (inventory pressure needs volume), and the off-event control (the same RV on rows
# outside every window, for the per-unit comparison)


def _runup71(p, c: Ctx, lo: int = 5) -> np.ndarray:
    """-(ar[X - lo] + ... + ar[t-1]) / sigma63[t] on rows t >= X - lo + 1 of the latest
    release's window (X fixed at its release), else NaN."""
    ar = _ar71(c)
    rows = np.arange(ar.shape[0], dtype=np.float32)[:, None]
    xr = _ev24(p, c, "x")
    rel = _ev(p, c, "rel")
    anyrel = np.isfinite(rel) | np.isfinite(xr)
    x = ops.ffill(np.where(anyrel, np.where(np.isfinite(xr), xr, np.float32(-1e7)), np.nan))
    cs = np.cumsum(np.nan_to_num(ar, nan=0.0), axis=0, dtype=np.float64)  # cs[t] = sum to t
    T, N = ar.shape
    with np.errstate(invalid="ignore"):
        start = x - lo  # first summed row
        ok = np.isfinite(x) & (rows - 1 >= start) & (start >= 1)
    s0 = np.where(ok, start - 1, 0).astype(np.int64)
    t1 = np.clip(np.arange(T) - 1, 0, None)[:, None]
    cols = np.arange(N)[None, :]
    m = cs[t1, cols] - cs[s0, cols]
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(ok, -m / _sig71(c), np.nan)
    return out.astype(np.float32)


def _abvol71(c: Ctx) -> np.ndarray:
    """log(mean dollar volume over t-3 .. t-1 / mean over t-63 .. t-4)."""

    def f():
        dv = c.p.dv.astype(np.float64)
        a = ops.delay(ops.ts_mean(dv, 3, 3), 1)
        b = ops.delay(ops.ts_mean(dv, 60, 40), 4)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.log(a / b).astype(np.float32)

    return c.get("r2ea71_abvol", f)


@alpha(f"{_N71}__1530", FAMILY, "EA71", _DESC71 + "; k = 3 ending at 15:30 of t (the partial "
       "day t and t-2, t-1), W(2), regular reporters, JR weight; ranked", horizon="days",
       gated=True)  # fmt: skip
def ea71_1530(p, c):
    return _ea71(p, c, at1530=True)


@alpha(f"{_N71}__lb1_1530", FAMILY, "EA71", _DESC71 + "; k = 1 ending at 15:30 of t (the "
       "partial day t only), W(2), regular reporters, JR weight; ranked", horizon="days",
       gated=True)  # fmt: skip
def ea71_lb1_1530(p, c):
    return _ea71(p, c, k=1, at1530=True)


@alpha(f"{_N71}__plain", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), all reporters, no JR "
       "weight (the plain reversal inside the window); ranked", horizon="days",
       gated=True)  # fmt: skip
def ea71_plain(p, c):
    return _ea71(p, c, reg=False, jr=False)


@alpha(f"{_N71}__w5", FAMILY, "EA71", _DESC71 + "; k = 3, W(5), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_w5(p, c):
    return _ea71(p, c, w=5)


@alpha(f"{_N71}__cum", FAMILY, "EA71", "EA71: minus the industry-relative run-up from X - 5 "
       "to the close of t-1 over its 63-session std, in W(2) (X: the next fiscal quarter's "
       "release date a year earlier + 364 days), regular reporters, JR weight; ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_cum(p, c):
    return _ea71(p, c, rv=_runup71(p, c, 5))


@alpha(f"{_N71}__hiav", FAMILY, "EA71", _DESC71 + "; k = 3, W(2), regular reporters, JR "
       "weight, only where the dollar volume of t-3 .. t-1 is above its 60-session mean "
       "before; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_hiav(p, c):
    return ops.gate(_ea71(p, c), _abvol71(c) > 0)


@alpha(f"{_N71}__off_ctrl", FAMILY, "EA71", "EA71 CONTROL: minus the industry-relative move "
       "over t-3 .. t-1 over its 63-session std, on every name outside the expected windows "
       "W(2) of the next release and with no release known in t-4 .. t (plain off-event "
       "reversal at the same scaling); ranked", horizon="days")  # fmt: skip
def ea71_off_ctrl(p, c):
    rel = np.isfinite(_ev(p, c, "rel"))
    recent = rel.copy()
    for j in range(1, 5):
        recent |= ops.delay(rel.astype(np.float32), j) > 0
    off = ~_w71(p, c, 2) & ~recent
    return np.where(off, _rv71(c, 3), np.float32(np.nan)).astype(np.float32)


# ---- EA71 batch 3, after batches 1-2 and the diagnostics (report section 3): the close-to-close
# move to t-1 reverses no more inside W(2) than outside it (per unit 0.1x), but the partial
# day t (close of t-1 to 15:30 of t) reverses about 7x as much per unit inside the window. The
# partial-day form (``__lb1_1530``) on a plateau of the window, the reporters kept, the JR
# weight, the look-back (k = 2), z, the size halves, and its off-event control; and the
# close-to-close form in W(3) (the event study's reversal falls on X - 2) and W(10).


def _off71(p, c: Ctx, rv: np.ndarray) -> np.ndarray:
    """``rv`` on every name outside the windows W(2) with no release known in t-4 .. t."""
    rel = np.isfinite(_ev(p, c, "rel"))
    recent = rel.copy()
    for j in range(1, 5):
        recent |= ops.delay(rel.astype(np.float32), j) > 0
    off = ~_w71(p, c, 2) & ~recent
    return np.where(off, rv, np.float32(np.nan)).astype(np.float32)


_D1530 = (
    "EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its "
    "63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 "
    "until a release is known; X: the next fiscal quarter's release date a year earlier + "
    "364 days)"
)


@alpha(f"{_N71}__lb1_1530_all", FAMILY, "EA71", _D1530 + "; W(2), all reporters, JR weight; "
       "ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_all(p, c):
    return _ea71(p, c, k=1, at1530=True, reg=False)


@alpha(f"{_N71}__lb1_1530_nojr", FAMILY, "EA71", _D1530 + "; W(2), regular reporters, no JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_nojr(p, c):
    return _ea71(p, c, k=1, at1530=True, jr=False)


@alpha(f"{_N71}__lb1_1530_plain", FAMILY, "EA71", _D1530 + "; W(2), all reporters, no JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_plain(p, c):
    return _ea71(p, c, k=1, at1530=True, reg=False, jr=False)


@alpha(f"{_N71}__lb1_1530_w1", FAMILY, "EA71", _D1530 + "; W(1), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_w1(p, c):
    return _ea71(p, c, k=1, at1530=True, w=1)


@alpha(f"{_N71}__lb1_1530_w5", FAMILY, "EA71", _D1530 + "; W(5), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_w5(p, c):
    return _ea71(p, c, k=1, at1530=True, w=5)


@alpha(f"{_N71}__lb1_1530_z", FAMILY, "EA71", _D1530 + "; W(2), regular reporters, JR "
       "weight; z-scored", horizon="days", transform="z", gated=True)  # fmt: skip
def ea71_lb1_1530_z(p, c):
    return _ea71(p, c, k=1, at1530=True)


@alpha(f"{_N71}__lb2_1530", FAMILY, "EA71", _DESC71 + "; k = 2 ending at 15:30 of t (the "
       "partial day t and t-1), W(2), regular reporters, JR weight; ranked", horizon="days",
       gated=True)  # fmt: skip
def ea71_lb2_1530(p, c):
    return _ea71(p, c, k=2, at1530=True)


@alpha(f"{_N71}__lb1_1530_small", FAMILY, "EA71", _D1530 + "; W(2), regular reporters, JR "
       "weight, less liquid half (63-session dollar volume rank through t-1); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_small(p, c):
    return ops.gate(_ea71(p, c, k=1, at1530=True), _liq24(c) < 0)


@alpha(f"{_N71}__lb1_1530_large", FAMILY, "EA71", _D1530 + "; W(2), regular reporters, JR "
       "weight, more liquid half (63-session dollar volume rank through t-1); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_large(p, c):
    return ops.gate(_ea71(p, c, k=1, at1530=True), _liq24(c) >= 0)


@alpha(f"{_N71}__w3", FAMILY, "EA71", _DESC71 + "; k = 3, W(3), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_w3(p, c):
    return _ea71(p, c, w=3)


@alpha(f"{_N71}__w10", FAMILY, "EA71", _DESC71 + "; k = 3, W(10), regular reporters, JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_w10(p, c):
    return _ea71(p, c, w=10)


@alpha(f"{_N71}__w5_plain", FAMILY, "EA71", _DESC71 + "; k = 3, W(5), all reporters, no JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_w5_plain(p, c):
    return _ea71(p, c, w=5, reg=False, jr=False)


@alpha(f"{_N71}__off1530_ctrl", FAMILY, "EA71", "EA71 CONTROL: minus the industry-relative "
       "move from the close of t-1 to 15:30 of t over its 63-session std, on every name "
       "outside the expected windows W(2) of the next release and with no release known in "
       "t-4 .. t (plain off-event partial-day reversal); ranked", horizon="days")  # fmt: skip
def ea71_off1530_ctrl(p, c):
    return _off71(p, c, _rv71(c, 1, at1530=True))


# ---- EA71 batch 4, after batch 3 and the partial-day diagnostics (report section 3): the
# partial-day form earns most with every reporter and no JR weight (``__lb1_1530_plain``);
# the reversal sits in the last row before the release and in the more liquid half, and does
# not continue past t+1 (no hold). Its plateau: window W(1) / W(5) / W(10), z, k = 2, the size
# halves, inverse-volatility sizing, and the irregular reporters alone.


@alpha(f"{_N71}__lb1_1530_plain_z", FAMILY, "EA71", _D1530 + "; W(2), all reporters, no JR "
       "weight; z-scored", horizon="days", transform="z", gated=True)  # fmt: skip
def ea71_lb1_1530_plain_z(p, c):
    return _ea71(p, c, k=1, at1530=True, reg=False, jr=False)


@alpha(f"{_N71}__lb1_1530_plain_w1", FAMILY, "EA71", _D1530 + "; W(1), all reporters, no JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_plain_w1(p, c):
    return _ea71(p, c, k=1, at1530=True, w=1, reg=False, jr=False)


@alpha(f"{_N71}__lb1_1530_plain_w5", FAMILY, "EA71", _D1530 + "; W(5), all reporters, no JR "
       "weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_plain_w5(p, c):
    return _ea71(p, c, k=1, at1530=True, w=5, reg=False, jr=False)


@alpha(f"{_N71}__lb1_1530_plain_w10", FAMILY, "EA71", _D1530 + "; W(10), all reporters, no "
       "JR weight; ranked", horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_plain_w10(p, c):
    return _ea71(p, c, k=1, at1530=True, w=10, reg=False, jr=False)


@alpha(f"{_N71}__lb2_1530_plain", FAMILY, "EA71", _DESC71 + "; k = 2 ending at 15:30 of t "
       "(the partial day t and t-1), W(2), all reporters, no JR weight; ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_lb2_1530_plain(p, c):
    return _ea71(p, c, k=2, at1530=True, reg=False, jr=False)


@alpha(f"{_N71}__lb1_1530_plain_large", FAMILY, "EA71", _D1530 + "; W(2), all reporters, no "
       "JR weight, more liquid half (63-session dollar volume rank through t-1); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_plain_large(p, c):
    return ops.gate(_ea71(p, c, k=1, at1530=True, reg=False, jr=False), _liq24(c) >= 0)


@alpha(f"{_N71}__lb1_1530_plain_small", FAMILY, "EA71", _D1530 + "; W(2), all reporters, no "
       "JR weight, less liquid half (63-session dollar volume rank through t-1); ranked",
       horizon="days", gated=True)  # fmt: skip
def ea71_lb1_1530_plain_small(p, c):
    return ops.gate(_ea71(p, c, k=1, at1530=True, reg=False, jr=False), _liq24(c) < 0)


@alpha(f"{_N71}__lb1_1530_plain_vs", FAMILY, "EA71", _D1530 + "; W(2), all reporters, no JR "
       "weight; ranked, inverse-volatility sized", horizon="days", scale="vol",
       gated=True)  # fmt: skip
def ea71_lb1_1530_plain_vs(p, c):
    return _ea71(p, c, k=1, at1530=True, reg=False, jr=False)


@alpha(f"{_N71}__lb1_1530_irreg", FAMILY, "EA71", _D1530 + "; W(2), irregular reporters only "
       "(REG above 3 sessions or unknown), no JR weight; ranked", horizon="days",
       gated=True)  # fmt: skip
def ea71_lb1_1530_irreg(p, c):
    s = _ea71(p, c, k=1, at1530=True, reg=False, jr=False)
    s = np.where(_reg71(p, c) > REGMAX71, s, np.float32(np.nan)).astype(np.float32)
    s[(np.isfinite(s) & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return s
