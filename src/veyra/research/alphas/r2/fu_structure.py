"""Round-2 alphas from the fu_structure catalogue (docs/alpha_research/ideas/fu_structure.md).

FS29 ``cover_vs_bs_gap``: a 10-Q or 10-K gives two share counts, the balance-sheet count at
the period end and the cover-page count a few weeks later (the cover date, median about 31
days after the period end for a 10-Q). Their log ratio X shows buybacks and issuance in the
weeks after the quarter end, which the cash-flow statement reports only a quarter later.
Score -X: falling counts long, rising counts short. Report:
docs/alpha_research/reports/fu_structure/FS29.md.

Timing (decision 1): both counts come from one filing, paired by accession number in
``facts.parquet``; a filing's quantities are usable from ``filed`` + 1 calendar day (the
fundamentals' ``avail``) and laid on the panel with ``dx._fn_data.lay``: row t shows the
latest filing available by session t. Splits between the two dates come from the price
panel's split factors on sessions up to the cover date (before the filing). The prior-filing
statistics (median |X| and std of X over the firm's previous 8 filings) use filings filed
before the current one. Look-back (decision 12): at most 8 earlier filings (about 2 years)
and the cover count 4 filings back (one year).
"""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "FU-S"

# --------------------------------------------------------------------------- FS29 cover_vs_bs_gap

_FS29_FORMS = ("10-Q", "10-K", "10-QT", "10-KT")  # originals only: amendments re-file
_FS29_MAXABS = 0.25  # |X| above this: classes or units differ, or a deal
_FS29_MED = 0.05  # firm median |X| over its previous 8 filings above this: the tags differ
_FS29_SDFLOOR = 0.002  # floor of the firm's std of X in the surprise version
FS29_QUANTITIES = ("x", "rate", "surp", "cc", "inq", "ni4", "dev", "dev_z", "accel")


def _split_events(p) -> pl.DataFrame:
    """(cik, date, ls): log split factor of each split on the price panel, one per company
    and date (two share classes of one company split together)."""
    s = p.split
    if s is None:
        return pl.DataFrame(schema={"cik": pl.String, "date": pl.Date, "ls": pl.Float64})
    s = np.asarray(s, dtype=np.float64)
    ti, jj = np.nonzero(np.isfinite(s) & (s > 0) & (np.abs(s - 1.0) > 1e-6))
    cik = [p.cik[j] for j in jj]
    df = pl.DataFrame(
        {"cik": cik, "date": p.dates[ti].astype("datetime64[D]"), "ls": np.log(s[ti, jj])},
        schema_overrides={"cik": pl.String},
    )
    df = df.filter(pl.col("cik").is_not_null())
    df = df.with_columns(pl.col("cik").str.zfill(10))
    return df.unique(["cik", "date"], keep="first").sort("cik", "date")


def _split_between(fr: pl.DataFrame, sp: pl.DataFrame, lo: str, hi: str, out: str):
    """Adds ``out``: the sum of log split factors of the firm's splits on dates in (lo, hi]."""
    j = (
        fr.select("cik", "end", pl.col(lo).alias("_lo"), pl.col(hi).alias("_hi"))
        .join(sp, on="cik", how="inner")
        .filter((pl.col("date") > pl.col("_lo")) & (pl.col("date") <= pl.col("_hi")))
        .group_by("cik", "end")
        .agg(pl.col("ls").sum().alias(out))
    )
    return fr.join(j, on=["cik", "end"], how="left").with_columns(pl.col(out).fill_null(0.0))


def _adj(raw: pl.Expr, ls: pl.Expr) -> pl.Expr:
    """A log share-count ratio restated across the splits between its two dates: without a
    split the raw ratio; with one, the smaller in size of the raw and the split-adjusted
    ratio (a filing may already restate its balance-sheet count for a split after the period
    end, as GAAP requires when the split precedes the issue of the statements)."""
    a = raw - ls
    return pl.when(ls == 0).then(raw).when(a.abs() < raw.abs()).then(a).otherwise(raw)


def _fs29_frame(p) -> pl.DataFrame:
    """One row per (cik, period end): the first original 10-Q/10-K reporting both counts.

    Columns: ``end`` (balance-sheet date), ``avail`` (filed + 1 day), and the quantities
    ``x`` (log cover / balance-sheet count, split-adjusted, NaN when filtered), ``rate``
    (x per 91 days of gap), ``surp`` (x over the std of the firm's previous 8 x, at least 4,
    floored), ``cc`` (log cover count over the previous filing's cover count), ``inq`` (cc -
    x: the part of the change inside the quarter), ``ni4`` (log cover count over the cover
    count 4 filings back, a year)."""
    from veyra.sec.fundamentals import FACTS_PATH

    f = (
        pl.scan_parquet(FACTS_PATH)
        .filter(pl.col("item").is_in(["shares_out", "shares_bs"]))
        .filter(pl.col("form").is_in(_FS29_FORMS) & pl.col("start").is_null())
        .select("cik", "item", "end", "val", "accn", "filed")
        .collect()
    )
    # the latest date of each count within one filing (a 10-Q also repeats the year-end count)
    g = (
        f.sort("end", "val")
        .group_by("cik", "accn", "item")
        .agg(pl.col("end").last(), pl.col("val").last(), pl.col("filed").first())
    )
    co = g.filter(pl.col("item") == "shares_out").select(
        "cik", "accn", pl.col("end").alias("cdate"), pl.col("val").alias("cover"), "filed"
    )
    bs = g.filter(pl.col("item") == "shares_bs").select(
        "cik", "accn", pl.col("end"), pl.col("val").alias("bs")
    )
    fr = (
        co.join(bs, on=["cik", "accn"], how="inner")
        .filter((pl.col("cover") > 0) & (pl.col("bs") > 0))
        .filter((pl.col("cdate") <= pl.col("filed")) & (pl.col("end") <= pl.col("filed")))
        .with_columns((pl.col("cdate") - pl.col("end")).dt.total_days().alias("gap"))
        .filter(pl.col("gap").is_between(1, 120))
        .filter((pl.col("filed") - pl.col("end")).dt.total_days() <= 200)
        .sort("cik", "end", "filed")
        .unique(["cik", "end"], keep="first", maintain_order=True)
    )
    sp = _split_events(p)
    fr = _split_between(fr, sp, "end", "cdate", "ls_x")
    # previous filings of the firm, in filing order (only filings filed before this one)
    fr = fr.sort("cik", "filed", "end")
    for k in (1, 4):
        fr = fr.with_columns(
            pl.col("cover").shift(k).over("cik").alias(f"cover_l{k}"),
            pl.col("cdate").shift(k).over("cik").alias(f"cdate_l{k}"),
        )
    fr = _split_between(fr, sp, "cdate_l1", "cdate", "ls_c1")
    fr = _split_between(fr, sp, "cdate_l4", "cdate", "ls_c4")
    x = _adj((pl.col("cover") / pl.col("bs")).log(), pl.col("ls_x"))
    c1 = _adj((pl.col("cover") / pl.col("cover_l1")).log(), pl.col("ls_c1"))
    c4 = _adj((pl.col("cover") / pl.col("cover_l4")).log(), pl.col("ls_c4"))
    d1 = (pl.col("cdate") - pl.col("cdate_l1")).dt.total_days()
    d4 = (pl.col("cdate") - pl.col("cdate_l4")).dt.total_days()
    fr = fr.with_columns(x.alias("x0"), c1.alias("cc0"), c4.alias("ni0"))
    fr = fr.with_columns(
        pl.col("x0").abs().rolling_median(8, min_samples=1).shift(1).over("cik").alias("med8"),
        pl.when(pl.col("x0").abs() <= _FS29_MAXABS).then(pl.col("x0"))
        .rolling_std(8, min_samples=4).shift(1).over("cik").alias("sd8"),
        pl.when(pl.col("x0").abs() <= _FS29_MAXABS).then(pl.col("x0"))
        .rolling_mean(8, min_samples=4).shift(1).over("cik").alias("mean8"),
        pl.when(pl.col("x0").abs() <= _FS29_MAXABS).then(pl.col("x0"))
        .rolling_median(8, min_samples=4).shift(1).over("cik").alias("mdx8"),
    )  # fmt: skip
    clean = (pl.col("x0").abs() <= _FS29_MAXABS) & ~(pl.col("med8") > _FS29_MED)
    fr = fr.with_columns(
        pl.when(clean).then(pl.col("x0")).alias("x"),
        pl.when(clean & d1.is_between(60, 130) & (pl.col("cc0").abs() <= _FS29_MAXABS))
        .then(pl.col("cc0")).alias("cc"),
        pl.when(~(pl.col("med8") > _FS29_MED) & d4.is_between(330, 400)
                & (pl.col("ni0").abs() <= 0.5))
        .then(pl.col("ni0")).alias("ni4"),
    )  # fmt: skip
    fr = fr.with_columns(
        (pl.col("x") * 91.0 / pl.col("gap")).alias("rate"),
        (pl.col("x") / pl.max_horizontal(pl.col("sd8"), pl.lit(_FS29_SDFLOOR)))
        .clip(-5.0, 5.0)
        .alias("surp"),
        (pl.col("cc") - pl.col("x")).alias("inq"),
        (pl.col("filed") + pl.duration(days=1)).alias("avail"),
        (pl.col("x") - pl.col("mdx8")).alias("dev"),
        ((pl.col("x") - pl.col("mean8")) / pl.max_horizontal(pl.col("sd8"), pl.lit(_FS29_SDFLOOR)))
        .clip(-5.0, 5.0)
        .alias("dev_z"),
    )  # fmt: skip
    # the change per 91 days after the quarter end less the change per 91 days inside it
    # (from the previous cover date to this period end)
    din = (pl.col("end") - pl.col("cdate_l1")).dt.total_days()
    fr = fr.with_columns(
        pl.when(din >= 30).then(pl.col("rate") - pl.col("inq") * 91.0 / din).alias("accel"),
    )
    fr = fr.join(_acceptance(), on="accn", how="left").with_columns(
        pl.min_horizontal("avail", pl.col("avail_acc").fill_null(pl.col("avail"))).alias(
            "avail_acc"
        )
    )
    return fr.select("cik", "end", "avail", "avail_acc", *FS29_QUANTITIES, "gap")


def _acceptance() -> pl.DataFrame:
    """(accn, avail_acc) of 10-Q/10-K filings by the acceptance rule of the data card: the
    acceptance day if accepted before 15:30 New York time, else the next day."""
    from veyra.sec import filings

    a = (
        pl.scan_parquet(filings.FILINGS_PATH)
        .filter(pl.col("form").is_in(_FS29_FORMS))
        .select("accn", pl.col("accepted").dt.convert_time_zone("America/New_York").alias("ny"))
        .collect()
    )
    early = pl.col("ny").dt.time() < pl.time(15, 30)
    d = pl.col("ny").dt.date()
    return a.select(
        "accn", pl.when(early).then(d).otherwise(d + pl.duration(days=1)).alias("avail_acc")
    ).unique("accn", keep="first")


_FRAME: dict = {}  # the per-filing frame, built once per process and panel


def _fs29_fr(p) -> pl.DataFrame:
    k = (len(p.ids), p.ids[0], p.ids[-1], len(p.dates))
    if k not in _FRAME:
        _FRAME.clear()
        _FRAME[k] = _fs29_frame(p)
    return _FRAME[k]


def _fs29_lay(p, q: str, av: str = "avail") -> tuple[np.ndarray, np.ndarray]:
    """(values, since) of quantity ``q`` on the panel: at each session the latest filing
    available by then (a filing whose ``q`` is NaN shows NaN, hiding older filings).
    ``av``: ``avail`` (filed + 1 day) or ``avail_acc`` (the acceptance rule)."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _fs29_fr(p)
    df = fr.select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"), pl.col(av).alias("avail"))
    v, s = D.lay(p, df)
    return v.astype(np.float32), s


def _sfx(av: str) -> str:
    return "" if av == "avail" else "_acc"


def _fs29_val(p, c: Ctx, q: str, av: str = "avail") -> np.ndarray:
    """FS29 quantity ``q`` of the latest filing on the panel (``_fs29_lay``)."""
    return c.get(f"r2fs29_lay_{q}{_sfx(av)}", lambda: _fs29_lay(p, q, av)[0])


def _fs29_age(p, c: Ctx, av: str = "avail") -> np.ndarray:
    """Sessions since the latest filing with both counts became available (NaN before any)."""

    def f():
        _, s = _fs29_lay(p, "x", av)
        t = np.arange(s.shape[0])[:, None]
        return np.where(s >= 0, t - s, np.nan).astype(np.float32)

    return c.get(f"r2fs29_age{_sfx(av)}", f)


def _held(p, c: Ctx, q: str, h: int, sign: float = -1.0, av: str = "avail") -> np.ndarray:
    """sign x quantity ``q`` for the ``h`` sessions from the filing's availability, NaN
    elsewhere (register gated: names outside hold a neutral score)."""
    v = _fs29_val(p, c, q, av)
    return ops.gate((sign * v).astype(np.float32), _fs29_age(p, c, av) < h)


def _fs29(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fs29_cover_vs_bs_gap{name}", FAMILY, "FS29", desc, horizon="1-3m", **kw)


@_fs29("", "-ln(cover-page count / balance-sheet count) of the same 10-Q/10-K (split-"
       "adjusted; NaN if |X| > 0.25 or the firm's median |X| over its previous 8 filings "
       "exceeds 5%), held 42 sessions from the filing; names outside at 0")  # fmt: skip
def fs29_main(p, c):
    return _held(p, c, "x", 42)


@_fs29("__h21", "As the main score, held 21 sessions from the filing")
def fs29_h21(p, c):
    return _held(p, c, "x", 21)


@_fs29("__h63", "As the main score, held 63 sessions from the filing")
def fs29_h63(p, c):
    return _held(p, c, "x", 63)


@_fs29("__rate", "-X per 91 days of gap between the balance-sheet and cover dates (a rate), "
       "held 42 sessions")  # fmt: skip
def fs29_rate(p, c):
    return _held(p, c, "rate", 42)


@_fs29("__surp", "-X over the std of the firm's X in its previous 8 filings (at least 4, std "
       "floored at 0.2%, clipped to +-5): the surprise version, held 42 sessions")  # fmt: skip
def fs29_surp(p, c):
    return _held(p, c, "surp", 42)


@_fs29("__z", "The main score with a winsorised z transform (the size of X counts, not only "
       "its rank)", transform="z")  # fmt: skip
def fs29_z(p, c):
    return _held(p, c, "x", 42)


def _leg(p, c: Ctx, keep, h: int = 42, av: str = "avail", binary: bool = False) -> np.ndarray:
    """-X (or 1 if ``binary``) where ``keep(X)`` within the ``h``-session hold, 0 for other
    names with a filing in the hold, NaN elsewhere (not gated: the leg against the other
    filers)."""
    v = _fs29_val(p, c, "x", av)
    live = (_fs29_age(p, c, av) < h) & np.isfinite(v)
    with np.errstate(invalid="ignore"):
        s = np.where(keep(v), 1.0 if binary else -v, 0.0)
    return np.where(live, s, np.nan).astype(np.float32)


@_fs29("__dec", "Decrease leg: -X where X < -0.3% (falling count), 0 for other filers in the "
       "42-session hold (long the falling counts against the other filers)", gated=False)  # fmt: skip
def fs29_dec(p, c):
    return _leg(p, c, lambda v: v < -0.003)


@_fs29("__inc", "Increase leg: -X where 0.3% < X < 5% (small unannounced issuance), 0 for "
       "other filers in the 42-session hold", gated=False)  # fmt: skip
def fs29_inc(p, c):
    return _leg(p, c, lambda v: (v > 0.003) & (v < 0.05))


@_fs29("__tails", "The main score only where |X| > 0.3% (ranked among those names; the rest "
       "at 0), held 42 sessions")  # fmt: skip
def fs29_tails(p, c):
    v = _fs29_val(p, c, "x")
    with np.errstate(invalid="ignore"):
        return ops.gate(-v, (_fs29_age(p, c) < 42) & (np.abs(v) > 0.003))


@_fs29("__cc", "Comparison: -ln(cover count / previous filing's cover count), the whole "
       "quarter's change the filing reveals, held 42 sessions")  # fmt: skip
def fs29_cc(p, c):
    return _held(p, c, "cc", 42)


@_fs29("__inq", "Comparison: -(cover-to-cover change - X), the part of the change inside "
       "the quarter (also in the cash-flow statement), held 42 sessions")  # fmt: skip
def fs29_inq(p, c):
    return _held(p, c, "inq", 42)


@_fs29("__ctrl_ni", "Control: -ln(cover count / cover count 4 filings earlier), one-year net "
       "issuance from cover counts, kept until the next filing", gated=False)  # fmt: skip
def fs29_ctrl_ni(p, c):
    return -_fs29_val(p, c, "ni4")


@_fs29("__resid", "-X residualised each session on one-year net issuance (cover counts) "
       "among names in the 42-session hold: what X adds to known issuance")  # fmt: skip
def fs29_resid(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        x = _held(p, c, "x", 42)
        ni = -_fs29_val(p, c, "ni4")
        return D.cs_resid(x, ni, c.univ & np.isfinite(x) & np.isfinite(ni))

    return c.get("r2fs29_resid", f)


@_fs29("__small", "The main score in the less liquid half (63-session dollar volume) only")
def fs29_small(p, c):
    return ops.gate(_held(p, c, "x", 42), ops.delay(c.liq_rank(63), 1) < 0)


@_fs29("__lag1", "The main score delayed one more session (timing robustness)")
def fs29_lag1(p, c):
    return ops.delay(_held(p, c, "x", 42), 1)


@_fs29("__dv", "-X x previous-close market cap / (63-session mean dollar volume x gap days): "
       "the shares bought or sold per day as a share of daily trading, held 42 sessions")  # fmt: skip
def fs29_dv(p, c):
    x = _held(p, c, "x", 42)
    gap = _fs29_val(p, c, "gap")
    mc = ops.delay(c.fund("mcap"), 1)
    dv = ops.delay(c.dv_mean(63), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where((dv > 0) & (gap > 0), x * mc / (dv * gap), np.nan).astype(np.float32)


@_fs29("__vs", "The main score sized by inverse volatility", scale="vol")
def fs29_vs(p, c):
    return _held(p, c, "x", 42)


# second round, after the first results and an event study (scratch): returns after the
# filing are not monotone in X. Filers with X near 0 (40% of filings, most with identical
# counts) lag; small decreases and small increases both beat them; large issuance does not
# lag. The decrease leg alone (__dec) carries the thesis; the plain rank of -X mixes it with
# a firm-type contrast (active vs inactive share management) and a value tilt.


@_fs29("__dev", "-(X - median of the firm's X in its previous 8 filings, at least 4): the "
       "change against the firm's own normal pace (strips the firm type), held 42 sessions")  # fmt: skip
def fs29_dev(p, c):
    return _held(p, c, "dev", 42)


@_fs29("__dev_z", "-(X - mean of the previous 8 X) / their std (floored at 0.2%, clipped "
       "+-5), held 42 sessions")  # fmt: skip
def fs29_dev_z(p, c):
    return _held(p, c, "dev_z", 42)


@_fs29("__accel", "-(change per 91 days after the quarter end - change per 91 days inside "
       "the quarter, from the previous cover date): buybacks stepped up after the blackout, "
       "held 42 sessions")  # fmt: skip
def fs29_accel(p, c):
    return _held(p, c, "accel", 42)


@_fs29("__dec_bin", "Decrease leg, binary: 1 where X < -0.3%, 0 for other filers in the "
       "42-session hold", gated=False)  # fmt: skip
def fs29_dec_bin(p, c):
    return _leg(p, c, lambda v: v < -0.003, binary=True)


@_fs29("__dec01", "Decrease leg with threshold X < -0.1%", gated=False)
def fs29_dec01(p, c):
    return _leg(p, c, lambda v: v < -0.001)


@_fs29("__dec1", "Decrease leg with threshold X < -1%", gated=False)
def fs29_dec1(p, c):
    return _leg(p, c, lambda v: v < -0.01)


@_fs29("__dec_h21", "Decrease leg held 21 sessions", gated=False)
def fs29_dec_h21(p, c):
    return _leg(p, c, lambda v: v < -0.003, h=21)


@_fs29("__dec_h63", "Decrease leg held 63 sessions", gated=False)
def fs29_dec_h63(p, c):
    return _leg(p, c, lambda v: v < -0.003, h=63)


@_fs29("__dec_big", "Decrease leg in the more liquid half (63-session dollar volume) only",
       gated=False)  # fmt: skip
def fs29_dec_big(p, c):
    d = _leg(p, c, lambda v: v < -0.003)
    return np.where(ops.delay(c.liq_rank(63), 1) >= 0, d, np.nan).astype(np.float32)


@_fs29("__dec_vs0", "-X among filers in the 42-session hold with X < -0.3% or |X| < 0.03% "
       "only: falling counts against unchanged counts (names outside at 0)")  # fmt: skip
def fs29_dec_vs0(p, c):
    v = _fs29_val(p, c, "x")
    with np.errstate(invalid="ignore"):
        return ops.gate(-v, (_fs29_age(p, c) < 42) & ((v < -0.003) | (np.abs(v) < 0.0003)))


@_fs29("__active", "Diagnostic: 1 where |X| > 0.03% (the count moved after the quarter end), "
       "0 where it did not, filers in the 42-session hold", gated=False)  # fmt: skip
def fs29_active(p, c):
    v = _fs29_val(p, c, "x")
    live = (_fs29_age(p, c) < 42) & np.isfinite(v)
    with np.errstate(invalid="ignore"):
        return np.where(live, (np.abs(v) > 0.0003).astype(np.float32), np.nan).astype(np.float32)


@_fs29("__acc", "The main score dated by the acceptance rule (the filing day if accepted "
       "before 15:30 New York time, else the next day) instead of filed + 1 day")  # fmt: skip
def fs29_acc(p, c):
    return _held(p, c, "x", 42, av="avail_acc")


@_fs29("__dec_acc", "Decrease leg dated by the acceptance rule", gated=False)
def fs29_dec_acc(p, c):
    return _leg(p, c, lambda v: v < -0.003, av="avail_acc")


# third round: the decrease leg holds on a plateau (thresholds -0.1% / -0.3%, holds 42-63,
# binary or ranked, liquid half, acceptance dating) and is not the firm-type contrast
# (P&L correlation 0.12 with __active) nor net issuance (0.33). Is the post-quarter window
# special, or is X < 0 just a flag for firms that buy back anyway?


def _leg_on(p, c: Ctx, q: str, keep, h: int = 42) -> np.ndarray:
    """1 where ``keep`` holds for FS29 quantities within the ``h``-session hold of a filing
    with a valid X, 0 for other such filers, NaN elsewhere. ``keep(v)`` gets a dict of the
    laid quantities named in ``q`` (comma-separated)."""
    x = _fs29_val(p, c, "x")
    live = (_fs29_age(p, c) < h) & np.isfinite(x)
    v = {k: _fs29_val(p, c, k) for k in q.split(",")}
    with np.errstate(invalid="ignore"):
        s = np.where(keep(v), 1.0, 0.0)
    return np.where(live, s, np.nan).astype(np.float32)


@_fs29("__inq_dec", "Comparison leg: 1 where the count fell more than 0.3% inside the quarter "
       "(previous cover date to this period end), 0 for other filers in the 42-session hold",
       gated=False)  # fmt: skip
def fs29_inq_dec(p, c):
    return _leg_on(p, c, "inq", lambda v: v["inq"] < -0.003)


@_fs29("__dec_new", "Decrease leg where the count did not fall inside the quarter (in-quarter "
       "change >= -0.1%): buybacks seen only after the quarter end; 1 / 0 for other filers",
       gated=False)  # fmt: skip
def fs29_dec_new(p, c):
    return _leg_on(p, c, "x,inq", lambda v: (v["x"] < -0.003) & (v["inq"] >= -0.001))


@_fs29("__dec_cont", "Decrease leg where the count also fell more than 0.1% inside the "
       "quarter (continuing buybacks); 1 / 0 for other filers", gated=False)  # fmt: skip
def fs29_dec_cont(p, c):
    return _leg_on(p, c, "x,inq", lambda v: (v["x"] < -0.003) & (v["inq"] < -0.001))


@_fs29("__dev_dec", "Leg on the firm's own norm: 1 where X is more than 0.3% below the median "
       "of its previous 8 filings, 0 for other filers", gated=False)  # fmt: skip
def fs29_dev_dec(p, c):
    return _leg_on(p, c, "dev", lambda v: v["dev"] < -0.003)


@_fs29("__dec_vs", "Decrease leg sized by inverse volatility", gated=False, scale="vol")
def fs29_dec_vs(p, c):
    return _leg(p, c, lambda v: v < -0.003)


def _bbq(p, c: Ctx) -> np.ndarray:
    """Cash paid for buybacks in the latest quarter (``buyback_q``, at its 10-Q/10-K
    ``avail``), on the panel."""

    def f():
        from veyra.research.alphas.dx import _fn_data as D

        d = D.long_items(["buyback_q"]).select("cik", "end", pl.col("value").alias("x"), "avail")
        return D.lay(p, d)[0]

    return c.get("r2fs29_bbq", f)


@_fs29("__ctrl_bb", "Control: the quarter's cash buybacks (untagged = 0) / previous-close "
       "market cap, among filers in the 42-session hold (what the same 10-Q's cash-flow "
       "statement shows)", gated=False)  # fmt: skip
def fs29_ctrl_bb(p, c):
    x = _fs29_val(p, c, "x")
    live = (_fs29_age(p, c) < 42) & np.isfinite(x)
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        y = np.where(mc > 0, np.nan_to_num(_bbq(p, c), nan=0.0) / mc, np.nan)
    return np.where(live, np.clip(y, 0.0, 0.2), np.nan).astype(np.float32)


@_fs29("__dec_xbb", "Decrease leg among filers whose same quarter shows no cash buyback "
       "(untagged or under 0.05% of market cap): falling counts no flow statement has shown; "
       "1 / 0 for those filers", gated=False)  # fmt: skip
def fs29_dec_xbb(p, c):
    d = _leg(p, c, lambda v: v < -0.003, binary=True)
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        y = np.nan_to_num(_bbq(p, c), nan=0.0) / mc
    return np.where(y < 0.0005, d, np.nan).astype(np.float32)


# fourth round: the decrease leg is carried by firms whose count fell both inside the quarter
# and after it (__dec_cont 0.84) and not by post-quarter falls alone (__dec_new 0.20) or
# in-quarter falls alone (__inq_dec 0.30): the news is that a buyback went on after the
# quarter end. Robustness of that reading, and the contrast among known buybackers.


def _cont(p, c: Ctx, xt: float = -0.003, it: float = -0.001, h: int = 42, av: str = "avail"):
    """(live, cont): filers in the ``h``-session hold with a valid X, and those whose count
    fell by more than ``-xt`` after the quarter end and ``-it`` inside it."""
    x, q = _fs29_val(p, c, "x", av), _fs29_val(p, c, "inq", av)
    live = (_fs29_age(p, c, av) < h) & np.isfinite(x)
    with np.errstate(invalid="ignore"):
        return live, live & (x < xt) & (q < it)


def _cont_leg(p, c: Ctx, **kw) -> np.ndarray:
    live, cont = _cont(p, c, **kw)
    return np.where(live, cont.astype(np.float32), np.nan).astype(np.float32)


@_fs29("__cont01", "Continuing-buyback leg with both thresholds at -0.1% (after and inside "
       "the quarter); 1 / 0 for other filers in the 42-session hold", gated=False)  # fmt: skip
def fs29_cont01(p, c):
    return _cont_leg(p, c, xt=-0.001, it=-0.001)


@_fs29("__cont03", "Continuing-buyback leg with both thresholds at -0.3%", gated=False)
def fs29_cont03(p, c):
    return _cont_leg(p, c, xt=-0.003, it=-0.003)


@_fs29("__cont_h63", "__dec_cont held 63 sessions", gated=False)
def fs29_cont_h63(p, c):
    return _cont_leg(p, c, h=63)


@_fs29("__cont_rank", "__dec_cont ranked by the post-quarter fall -X (0 for other filers)",
       gated=False)  # fmt: skip
def fs29_cont_rank(p, c):
    live, cont = _cont(p, c)
    x = _fs29_val(p, c, "x")
    return np.where(live, np.where(cont, -x, 0.0), np.nan).astype(np.float32)


@_fs29("__cont_big", "__dec_cont in the more liquid half (63-session dollar volume) only",
       gated=False)  # fmt: skip
def fs29_cont_big(p, c):
    d = _cont_leg(p, c)
    return np.where(ops.delay(c.liq_rank(63), 1) >= 0, d, np.nan).astype(np.float32)


@_fs29("__cont_acc", "__dec_cont dated by the acceptance rule", gated=False)
def fs29_cont_acc(p, c):
    return _cont_leg(p, c, av="avail_acc")


@_fs29("__cont_vs0", "__dec_cont against unchanged counts only: 1 for continuing buybacks, 0 "
       "for filers with |X| < 0.03%, other names out", gated=False)  # fmt: skip
def fs29_cont_vs0(p, c):
    live, cont = _cont(p, c)
    x = _fs29_val(p, c, "x")
    with np.errstate(invalid="ignore"):
        keep = cont | (live & (np.abs(x) < 0.0003))
    return np.where(keep, cont.astype(np.float32), np.nan).astype(np.float32)


@_fs29("__bb_cont", "Among known buybackers (the quarter's cash buybacks >= 0.1% of market "
       "cap, from the same 10-Q): 1 where the count kept falling after the quarter end (X < "
       "-0.1%), 0 where it did not; other names out", gated=False)  # fmt: skip
def fs29_bb_cont(p, c):
    x = _fs29_val(p, c, "x")
    live = (_fs29_age(p, c) < 42) & np.isfinite(x)
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        bb = live & (np.nan_to_num(_bbq(p, c), nan=0.0) / mc >= 0.001)
        return np.where(bb, (x < -0.001).astype(np.float32), np.nan).astype(np.float32)


# --------------------------------------------------------------------------- FS42 bb_price_anchor
# FS42 ``bb_price_anchor``: dollars spent on buybacks over shares bought is the firm's average
# repurchase price in the quarter. Where the stock now trades below it, management has shown it
# was willing to buy higher; programmes tend to step up and the level acts as an anchor.
# Report: docs/alpha_research/reports/fu_structure/FS42.md.
#
# Timing (decision 1): a quarter's ``buyback_q`` and ``buyback_shares_q`` are usable from the
# later of their ``avail`` (the day after the 10-Q/10-K); the earlier quarters of an anchor
# only if they were available by then. One per-(cik, period end) frame holds a quarter and its
# 3 predecessors; its row number is laid on the panel with ``dx._fn_data.lay`` (the latest
# quarter available by session t), and the alphas gather from it. Prices: closes through t-1
# only (the quarter's close range ends at the period end; the gap uses the close of t-1).
# Split basis: closes are as traded, so prices of different dates are compared through
# differences of the cumulative log split factor (``_fs42_cs``): only splits between the two
# dates count, and the anchor is restated to the share basis of t-1 before it meets the close
# of t-1. A repurchase price is tried in the basis of its period end and of
# its filing (a filing may restate shares for a split after the quarter end); it is valid
# only if within [0.8 x lowest close, 1.2 x highest close] of the quarter's 63 sessions.
# Look-back (decision 12): at most 4 quarters plus the quarter's 63 sessions (about 15 months).

_FS42_FRESH = 130  # days: the newest valid quarter must have ended within this many days of t
_FS42_BAND = (0.8, 1.2)  # valid repurchase price: within these multiples of the close range
_FS42_INT = 0.02  # buyback_ttm / market cap at which the intensity weight reaches 1
_FS42_QW = 63  # sessions of a quarter for its close range and mean
_FS42_FR: dict = {}


def _fs42_frame() -> pl.DataFrame:
    """One row per (cik, period end) with ``buyback_q`` > 0 and ``buyback_shares_q`` > 0:
    ``P`` (raw repurchase price), ``Dq`` (dollars), ``end``, ``avail`` (the later of the two
    items' ``avail``), the same for the 3 previous quarters (``P_l{k}``, ``Dq_l{k}``,
    ``end_l{k}``; only quarters available by ``avail``), ``ttm`` (``buyback_ttm``, else the
    sum of the available quarters) and ``auth`` (``buyback_auth_left`` at the period end),
    both only if available by ``avail``."""
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(["buyback_q", "buyback_shares_q", "buyback_ttm", "buyback_auth_left"])
    fr = w.filter((pl.col("buyback_q") > 0) & (pl.col("buyback_shares_q") > 0)).with_columns(
        (pl.col("buyback_q") / pl.col("buyback_shares_q")).alias("P"),
        pl.col("buyback_q").alias("Dq"),
        D.max_avail("buyback_q__av", "buyback_shares_q__av").alias("avail"),
    )
    # a period end on or after its availability (bad end dates, 0.02% of shown rows) is dropped:
    # the quarter's close range must end before the decision
    fr = fr.filter(pl.col("avail").is_not_null() & (pl.col("end") < pl.col("avail"))).with_columns(
        pl.col("avail").alias("P__av"), pl.col("avail").alias("Dq__av")
    )
    for k in (1, 2, 3):
        fr = D.lag_join(fr, ["P", "Dq"], k)
        ok = pl.col("P__av__l") <= pl.col("avail")
        fr = fr.with_columns(
            pl.when(ok).then(pl.col("P__l")).alias(f"P_l{k}"),
            pl.when(ok).then(pl.col("Dq__l")).alias(f"Dq_l{k}"),
            pl.when(ok).then(pl.col("end_l")).alias(f"end_l{k}"),
        ).drop("P__l", "Dq__l", "end_l", "P__av__l", "Dq__av__l")
    qsum = pl.sum_horizontal("Dq", "Dq_l1", "Dq_l2", "Dq_l3")
    fr = fr.with_columns(
        pl.when(pl.col("buyback_ttm__av") <= pl.col("avail"))
        .then(pl.col("buyback_ttm")).otherwise(qsum).alias("ttm"),
        pl.when(pl.col("buyback_auth_left__av") <= pl.col("avail"))
        .then(pl.col("buyback_auth_left")).alias("auth"),
    )  # fmt: skip
    cols = ["P", "Dq", "end"] + [f"{a}_l{k}" for k in (1, 2, 3) for a in ("P", "Dq", "end")]
    return fr.select("cik", "avail", *cols, "ttm", "auth").sort("cik", "end").with_row_index("rid")


def _fs42_fr() -> pl.DataFrame:
    if "fr" not in _FS42_FR:
        _FS42_FR["fr"] = _fs42_frame()
    return _FS42_FR["fr"]


def _fs42_rid(p, c: Ctx) -> np.ndarray:
    """Row of ``_fs42_frame`` shown on the panel: the latest quarter available by t (NaN
    where none; stale after 500 days, the freshness rule below is stricter)."""

    def f():
        from veyra.research.alphas.dx import _fn_data as D

        fr = _fs42_fr()
        v, _ = D.lay(p, fr.select("cik", "end", pl.col("rid").cast(pl.Float64).alias("x"),
                                  "avail"))  # fmt: skip
        return v.astype(np.float32)  # row numbers are exact in float32 (below 2**24)

    return c.get("r2fs42_rid", f)


def _fs42_age(p, c: Ctx) -> np.ndarray:
    """Sessions since the shown quarter became available (NaN where none)."""

    def f():
        from veyra.research.alphas.dx import _fn_data as D

        fr = _fs42_fr()
        _, s = D.lay(p, fr.select("cik", "end", pl.col("rid").cast(pl.Float64).alias("x"),
                                  "avail"))  # fmt: skip
        t = np.arange(s.shape[0])[:, None]
        return np.where(s >= 0, t - s, np.nan).astype(np.float32)

    return c.get("r2fs42_age", f)


def _fs42_cs(p, c: Ctx) -> np.ndarray:
    """Cumulative log split factor through each session (0 before the first split)."""

    def f():
        s = np.asarray(p.split, dtype=np.float64) if p.split is not None else None
        if s is None:
            return np.zeros(p.ret.shape)
        with np.errstate(invalid="ignore", divide="ignore"):
            ls = np.where(np.isfinite(s) & (s > 0), np.log(s), 0.0)
        return np.cumsum(ls, axis=0)

    return c.get("r2fs42_cs", f, double=True)


def _fs42_lca(p, c: Ctx) -> np.ndarray:
    """Log close in the panel's first-session share basis (NaN where no close)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            lc = np.log(np.where(p.close > 0, p.close, np.nan).astype(np.float64))
        return lc + _fs42_cs(p, c)

    return c.get("r2fs42_lca", f, double=True)


def _fs42_q(p, c: Ctx, what: str) -> np.ndarray:
    """Over the 63 sessions ending at each session: min, max or mean of ``_fs42_lca``."""
    fn = {"min": ops.ts_min, "max": ops.ts_max, "mean": ops.ts_mean}[what]
    return c.get(f"r2fs42_q{what}", lambda: fn(_fs42_lca(p, c), _FS42_QW, 20))


def _fs42_anc(p, c: Ctx, k_q: int = 2, kind: str = "bb") -> np.ndarray:
    """Log anchor in the first-session share basis over the latest ``k_q`` quarters of the
    shown row: the dollar-weighted mean of the valid repurchase prices (``kind`` "bb"), or of
    the same quarters' mean log close (``kind`` "avg", the control). NaN where no quarter is
    valid or the newest valid one ended more than 130 days before t."""

    def f():
        fr = _fs42_fr()
        rid = _fs42_rid(p, c)
        age = _fs42_age(p, c)
        T, N = rid.shape
        out = np.full((T, N), np.nan, dtype=np.float32)
        ok = np.isfinite(rid) & np.isfinite(age)
        ti, ii = np.nonzero(ok)
        if len(ti) == 0:
            return out
        r = rid[ti, ii].astype(np.int64)
        since = ti - age[ti, ii].astype(np.int64)
        dd = p.dates.astype("datetime64[D]").astype(np.int64)
        cs, lo, hi = _fs42_cs(p, c), _fs42_q(p, c, "min"), _fs42_q(p, c, "max")
        mean = _fs42_q(p, c, "mean") if kind == "avg" else None
        num = np.zeros(len(ti))
        den = np.zeros(len(ti))
        newest = np.full(len(ti), np.iinfo(np.int64).min)
        for k in range(k_q):
            sx = "" if k == 0 else f"_l{k}"
            e = fr[f"end{sx}"].cast(pl.Date).cast(pl.Int64).fill_null(-(10**9)).to_numpy()[r]
            pr = fr[f"P{sx}"].fill_null(np.nan).to_numpy()[r]
            dq = fr[f"Dq{sx}"].fill_null(np.nan).to_numpy()[r]
            eidx = np.searchsorted(dd, e, side="right") - 1
            have = (eidx >= 0) & (eidx < since) & np.isfinite(pr) & (pr > 0) & (dq > 0)
            eidx = np.clip(eidx, 0, T - 1)
            fidx = np.clip(since - 1 if k == 0 else np.minimum(eidx + 42, since - 1), 0, T - 1)
            qlo = lo[eidx, ii] + np.log(_FS42_BAND[0])
            qhi = hi[eidx, ii] + np.log(_FS42_BAND[1])
            with np.errstate(invalid="ignore", divide="ignore"):
                lp = np.log(pr)
                c1 = lp + cs[eidx, ii]
                c2 = lp + cs[fidx, ii]
                in1 = (c1 >= qlo) & (c1 <= qhi)
                in2 = (c2 >= qlo) & (c2 <= qhi)
            val = np.where(in1, c1, np.where(in2, c2, np.nan))
            v = have & np.isfinite(val)
            x = val if kind == "bb" else mean[eidx, ii].astype(np.float64)
            v &= np.isfinite(x)
            num += np.where(v, dq * np.exp(np.where(v, x, 0.0)), 0.0)
            den += np.where(v, dq, 0.0)
            newest = np.where(v, np.maximum(newest, e), newest)
        fresh = (den > 0) & (dd[ti] - newest <= _FS42_FRESH) & (ti >= 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            # in the share basis of session t-1 (only splits after the price's date count)
            a = np.log(num / den) - cs[np.maximum(ti - 1, 0), ii]
        out[ti[fresh], ii[fresh]] = a[fresh]
        return out

    return c.get(f"r2fs42_anc{k_q}_{kind}", f)


def _fs42_item(p, c: Ctx, col: str) -> np.ndarray:
    """Frame column ``col`` (``ttm``, ``auth``) of the shown row."""

    def f():
        fr = _fs42_fr()
        rid = _fs42_rid(p, c)
        out = np.full(rid.shape, np.nan, dtype=np.float32)
        ok = np.isfinite(rid)
        vals = fr[col].cast(pl.Float64).fill_null(np.nan).to_numpy()
        out[ok] = vals[rid[ok].astype(np.int64)]
        return out

    return c.get(f"r2fs42_{col}", f)


def _fs42_lc1(p, c: Ctx) -> np.ndarray:
    """Log close of t-1 (as traded: the share basis of t-1)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return ops.delay(np.log(np.where(p.close > 0, p.close, np.nan)), 1)

    return c.get("r2fs42_lc1", f)


def _fs42_gap(p, c: Ctx, k_q: int = 2, kind: str = "bb") -> np.ndarray:
    """ln(anchor / close of t-1), both in the share basis of t-1."""
    return (_fs42_anc(p, c, k_q, kind) - _fs42_lc1(p, c)).astype(np.float32)


def _fs42_int(p, c: Ctx) -> np.ndarray:
    """buyback_ttm / market cap of t-1 (NaN where unknown)."""
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mc > 0, _fs42_item(p, c, "ttm") / mc, np.nan).astype(np.float32)


def _fs42_w(p, c: Ctx) -> np.ndarray:
    """Intensity weight min(1, (buyback_ttm / mcap) / 2%); 0 where the ratio is unknown."""
    return np.clip(np.nan_to_num(_fs42_int(p, c), nan=0.0) / _FS42_INT, 0.0, 1.0)


def _fs42(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fs42_bb_price_anchor{name}", FAMILY, "FS42", desc, horizon="1-3m", **kw)


def _fs42_score(p, c: Ctx, k_q: int = 2, weight: bool = True, kind: str = "bb") -> np.ndarray:
    g = _fs42_gap(p, c, k_q, kind)
    s = g * _fs42_w(p, c) if weight else g
    return ops.gate(s.astype(np.float32), np.isfinite(g))


@_fs42("", "ln(anchor / close of t-1) x min(1, (buyback_ttm / mcap) / 2%); anchor = dollar-"
       "weighted mean repurchase price (buyback_q / buyback_shares_q, split-adjusted, valid "
       "within [0.8 x low, 1.2 x high] of the quarter's closes) over the last 2 quarters, the "
       "newest ended within 130 days; names without a valid anchor at 0")  # fmt: skip
def fs42_main(p, c):
    return _fs42_score(p, c)


@_fs42("__q1", "As the main score, anchor from the latest quarter only")
def fs42_q1(p, c):
    return _fs42_score(p, c, k_q=1)


@_fs42("__q4", "As the main score, anchor over the last 4 quarters")
def fs42_q4(p, c):
    return _fs42_score(p, c, k_q=4)


@_fs42("__nw", "ln(anchor / close of t-1) without the intensity weight")
def fs42_nw(p, c):
    return _fs42_score(p, c, weight=False)


@_fs42("__pos", "The main score only where the price is below the anchor (other names at 0)")
def fs42_pos(p, c):
    g = _fs42_gap(p, c)
    with np.errstate(invalid="ignore"):
        return ops.gate((g * _fs42_w(p, c)).astype(np.float32), g > 0)


def _fs42_r63(p, c: Ctx) -> np.ndarray:
    """63-session log return through t-1."""
    return c.get("r2fs42_r63", lambda: ops.delay(ops.ts_sum(c.lr, 63, 50), 1))


@_fs42("__r63", "The main score residualised each session on the 63-session return through "
       "t-1 among anchor names (is it reversal?)")  # fmt: skip
def fs42_r63(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    s = _fs42_score(p, c)
    r = _fs42_r63(p, c)
    return D.cs_resid(s, r, c.univ & np.isfinite(s) & np.isfinite(r)).astype(np.float32)


@_fs42("__auth", "The main score only where the remaining authorisation exceeds two quarters "
       "of pace (buyback_auth_left > buyback_ttm / 2); other names at 0")  # fmt: skip
def fs42_auth(p, c):
    s = _fs42_score(p, c)
    au, tt = _fs42_item(p, c, "auth"), _fs42_item(p, c, "ttm")
    with np.errstate(invalid="ignore"):
        return ops.gate(s, au > tt / 2.0)


@_fs42("__fix", "ln(anchor / close of the session before the filing became available) x "
       "intensity: the gap the filing revealed, fixed while the quarter is shown (no later "
       "price moves)")  # fmt: skip
def fs42_fix(p, c):
    anc = _fs42_anc(p, c)
    age = _fs42_age(p, c)
    lca, cs = _fs42_lca(p, c), _fs42_cs(p, c)
    T, N = anc.shape
    ok = np.isfinite(anc) & np.isfinite(age)
    ti, ii = np.nonzero(ok)
    j = ti - age[ti, ii].astype(np.int64) - 1
    out = np.full((T, N), np.nan, dtype=np.float32)
    keep = j >= 0
    ti, ii, j = ti[keep], ii[keep], j[keep]
    # the close of session j restated to the share basis of t-1 (splits between j and t-1)
    out[ti, ii] = anc[ti, ii] - (lca[j, ii] - cs[ti - 1, ii])
    return ops.gate((out * _fs42_w(p, c)).astype(np.float32), np.isfinite(out))


@_fs42("__sig", "ln(anchor / close of t-1) / (63-session volatility of t-1 x sqrt(63)) x "
       "intensity: the gap in units of the stock's quarterly volatility")  # fmt: skip
def fs42_sig(p, c):
    g = _fs42_gap(p, c)
    v = ops.delay(c.vol63, 1) * np.float32(np.sqrt(63.0))
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.where(v > 0, g / v, np.nan) * _fs42_w(p, c)
    return ops.gate(s.astype(np.float32), np.isfinite(s))


@_fs42("__ev63", "The main score only in the 63 sessions after the quarter became available "
       "(the disclosure drift); other names at 0")  # fmt: skip
def fs42_ev63(p, c):
    s = _fs42_score(p, c)
    return ops.gate(s, _fs42_age(p, c) < 63)


@_fs42("__z", "The main score with a winsorised z transform", transform="z")
def fs42_z(p, c):
    return _fs42_score(p, c)


@_fs42("__vs", "The main score sized by inverse volatility", scale="vol")
def fs42_vs(p, c):
    return _fs42_score(p, c)


@_fs42("__leg", "Leg: 1 where the close of t-1 is more than 5% below the anchor, 0 for other "
       "names with a valid anchor, no position elsewhere", gated=False)  # fmt: skip
def fs42_leg(p, c):
    g = _fs42_gap(p, c)
    with np.errstate(invalid="ignore"):
        return np.where(np.isfinite(g), (g > 0.05).astype(np.float32), np.nan).astype(np.float32)


@_fs42("__ctrl_avg", "Control: the anchor replaced by the mean log close of the same valid "
       "quarters (same dollar weights): price against its recent average, no buyback price")  # fmt: skip
def fs42_ctrl_avg(p, c):
    s = _fs42_score(p, c, kind="avg")
    return ops.gate(s, np.isfinite(_fs42_anc(p, c)))


@_fs42("__prem", "Diagnostic: ln(anchor) - mean log close of the same quarters (the firm "
       "bought above its quarter's average price), among anchor names")  # fmt: skip
def fs42_prem(p, c):
    d = _fs42_anc(p, c) - _fs42_anc(p, c, kind="avg")
    return ops.gate(d.astype(np.float32), np.isfinite(d))


@_fs42("__ctrl_r63", "Control: minus the 63-session return through t-1 among anchor names")
def fs42_ctrl_r63(p, c):
    return ops.gate(-_fs42_r63(p, c), np.isfinite(_fs42_anc(p, c)))


@_fs42("__ctrl_int", "Control: buyback_ttm / mcap of t-1 (clipped to [0, 0.2]) among anchor "
       "names: buyback yield on the same names")  # fmt: skip
def fs42_ctrl_int(p, c):
    return ops.gate(np.clip(_fs42_int(p, c), 0.0, 0.2), np.isfinite(_fs42_anc(p, c)))


# FS42 second round, after the first results and an event study (scratch): forward returns are
# hump-shaped in the gap, not monotone. Names trading at or a little below the anchor (gap 0 to
# +5%) do best over 21-63 sessions; names far below it (gap above about +15%, the firm paid
# much more than today's price) do worst: a falling knife, not a bargain. The rank of the gap
# is mostly price against its recent average (__ctrl_avg 0.40) and 63-session reversal.
# Readings tested: the anchor as a support level (proximity), its band, and the deep-discount
# leg; with controls for "price near its recent average" and for volatility.


def _fs42_near(g: np.ndarray) -> np.ndarray:
    return ops.gate((-np.abs(g)).astype(np.float32), np.isfinite(g))


@_fs42("__near", "-|ln(anchor / close of t-1)|: proximity to the price the firm paid (the "
       "anchor as a support level), among anchor names")  # fmt: skip
def fs42_near(p, c):
    return _fs42_near(_fs42_gap(p, c))


@_fs42("__near_sig", "-|gap| / (63-session volatility of t-1 x sqrt(63)): proximity in units "
       "of the stock's quarterly volatility (not a low-volatility proxy)")  # fmt: skip
def fs42_near_sig(p, c):
    g = _fs42_gap(p, c)
    v = ops.delay(c.vol63, 1) * np.float32(np.sqrt(63.0))
    with np.errstate(invalid="ignore", divide="ignore"):
        return _fs42_near(np.where(v > 0, g / v, np.nan))


@_fs42("__near_avg", "Control: -|ln(mean close of the same quarters / close of t-1)|: "
       "proximity to the recent average price, no buyback price")  # fmt: skip
def fs42_near_avg(p, c):
    g = _fs42_gap(p, c, kind="avg")
    return _fs42_near(np.where(np.isfinite(_fs42_anc(p, c)), g, np.nan))


def _fs42_band(p, c: Ctx, lo: float, hi: float, sign: float = 1.0) -> np.ndarray:
    """``sign`` where lo < gap <= hi, 0 for other names with a valid anchor, NaN elsewhere."""
    g = _fs42_gap(p, c)
    with np.errstate(invalid="ignore"):
        s = np.where((g > lo) & (g <= hi), sign, 0.0)
    return np.where(np.isfinite(g), s, np.nan).astype(np.float32)


@_fs42("__band", "Leg: 1 where the close of t-1 is between 5% above and 15% below the anchor, "
       "0 for other anchor names", gated=False)  # fmt: skip
def fs42_band(p, c):
    return _fs42_band(p, c, -0.05, 0.15)


@_fs42("__band10", "Leg: 1 where the close of t-1 is within 10% of the anchor either way, 0 "
       "for other anchor names", gated=False)  # fmt: skip
def fs42_band10(p, c):
    return _fs42_band(p, c, -0.10, 0.10)


@_fs42("__knife", "Short leg: -1 where the close of t-1 is more than 20% below the anchor (the "
       "firm paid far more than today's price), 0 for other anchor names", gated=False)  # fmt: skip
def fs42_knife(p, c):
    return _fs42_band(p, c, 0.20, np.inf, sign=-1.0)


@_fs42("__int_near", "Blend: mean of the cross-sectional ranks of buyback_ttm / mcap and of "
       "-|gap|, among anchor names")  # fmt: skip
def fs42_int_near(p, c):
    g = _fs42_gap(p, c)
    m = np.isfinite(g)
    it = np.clip(_fs42_int(p, c), 0.0, 0.2)
    a = ops.cs_rank(it, m & np.isfinite(it))
    b = ops.cs_rank(-np.abs(g), m)
    return ops.gate(((a + b) / 2.0).astype(np.float32), m & np.isfinite(a) & np.isfinite(b))


# FS42 third round: proximity to the anchor beats proximity to the same quarters' average close
# (__near 0.32 vs __near_avg 0.13; __band10 0.65), and the catalogue's gap is reversal (P&L
# correlation 0.96 with __ctrl_avg, 0.82 with __ctrl_r63). Is the band a plateau, does the
# side matter (just below vs just above), does it need a large buyer, and is it the buyback
# price or the recent average price?


@_fs42("__band5", "Leg: 1 where the close of t-1 is within 5% of the anchor, 0 for other "
       "anchor names", gated=False)  # fmt: skip
def fs42_band5(p, c):
    return _fs42_band(p, c, -0.05, 0.05)


@_fs42("__band15", "Leg: 1 where the close of t-1 is within 15% of the anchor, 0 for other "
       "anchor names", gated=False)  # fmt: skip
def fs42_band15(p, c):
    return _fs42_band(p, c, -0.15, 0.15)


@_fs42("__below10", "Leg: 1 where the close of t-1 is 0-10% below the anchor (the firm paid a "
       "little more than today's price), 0 for other anchor names", gated=False)  # fmt: skip
def fs42_below10(p, c):
    return _fs42_band(p, c, 0.0, 0.10)


@_fs42("__above10", "Leg: 1 where the close of t-1 is 0-10% above the anchor, 0 for other "
       "anchor names", gated=False)  # fmt: skip
def fs42_above10(p, c):
    return _fs42_band(p, c, -0.10, 0.0)


@_fs42("__band10_avg", "Control: __band10 with the anchor replaced by the mean log close of the "
       "same quarters (same names)", gated=False)  # fmt: skip
def fs42_band10_avg(p, c):
    g = _fs42_gap(p, c, kind="avg")
    with np.errstate(invalid="ignore"):
        s = np.where((g > -0.10) & (g <= 0.10), 1.0, 0.0)
    return np.where(np.isfinite(_fs42_anc(p, c)) & np.isfinite(g), s, np.nan).astype(np.float32)


@_fs42("__band10_big", "__band10 among firms buying at least 1% of market cap a year "
       "(buyback_ttm / mcap >= 1%); other names out", gated=False)  # fmt: skip
def fs42_band10_big(p, c):
    s = _fs42_band(p, c, -0.10, 0.10)
    with np.errstate(invalid="ignore"):
        return np.where(_fs42_int(p, c) >= 0.01, s, np.nan).astype(np.float32)


# --------------------------------------------------------------------------- FS77 cfo_reclass_up
# FS77 ``cfo_reclass_up``: a prior-period operating cash flow that is higher in a later filing's
# comparative column than when first reported, with net income for the same period unchanged,
# marks a firm moving items into operating cash flow (Lee 2012, classification shifting).
# Upward recasts are scored negative. Report: docs/alpha_research/reports/fu_structure/FS77.md.
#
# Vintages (``facts.parquet``, original 10-K/10-Q/10-KT/10-QT only): one value per filing and
# period (the winning tag, lowest ``prio``). first(x, p) = the value in the earliest filing that
# reported period p (same ``start`` and ``end``); the revision of p is counted once, at the first
# later filing A whose value (same tag) differs. Every quantity of an event is read from filings
# filed on or before A: the first report of p, first-reported total assets at p's end (or the
# latest balance sheet before it, within 100 days), net income for p in A and as first
# reported. An event is known at A's ``filed`` + 1 calendar day (``known``) or by the
# acceptance rule (``known_acc``: the acceptance day if accepted before the 15:30 cutoff,
# never before ``filed``). Period ends on or after their filing date are dropped.
# Look-back (decision 12): an event counts at session t only if the first report of its period
# was filed within 1,008 sessions (1,460 calendar days, conservatively 1,400) of t.

_FS77_FORMS = ("10-K", "10-Q", "10-KT", "10-QT")
_FS77_MASK = ((date(2016, 12, 16), date(2018, 12, 15)),)  # fiscal-year starts: ASU 2016-09/15/18
_FS77_MASK16 = (date(2015, 12, 16), date(2018, 12, 15))  # also FY2016 (early adopters)
_FS77_KMIN = 10  # fewest event names for a session to hold a book
_FS77_CAPDAYS = 1400  # calendar days from the first report of p to the session (< 1,008 sessions)
_FS77_FR: dict = {}


def _fs77_vint(items: list[str], cut: date | None = None) -> pl.DataFrame:
    """One row per (cik, item, start, end, accn): the winning tag's value in that filing."""
    from veyra.sec.fundamentals import FACTS_PATH

    lf = pl.scan_parquet(FACTS_PATH).filter(
        pl.col("item").is_in(items) & pl.col("form").is_in(_FS77_FORMS)
    )
    if cut is not None:
        lf = lf.filter(pl.col("filed") < cut)
    f = (
        lf.select("cik", "item", "prio", "tag", "start", "end", "val", "form", "accn", "filed")
        .filter(pl.col("end") < pl.col("filed"))
        .collect()
    )
    return f.sort("prio").unique(["cik", "item", "start", "end", "accn"], keep="first")


def _fs77_frame(cut: date | None = None) -> pl.DataFrame:
    """One row per revised (cik, period) of ``cfo``: the first later original filing A whose
    value (same tag as the first report) differs from the first report. Columns: ``cik``,
    ``start``, ``end``, ``days`` (period length), ``accn``, ``form`` (of A), ``filed`` (A),
    ``f0`` (first report's filing date), ``v0`` (first-reported cfo), ``d`` (A's value - v0),
    ``at0`` (first-reported assets at p's end, else the latest within 100 days before it,
    filed by A), ``dni`` (net income for p in A - as first reported, same tag; null if
    either is missing), ``fys`` (fiscal-year start of A: the start of A's latest-ending cfo
    period), ``known`` (filed + 1 day) and ``known_acc`` (the acceptance rule)."""
    from veyra.research.alphas.dx._ev_filing import FILINGS_PATH, known_expr

    v = _fs77_vint(["cfo", "net_income", "assets"], cut)
    key = ["cik", "start", "end"]

    def firsts(it: str) -> pl.DataFrame:
        x = v.filter(pl.col("item") == it).sort("filed", "accn")
        return x.unique(key, keep="first", maintain_order=True)

    cf = v.filter((pl.col("item") == "cfo") & pl.col("start").is_not_null())
    c0 = (
        firsts("cfo")
        .filter(pl.col("start").is_not_null())
        .select(
            *key,
            pl.col("val").alias("v0"),
            pl.col("tag").alias("tag0"),
            pl.col("filed").alias("f0"),
        )
    )
    rv = (
        cf.join(c0, on=key, how="inner")
        .filter((pl.col("filed") > pl.col("f0")) & (pl.col("tag") == pl.col("tag0")))
        .with_columns((pl.col("val") - pl.col("v0")).alias("d"))
        .filter(pl.col("d").abs() > pl.max_horizontal(pl.lit(1.0), 1e-6 * pl.col("v0").abs()))
        .sort("filed", "accn")
        .unique(key, keep="first", maintain_order=True)
        .select(*key, "accn", "form", "filed", "f0", "v0", "d")
    )
    # net income for p in A and as first reported (same tag)
    ni = v.filter((pl.col("item") == "net_income") & pl.col("start").is_not_null())
    n0 = firsts("net_income").select(
        *key, pl.col("val").alias("n0"), pl.col("tag").alias("ntag0"), pl.col("filed").alias("nf0")
    )
    na = ni.select(*key, "accn", pl.col("val").alias("na"), pl.col("tag").alias("ntag"))
    rv = (
        rv.join(na, on=[*key, "accn"], how="left")
        .join(n0, on=key, how="left")
        .with_columns(
            pl.when((pl.col("ntag") == pl.col("ntag0")) & (pl.col("nf0") <= pl.col("filed")))
            .then(pl.col("na") - pl.col("n0"))
            .alias("dni")
        )
    )
    # first-reported total assets at p's end (or the latest balance sheet within 100 days
    # before it), from a filing filed no later than A
    at = (
        firsts("assets")
        .filter(pl.col("start").is_null() & (pl.col("val") > 0))
        .select("cik", pl.col("end").alias("at_end"), pl.col("val").alias("at0"),
                pl.col("filed").alias("at_f"))
        .sort("at_end")
    )  # fmt: skip
    rv = (
        rv.sort("end")
        .join_asof(
            at, left_on="end", right_on="at_end", by="cik", strategy="backward", tolerance="100d"
        )  # fmt: skip
        .with_columns(pl.when(pl.col("at_f") <= pl.col("filed")).then(pl.col("at0")).alias("at0"))
    )
    # fiscal-year start of A: the start of its latest-ending cfo period
    fy = (
        cf.sort("end", "start", descending=[True, False])
        .unique("accn", keep="first")
        .select("accn", pl.col("start").alias("fys"))
    )
    acc = (
        pl.scan_parquet(FILINGS_PATH)
        .select("accn", "accepted")
        .collect()
        .unique("accn", keep="first")
    )
    rv = (
        rv.join(fy, on="accn", how="left")
        .join(acc, on="accn", how="left")
        .with_columns(
            (pl.col("filed") + pl.duration(days=1)).alias("known"),
            known_expr().alias("known_acc"),
            (pl.col("end") - pl.col("start")).dt.total_days().alias("days"),
        )
    )
    return rv.select(
        "cik", "start", "end", "days", "accn", "form", "filed", "f0", "v0", "d", "at0", "dni",
        "fys", "known", "known_acc",
    ).sort("cik", "known", "end")  # fmt: skip


def _fs77_fr() -> pl.DataFrame:
    if "fr" not in _FS77_FR:
        _FS77_FR["fr"] = _fs77_frame()
    return _FS77_FR["fr"]


def _fs77_events(
    thr: float = 0.0025, rel: float = 0.02, nit: float | None = 0.0005, mask: str = "std",
    up_w: float = 1.0, dn_w: float = 0.25, how: str = "size", per: str = "period",
    av: str = "known", maxage: int = 1035, plen: str = "all",
) -> pl.DataFrame:  # fmt: skip
    """Events of the frame as (cik, known, v). rc = d / at0, rn = dni / at0. Upward event: rc >
    ``thr`` and d > ``rel`` x |v0|; downward: the mirror image; both need |rn| < ``nit``
    (``None``: no net-income condition). ``mask``: "std" drops filings whose fiscal year starts
    in the ASU 2016-09/15/18 adoption years, "fy16" also FY2016, "none" keeps all. Value: -rc x
    ``up_w`` up and +|rc| x ``dn_w`` down (``how`` "size"), or -``up_w`` / +``dn_w`` ("count").
    ``per`` "filing" keeps one value per filing (the largest in size). ``maxage``: calendar
    days from the first report of the period to the event's known date (the look-back cap
    with the score's window). ``plen``: "all" periods, "ann" annual periods only (over 300
    days), "int" interim periods only (10-Q quarters and year-to-date, up to 300 days)."""
    fr = _fs77_fr()
    rc = pl.col("d") / pl.col("at0")
    rn = pl.col("dni") / pl.col("at0")
    r = pl.col("d") / pl.col("v0").abs()
    up = (rc > thr) & (r > rel)
    dn = (rc < -thr) & (r < -rel)
    ok = pl.col("at0").is_not_null()
    if nit is not None:
        ok = ok & (rn.abs() < nit).fill_null(False)
    if mask != "none":
        lo, hi = _FS77_MASK16 if mask == "fy16" else _FS77_MASK[0]
        ok = ok & ~pl.col("fys").is_between(lo, hi).fill_null(False)
    if plen != "all":
        ok = ok & ((pl.col("days") > 300) if plen == "ann" else (pl.col("days") <= 300))
    ok = ok & ((pl.col(av) - pl.col("f0")).dt.total_days() <= maxage)
    if how == "size":
        val = pl.when(up).then(-rc * up_w).when(dn).then(-rc * dn_w).otherwise(0.0)
    else:
        val = pl.when(up).then(-up_w).when(dn).then(dn_w).otherwise(0.0)
    e = fr.filter(ok).with_columns(val.alias("v"), pl.col(av).alias("kn")).filter(pl.col("v") != 0)
    if per == "filing":
        e = (
            e.with_columns(pl.col("v").abs().alias("_a"))
            .sort("_a", descending=True)
            .unique(["cik", "accn"], keep="first")
        )
    return e.select("cik", pl.col("kn").alias("known"), "v")


def _fs77_key(kw: dict) -> str:
    return "_".join(f"{k}{kw[k]}" for k in sorted(kw))


def _fs77_ev(p, c: Ctx, **kw) -> np.ndarray:
    """(T, N) sum of event values placed on the first session on or after their known date,
    through the CIK history (0 elsewhere)."""

    def f():
        from veyra.research.alphas.dx import _ev_common as E

        ev = E.with_security(_fs77_events(**kw), "cik")
        r = E.rows(p, ev["known"].to_numpy())
        cc = E.cols(p, ev["security_id"].to_list())
        return E.scatter(p, r, cc, ev["v"].to_numpy())

    return c.get(f"r2fs77_ev_{_fs77_key(kw)}", f, double=True)


def _fs77_maxage(w: int) -> int:
    """Calendar days allowed between a period's first report and the event, so that a score
    summing events over ``w`` sessions reads nothing filed more than about 1,400 days (under
    1,008 sessions) before the session."""
    return _FS77_CAPDAYS - int(np.ceil(w * 1.46))


def _fs77_sum(
    p, c: Ctx, w: int = 252, clip: float = 0.05, kmin: int = _FS77_KMIN, **kw
) -> np.ndarray:
    """Sum of event values known in the last ``w`` sessions (rows t-w+1..t), clipped to
    +-``clip``. Universe names without an event in the window: 0 where ``cfo_ttm`` is known,
    NaN otherwise; sessions where fewer than ``kmin`` names (at least 1) have an event: NaN
    for every name (a book of one or two event names is no signal)."""
    from veyra.research.alphas.dx import _ev_common as E

    kw.setdefault("maxage", _fs77_maxage(w))
    e = _fs77_ev(p, c, **kw)
    s = np.clip(E.box(e, w), -clip, clip)
    on = s != 0
    have = c.univ & (np.isfinite(c.fund("cfo_ttm")) | on)
    out = np.where(have, s, np.nan)
    out[(on & have).sum(axis=1) < max(kmin, 1)] = np.nan
    return out.astype(np.float32)


def _fs77(name: str, desc: str, **kw):
    return alpha(f"r2_fs77_cfo_reclass_up{name}", FAMILY, "FS77", desc, horizon="3-12m", **kw)


@_fs77("", "Sum over the last 252 sessions of comparative-column recasts of a prior period's "
       "operating cash flow with net income unchanged (|dNI| < 0.05% of assets): -rc for "
       "upward recasts (rc = (restated - first-reported cfo) / first-reported assets > 0.25% "
       "and > 2% of |first cfo|), +0.25|rc| for downward ones; ASU 2016-09/15/18 adoption "
       "years masked; clipped +-0.05; known at filed + 1; other names 0")  # fmt: skip
def fs77_main(p, c):
    return _fs77_sum(p, c)


@_fs77("__w126", "As the main score, events of the last 126 sessions")
def fs77_w126(p, c):
    return _fs77_sum(p, c, w=126)


@_fs77("__w504", "As the main score, events of the last 504 sessions (periods first reported "
       "within 670 days of the recast, for the look-back cap)")  # fmt: skip
def fs77_w504(p, c):
    return _fs77_sum(p, c, w=504)


@_fs77("__t10", "As the main score, event threshold 0.1% of assets")
def fs77_t10(p, c):
    return _fs77_sum(p, c, thr=0.001)


@_fs77("__t50", "As the main score, event threshold 0.5% of assets")
def fs77_t50(p, c):
    return _fs77_sum(p, c, thr=0.005)


@_fs77("__up", "Upward leg only: -rc for upward recasts, other names 0")
def fs77_up(p, c):
    return _fs77_sum(p, c, dn_w=0.0)


@_fs77("__down", "Downward leg only: +|rc| for downward recasts (the mirror image), other "
       "names 0")  # fmt: skip
def fs77_down(p, c):
    return _fs77_sum(p, c, up_w=0.0, dn_w=1.0)


@_fs77("__cnt", "Count of events instead of size: -1 per upward, +0.25 per downward recast "
       "in the last 252 sessions (clipped +-3)")  # fmt: skip
def fs77_cnt(p, c):
    return _fs77_sum(p, c, how="count", clip=3.0)


@_fs77("__nomask", "As the main score without the adoption mask (shows the mechanical "
       "2017-2018 recasts)")  # fmt: skip
def fs77_nomask(p, c):
    return _fs77_sum(p, c, mask="none")


@_fs77("__mask16", "As the main score, the mask also covering fiscal years starting in 2016 "
       "(early adopters of ASU 2016-09)")  # fmt: skip
def fs77_mask16(p, c):
    return _fs77_sum(p, c, mask="fy16")


@_fs77("__filing", "One value per filing (the largest recast in size) instead of one per "
       "period: a reclass recasts the prior-year YTD in each 10-Q and the prior years in "
       "the 10-K, so the main score counts it up to 4-5 times")  # fmt: skip
def fs77_filing(p, c):
    return _fs77_sum(p, c, per="filing")


@_fs77("__anyni", "As the main score without the net-income condition: every cash-flow recast, "
       "restatements included")  # fmt: skip
def fs77_anyni(p, c):
    return _fs77_sum(p, c, nit=None)


@_fs77("__acc", "As the main score, events known by the acceptance rule (accepted before "
       "15:30: that day)")  # fmt: skip
def fs77_acc(p, c):
    return _fs77_sum(p, c, av="known_acc")


@_fs77("__z", "The main score with a winsorised z transform", transform="z")
def fs77_z(p, c):
    return _fs77_sum(p, c)


@_fs77("__ann", "As the main score, annual periods only (10-K prior years)")
def fs77_ann(p, c):
    return _fs77_sum(p, c, plen="ann")


@_fs77("__ev63", "As the main score, events of the last 63 sessions (a fast reaction)")
def fs77_ev63(p, c):
    return _fs77_sum(p, c, w=63)


def _fs77_ratio(c: Ctx, a: str, b: str = "assets") -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        x = c.fund(a) / np.where(c.fund(b) > 0, c.fund(b), np.nan)
    return x.astype(np.float32)


def _fs77_acc_ratio(c: Ctx) -> np.ndarray:
    """(net_income_ttm - cfo_ttm) / assets: accruals."""
    with np.errstate(invalid="ignore", divide="ignore"):
        x = (c.fund("net_income_ttm") - c.fund("cfo_ttm")) / np.where(
            c.fund("assets") > 0, c.fund("assets"), np.nan
        )
    return x.astype(np.float32)


def _fs77_on_half(p, c: Ctx, x: np.ndarray, high: bool) -> np.ndarray:
    """The main score kept for event names where ``x`` is above (``high``) or below the
    universe median of the session; other event names 0."""
    s = _fs77_sum(p, c)
    med = np.nanmedian(np.where(c.univ & np.isfinite(x), x, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        keep = (x > med) if high else (x < med)
    out = np.where((s != 0) & ~keep, np.float32(0.0), s)
    out[(np.nan_to_num(out) != 0).sum(axis=1) < _FS77_KMIN] = np.nan
    return out.astype(np.float32)


@_fs77("__lev", "The main score only for event firms with liabilities / assets above the "
       "session's universe median (other event names 0)")  # fmt: skip
def fs77_lev(p, c):
    return _fs77_on_half(p, c, _fs77_ratio(c, "liabilities"), True)


@_fs77("__lowcfo", "The main score only for event firms with accruals (net_income_ttm - "
       "cfo_ttm) / assets above the universe median: low CFO relative to net income")  # fmt: skip
def fs77_lowcfo(p, c):
    return _fs77_on_half(p, c, _fs77_acc_ratio(c), True)


@_fs77("__ctrl_cfo", "Control: cfo_ttm / assets (clipped +-0.5), whole universe: the plain "
       "operating-cash-flow level")  # fmt: skip
def fs77_ctrl_cfo(p, c):
    return np.clip(_fs77_ratio(c, "cfo_ttm"), -0.5, 0.5)


@_fs77("__ctrl_acc", "Control: -(net_income_ttm - cfo_ttm) / assets (clipped +-0.5), whole "
       "universe: low accruals long")  # fmt: skip
def fs77_ctrl_acc(p, c):
    return -np.clip(_fs77_acc_ratio(c), -0.5, 0.5)


@_fs77("__res", "The main score residualised among event names on accruals and on cfo_ttm / "
       "assets (each session; other names 0)")  # fmt: skip
def fs77_res(p, c):
    from veyra.research.alphas.dx import _ev_common as E

    s = _fs77_sum(p, c).astype(np.float64)
    m = np.isfinite(s)
    for x in (_fs77_acc_ratio(c), _fs77_ratio(c, "cfo_ttm")):
        x = np.clip(x, -0.5, 0.5).astype(np.float64)
        s = E.resid_events(s, np.where(np.isfinite(x), x, 0.0), m)
    s[~(np.nan_to_num(s) != 0).any(axis=1)] = np.nan
    return s.astype(np.float32)


# FS77 second round, after the first results and an event study (scratch ``event2.py``):
# (1) the first main had sessions with only 1-3 live event names (the 2018-19 edge of the
# adoption mask), where one name took 30% of the book: a session now needs 10 event names
# (``__nofloor`` keeps the catalogue's formula without the floor). (2) Upward recasts first
# shown in a 10-Q (prior-year quarter or year to date) drift down (-8% market-adjusted over
# 252 sessions, t -3.2); upward recasts of prior years in a 10-K drift up (+6%, t +2.8), so
# the two cancel in the main. Interim-period recasts are tested on their own.


@_fs77("__nofloor", "The catalogue formula as first run: the main score without the 10-name "
       "floor (any session with one event name holds a book)")  # fmt: skip
def fs77_nofloor(p, c):
    return _fs77_sum(p, c, kmin=1)


@_fs77("__q", "As the main score, interim periods only: recasts of a prior-year quarter or "
       "year to date first shown in a 10-Q")  # fmt: skip
def fs77_q(p, c):
    return _fs77_sum(p, c, plen="int")


@_fs77("__q_up", "Interim periods, upward leg only (-rc), other names 0")
def fs77_q_up(p, c):
    return _fs77_sum(p, c, plen="int", dn_w=0.0)


@_fs77("__q_cnt", "Interim periods, counts: -1 per upward, +0.25 per downward recast "
       "(clipped +-3)")  # fmt: skip
def fs77_q_cnt(p, c):
    return _fs77_sum(p, c, plen="int", how="count", clip=3.0)


@_fs77("__q_sym", "Interim periods, both legs at full weight: -rc for every recast (the "
       "downward leg at 1 instead of 0.25)")  # fmt: skip
def fs77_q_sym(p, c):
    return _fs77_sum(p, c, plen="int", dn_w=1.0)


@_fs77("__q_w378", "Interim periods, events of the last 378 sessions")
def fs77_q_w378(p, c):
    return _fs77_sum(p, c, plen="int", w=378)


@_fs77("__q_w126", "Interim periods, events of the last 126 sessions")
def fs77_q_w126(p, c):
    return _fs77_sum(p, c, plen="int", w=126)


@_fs77("__q_t10", "Interim periods, threshold 0.1% of assets")
def fs77_q_t10(p, c):
    return _fs77_sum(p, c, plen="int", thr=0.001)


@_fs77("__q_t50", "Interim periods, threshold 0.5% of assets")
def fs77_q_t50(p, c):
    return _fs77_sum(p, c, plen="int", thr=0.005)


@_fs77("__q_vs", "Interim periods, sized by inverse volatility", scale="vol")
def fs77_q_vs(p, c):
    return _fs77_sum(p, c, plen="int")


@_fs77("__q_res", "Interim periods, residualised among event names on accruals and on "
       "cfo_ttm / assets (other names 0)")  # fmt: skip
def fs77_q_res(p, c):
    from veyra.research.alphas.dx import _ev_common as E

    s = _fs77_sum(p, c, plen="int").astype(np.float64)
    m = np.isfinite(s)
    for x in (_fs77_acc_ratio(c), _fs77_ratio(c, "cfo_ttm")):
        x = np.clip(x, -0.5, 0.5).astype(np.float64)
        s = E.resid_events(s, np.where(np.isfinite(x), x, 0.0), m)
    s[~(np.nan_to_num(s) != 0).any(axis=1)] = np.nan
    return s.astype(np.float32)


@_fs77("__ann_up", "Annual periods (10-K prior years), upward leg only, catalogue sign (-rc): "
       "the event study says these drift up, so expect a negative Sharpe")  # fmt: skip
def fs77_ann_up(p, c):
    return _fs77_sum(p, c, plen="ann", dn_w=0.0)


# FS77 third round: the interim upward leg (__q_up) is the strongest reading. Its plateau over
# window and threshold, whether the net-income condition and the mask matter for it, its
# binary form, and the same leg with the plain CFO level and accruals removed.


def _fs77_qup(p, c: Ctx, **kw) -> np.ndarray:
    return _fs77_sum(p, c, plen="int", dn_w=0.0, **kw)


@_fs77("__q_up_w126", "Interim upward leg, events of the last 126 sessions")
def fs77_q_up_w126(p, c):
    return _fs77_qup(p, c, w=126)


@_fs77("__q_up_w378", "Interim upward leg, events of the last 378 sessions")
def fs77_q_up_w378(p, c):
    return _fs77_qup(p, c, w=378)


@_fs77("__q_up_t10", "Interim upward leg, threshold 0.1% of assets")
def fs77_q_up_t10(p, c):
    return _fs77_qup(p, c, thr=0.001)


@_fs77("__q_up_t50", "Interim upward leg, threshold 0.5% of assets")
def fs77_q_up_t50(p, c):
    return _fs77_qup(p, c, thr=0.005)


@_fs77("__q_up_anyni", "Interim upward leg without the net-income condition")
def fs77_q_up_anyni(p, c):
    return _fs77_qup(p, c, nit=None)


@_fs77("__q_up_nomask", "Interim upward leg without the adoption mask")
def fs77_q_up_nomask(p, c):
    return _fs77_qup(p, c, mask="none")


@_fs77("__q_up_cnt", "Interim upward leg, binary: -1 per upward recast in the window (clipped "
       "at -3)")  # fmt: skip
def fs77_q_up_cnt(p, c):
    return _fs77_qup(p, c, how="count", clip=3.0)


@_fs77("__q_up_res", "Interim upward leg residualised among event names on accruals and on "
       "cfo_ttm / assets (other names 0)")  # fmt: skip
def fs77_q_up_res(p, c):
    from veyra.research.alphas.dx import _ev_common as E

    s = _fs77_qup(p, c).astype(np.float64)
    m = np.isfinite(s)
    for x in (_fs77_acc_ratio(c), _fs77_ratio(c, "cfo_ttm")):
        x = np.clip(x, -0.5, 0.5).astype(np.float64)
        s = E.resid_events(s, np.where(np.isfinite(x), x, 0.0), m)
    s[(np.nan_to_num(s) != 0).sum(axis=1) < _FS77_KMIN] = np.nan
    return s.astype(np.float32)


@_fs77("__q_up_acc", "Interim upward leg, events known by the acceptance rule")
def fs77_q_up_acc(p, c):
    return _fs77_qup(p, c, av="known_acc")


# --------------------------------------------------------------------------- FS78 opinc_reclass_shift
# FS78 ``opinc_reclass_shift``: a prior-period operating income that is higher in a later
# filing's comparative column than when first reported, with revenue and net income for the
# same period unchanged, means costs were moved below the operating line (McVay 2006,
# classification shifting). Upward recasts are scored negative, downward ones mildly positive.
# Report: docs/alpha_research/reports/fu_structure/FS78.md.
#
# Vintages as FS77 (``_fs77_vint``: original 10-K/10-Q/10-KT/10-QT, the winning tag per filing
# and period, period ends on or after the filing date dropped). The revision of ``op_income``
# (one tag) for period p is counted once, at the first later filing A whose value differs from
# the first report. Revenue and net income of p are compared as A shows them against their
# first report (any tag: a tag switch with an unchanged value is no recast; a switch with a
# changed value fails the condition), both first reports filed on or before A. ro, rr, rn =
# the revisions of operating income, revenue and net income over |first-reported revenue|.
# Known at A's ``filed`` + 1 day (``known``) or by the acceptance rule (``known_acc``).
# Adoption mask: filings whose fiscal year (the start of A's latest-ending, longest op_income
# period) starts 2017-12-16 to 2018-12-15 (ASU 2017-07 pension cost, ASC 606).
# Look-back (decision 12): as FS77, an event counts at t only if its period's first report was
# filed within 1,400 calendar days of t (``_fs77_maxage``).

_FS78_MASK = (date(2017, 12, 16), date(2018, 12, 15))  # fiscal-year starts: ASU 2017-07, ASC 606
_FS78_MASK17 = (date(2016, 12, 16), date(2018, 12, 15))  # also FY2017 (early adopters)
_FS78_KMIN = 10  # fewest event names for a session to hold a book
_FS78_FR: dict = {}


def _fs78_frame(item: str = "op_income", cut: date | None = None) -> pl.DataFrame:
    """One row per revised (cik, period) of ``item``: the first later original filing A whose
    value (same tag as the first report) differs from the first report. Columns: ``cik``,
    ``start``, ``end``, ``days``, ``accn``, ``form``, ``filed`` (A), ``f0`` (first report's
    filing date), ``v0`` (first-reported item), ``d`` (A's value - v0), ``r0`` (first-reported
    revenue of p), ``dr`` and ``dn`` (revenue and net income of p in A - as first reported;
    null if either is missing or a first report is filed after A), ``fys``, ``known`` and
    ``known_acc``."""
    from veyra.research.alphas.dx._ev_filing import FILINGS_PATH, known_expr

    v = _fs77_vint([item, "revenue", "net_income"], cut).filter(pl.col("start").is_not_null())
    key = ["cik", "start", "end"]

    def firsts(it: str) -> pl.DataFrame:
        x = v.filter(pl.col("item") == it).sort("filed", "accn")
        return x.unique(key, keep="first", maintain_order=True)

    ox = v.filter(pl.col("item") == item)
    o0 = firsts(item).select(
        *key, pl.col("val").alias("v0"), pl.col("tag").alias("tag0"), pl.col("filed").alias("f0")
    )
    rv = (
        ox.join(o0, on=key, how="inner")
        .filter((pl.col("filed") > pl.col("f0")) & (pl.col("tag") == pl.col("tag0")))
        .with_columns((pl.col("val") - pl.col("v0")).alias("d"))
        .filter(pl.col("d").abs() > pl.max_horizontal(pl.lit(1.0), 1e-6 * pl.col("v0").abs()))
        .sort("filed", "accn")
        .unique(key, keep="first", maintain_order=True)
        .select(*key, "accn", "form", "filed", "f0", "v0", "d")
    )
    for it, nm in (("revenue", "r"), ("net_income", "n")):
        a = v.filter(pl.col("item") == it).select(*key, "accn", pl.col("val").alias(f"{nm}a"))
        f0 = firsts(it).select(
            *key, pl.col("val").alias(f"{nm}0"), pl.col("filed").alias(f"{nm}f0")
        )
        ok = pl.col(f"{nm}f0") <= pl.col("filed")
        rv = (
            rv.join(a, on=[*key, "accn"], how="left")
            .join(f0, on=key, how="left")
            .with_columns(
                pl.when(ok).then(pl.col(f"{nm}a") - pl.col(f"{nm}0")).alias(f"d{nm}"),
                pl.when(ok).then(pl.col(f"{nm}0")).alias(f"{nm}0"),
            )
        )
    fy = (
        ox.sort("end", "start", descending=[True, False])
        .unique("accn", keep="first")
        .select("accn", pl.col("start").alias("fys"))
    )
    acc = (
        pl.scan_parquet(FILINGS_PATH)
        .select("accn", "accepted")
        .collect()
        .unique("accn", keep="first")
    )
    rv = (
        rv.join(fy, on="accn", how="left")
        .join(acc, on="accn", how="left")
        .with_columns(
            (pl.col("filed") + pl.duration(days=1)).alias("known"),
            known_expr().alias("known_acc"),
            (pl.col("end") - pl.col("start")).dt.total_days().alias("days"),
        )
    )
    return rv.select(
        "cik", "start", "end", "days", "accn", "form", "filed", "f0", "v0", "d", "r0", "dr",
        "dn", "fys", "known", "known_acc",
    ).sort("cik", "known", "end")  # fmt: skip


def _fs78_fr(item: str = "op_income") -> pl.DataFrame:
    if item not in _FS78_FR:
        _FS78_FR[item] = _fs78_frame(item)
    return _FS78_FR[item]


def _fs78_events(
    item: str = "op_income", thr: float = 0.002, rrt: float = 0.005, nit: float | None = 0.001,
    mask: str = "std", up_w: float = 1.0, dn_w: float = 0.25, how: str = "size",
    per: str = "period", av: str = "known", maxage: int = 1035, plen: str = "all",
    src: str = "all",
) -> pl.DataFrame:  # fmt: skip
    """Events as (cik, known, v). ro = d / |r0|, rr = dr / |r0|, rn = dn / |r0|. Upward event:
    ro > ``thr``; downward: ro < -``thr``; both need |rr| < ``rrt`` (not a discontinued-
    operations recast) and |rn| < ``nit`` (``None``: no net-income condition). ``mask``: "std"
    drops filings whose fiscal year starts in the ASU 2017-07 / ASC 606 adoption year, "fy17"
    also FY2017, "none" keeps all, "only" keeps only the adoption-year filings. Value: -ro x ``up_w`` up and +|ro| x ``dn_w`` down (``how``
    "size") or -``up_w`` / +``dn_w`` ("count"). ``per`` "filing": one value per filing (the
    largest). ``maxage``: calendar days from the period's first report to the known date.
    ``plen``: "all", "ann" (periods over 300 days, 10-K prior years) or "int" (quarters and
    year to date, up to 300 days). ``src``: "all", "10q" (recast first shown in a 10-Q) or
    "10k" (in a 10-K)."""
    fr = _fs78_fr(item)
    rab = pl.col("r0").abs()
    ro = pl.col("d") / rab
    rr = pl.col("dr") / rab
    rn = pl.col("dn") / rab
    up = ro > thr
    dn = ro < -thr
    ok = (rab > 0).fill_null(False) & (rr.abs() < rrt).fill_null(False)
    if nit is not None:
        ok = ok & (rn.abs() < nit).fill_null(False)
    if mask == "only":
        ok = ok & pl.col("fys").is_between(*_FS78_MASK).fill_null(False)
    elif mask != "none":
        lo, hi = _FS78_MASK17 if mask == "fy17" else _FS78_MASK
        ok = ok & ~pl.col("fys").is_between(lo, hi).fill_null(False)
    if plen != "all":
        ok = ok & ((pl.col("days") > 300) if plen == "ann" else (pl.col("days") <= 300))
    if src != "all":
        ok = ok & pl.col("form").is_in(["10-Q", "10-QT"] if src == "10q" else ["10-K", "10-KT"])
    ok = ok & ((pl.col(av) - pl.col("f0")).dt.total_days() <= maxage)
    if how == "size":
        val = pl.when(up).then(-ro * up_w).when(dn).then(-ro * dn_w).otherwise(0.0)
    else:
        val = pl.when(up).then(-up_w).when(dn).then(dn_w).otherwise(0.0)
    e = fr.filter(ok).with_columns(val.alias("v"), pl.col(av).alias("kn")).filter(pl.col("v") != 0)
    if per == "filing":
        e = (
            e.with_columns(pl.col("v").abs().alias("_a"))
            .sort("_a", descending=True)
            .unique(["cik", "accn"], keep="first")
        )
    return e.select("cik", pl.col("kn").alias("known"), "v")


def _fs78_ev(p, c: Ctx, **kw) -> np.ndarray:
    """(T, N) sum of event values on the first session on or after their known date."""

    def f():
        from veyra.research.alphas.dx import _ev_common as E

        ev = E.with_security(_fs78_events(**kw), "cik")
        r = E.rows(p, ev["known"].to_numpy())
        cc = E.cols(p, ev["security_id"].to_list())
        return E.scatter(p, r, cc, ev["v"].to_numpy())

    return c.get(f"r2fs78_ev_{_fs77_key(kw)}", f, double=True)


def _fs78_sum(
    p, c: Ctx, w: int = 252, clip: float = 0.05, kmin: int = _FS78_KMIN, **kw
) -> np.ndarray:
    """Sum of event values known in the last ``w`` sessions, clipped to +-``clip``. Universe
    names without an event: 0 where ``op_income_ttm`` is known, NaN otherwise; sessions where
    fewer than ``kmin`` names have an event: NaN for every name."""
    from veyra.research.alphas.dx import _ev_common as E

    kw.setdefault("maxage", _fs77_maxage(w))
    s = np.clip(E.box(_fs78_ev(p, c, **kw), w), -clip, clip)
    on = s != 0
    have = c.univ & (np.isfinite(c.fund("op_income_ttm")) | on)
    out = np.where(have, s, np.nan)
    out[(on & have).sum(axis=1) < max(kmin, 1)] = np.nan
    return out.astype(np.float32)


def _fs78(name: str, desc: str, **kw):
    return alpha(f"r2_fs78_opinc_reclass_shift{name}", FAMILY, "FS78", desc, horizon="3-12m", **kw)


@_fs78("", "Sum over the last 252 sessions of comparative-column recasts of a prior period's "
       "operating income with revenue and net income unchanged (|dRev| < 0.5%, |dNI| < 0.1% "
       "of first-reported revenue): -ro for upward recasts (ro = (restated - first-reported "
       "op_income) / |first-reported revenue| > 0.2%), +0.25|ro| for downward ones; ASU "
       "2017-07 / ASC 606 adoption year masked; clipped +-0.05; known at filed + 1; other "
       "names 0; sessions with under 10 event names NaN")  # fmt: skip
def fs78_main(p, c):
    return _fs78_sum(p, c)


@_fs78("__nofloor", "The catalogue formula without the 10-name floor")
def fs78_nofloor(p, c):
    return _fs78_sum(p, c, kmin=1)


@_fs78("__w126", "As the main score, events of the last 126 sessions")
def fs78_w126(p, c):
    return _fs78_sum(p, c, w=126)


@_fs78("__w504", "As the main score, events of the last 504 sessions (periods first reported "
       "within 664 days of the recast, for the look-back cap)")  # fmt: skip
def fs78_w504(p, c):
    return _fs78_sum(p, c, w=504)


@_fs78("__t10", "As the main score, event threshold 0.1% of revenue")
def fs78_t10(p, c):
    return _fs78_sum(p, c, thr=0.001)


@_fs78("__t50", "As the main score, event threshold 0.5% of revenue")
def fs78_t50(p, c):
    return _fs78_sum(p, c, thr=0.005)


@_fs78("__up", "Upward leg only: -ro for upward recasts, other names 0")
def fs78_up(p, c):
    return _fs78_sum(p, c, dn_w=0.0)


@_fs78("__down", "Downward leg only: +|ro| for downward recasts, other names 0")
def fs78_down(p, c):
    return _fs78_sum(p, c, up_w=0.0, dn_w=1.0)


@_fs78("__cnt", "Count of events: -1 per upward, +0.25 per downward recast (clipped +-3)")
def fs78_cnt(p, c):
    return _fs78_sum(p, c, how="count", clip=3.0)


@_fs78("__filing", "One value per filing (the largest recast) instead of one per period")
def fs78_filing(p, c):
    return _fs78_sum(p, c, per="filing")


@_fs78("__anyni", "As the main score without the net-income condition")
def fs78_anyni(p, c):
    return _fs78_sum(p, c, nit=None)


@_fs78("__acc", "As the main score, events known by the acceptance rule")
def fs78_acc(p, c):
    return _fs78_sum(p, c, av="known_acc")


@_fs78("__q10", "As the main score, recasts first shown in a 10-Q only")
def fs78_q10(p, c):
    return _fs78_sum(p, c, src="10q")


@_fs78("__k10", "As the main score, recasts first shown in a 10-K only")
def fs78_k10(p, c):
    return _fs78_sum(p, c, src="10k")


@_fs78("__nomask", "As the main score without the adoption mask (keeps the mechanical ASU "
       "2017-07 pension-cost recasts)")  # fmt: skip
def fs78_nomask(p, c):
    return _fs78_sum(p, c, mask="none")


@_fs78("__mask17", "As the main score, the mask also covering fiscal years starting in 2017 "
       "(early adopters)")  # fmt: skip
def fs78_mask17(p, c):
    return _fs78_sum(p, c, mask="fy17")


@_fs78("__gp", "As the main score with gross profit in place of operating income (cost of "
       "revenue moved into operating expenses)")  # fmt: skip
def fs78_gp(p, c):
    return _fs78_sum(p, c, item="gross_profit")


def _fs78_om(c: Ctx) -> np.ndarray:
    """op_income_ttm / revenue_ttm (revenue > 0), clipped +-1: the operating margin."""
    with np.errstate(invalid="ignore", divide="ignore"):
        rev = c.fund("revenue_ttm")
        x = c.fund("op_income_ttm") / np.where(rev > 0, rev, np.nan)
    return np.clip(x, -1.0, 1.0).astype(np.float32)


def _fs78_dom(c: Ctx) -> np.ndarray:
    """Operating margin minus its value 252 sessions earlier (first-reported basis)."""
    om = _fs78_om(c)
    return (om - ops.delay(om, 252)).astype(np.float32)


def _fs78_laid(p, c: Ctx, name: str, items: list[str], num) -> np.ndarray:
    """A per-(cik, end) ratio num / revenue_ttm laid on the panel (latest period available)."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        w = D.wide([*items, "revenue_ttm"])
        av = pl.max_horizontal(*[pl.col(f"{i}__av") for i in items])
        w = w.with_columns(
            pl.when((pl.col("revenue_ttm") > 0) & pl.col("revenue_ttm__av").is_not_null())
            .then(num / pl.col("revenue_ttm"))
            .alias("x"),
            pl.max_horizontal(av, pl.col("revenue_ttm__av")).alias("avail"),
        )
        return np.clip(D.lay(p, w.filter(pl.col("x").is_not_null()))[0], -1.0, 1.0)

    return c.get(f"r2fs78_{name}", f)


def _fs78_nonop(p, c: Ctx) -> np.ndarray:
    """(op_income_ttm - pretax_income_ttm) / revenue_ttm: expense below the operating line."""
    num = pl.col("op_income_ttm") - pl.col("pretax_income_ttm")
    return _fs78_laid(p, c, "nonop", ["op_income_ttm", "pretax_income_ttm"], num)


def _fs78_spec(p, c: Ctx) -> np.ndarray:
    """(restructuring + asset impairment + goodwill impairment, TTM, missing items 0) /
    revenue_ttm, where op_income_ttm is known: special items."""
    its = ["restructuring_ttm", "asset_impairment_ttm", "goodwill_impairment_ttm"]
    num = (
        pl.when(pl.col("op_income_ttm").is_not_null())
        .then(pl.sum_horizontal(*[pl.col(i).fill_null(0.0) for i in its]))
        .otherwise(None)
    )
    return _fs78_laid(p, c, "spec", ["op_income_ttm", *its], num)


@_fs78("__ctrl_om", "Control: operating margin (op_income_ttm / revenue_ttm, clipped +-1), "
       "whole universe")  # fmt: skip
def fs78_ctrl_om(p, c):
    return _fs78_om(c)


@_fs78("__ctrl_dom", "Control: change in operating margin over 252 sessions, whole universe")
def fs78_ctrl_dom(p, c):
    return _fs78_dom(c)


@_fs78("__ctrl_nonop", "Control: minus (op_income_ttm - pretax_income_ttm) / revenue_ttm, "
       "whole universe: low expense below the operating line long")  # fmt: skip
def fs78_ctrl_nonop(p, c):
    return -_fs78_nonop(p, c)


@_fs78("__ctrl_spec", "Control: minus (restructuring + impairments, TTM) / revenue_ttm, whole "
       "universe (missing items 0 where op_income_ttm is known): low special items long")  # fmt: skip
def fs78_ctrl_spec(p, c):
    return -_fs78_spec(p, c)


def _fs78_on_half(p, c: Ctx, x: np.ndarray, high: bool, **kw) -> np.ndarray:
    """The score kept for event names where ``x`` is above (``high``) or below 0; other event
    names 0; under 10 kept names: NaN."""
    s = _fs78_sum(p, c, **kw)
    with np.errstate(invalid="ignore"):
        keep = (x > 0) if high else (x < 0)
    out = np.where((s != 0) & ~keep, np.float32(0.0), s)
    out[(np.nan_to_num(out) != 0).sum(axis=1) < _FS78_KMIN] = np.nan
    return out.astype(np.float32)


@_fs78("__mfall", "The main score only for event firms whose operating margin fell over the "
       "last 252 sessions (first-reported basis); other event names 0")  # fmt: skip
def fs78_mfall(p, c):
    return _fs78_on_half(p, c, _fs78_dom(c), False)


@_fs78("__mrise", "The main score only for event firms whose operating margin rose")
def fs78_mrise(p, c):
    return _fs78_on_half(p, c, _fs78_dom(c), True)


def _fs78_res(p, c: Ctx, **kw) -> np.ndarray:
    """The score residualised among event names on operating margin, its change and the
    below-the-line expense (other names 0; under 10 event names NaN)."""
    from veyra.research.alphas.dx import _ev_common as E

    s = _fs78_sum(p, c, **kw).astype(np.float64)
    m = np.isfinite(s)
    for x in (_fs78_om(c), _fs78_dom(c), _fs78_nonop(p, c)):
        x = x.astype(np.float64)
        s = E.resid_events(s, np.where(np.isfinite(x), x, 0.0), m)
    s[(np.nan_to_num(s) != 0).sum(axis=1) < _FS78_KMIN] = np.nan
    return s.astype(np.float32)


@_fs78("__res", "The main score residualised among event names on operating margin, its "
       "252-session change and (op_income - pretax_income) / revenue")  # fmt: skip
def fs78_res(p, c):
    return _fs78_res(p, c)


# FS78 second round, after the first results and an event study (scratch ``event.py``): the
# upward leg (the thesis) is flat as a whole (__up -0.04) and the catalogue formula earns only
# through its downward leg (__down 0.70). Split by the recasting filing, as in FS77: upward
# recasts first shown in a 10-Q drift down (prior-year quarters -5% market-adjusted over 252
# sessions, t -1.8), those shown in a 10-K drift up (+3 to +5%); downward recasts shown in a
# 10-K drift up strongly (+15% over 252 sessions for recast quarters, t 4.2, mostly in the less
# liquid half). Tested: the interim upward leg on its own, the full-weight symmetric score
# (-ro on every recast), and the downward leg's robustness.


@_fs78("__q10_up", "Upward leg only, recasts first shown in a 10-Q (-ro), other names 0")
def fs78_q10_up(p, c):
    return _fs78_sum(p, c, src="10q", dn_w=0.0)


@_fs78("__k10_up", "Upward leg only, recasts first shown in a 10-K, catalogue sign (-ro): "
       "the event study says these drift up, so expect a negative Sharpe")  # fmt: skip
def fs78_k10_up(p, c):
    return _fs78_sum(p, c, src="10k", dn_w=0.0)


@_fs78("__sym", "Both legs at full weight: -ro for every recast (the downward leg at 1 "
       "instead of 0.25)")  # fmt: skip
def fs78_sym(p, c):
    return _fs78_sum(p, c, dn_w=1.0)


@_fs78("__q10_sym", "Recasts first shown in a 10-Q, both legs at full weight (-ro)")
def fs78_q10_sym(p, c):
    return _fs78_sum(p, c, src="10q", dn_w=1.0)


def _fs78_dn(p, c: Ctx, **kw) -> np.ndarray:
    return _fs78_sum(p, c, up_w=0.0, dn_w=1.0, **kw)


@_fs78("__down_q10", "Downward leg only, recasts first shown in a 10-Q")
def fs78_down_q10(p, c):
    return _fs78_dn(p, c, src="10q")


@_fs78("__down_k10", "Downward leg only, recasts first shown in a 10-K")
def fs78_down_k10(p, c):
    return _fs78_dn(p, c, src="10k")


@_fs78("__down_filing", "Downward leg only, one value per filing (the largest recast)")
def fs78_down_filing(p, c):
    return _fs78_dn(p, c, per="filing")


@_fs78("__down_cnt", "Downward leg only, binary: +1 per downward recast (clipped at 3)")
def fs78_down_cnt(p, c):
    return _fs78_dn(p, c, how="count", clip=3.0)


@_fs78("__down_mask17", "Downward leg only, the mask also covering fiscal years starting in "
       "2017 (early adopters of ASU 2017-07)")  # fmt: skip
def fs78_down_mask17(p, c):
    return _fs78_dn(p, c, mask="fy17")


@_fs78("__down_nomask", "Downward leg only, no adoption mask")
def fs78_down_nomask(p, c):
    return _fs78_dn(p, c, mask="none")


@_fs78("__down_w126", "Downward leg only, events of the last 126 sessions")
def fs78_down_w126(p, c):
    return _fs78_dn(p, c, w=126)


@_fs78("__down_w504", "Downward leg only, events of the last 504 sessions")
def fs78_down_w504(p, c):
    return _fs78_dn(p, c, w=504)


@_fs78("__down_t10", "Downward leg only, threshold 0.1% of revenue")
def fs78_down_t10(p, c):
    return _fs78_dn(p, c, thr=0.001)


@_fs78("__down_t50", "Downward leg only, threshold 0.5% of revenue")
def fs78_down_t50(p, c):
    return _fs78_dn(p, c, thr=0.005)


@_fs78("__down_anyni", "Downward leg only, no net-income condition")
def fs78_down_anyni(p, c):
    return _fs78_dn(p, c, nit=None)


@_fs78("__down_res", "Downward leg residualised among event names on operating margin, its "
       "252-session change and (op_income - pretax_income) / revenue")  # fmt: skip
def fs78_down_res(p, c):
    return _fs78_res(p, c, up_w=0.0, dn_w=1.0)


@_fs78("__q10_up_res", "Interim (10-Q) upward leg residualised among event names on operating "
       "margin, its change and (op_income - pretax_income) / revenue")  # fmt: skip
def fs78_q10_up_res(p, c):
    return _fs78_res(p, c, src="10q", dn_w=0.0)


# FS78 third round: the gross-profit version is negative (-0.52), so its legs are split; the
# unmasked score (0.60) is far above the masked one (0.25), so the adoption-year recasts (ASU
# 2017-07: non-service pension cost moved below the operating line by every firm with a plan)
# are tested on their own.


@_fs78("__gp_up", "Gross-profit version, upward leg only (-ro): cost of revenue moved out")
def fs78_gp_up(p, c):
    return _fs78_sum(p, c, item="gross_profit", dn_w=0.0)


@_fs78("__gp_down", "Gross-profit version, downward leg only (+|ro|): cost moved into cost of "
       "revenue")  # fmt: skip
def fs78_gp_down(p, c):
    return _fs78_sum(p, c, item="gross_profit", up_w=0.0, dn_w=1.0)


@_fs78("__pens", "Adoption-year filings only (fiscal years starting 2017-12-16 to 2018-12-15: "
       "mostly the ASU 2017-07 pension-cost recast), both legs at full weight (-ro)")  # fmt: skip
def fs78_pens(p, c):
    return _fs78_sum(p, c, mask="only", dn_w=1.0)


@_fs78("__nomask_sym", "No adoption mask, both legs at full weight (-ro)")
def fs78_nomask_sym(p, c):
    return _fs78_sum(p, c, mask="none", dn_w=1.0)


# --------------------------------------------------------------------------- FS88 line_item_withdrawal
# FS88 ``line_item_withdrawal``: a firm stops reporting a line it used to report (cost of
# revenue, operating income, R&D, an inventory stage, ...), removing a number that had started
# to tell a bad story (disclosure withholding). Report:
# docs/alpha_research/reports/fu_structure/FS88.md.
#
# Filings: original 10-K and 10-Q filings in ``facts.parquet`` that report total assets or net
# income (transition reports and amendments left out), filed up to the panel's last year. A
# watched item is present in a filing if any of its tags carries a value for any period
# ("any": the line is gone from every column) or, in the ``cur`` variant, for the filing's own
# period end. Withdrawal of item x at filing A: x absent from A and present in each of the
# previous k filings of A's form (like with like). The catalogue asks for 6; for 10-Ks that
# is 6 years of 10-Ks, past the decision-12 cap, so 10-Qs use the previous 6 10-Qs (about two
# years) and 10-Ks the previous 3 10-Ks (2 with a 252-session hold); every input filing must
# be filed within 1,400 - 1.46 x hold calendar days of the event (``_fs77_maxage``), so the
# score never reads a filing more than about 1,400 days (under 1,008 sessions) back.
# Tag switches: the item lists hold a few tags each, so a firm that moves a line to a tag
# outside the list looks like a withdrawal. ``_fs88_switch`` reads the filing A's full company
# facts (every standard tag, ``data/raw/sec/companyfacts``) and flags the event as a switch if
# some other tag in A carries exactly the value x had for one of A's comparative periods in
# the firm's filings of the previous 450 days. Switches are dropped unless stated.
# ``gross_profit`` counts only if ``cogs`` is also absent from A. Adoption mask (fiscal year
# of A from its net-income year-to-date start): ASC 606 (fiscal years starting 2017-12-16 to
# 2018-12-15) for cogs, gross profit, receivables, the allowance and rpo; CECL (2019-12-16 to
# 2020-12-15, the 2020 allowance tags) for the allowance and receivables. ASC 842 changes none
# of the watched items. Known at A's ``filed`` + 1 day (``known``) or by the acceptance rule.
# Score: minus the sum of the withdrawn items' weights over events known in the last h
# sessions; universe names without one 0 where total assets are known; sessions with fewer
# than 10 event names NaN for every name.

_FS88_W = {
    "cogs": 1.0, "gross_profit": 1.0, "op_income": 1.0, "rnd": 0.5, "sga": 0.5,
    "receivables": 0.5, "inv_raw": 0.5, "inv_wip": 0.5, "inv_fg": 0.5,
    "allowance_doubtful": 0.5, "warranty": 0.5, "rpo": 0.5, "buyback_auth_left": 0.5,
}  # fmt: skip
_FS88_CORE = ("cogs", "gross_profit", "op_income", "rnd", "sga", "receivables")
_FS88_IS = ("cogs", "gross_profit", "op_income", "rnd", "sga")
_FS88_FORMS = ("10-K", "10-Q")
_FS88_NPREV = 8  # previous same-form filings tracked
_FS88_GAP = {"10-K": 400, "10-Q": 200}  # most days since the previous filing of the form
_FS88_MASK = {
    (date(2017, 12, 16), date(2018, 12, 15)): (
        "cogs", "gross_profit", "receivables", "allowance_doubtful", "rpo",
    ),
    (date(2019, 12, 16), date(2020, 12, 15)): ("allowance_doubtful", "receivables"),
}  # fmt: skip
_FS88_KMIN = 10  # fewest event names for a session to hold a book
_FS88_SWDAYS = 450  # days of earlier filings whose values identify a tag switch
_FS88_SWV = "v1"  # version of the switch table's file
_FS88_FR: dict = {}


def _fs88_last() -> date:
    from veyra.research import panel as P

    return date(P.DEV_END.year, 12, 31)


def _fs88_facts(cut: date | None = None) -> pl.DataFrame:
    """Rows (cik, item, start, end, val, form, accn, filed) of the watched items, assets and
    net income in original 10-K/10-Q filings filed up to the panel's last year (and before
    ``cut``), period ends before the filing date."""
    from veyra.sec.fundamentals import FACTS_PATH
    from veyra.sec.fundamentals_ext import FACTS_EXT_PATH

    last = _fs88_last()
    ext = [i for i in _FS88_W if i not in _FS88_CORE]

    def scan(path, items):
        lf = pl.scan_parquet(path).filter(
            pl.col("item").is_in(items)
            & pl.col("form").is_in(_FS88_FORMS)
            & (pl.col("filed") <= last)
            & (pl.col("end") < pl.col("filed"))
        )
        if cut is not None:
            lf = lf.filter(pl.col("filed") < cut)
        return lf.select("cik", "item", "start", "end", "val", "form", "accn", "filed")

    return pl.concat(
        [scan(FACTS_PATH, [*_FS88_CORE, "assets", "net_income"]), scan(FACTS_EXT_PATH, ext)]
    ).collect()


def _fs88_filings(f: pl.DataFrame) -> pl.DataFrame:
    """One row per (cik, accn): form, filed, ``pend`` (latest period end of its assets or net
    income), ``fys`` (fiscal-year start: the earliest net-income start ending at ``pend``), the
    next filing of the CIK (any form: ``nx_accn``, ``nx_filed``) and ``known_acc``."""
    from veyra.research.alphas.dx._ev_filing import FILINGS_PATH, known_expr

    b = f.filter(pl.col("item").is_in(["assets", "net_income"]))
    fil = b.group_by("cik", "accn", "form", "filed").agg(pl.col("end").max().alias("pend"))
    fys = (
        b.filter(pl.col("item") == "net_income")
        .join(fil.select("cik", "accn", "pend"), on=["cik", "accn"])
        .filter(pl.col("end") == pl.col("pend"))
        .group_by("cik", "accn")
        .agg(pl.col("start").min().alias("fys"))
    )
    acc = (
        pl.scan_parquet(FILINGS_PATH)
        .select("accn", "accepted")
        .collect()
        .unique("accn", keep="first")
    )
    return (
        fil.join(fys, on=["cik", "accn"], how="left")
        .join(acc, on="accn", how="left")
        .with_columns(known_expr().alias("known_acc"))
        .drop("accepted")
        .sort("cik", "filed", "accn")
        .with_columns(
            pl.col("accn").shift(-1).over("cik").alias("nx_accn"),
            pl.col("filed").shift(-1).over("cik").alias("nx_filed"),
        )
    )


def _fs88_frame(how: str = "any", cut: date | None = None) -> pl.DataFrame:
    """Candidate events: one row per (cik, filing A, watched item) where the item is absent
    from A and present in the previous filing of A's form (``kind`` "out"), or present in A
    and absent from that filing ("new"). Columns: cik, accn, form, filed, pend, fys,
    known_acc, item, kind, ``run`` (consecutive previous same-form filings, up to 8, with the
    item present for "out", absent for "new"), ``f1``..``f8`` (their filing dates),
    ``cogs_p`` (cogs present in A), ``nx_p`` (the item present in the CIK's next filing of
    any form) and ``nx_filed``. ``how``: "any" (present = any period) or "cur" (a value for
    A's own period end)."""
    f = _fs88_facts(cut)
    fil = _fs88_filings(f)
    w = f.filter(pl.col("item").is_in(list(_FS88_W)))
    if how == "cur":
        w = w.join(fil.select("cik", "accn", "pend"), on=["cik", "accn"]).filter(
            pl.col("end") == pl.col("pend")
        )
    pres = w.select("cik", "accn", "item").unique()
    cogs = pres.filter(pl.col("item") == "cogs").select(
        "cik", "accn", pl.lit(1, pl.Int8).alias("cogs_p")
    )
    fil = fil.join(cogs, on=["cik", "accn"], how="left").with_columns(pl.col("cogs_p").fill_null(0))
    g = ["cik", "form"]
    out = []
    for it in _FS88_W:
        x = (
            fil.join(
                pres.filter(pl.col("item") == it).select("cik", "accn", pl.lit(1, pl.Int8).alias("p")),
                on=["cik", "accn"],
                how="left",
            )
            .with_columns(pl.col("p").fill_null(0))
            .sort("cik", "form", "filed", "accn")
        )  # fmt: skip
        x = x.with_columns(
            *[pl.col("p").shift(j).over(g).alias(f"p{j}") for j in range(1, _FS88_NPREV + 1)],
            *[pl.col("filed").shift(j).over(g).alias(f"f{j}") for j in range(1, _FS88_NPREV + 1)],
        )  # fmt: skip
        nx = x.select("cik", pl.col("accn").alias("nx_accn"), pl.col("p").alias("nx_p"))
        x = x.join(nx, on=["cik", "nx_accn"], how="left")
        runs = []
        for v in (1, 0):
            alive = pl.lit(True)
            run = pl.lit(0, pl.Int32)
            for j in range(1, _FS88_NPREV + 1):
                alive = alive & (pl.col(f"p{j}") == v).fill_null(False)
                run = run + alive.cast(pl.Int32)
            runs.append(run)
        x = x.with_columns(
            pl.when(pl.col("p") == 0).then(runs[0]).otherwise(runs[1]).alias("run"),
            pl.when(pl.col("p") == 0).then(pl.lit("out")).otherwise(pl.lit("new")).alias("kind"),
            pl.lit(it).alias("item"),
        )
        x = x.filter((pl.col("p") != pl.col("p1")) & pl.col("p1").is_not_null())
        out.append(
            x.select(
                "cik", "accn", "form", "filed", "pend", "fys", "known_acc", "item", "kind",
                "run", *[f"f{j}" for j in range(1, _FS88_NPREV + 1)], "cogs_p", "nx_p",
                "nx_filed",
            )
        )  # fmt: skip
    return pl.concat(out).sort("cik", "filed", "item")


def _fs88_fr(how: str = "any") -> pl.DataFrame:
    if how not in _FS88_FR:
        _FS88_FR[how] = _fs88_frame(how)
    return _FS88_FR[how]


def _fs88_own_tags() -> dict[str, set]:
    from veyra.sec.fundamentals import ITEMS as I1
    from veyra.sec.fundamentals_ext import ITEMS as I2

    return {it: {t for _, t, _ in (I1.get(it) or I2[it])[1]} for it in _FS88_W}


def _fs88_switch_one(args) -> list[tuple]:
    """Switch flags of one CIK's candidate events: (cik, accn, item, sw, tested, sw_tag)."""
    import gzip
    import json

    from veyra import config

    cik, cand, own = args
    path = config.RAW_DIR / "sec" / "companyfacts" / f"CIK{cik}.json.gz"
    try:
        with gzip.open(path) as fh:
            doc = json.loads(fh.read())
    except (OSError, ValueError):
        return [(cik, a, it, None, False, None) for a, it, _ in cand]
    need = {a for a, _, _ in cand}
    facts: dict[str, dict] = {}
    for tax, block in (doc.get("facts") or {}).items():
        if tax == "dei":
            continue
        for tag, body in block.items():
            for f in (body.get("units") or {}).get("USD") or []:
                a = f.get("accn")
                if a in need and f.get("val") is not None:
                    k = (f.get("start"), f.get("end"))
                    facts.setdefault(a, {}).setdefault(k, []).append((tag, float(f["val"])))
    out = []
    for a, it, prior in cand:
        fa = facts.get(a, {})
        sw, tested, st = False, False, None
        for s, e, v in prior:
            lst = fa.get((s, e))
            if not lst:
                continue
            tested = True
            for tag, val in lst:
                if tag not in own[it] and abs(val - v) <= 0.5:
                    sw, st = True, tag
                    break
            if sw:
                break
        out.append((cik, a, it, sw, tested, st))
    return out


def _fs88_switch() -> pl.DataFrame:
    """(cik, accn, item, sw, tested, sw_tag) for every "out" candidate of both presence
    definitions; cached in ``data/research/fs88`` by the company-facts and facts tables."""
    from veyra import config
    from veyra.research.alphas.dx import _cache as K

    if "sw" in _FS88_FR:
        return _FS88_FR["sw"]
    stamp = K.stamp(
        ("raw/sec/companyfacts_manifest.parquet", "clean/sec/facts.parquet",
         "clean/sec/facts_ext.parquet", "clean/sec/filings.parquet"), ()
    )  # fmt: skip
    path = config.DATA_DIR / "research" / "fs88" / f"switch_{_FS88_SWV}_{_fs88_last().year}_{stamp}.parquet"  # fmt: skip
    if path.exists():
        _FS88_FR["sw"] = pl.read_parquet(path)
        return _FS88_FR["sw"]
    cand = (
        pl.concat([_fs88_fr("any"), _fs88_fr("cur")])
        .filter(pl.col("kind") == "out")
        .select("cik", "accn", "filed", "item")
        .unique()
    )
    f = _fs88_facts().filter(pl.col("item").is_in(list(_FS88_W)) & (pl.col("val") != 0))
    prior = (
        cand.join(
            f.select("cik", "item", "start", "end", "val", pl.col("filed").alias("pf")),
            on=["cik", "item"],
        )
        .filter(
            (pl.col("pf") < pl.col("filed"))
            & (pl.col("pf") >= pl.col("filed") - pl.duration(days=_FS88_SWDAYS))
        )
        .select(
            "cik", "accn", "item", pl.col("start").cast(pl.String), pl.col("end").cast(pl.String),
            "val",
        )
        .unique()
    )  # fmt: skip
    own = _fs88_own_tags()
    rows: list[tuple] = []
    for (cik,), g in cand.join(prior, on=["cik", "accn", "item"], how="left").group_by(
        "cik", maintain_order=True
    ):
        cl = []
        for (a, it), h in g.group_by("accn", "item", maintain_order=True):
            pr = [
                (s, e, v)
                for s, e, v in h.select("start", "end", "val").iter_rows()
                if e is not None
            ]
            cl.append((a, it, pr))
        rows.extend(_fs88_switch_one((cik, cl, own)))
    df = pl.DataFrame(
        rows,
        schema={"cik": pl.String, "accn": pl.String, "item": pl.String, "sw": pl.Boolean,
                "tested": pl.Boolean, "sw_tag": pl.String},
        orient="row",
    )  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    _FS88_FR["sw"] = df
    return df


def _fs88_switch_in_one(args) -> list[tuple]:
    """Switch-in flags of one CIK's new-line candidates: (cik, accn, item, sw, sw_tag). A new
    line is a switch-in if a value it shows in A (any period) was reported under another
    standard tag, for the same period, in an original 10-K/10-Q filed in the 450 days before
    A."""
    import gzip
    import json
    from datetime import timedelta

    from veyra import config

    cik, cand, own = args
    path = config.RAW_DIR / "sec" / "companyfacts" / f"CIK{cik}.json.gz"
    try:
        with gzip.open(path) as fh:
            doc = json.loads(fh.read())
    except (OSError, ValueError):
        return [(cik, a, it, None, None) for a, _, it, _ in cand]
    idx: dict[tuple, list] = {}
    for tax, block in (doc.get("facts") or {}).items():
        if tax == "dei":
            continue
        for tag, body in block.items():
            for f in (body.get("units") or {}).get("USD") or []:
                if f.get("form") in _FS88_FORMS and f.get("val") is not None and f.get("filed"):
                    k = (f.get("start"), f.get("end"))
                    idx.setdefault(k, []).append((tag, float(f["val"]), f["filed"]))
    out = []
    for a, filed, it, vals in cand:
        lo = (filed - timedelta(days=_FS88_SWDAYS)).isoformat()
        hi = filed.isoformat()
        sw, st = False, None
        for s, e, v in vals:
            for tag, val, fd in idx.get((s, e), ()):
                if lo <= fd < hi and tag not in own[it] and abs(val - v) <= 0.5:
                    sw, st = True, tag
                    break
            if sw:
                break
        out.append((cik, a, it, sw, st))
    return out


def _fs88_switch_in() -> pl.DataFrame:
    """(cik, accn, item, sw, sw_tag) for every "new" candidate (both presence definitions);
    cached like ``_fs88_switch``."""
    from veyra import config
    from veyra.research.alphas.dx import _cache as K

    if "swin" in _FS88_FR:
        return _FS88_FR["swin"]
    stamp = K.stamp(
        ("raw/sec/companyfacts_manifest.parquet", "clean/sec/facts.parquet",
         "clean/sec/facts_ext.parquet", "clean/sec/filings.parquet"), ()
    )  # fmt: skip
    path = config.DATA_DIR / "research" / "fs88" / f"switchin_{_FS88_SWV}_{_fs88_last().year}_{stamp}.parquet"  # fmt: skip
    if path.exists():
        _FS88_FR["swin"] = pl.read_parquet(path)
        return _FS88_FR["swin"]
    cand = (
        pl.concat([_fs88_fr("any"), _fs88_fr("cur")])
        .filter(pl.col("kind") == "new")
        .select("cik", "accn", "filed", "item")
        .unique()
    )
    f = _fs88_facts().filter(pl.col("item").is_in(list(_FS88_W)) & (pl.col("val") != 0))
    vals = cand.join(
        f.select("cik", "accn", "item", pl.col("start").cast(pl.String),
                 pl.col("end").cast(pl.String), "val"),
        on=["cik", "accn", "item"],
        how="left",
    ).unique()  # fmt: skip
    own = _fs88_own_tags()
    rows: list[tuple] = []
    for (cik,), g in vals.group_by("cik", maintain_order=True):
        cl = []
        for (a, fd, it), h in g.group_by("accn", "filed", "item", maintain_order=True):
            vv = [(s, e, v) for s, e, v in h.select("start", "end", "val").iter_rows() if e]
            cl.append((a, fd, it, vv))
        rows.extend(_fs88_switch_in_one((cik, cl, own)))
    df = pl.DataFrame(
        rows,
        schema={"cik": pl.String, "accn": pl.String, "item": pl.String, "sw": pl.Boolean,
                "sw_tag": pl.String},
        orient="row",
    )  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    _FS88_FR["swin"] = df
    return df


def _fs88_events(
    how: str = "any", kq: int = 6, kk: int = 3, sw: str = "drop", mask: bool = True,
    items: tuple | None = None, conf: bool = False, kind: str = "out", wmode: str = "w",
    maxage: int = 1216, av: str = "known", gp: bool = True, form: str = "all",
    nsw: str = "keep",
) -> pl.DataFrame:  # fmt: skip
    """Events as (cik, known, v). "out": the item absent from A and present in each of the
    previous ``kq`` 10-Qs (``kk`` 10-Ks) of A's form, the last within 200 (400) days, every
    one filed within ``maxage`` days of the known date. ``sw``: "drop" tag switches, "keep"
    them, "only" switches. ``mask``: the adoption mask. ``items``: a subset of the watched
    items. ``conf``: also absent from the CIK's next filing, known at that filing. "new": the
    item present in A after ``kq`` (``kk``) absences, filings from 2014 on. Value: -weight
    ("w") or -1 ("bin") for "out", +weight / +1 for "new". ``av``: "known" (filed + 1) or
    "known_acc". ``gp``: gross profit counts only if cogs is absent too. ``form``: "all",
    "10-K" or "10-Q". ``nsw`` (new lines): "keep", "drop" or "only" switch-ins
    (``_fs88_switch_in``)."""
    fr = _fs88_fr(how).filter(pl.col("kind") == kind)
    k10 = pl.col("form") == "10-K"
    need = pl.when(k10).then(kk).otherwise(kq)
    fk = pl.when(k10).then(pl.col(f"f{kk}")).otherwise(pl.col(f"f{kq}"))
    gap = pl.when(k10).then(_FS88_GAP["10-K"]).otherwise(_FS88_GAP["10-Q"])
    kn = pl.col("filed") + pl.duration(days=1) if av == "known" else pl.col("known_acc")
    if conf:
        kn = pl.col("nx_filed") + pl.duration(days=1)
    e = fr.with_columns(kn.alias("kn")).filter(
        (pl.col("run") >= need)
        & ((pl.col("filed") - pl.col("f1")).dt.total_days() <= gap)
        & ((pl.col("kn") - fk).dt.total_days() <= maxage)
    )
    if conf:
        e = e.filter((pl.col("nx_p") == 0).fill_null(False))
    if kind == "new":
        e = e.filter(pl.col("filed") >= date(2014, 1, 1))
    if items is not None:
        e = e.filter(pl.col("item").is_in(list(items)))
    if form != "all":
        e = e.filter(pl.col("form") == form)
    if gp:
        e = e.filter((pl.col("item") != "gross_profit") | (pl.col("cogs_p") == 0))
    if mask:
        for (lo, hi), its in _FS88_MASK.items():
            e = e.filter(
                ~(pl.col("item").is_in(list(its)) & pl.col("fys").is_between(lo, hi)).fill_null(
                    False
                )
            )
    if kind == "out" and sw != "keep":
        s = _fs88_switch().select("cik", "accn", "item", "sw")
        e = e.join(s, on=["cik", "accn", "item"], how="left").with_columns(
            pl.col("sw").fill_null(False)
        )
        e = e.filter(pl.col("sw") if sw == "only" else ~pl.col("sw"))
    if kind == "new" and nsw != "keep":
        s = _fs88_switch_in().select("cik", "accn", "item", "sw")
        e = e.join(s, on=["cik", "accn", "item"], how="left").with_columns(
            pl.col("sw").fill_null(False)
        )
        e = e.filter(pl.col("sw") if nsw == "only" else ~pl.col("sw"))
    wt = pl.col("item").replace_strict(_FS88_W, return_dtype=pl.Float64)
    sign = -1.0 if kind == "out" else 1.0
    v = wt * sign if wmode == "w" else pl.lit(sign)
    return e.select("cik", pl.col("kn").alias("known"), v.alias("v"))


def _fs88_ev(p, c: Ctx, **kw) -> np.ndarray:
    """(T, N) sum of event values on the first session on or after their known date."""

    def f():
        from veyra.research.alphas.dx import _ev_common as E

        ev = E.with_security(_fs88_events(**kw), "cik")
        r = E.rows(p, ev["known"].to_numpy())
        cc = E.cols(p, ev["security_id"].to_list())
        return E.scatter(p, r, cc, ev["v"].to_numpy())

    return c.get(f"r2fs88_ev_{_fs77_key(kw)}", f, double=True)


def _fs88_sum(p, c: Ctx, h: int = 126, kmin: int = _FS88_KMIN, **kw) -> np.ndarray:
    """Sum of event values known in the last ``h`` sessions. Universe names without an event:
    0 where total assets are known, NaN otherwise; sessions where fewer than ``kmin`` names
    have an event: NaN for every name."""
    from veyra.research.alphas.dx import _ev_common as E

    kw.setdefault("maxage", _fs77_maxage(h))
    s = E.box(_fs88_ev(p, c, **kw), h)
    on = s != 0
    have = c.univ & (np.isfinite(c.fund("assets")) | on)
    out = np.where(have, s, np.nan)
    out[(on & have).sum(axis=1) < max(kmin, 1)] = np.nan
    return out.astype(np.float32)


def _fs88(name: str, desc: str, **kw):
    return alpha(f"r2_fs88_line_item_withdrawal{name}", FAMILY, "FS88", desc, horizon="3-12m", **kw)


@_fs88("", "Minus the summed weights of watched lines withdrawn in filings known in the last "
       "126 sessions: a line (weight 1: cogs, gross profit, operating income; 0.5: R&D, SG&A, "
       "receivables, inventory stages, allowance, warranty, rpo, remaining buyback "
       "authorisation) absent from an original 10-Q (10-K) after being reported in each of "
       "the previous six 10-Qs (three 10-Ks); tag switches (another tag carries the line's "
       "comparative value) dropped; gross profit only with cogs gone; ASC 606 / CECL "
       "adoption years masked; known at filed + 1; other names 0")  # fmt: skip
def fs88_main(p, c):
    return _fs88_sum(p, c)


@_fs88("__raw", "As the main score, tag switches kept (the catalogue's 'item absent' as "
       "extracted)")  # fmt: skip
def fs88_raw(p, c):
    return _fs88_sum(p, c, sw="keep")


@_fs88("__swonly", "Tag switches only (diagnostic: the line moved to another tag)")
def fs88_swonly(p, c):
    return _fs88_sum(p, c, sw="only")


@_fs88("__cur", "As the main score, a line counts as reported when it has a value for the "
       "filing's own period end (withdrawn = no current value)")  # fmt: skip
def fs88_cur(p, c):
    return _fs88_sum(p, c, how="cur")


@_fs88("__bin", "As the main score, every withdrawn line -1 (no weights)")
def fs88_bin(p, c):
    return _fs88_sum(p, c, wmode="bin")


@_fs88("__is", "As the main score, income-statement lines only (cogs, gross profit, "
       "operating income, R&D, SG&A)")  # fmt: skip
def fs88_is(p, c):
    return _fs88_sum(p, c, items=_FS88_IS)


@_fs88("__conf", "Confirmed withdrawals: also absent from the firm's next filing (any form), "
       "known at that filing")  # fmt: skip
def fs88_conf(p, c):
    return _fs88_sum(p, c, conf=True)


@_fs88("__nomask", "As the main score without the adoption mask")
def fs88_nomask(p, c):
    return _fs88_sum(p, c, mask=False)


@_fs88("__acc", "As the main score, events known by the acceptance rule")
def fs88_acc(p, c):
    return _fs88_sum(p, c, av="known_acc")


@_fs88("__h21", "As the main score, events known in the last 21 sessions")
def fs88_h21(p, c):
    return _fs88_sum(p, c, h=21)


@_fs88("__h63", "As the main score, events known in the last 63 sessions")
def fs88_h63(p, c):
    return _fs88_sum(p, c, h=63)


@_fs88("__h252", "As the main score, events known in the last 252 sessions (10-Ks against "
       "the previous two 10-Ks, for the look-back cap)")  # fmt: skip
def fs88_h252(p, c):
    return _fs88_sum(p, c, h=252, kk=2)


@_fs88("__k10", "As the main score, withdrawals in 10-Ks only")
def fs88_k10(p, c):
    return _fs88_sum(p, c, form="10-K")


@_fs88("__q10", "As the main score, withdrawals in 10-Qs only")
def fs88_q10(p, c):
    return _fs88_sum(p, c, form="10-Q")


def _fs88_mix(p, c: Ctx, legs: list, h: int = 126, kmin: int = _FS88_KMIN) -> np.ndarray:
    """Sum over ``legs`` [(multiplier, event kwargs), ...] of their event arrays, summed over
    the last ``h`` sessions; as ``_fs88_sum`` otherwise."""
    from veyra.research.alphas.dx import _ev_common as E

    ma = _fs77_maxage(h)
    e = sum(m * _fs88_ev(p, c, **({"maxage": ma} | kw)) for m, kw in legs)
    s = E.box(e, h)
    on = s != 0
    have = c.univ & (np.isfinite(c.fund("assets")) | on)
    out = np.where(have, s, np.nan)
    out[(on & have).sum(axis=1) < kmin] = np.nan
    return out.astype(np.float32)


@_fs88("__new", "Lines newly reported after being absent from each of the previous six 10-Qs "
       "(three 10-Ks), weighted as the main score, positive; filings from 2014 on")  # fmt: skip
def fs88_new(p, c):
    return _fs88_sum(p, c, kind="new")


@_fs88("__sym", "Both legs: withdrawals negative (the main score) plus new lines positive")
def fs88_sym(p, c):
    return _fs88_mix(p, c, [(1.0, {}), (1.0, {"kind": "new"})])


def _fs88_on_half(p, c: Ctx, x: np.ndarray, high: bool, **kw) -> np.ndarray:
    """The score kept for event names where ``x`` is above (``high``) or below 0; other event
    names 0; under 10 kept names: NaN."""
    s = _fs88_sum(p, c, **kw)
    with np.errstate(invalid="ignore"):
        keep = (x > 0) if high else (x < 0)
    out = np.where((s != 0) & ~keep, np.float32(0.0), s)
    out[(np.nan_to_num(out) != 0).sum(axis=1) < _FS88_KMIN] = np.nan
    return out.astype(np.float32)


@_fs88("__mfall", "The main score only for event firms whose operating margin fell over the "
       "last 252 sessions (first-reported basis); other event names 0")  # fmt: skip
def fs88_mfall(p, c):
    return _fs88_on_half(p, c, _fs78_dom(c), False)


@_fs88("__mrise", "The main score only for event firms whose operating margin rose")
def fs88_mrise(p, c):
    return _fs88_on_half(p, c, _fs78_dom(c), True)


def _fs88_tags(p, c: Ctx, chg: bool) -> np.ndarray:
    """log of the number of distinct standard XBRL tags in the latest original 10-K/10-Q
    (the FB6 per-filing count, known by the acceptance rule), held up to 252 sessions; with
    ``chg``, its change against the same-form filing about a year earlier (the previous 10-K,
    or the third previous 10-Q, filed 300-430 days before)."""

    def f():
        from veyra.research.alphas.dx import _ev2_filing as F
        from veyra.research.alphas.dx import _ev_common as E

        m = (
            F.measures()
            .filter(pl.col("n_tags") > 0)
            .sort("cik", "filed", "accn")
            .with_columns(pl.col("n_tags").cast(pl.Float64).log().alias("lt"))
        )
        if chg:
            g = ["cik", "form"]
            k10 = pl.col("form") == "10-K"
            lt0 = (
                pl.when(k10)
                .then(pl.col("lt").shift(1).over(g))
                .otherwise(pl.col("lt").shift(3).over(g))
            )
            fd0 = (
                pl.when(k10)
                .then(pl.col("filed").shift(1).over(g))
                .otherwise(pl.col("filed").shift(3).over(g))
            )
            dd = (pl.col("filed") - fd0).dt.total_days()
            m = m.with_columns(
                pl.when(dd.is_between(300, 430)).then(pl.col("lt") - lt0).alias("x")
            ).filter(pl.col("x").is_not_null())
        else:
            m = m.with_columns(pl.col("lt").alias("x"))
        m = E.with_security(m, "cik").sort("known")
        r = E.rows(p, m["known"].to_numpy())
        cc = E.cols(p, m["security_id"].to_list())
        return ops.ffill(E.scatter_nan(p, r, cc, m["x"].to_numpy()), 251)

    return c.get(f"r2fs88_tags_{int(chg)}", f)


@_fs88("__ctrl_ntags", "Control: minus log distinct standard XBRL tags in the latest 10-K/10-Q "
       "(the dx_reporting_opacity count level), whole universe")  # fmt: skip
def fs88_ctrl_ntags(p, c):
    return np.where(c.univ, -_fs88_tags(p, c, False), np.nan).astype(np.float32)


@_fs88("__ctrl_dntags", "Control (FS89's idea): change in log distinct XBRL tags against the "
       "same-form filing a year earlier, whole universe (more detail long)")  # fmt: skip
def fs88_ctrl_dntags(p, c):
    return np.where(c.univ, _fs88_tags(p, c, True), np.nan).astype(np.float32)


@_fs88("__ctrl_mom", "Control: 12-1 month momentum (log return over sessions t-252..t-22)")
def fs88_ctrl_mom(p, c):
    return ops.delay(ops.ts_sum(c.lr, 231, 185), 21).astype(np.float32)


@_fs88("__ctrl_size", "Control: minus log market cap at 15:30 (small long)")
def fs88_ctrl_size(p, c):
    with np.errstate(invalid="ignore", divide="ignore"):
        return (-np.log(c.mcap_1530)).astype(np.float32)


@_fs88("__ctrl_ag", "Control: minus asset growth (log total assets against 252 sessions "
       "earlier, first-reported), whole universe")  # fmt: skip
def fs88_ctrl_ag(p, c):
    with np.errstate(invalid="ignore", divide="ignore"):
        la = np.log(np.where(c.fund("assets") > 0, c.fund("assets"), np.nan))
    return (-(la - ops.delay(la, 252))).astype(np.float32)


# FS88 second round, after the first results and an event study (scratch ``event.py``, ex,
# market-adjusted, one row per filing): withdrawals as a whole drift by about 0 (+0.1% at 63
# sessions, +0.7% at 252; 1,192 filings), so the catalogue score is flat (-0.08 at h0).
# Income-statement withdrawals drift down (-2.4% at 252, t -0.9; op income -6.5%, t -2.0),
# mostly between sessions 126 and 252; other lines drift up (warranty, remaining buyback
# authorisation). The catalogue's positive leg points the other way: lines newly reported
# after six absences drift down strongly (-2.4% at 126, t -3.6; -5.2% at 252, t -4.8; 2,152
# filings), most for inventory stages, receivables, cost of revenue and the allowance, and
# for filings adding two or more lines (-25% at 252), in every year 2014-2021. So: new lines
# scored negative (a changed business: new working capital, acquisitions), any change of the
# line set negative, and the income-statement withdrawals held longer.


@_fs88("__newneg", "New lines (absent from each of the previous six 10-Qs / three 10-Ks, "
       "2014 on) scored negative: minus their summed weights over the last 126 sessions")  # fmt: skip
def fs88_newneg(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new"})])


@_fs88("__newneg_h63", "As __newneg, new lines of the last 63 sessions")
def fs88_newneg_h63(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new"})], h=63)


@_fs88("__newneg_h252", "As __newneg, new lines of the last 252 sessions (10-Ks after two "
       "absent 10-Ks, for the look-back cap)")  # fmt: skip
def fs88_newneg_h252(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "kk": 2})], h=252)


@_fs88("__newneg_bin", "As __newneg, every new line -1 (no weights)")
def fs88_newneg_bin(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "wmode": "bin"})])


_FS88_WC = ("receivables", "inv_raw", "inv_wip", "inv_fg", "allowance_doubtful", "warranty")


@_fs88("__newneg_wc", "As __newneg, working-capital lines only (receivables, inventory "
       "stages, allowance, warranty)")  # fmt: skip
def fs88_newneg_wc(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "items": _FS88_WC})])


@_fs88("__chg", "Any change of the line set negative: minus the weights of withdrawn and of "
       "new lines over the last 126 sessions")  # fmt: skip
def fs88_chg(p, c):
    return _fs88_mix(p, c, [(1.0, {}), (-1.0, {"kind": "new"})])


@_fs88("__is_h252", "Income-statement withdrawals (cogs, gross profit, op income, R&D, SG&A) "
       "of the last 252 sessions (10-Ks against two 10-Ks, for the look-back cap)")  # fmt: skip
def fs88_is_h252(p, c):
    return _fs88_sum(p, c, h=252, kk=2, items=_FS88_IS)


@_fs88("__is_h63", "Income-statement withdrawals of the last 63 sessions")
def fs88_is_h63(p, c):
    return _fs88_sum(p, c, h=63, items=_FS88_IS)


# FS88 third round: is a new line a real new disclosure or a re-tag (the line was shown before
# under a tag outside the item's list)? Switch-ins: a value the new line shows in A was
# reported for the same period under another tag in the 450 days before A.


@_fs88("__newneg_xsw", "As __newneg, switch-ins dropped (a value of the new line already "
       "reported under another tag in the previous 450 days)")  # fmt: skip
def fs88_newneg_xsw(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "nsw": "drop"})])


@_fs88("__newneg_insw", "As __newneg, switch-ins only (diagnostic: re-tagged lines)")
def fs88_newneg_insw(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "nsw": "only"})])


@_fs88("__newneg_h252_xsw", "As __newneg_h252, switch-ins dropped")
def fs88_newneg_h252_xsw(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "kk": 2, "nsw": "drop"})], h=252)


@_fs88("__newneg_wc_h252", "As __newneg_wc, new working-capital lines of the last 252 sessions "
       "(10-Ks after two absent 10-Ks)")  # fmt: skip
def fs88_newneg_wc_h252(p, c):
    return _fs88_mix(p, c, [(-1.0, {"kind": "new", "kk": 2, "items": _FS88_WC})], h=252)


# --------------------------------------------------------------------------- FS90 fourteen_week_quarter
# FS90 ``fourteen_week_quarter``: firms on a 52/53-week calendar have a 14-week quarter every
# five or six years; its revenue is about 7% higher for no business reason, and the same
# quarter a year later compares against it. Anticipation leg (+1): a fiscal Q4 predicted to
# be 14 weeks long, from 10 sessions before its expected release through the release.
# Anniversary leg (-1): the quarter four quarters after a long one, same window. Report:
# docs/alpha_research/reports/fu_structure/FS90.md.
#
# Periods: every (start, end) of revenue or net income in an original 10-K/10-Q
# (``facts.parquet``), first known at its first filing + 1 day. A long quarter is a direct
# quarterly period of 96-100 days (end - start; 13 weeks are 90), or a fiscal Q4 derived as
# the annual period's end minus its nine-month year-to-date end, known when both are; the
# catalogue's "other quarters 89-93" reads the firm's other quarterly periods first known in
# the 800 days before. Fiscal-year ends are the annual periods' ends and starts - 1 day,
# each first known. Anticipation: from the firm's fiscal-year ends first known in the 800
# days up to F0's (three under the look-back cap, the catalogue's four would read past it),
# same weekday and 364/371 days apart, the rule "last weekday of the month" (A) or "weekday
# nearest the month end" (B); the next year is 371 days if the rule says so (where both rules
# fit and disagree, the event is "ambiguous" and kept only in the stated variants). The
# extra week goes to fiscal Q4 (a long quarter last seen five or six years back is past the
# cap); a long Q1-Q3 known inside the predicted year cancels the event from its filing.
# Releases: 8-K item 2.02 (fundamentals' ``earnings_ann``, acceptance rule), Benzinga
# ``known_best`` and the first filing of a period (for a period ending at most 10 days
# before the target end). Expected release E: the long quarter's release + 364 days, or
# F0's Q4 release + 371 days. Window: rows from k sessions before E (not before the event is
# known) to the session before the target's release is known (the last row whose next
# return holds the reaction), at most E + 15 sessions; then h sessions from the release.
# Look-back (decision 12): no row more than 1,400 calendar days after the oldest input's
# known date.

_FS90_FORMS = ("10-K", "10-Q", "10-KT", "10-QT")
_FS90_LONG = (96, 100)  # end - start (days) of a 14-week quarter (13 weeks: 90)
_FS90_NORM = (89, 93)  # the firm's other quarters (catalogue)
_FS90_HIST = 800  # days before a quantity's known date from which its history is read
_FS90_RELMAX = 120  # days after a period end within which its release must come
_FS90_CAPDAYS = 1400  # calendar days from the oldest input's known date to the session
_FS90_CAP = 15  # sessions after E without a release: the window closes
_FS90_SIC = (20, 35, 36, 52, 53, 54, 55, 56, 57, 58, 59)  # catalogue subset
_FS90_FR: dict = {}


def _fs90_periods(cut: date | None = None) -> pl.DataFrame:
    """(cik, start, end, d, known): every (start, end) period of revenue or net income in an
    original 10-K/10-Q (or transition report), d = end - start in days, known = the first
    filing's date + 1 day."""
    from veyra.sec.fundamentals import FACTS_PATH

    lf = pl.scan_parquet(FACTS_PATH).filter(
        pl.col("item").is_in(["revenue", "net_income"])
        & pl.col("form").is_in(_FS90_FORMS)
        & pl.col("start").is_not_null()
        & (pl.col("end") < pl.col("filed"))
    )
    if cut is not None:
        lf = lf.filter(pl.col("filed") < cut)
    return (
        lf.group_by("cik", "start", "end")
        .agg(pl.col("filed").min())
        .with_columns(
            (pl.col("end") - pl.col("start")).dt.total_days().alias("d"),
            (pl.col("filed") + pl.duration(days=1)).alias("known"),
        )
        .select("cik", "start", "end", "d", "known")
        .collect()
        .sort("cik", "end", "start")
    )


def _fs90_rel(per: pl.DataFrame, cut: date | None = None) -> pl.DataFrame:
    """(cik, rel, pend): release dates (the first day a 15:30 decision can use them). 8-K
    item 2.02 announcements and Benzinga releases have pend null; the first filing of each
    period (``known``) has pend = the period end."""
    from veyra import config

    fund = config.DATA_DIR / "clean" / "sec" / "fundamentals.parquet"
    bzp = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
    a = (
        pl.scan_parquet(fund)
        .filter(pl.col("item") == "earnings_ann")
        .select("cik", pl.col("avail").alias("rel"))
    )
    b = (
        pl.scan_parquet(bzp)
        .filter(
            pl.col("cik").is_not_null()
            & pl.col("known_best").is_not_null()
            & (pl.col("date") <= pl.col("known_best"))
        )
        .select(pl.col("cik").cast(pl.String).str.zfill(10), pl.col("known_best").alias("rel"))
    )
    if cut is not None:
        a = a.filter(pl.col("rel") < cut)
        b = b.filter(pl.col("rel") < cut)
    ab = pl.concat([a.collect(), b.collect()]).unique()
    ab = ab.with_columns(pl.lit(None, pl.Date).alias("pend"))
    f = per.group_by("cik", "end").agg(pl.col("known").min().alias("rel"))
    f = f.select("cik", "rel", pl.col("end").alias("pend"))
    return pl.concat([ab.select("cik", "rel", "pend"), f]).sort("cik", "rel")


def _fs90_first_rel(ev: pl.DataFrame, rel: pl.DataFrame, after: str, out: str) -> pl.DataFrame:
    """Adds ``out``: the first release dated after ``after`` (a period end) and within
    ``_FS90_RELMAX`` days of it; a filing counts only for a period ending on or after
    ``after`` - 10 days."""
    j = (
        ev.select("cik", after)
        .unique()
        .join(rel, on="cik", how="inner")
        .filter(
            (pl.col("rel") > pl.col(after))
            & (pl.col("rel") <= pl.col(after) + pl.duration(days=_FS90_RELMAX))
            & (pl.col("pend").is_null() | (pl.col("pend") >= pl.col(after) - pl.duration(days=10)))
        )
        .group_by("cik", after)
        .agg(pl.col("rel").min().alias(out))
    )
    return ev.join(j, on=["cik", after], how="left")


def _fs90_long(per: pl.DataFrame) -> pl.DataFrame:
    """Long quarters (cik, start, end, d, known, src, n_oth, oth_ok, old, fy_d, fq, ak):
    ``src`` "q" a direct quarterly period, "q4" a derived fiscal Q4; ``n_oth`` / ``oth_ok``
    the firm's other quarterly periods first known in the ``_FS90_HIST`` days before (their
    number, all 89-93 days); ``old`` the earliest of their known dates; ``fy_d`` the length
    of the enclosing fiscal year and ``ak`` its known date (the first annual period
    containing the quarter, null if none); ``fq`` the quarter's position in it (0-3)."""
    q = per.filter(pl.col("d").is_between(80, 105))
    direct = q.filter(pl.col("d").is_between(*_FS90_LONG)).with_columns(pl.lit("q").alias("src"))
    ann = per.filter(pl.col("d").is_between(355, 377))
    y9 = per.filter(pl.col("d").is_between(265, 280)).select(
        "cik", "start", pl.col("end").alias("e9"), pl.col("known").alias("k9")
    )
    q4 = (
        ann.join(y9, on=["cik", "start"], how="inner")
        .with_columns(
            ((pl.col("end") - pl.col("e9")).dt.total_days() - 1).alias("dq"),
            pl.max_horizontal("known", "k9").alias("kq"),
        )
        .filter(pl.col("dq").is_between(*_FS90_LONG))
        .select(
            "cik",
            (pl.col("e9") + pl.duration(days=1)).alias("start"),
            "end",
            pl.col("dq").alias("d"),
            pl.col("kq").alias("known"),
            pl.lit("q4").alias("src"),
        )
    )
    lq = (
        pl.concat([direct.select(q4.columns), q4])
        .sort("known", "src")
        .unique(["cik", "end"], keep="first", maintain_order=True)
    )
    oq = q.select("cik", pl.col("end").alias("oe"), pl.col("d").alias("od"),
                  pl.col("known").alias("ok"))  # fmt: skip
    oth = (
        lq.select("cik", "end", pl.col("known").alias("kl"))
        .join(oq, on="cik")
        .filter(
            (pl.col("ok") <= pl.col("kl"))
            & (pl.col("ok") > pl.col("kl") - pl.duration(days=_FS90_HIST))
            & ((pl.col("oe") - pl.col("end")).dt.total_days().abs() > 5)
        )
        .group_by("cik", "end")
        .agg(
            pl.len().alias("n_oth"),
            pl.col("od").is_between(*_FS90_NORM).all().alias("oth_ok"),
            pl.col("ok").min().alias("old"),
        )
    )
    fy = (
        lq.select("cik", "start", "end")
        .join(
            ann.select(
                "cik",
                pl.col("start").alias("as_"),
                pl.col("end").alias("ae"),
                pl.col("known").alias("ak"),
            ),
            on="cik",
        )  # fmt: skip
        .filter((pl.col("start") >= pl.col("as_")) & (pl.col("end") <= pl.col("ae")))
        .sort("ak", "as_")
        .unique(["cik", "end"], keep="first", maintain_order=True)
        .with_columns(
            (pl.col("ae") - pl.col("as_")).dt.total_days().alias("fy_d"),
            ((pl.col("start") - pl.col("as_")).dt.total_days() / 91)
            .round()
            .cast(pl.Int8)
            .alias("fq"),
        )
        .select("cik", "end", "fy_d", "fq", "ak")
    )
    return (
        lq.join(oth, on=["cik", "end"], how="left")
        .join(fy, on=["cik", "end"], how="left")
        .sort("cik", "end")
    )


def _fs90_fye(per: pl.DataFrame) -> pl.DataFrame:
    """(cik, fye, known): fiscal-year ends seen in annual periods (their end, and their start
    - 1 day), each at its first known date."""
    ann = per.filter(pl.col("d").is_between(355, 377))
    a = pl.concat(
        [
            ann.select("cik", pl.col("end").alias("fye"), "known"),
            ann.select("cik", (pl.col("start") - pl.duration(days=1)).alias("fye"), "known"),
        ]
    )
    return a.group_by("cik", "fye").agg(pl.col("known").min()).sort("cik", "fye")


def _fs90_mpos(f: date) -> tuple[int, int]:
    """(month key, days from that month's last day) of a fiscal-year end; a date in the first
    3 days of a month belongs to the previous month."""
    from datetime import timedelta

    if f.day <= 3:
        m_end = f.replace(day=1) - timedelta(days=1)
    else:
        m_end = (f.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
    return m_end.year * 12 + m_end.month, (f - m_end).days


def _fs90_rule(hist: list[date]) -> tuple[str, int, int]:
    """(rule, next year's length under A, under B) from consecutive fiscal-year ends ``hist``
    of one weekday. A: the last weekday of the month (days -6..0 from its end); B: the
    weekday nearest the month end (-3..+3). rule "A", "B", "AB" (both fit) or "" (neither,
    or the month changes). Lengths 364 or 371 days."""
    from datetime import timedelta

    pos = [_fs90_mpos(f) for f in hist]
    if len({k % 12 for k, _ in pos}) != 1:
        return "", 0, 0
    rule = ("A" if all(-6 <= d <= 0 for _, d in pos) else "") + (
        "B" if all(-3 <= d <= 3 for _, d in pos) else ""
    )
    k0 = pos[-1][0]
    kc, dc = _fs90_mpos(hist[-1] + timedelta(days=364))
    same = kc == k0 + 12
    na = 364 if (same and -6 <= dc <= 0) else 371
    nb = 364 if (same and -3 <= dc <= 3) else 371
    return rule, na, nb


def _fs90_ant(per: pl.DataFrame) -> pl.DataFrame:
    """Predictions (cik, f0, known, old, rule, na, nb, pred, nh) for each fiscal-year end F0:
    the history is the firm's fiscal-year ends first known in the ``_FS90_HIST`` days up to
    F0's known date, chained back from F0 at 364/371-day steps (at least 3, one weekday);
    ``pred`` the next year's length where the rule is unambiguous (null where A and B fit and
    disagree)."""
    from datetime import timedelta

    fy = _fs90_fye(per)
    out = []
    for (cik,), g in fy.group_by(["cik"], maintain_order=True):
        fyes, kn = g["fye"].to_list(), g["known"].to_list()
        for i, f0 in enumerate(fyes):
            k0 = kn[i]
            lo = k0 - timedelta(days=_FS90_HIST)
            hist = [(f, k) for f, k in zip(fyes[:i], kn[:i], strict=True) if lo < k <= k0]
            chain = [(f0, k0)]
            for f, k in reversed(hist):
                gap = (chain[-1][0] - f).days
                if gap in (364, 371):
                    chain.append((f, k))
                elif gap > 371:
                    break
            if len(chain) < 3 or len({f.weekday() for f, _ in chain}) != 1:
                continue
            ds = [f for f, _ in reversed(chain)]
            rule, na, nb = _fs90_rule(ds)
            if not rule:
                continue
            pred = na if rule == "A" else nb if rule == "B" else (na if na == nb else None)
            out.append((cik, f0, k0, min(k for _, k in chain), rule, na, nb, pred, len(ds)))
    schema = {"cik": pl.String, "f0": pl.Date, "known": pl.Date, "old": pl.Date,
              "rule": pl.String, "na": pl.Int32, "nb": pl.Int32, "pred": pl.Int32,
              "nh": pl.Int32}  # fmt: skip
    return pl.DataFrame(out, schema=schema, orient="row")


def _fs90_frame(cut: date | None = None) -> pl.DataFrame:
    """Events, one row per (cik, leg, target). leg "ann": the quarter four quarters after a
    long one; "ant": a fiscal Q4 predicted long; "lq": the long quarter itself (for the
    holds from its filing). Columns: ``end`` (the long quarter's end, or F0), ``tend`` (the
    target's end: end + 364 days, F0 + 371, or the long quarter's end), ``E`` (expected
    release: the long quarter's release + 364 days, or F0's Q4 release + 371 days; for "lq"
    its known date), ``known`` (when the event can be formed), ``old`` (the earliest known
    date of an input), ``R`` (the target's release: the first after its earliest possible
    end; null if none), ``stop`` (cancelled from this date: a long Q1-Q3 known inside the
    predicted year), ``amb``, ``rule``, ``src``, ``fy_d``, ``fq``, ``oth_ok``, ``n_oth``,
    ``ak``. Built from facts and releases dated before ``cut`` (the truncation check)."""
    per = _fs90_periods(cut)
    rel = _fs90_rel(per, cut)
    lq = _fs90_long(per)
    cols = ["cik", "leg", "end", "tend", "E", "known", "old", "R", "stop", "amb", "rule",
            "src", "fy_d", "fq", "oth_ok", "n_oth", "ak"]  # fmt: skip
    # the long quarter itself, from its filing
    lqe = lq.with_columns(
        pl.lit("lq").alias("leg"),
        pl.col("end").alias("tend"),
        pl.col("known").alias("E"),
        pl.col("old").fill_null(pl.col("known")),
        pl.lit(None, pl.Date).alias("R"),
        pl.lit(None, pl.Date).alias("stop"),
        pl.lit(False).alias("amb"),
        pl.lit("").alias("rule"),
    )
    # anniversary leg
    an = _fs90_first_rel(lq, rel, "end", "RL").drop_nulls("RL")
    an = an.with_columns(
        pl.lit("ann").alias("leg"),
        (pl.col("end") + pl.duration(days=364)).alias("tend"),
        (pl.col("RL") + pl.duration(days=364)).alias("E"),
        pl.max_horizontal("known", "RL").alias("known"),
        pl.col("old").fill_null(pl.col("known")),
        pl.lit(None, pl.Date).alias("stop"),
        pl.lit(False).alias("amb"),
        pl.lit("").alias("rule"),
    )
    an = _fs90_first_rel(an, rel, "tend", "R")
    # anticipation leg
    at = _fs90_ant(per).with_columns(
        pl.col("pred").is_null().alias("amb"), pl.col("f0").alias("end")
    )
    at = _fs90_first_rel(at, rel, "end", "R0").drop_nulls("R0")
    at = at.filter(pl.col("pred").is_null() | (pl.col("pred") == 371)).with_columns(
        pl.lit("ant").alias("leg"),
        (pl.col("f0") + pl.duration(days=371)).alias("tend"),
        (pl.col("R0") + pl.duration(days=371)).alias("E"),
        pl.max_horizontal("known", "R0").alias("known"),
        pl.lit("fye").alias("src"),
        pl.lit(None, pl.Int64).alias("fy_d"),
        pl.lit(3, pl.Int8).alias("fq"),
        pl.lit(True).alias("oth_ok"),
        pl.lit(None, pl.UInt32).alias("n_oth"),
        pl.lit(None, pl.Date).alias("ak"),
        (pl.col("f0") + pl.duration(days=364)).alias("t0"),
    )
    at = _fs90_first_rel(at, rel, "t0", "R").drop("t0")
    ins = (
        at.select("cik", "f0")
        .join(
            lq.select(
                "cik",
                pl.col("start").alias("ls"),
                pl.col("end").alias("le"),
                pl.col("known").alias("lk"),
            ),
            on="cik",
        )  # fmt: skip
        .filter(
            (pl.col("ls") > pl.col("f0")) & (pl.col("le") < pl.col("f0") + pl.duration(days=330))
        )
        .group_by("cik", "f0")
        .agg(pl.col("lk").min().alias("stop"))
    )
    at = at.join(ins, on=["cik", "f0"], how="left")
    fix = [pl.col("fy_d").cast(pl.Int64), pl.col("n_oth").cast(pl.UInt32),
           pl.col("fq").cast(pl.Int8)]  # fmt: skip
    parts = [x.with_columns(*fix).select(cols) for x in (lqe, an, at)]
    return pl.concat(parts).sort("cik", "leg", "E")


def _fs90_fr() -> pl.DataFrame:
    if "fr" not in _FS90_FR:
        _FS90_FR["fr"] = _fs90_frame()
    return _FS90_FR["fr"]


def _fs90_sel(leg: str, amb: bool = False, w53: bool = False, lit: bool = True,
              fr: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """Events of one leg. ``lit`` (long quarters, "ann" and "lq"): the catalogue's 'other
    quarters 89-93', at least 2 of them; ``w53``: the long quarter's fiscal year is 53 weeks
    (366-375 days), the event formed only once that annual period is known; ``amb``
    ("ant"): keep events where the two rules disagree."""
    fr = _fs90_fr() if fr is None else fr
    e = fr.filter(pl.col("leg") == leg)
    if leg in ("ann", "lq"):
        if lit:
            e = e.filter(pl.col("oth_ok").fill_null(False) & (pl.col("n_oth") >= 2))
        if w53:
            e = e.filter(pl.col("fy_d").is_between(366, 375)).with_columns(
                pl.max_horizontal("known", "ak").alias("known")
            )
    elif not amb:
        e = e.filter(~pl.col("amb"))
    return e


def _fs90_win(p, ev: pl.DataFrame, k: int = 10, h: int = 0, cap: int = _FS90_CAP,
              mode: str = "pre") -> np.ndarray:  # fmt: skip
    """(T, N) count of live events per cell. ``mode`` "pre": rows from ``k`` sessions before
    E (not before the event is known) to the session before the target's release is known,
    at most E + ``cap``; then ``h`` sessions from the release session when the release came
    within the window. "post": only the ``h`` sessions from the release. "from": ``h``
    sessions from E (the "lq" holds from the filing). Rows stop at ``stop`` and more than
    ``_FS90_CAPDAYS`` days after ``old`` (decision 12)."""
    from veyra.research import ahead
    from veyra.research.alphas.dx import _ev_common as E

    out = np.zeros((p.T, p.N), dtype=np.float32)
    if ev.height == 0:
        return out
    ev = E.with_security(ev.rename({"known": "kev"}).with_columns(pl.col("E").alias("known")))
    far = date(2100, 1, 1)
    j = E.cols(p, ev["security_id"].to_list())
    rE = ahead.rows(p, ev["E"].to_numpy())  # may lie after the panel's last session
    rK = E.rows(p, ev["kev"].to_numpy())
    rR = E.rows(p, ev["R"].fill_null(far).to_numpy())
    rS = E.rows(p, ev["stop"].fill_null(far).to_numpy())
    old = ev["old"].to_numpy().astype("datetime64[D]") + np.timedelta64(_FS90_CAPDAYS + 1, "D")
    lim = np.minimum(rS, E.rows(p, old))
    got = rR <= rE + cap
    for i in np.nonzero(j >= 0)[0]:
        spans = []
        if mode == "pre":
            spans.append((max(rE[i] - k, rK[i]), min(rR[i], rE[i] + cap + 1)))
        if mode in ("pre", "post") and h > 0 and got[i]:
            spans.append((max(rR[i], rK[i]), rR[i] + h))
        if mode == "from":
            spans.append((max(rE[i], rK[i]), rE[i] + h))
        for a, b in spans:
            b = min(b, lim[i], p.T)
            if b > a:
                out[a:b, j[i]] += 1.0
    return out


def _fs90_key(kw: dict) -> str:
    return "_".join(f"{k}{kw[k]}" for k in sorted(kw))


def _fs90_leg(p, c: Ctx, leg: str, k: int = 10, h: int = 0, mode: str = "pre",
              **sel) -> np.ndarray:  # fmt: skip
    """Cached window counts of one leg (``_fs90_sel`` options in ``sel``)."""
    kw = {"leg": leg, "k": k, "h": h, "mode": mode} | sel
    return c.get(f"r2fs90_w_{_fs90_key(kw)}",
                 lambda: _fs90_win(p, _fs90_sel(leg, **sel), k=k, h=h, mode=mode))  # fmt: skip


def _fs90_score(p, c: Ctx, legs: list, keep: np.ndarray | None = None, kmin: int = 1,
                gate: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """Sum over ``legs`` [(sign, leg kwargs), ...] of sign x live events. ``keep``: cells
    where events count (others 0). Universe names without an event: 0; sessions with fewer
    than ``kmin`` event names: NaN for every name (no position). ``gate``: names outside it
    NaN (register with gated=True)."""
    s = np.zeros((p.T, p.N), dtype=np.float32)
    for sign, kw in legs:
        s += np.float32(sign) * _fs90_leg(p, c, **kw)
    if keep is not None:
        s = np.where(keep, s, np.float32(0.0))
    on = (s != 0) & c.univ
    out = np.where(c.univ, s, np.float32(np.nan))
    out[on.sum(axis=1) < max(kmin, 1)] = np.nan
    if gate is not None:
        out = ops.gate(out, gate | on)
    return out.astype(np.float32)


_FS90_ANT = (1.0, {"leg": "ant"})
_FS90_ANN = (-1.0, {"leg": "ann"})


def _fs90_small(p, c: Ctx) -> np.ndarray:
    """Market cap below the universe median at the close of t-1."""

    def f():
        mc = ops.delay(c.fund("mcap"), 1)
        med = np.nanmedian(np.where(c.univ & np.isfinite(mc), mc, np.nan), axis=1, keepdims=True)
        with np.errstate(invalid="ignore"):
            return (mc < med).astype(np.float32)

    return c.get("r2fs90_small", f) > 0


def _fs90(name: str, desc: str, **kw):
    return alpha(f"r2_fs90_fourteen_week_quarter{name}", FAMILY, "FS90", desc, horizon="weeks",
                 **kw)  # fmt: skip


@_fs90("", "Anticipation +1: a fiscal Q4 predicted 14 weeks long (next fiscal year 371 days "
       "by the firm's 52/53-week rule, inferred from its last three fiscal-year ends), from 10 "
       "sessions before its expected release (F0's Q4 release + 371 days) through the release; "
       "anniversary -1: the quarter four quarters after a quarter of 96-100 days (the other "
       "quarters of 89-93 days), from 10 sessions before its expected release (the long "
       "quarter's release + 364 days) through the release; other names 0; no event: no "
       "position")  # fmt: skip
def fs90_main(p, c):
    return _fs90_score(p, c, [_FS90_ANT, _FS90_ANN])


@_fs90("__ann", "Anniversary leg alone (-1)")
def fs90_ann(p, c):
    return _fs90_score(p, c, [_FS90_ANN])


@_fs90("__ant", "Anticipation leg alone (+1)")
def fs90_ant(p, c):
    return _fs90_score(p, c, [_FS90_ANT])


@_fs90("__amb", "As the main score, anticipation also where the two calendar rules fit the "
       "history and disagree (ambiguous)")  # fmt: skip
def fs90_amb(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "amb": True}), _FS90_ANN])


@_fs90("__e5", "As the main score, entry 5 sessions before the expected release")
def fs90_e5(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "k": 5}), (-1.0, {"leg": "ann", "k": 5})])


@_fs90("__e20", "As the main score, entry 20 sessions before the expected release")
def fs90_e20(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "k": 20}), (-1.0, {"leg": "ann", "k": 20})])


@_fs90("__h5", "As the main score, held 5 more sessions from the release")
def fs90_h5(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "h": 5}), (-1.0, {"leg": "ann", "h": 5})])


@_fs90("__h21", "As the main score, held 21 more sessions from the release")
def fs90_h21(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "h": 21}), (-1.0, {"leg": "ann", "h": 21})])


@_fs90("__sic", "As the main score, events only in SIC2 20, 35, 36 and 52-59 (catalogue)")
def fs90_sic(p, c):
    return _fs90_score(p, c, [_FS90_ANT, _FS90_ANN], keep=np.isin(c.sic, _FS90_SIC))


@_fs90("__small", "As the main score, events only in names with market cap below the "
       "universe median at t-1 (catalogue: stronger in the smaller half)")  # fmt: skip
def fs90_small(p, c):
    return _fs90_score(p, c, [_FS90_ANT, _FS90_ANN], keep=_fs90_small(p, c))


@_fs90("__w53", "As the main score, anniversary events only where the long quarter's fiscal "
       "year is 53 weeks (formed once that annual period is known)")  # fmt: skip
def fs90_w53(p, c):
    return _fs90_score(p, c, [_FS90_ANT, (-1.0, {"leg": "ann", "w53": True})])


@_fs90("__known21", "The long quarter itself (96-100 days, other quarters of 89-93 days), +1 "
       "for 21 sessions from its first filing (event study: drift after it is known)")  # fmt: skip
def fs90_known21(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "lq", "h": 21, "mode": "from"})])


@_fs90("__known63", "As __known21, +1 for 63 sessions from the filing")
def fs90_known63(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "lq", "h": 63, "mode": "from"})])


@_fs90("__ant_amb_h21", "Anticipation alone, ambiguous predictions included, through the "
       "release and 21 more sessions")  # fmt: skip
def fs90_ant_amb_h21(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "amb": True, "h": 21})])


def _fs90_prem(p, c: Ctx, w: int = 10) -> np.ndarray:
    """Names with an expected release: from w sessions before (a release a year earlier +
    364 days) through the session after (``dx._ev_earn.premium_panel`` on the union of 8-K
    and Benzinga releases)."""
    from veyra.research.alphas.dx import _ev_earn as EE
    from veyra.research.alphas.rx import _event_build as EB

    return c.get(f"r2fs90_prem{w}", lambda: EE.premium_panel(p, EB.ea_any(c), w)) > 0


@_fs90("__vsrel", "As the main score, ranked only among names with an expected release in "
       "the same window (other expected releasers 0: the earnings-announcement premium "
       "hedged); names outside NaN", gated=True)  # fmt: skip
def fs90_vsrel(p, c):
    return _fs90_score(p, c, [_FS90_ANT, _FS90_ANN], gate=_fs90_prem(p, c))


@_fs90("__ctrl_prem", "Control: +1 for every name from 10 sessions before its expected "
       "release (a year after the last) through the session after; other names 0")  # fmt: skip
def fs90_ctrl_prem(p, c):
    s = np.where(_fs90_prem(p, c), np.float32(1.0), np.float32(0.0))
    return np.where(c.univ, s, np.float32(np.nan)).astype(np.float32)


# FS90 second round, after the first results and the event studies (scratch ``event*.py``,
# ex, market-adjusted). The anticipation leg alone is the strongest (0.70 at h0); its window
# also holds the earnings-announcement premium (the control ``__ctrl_prem`` earns 0.43), so
# each leg is re-run ranked only among names with an expected release. The anniversary leg
# drifts up into its release (+0.5% over the 10 sessions before) and falls on the release day
# (-0.6% against -0.3% for all releases, log returns), so an entry 2 sessions before E tests
# the reaction alone. After a long quarter is first filed its firm drifts up (+1.8% over 21
# sessions, +3.4% over 63, against +0.4% / +0.7% after the same firms' other quarters):
# ``__known63`` holds it; the control holds the other quarters of 52/53-week filers.


def _fs90_nq(cut: date | None = None) -> pl.DataFrame:
    """Normal quarters of 52/53-week filers, as "nq" events (cik, E = known, known, old, R,
    stop): a direct quarterly period of 80-95 days whose firm's annual periods first known in
    the ``_FS90_HIST`` days before are all 363 or 370 days long (at least one)."""
    per = _fs90_periods(cut)
    q = (
        per.filter(pl.col("d").is_between(80, 95))
        .sort("known")
        .unique(["cik", "end"], keep="first", maintain_order=True)
    )
    ann = per.filter(pl.col("d").is_between(355, 377)).select(
        "cik", pl.col("d").alias("ad"), pl.col("known").alias("ak")
    )
    ok = (
        q.select("cik", "end", "known")
        .join(ann, on="cik")
        .filter(
            (pl.col("ak") <= pl.col("known"))
            & (pl.col("ak") > pl.col("known") - pl.duration(days=_FS90_HIST))
        )
        .group_by("cik", "end")
        .agg(pl.col("ad").is_in([363, 370]).all().alias("w"), pl.col("ak").min().alias("old"))
        .filter(pl.col("w"))
    )
    return (
        q.join(ok, on=["cik", "end"], how="inner")
        .with_columns(
            pl.lit("nq").alias("leg"),
            pl.col("known").alias("E"),
            pl.lit(None, pl.Date).alias("R"),
            pl.lit(None, pl.Date).alias("stop"),
        )
        .select("cik", "leg", "end", "E", "known", "old", "R", "stop")
        .sort("cik", "E")
    )


def _fs90_leg2(p, c: Ctx, leg: str, k: int = 10, h: int = 0, mode: str = "pre",
               **sel) -> np.ndarray:  # fmt: skip
    """As ``_fs90_leg``; leg "nq" reads ``_fs90_nq``."""
    if leg != "nq":
        return _fs90_leg(p, c, leg, k=k, h=h, mode=mode, **sel)

    def f():
        if "nq" not in _FS90_FR:
            _FS90_FR["nq"] = _fs90_nq()
        return _fs90_win(p, _FS90_FR["nq"], k=k, h=h, mode=mode)

    return c.get(f"r2fs90_w_{_fs90_key({'leg': leg, 'k': k, 'h': h, 'mode': mode})}", f)


def _fs90_vs(p, c: Ctx, legs: list) -> np.ndarray:
    """``_fs90_score`` ranked among names with an expected release (register gated=True)."""
    return _fs90_score(p, c, legs, gate=_fs90_prem(p, c))


@_fs90("__ant_vsrel", "Anticipation leg alone, ranked only among names with an expected "
       "release in the same window (other expected releasers 0); names outside NaN",
       gated=True)  # fmt: skip
def fs90_ant_vsrel(p, c):
    return _fs90_vs(p, c, [_FS90_ANT])


@_fs90("__ann_vsrel", "Anniversary leg alone, ranked only among names with an expected "
       "release in the same window (other expected releasers 0); names outside NaN",
       gated=True)  # fmt: skip
def fs90_ann_vsrel(p, c):
    return _fs90_vs(p, c, [_FS90_ANN])


@_fs90("__w53_vsrel", "As __w53, ranked only among names with an expected release in the "
       "same window; names outside NaN", gated=True)  # fmt: skip
def fs90_w53_vsrel(p, c):
    return _fs90_vs(p, c, [_FS90_ANT, (-1.0, {"leg": "ann", "w53": True})])


@_fs90("__ant_e5", "Anticipation leg alone, entry 5 sessions before the expected release")
def fs90_ant_e5(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "k": 5})])


@_fs90("__ant_e20", "Anticipation leg alone, entry 20 sessions before the expected release")
def fs90_ant_e20(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "k": 20})])


@_fs90("__ant_h5", "Anticipation leg alone, held 5 more sessions from the release")
def fs90_ant_h5(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "h": 5})])


@_fs90("__ant_h21", "Anticipation leg alone, held 21 more sessions from the release")
def fs90_ant_h21(p, c):
    return _fs90_score(p, c, [(1.0, {"leg": "ant", "h": 21})])


@_fs90("__ant_small", "Anticipation leg alone, events only in names with market cap below "
       "the universe median at t-1")  # fmt: skip
def fs90_ant_small(p, c):
    return _fs90_score(p, c, [_FS90_ANT], keep=_fs90_small(p, c))


@_fs90("__ann_e2", "Anniversary leg alone, entry 2 sessions before the expected release (the "
       "release reaction without the drift into it)")  # fmt: skip
def fs90_ann_e2(p, c):
    return _fs90_score(p, c, [(-1.0, {"leg": "ann", "k": 2})])


@_fs90("__ant_known63", "Both readings of the long quarter, +1: the anticipation window "
       "(main) and the 63 sessions from the long quarter's first filing (__known63)")  # fmt: skip
def fs90_ant_known63(p, c):
    return _fs90_score(p, c, [_FS90_ANT, (1.0, {"leg": "lq", "h": 63, "mode": "from"})])


@_fs90("__ctrl_fil63", "Control for __known63: +1 for 63 sessions from the first filing of "
       "every other quarter (80-95 days) of 52/53-week filers (annual periods of 363 or 370 "
       "days)")  # fmt: skip
def fs90_ctrl_fil63(p, c):
    s = _fs90_leg2(p, c, "nq", h=63, mode="from")
    on = (s != 0) & c.univ
    out = np.where(c.univ, s, np.float32(np.nan))
    out[on.sum(axis=1) < 1] = np.nan
    return out.astype(np.float32)
