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
