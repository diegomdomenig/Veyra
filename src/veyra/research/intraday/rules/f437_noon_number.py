"""F437 (round 6; TR-03): a hard number that lands while everybody is at work.

Story. Results, an outlook or a dividend change published in the session are on no calendar; nobody has prepared, often no call explains
them, and whoever quotes the stock assumes that nothing is scheduled. The first minutes don't finish the job.

Rule. Ranks 1-2000, items known 09:45-14:45, first such item of the day. The sign comes from the *figure*, not the price:
- results: earnings per share against the year before (the 8-K's own table, ``ft_release``) or against the figure in the
  headline (estimate, else last year); first results item of the session's window, and a burst of volume within half an hour (EV62's);
- outlook: the figure against the estimate in the same headline, no results in this or the last five sessions;
- dividend: raised by 10% or more, or cut.
The sector-relative move from the last mark before the item (results: the minute before the burst, if earlier) to five minutes after the later of item and
burst agrees with the figure and is over half a unit. Enter then at market. Main: out in the closing auction; variant: held an hour.

Editor's choices. Entry at +5 as in the tested parents (EV62 26.0 in the hour, EV39 20.2 to the close), signs the practice critic could
code, all three kinds in the main with the kind as a column (the truth critic wants dividends apart: read it there). The ``release``
table dates only the "no results before" filter: its in-session rows vanish in 2015, when the source of the time changes, so events
here are timed by the 8-K's acceptance or the headline alone. Counts by year are part of the result.

Control. Figure and first minutes *disagree*, followed with the price.
Counted before pricing: 298 trades in 2012-2017 (75, 85, 60, 28, 28, 22 a year: the feed fades), 149 of them in ranks 1-1000,
under the limit of 150; so the main takes all ranks, and ranks 1-1000, where the critics wanted it, are a variant.
Forecast 16 at 12, 50 a year. Kills it: under its cost, the control earns as much, or results alone carry it.

Seen in 2012-2017 (five variants priced): main 30.1 at 9.5, t 1.7, but -1.5 without the six best days; the control, where figure and
price disagree, 39.8; held an hour 25.1 at 13.8 against 18.5; ranks 1-1000 14.4, t 0.8. The figure adds nothing to the price.
Failed its control; no bar is set."""

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD

from . import (
    Spec,
    Variant,
    _head,  # noqa: F401 - adds the headline figures to a year's events
    hold,
    partial,
    sector,
)
from . import _events as E
from . import _more as M

EPS = config.DATA_DIR / "research" / "intraday" / "r4" / "ft_release.parquet"


def _add(D):
    """``+c6eps``: 8-Ks with results by their acceptance (the ``t`` of ``8-K`` events), ``side`` the sign of earnings
    per share less the year before's in the release's own table."""
    if D.ev is None:
        return
    x = (
        pl.read_parquet(EPS, columns=["accn", "eps", "eps_was"])
        .drop_nulls()
        .unique("accn", keep="none")
    )
    x = x.with_columns(s=(pl.col("eps") - pl.col("eps_was")).sign()).filter(pl.col("s").is_finite())
    e = D.ev.filter((pl.col("kind") == "8-K") & pl.col("flag"))
    e = e.join(x.select("s", ref="accn"), on="ref").with_columns(
        kind=pl.lit("+c6eps"), side=pl.col("s")
    )
    e = e.select([pl.col(k).cast(v) for k, v in D.ev.schema.items()])
    D.ev = pl.concat([D.ev, e]).sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)


def _items(D):
    """d, j, t, side, kind of the day's first item with a figure, 09:45-14:45."""
    n = pl.col("side") != 0
    r = M.ev(
        D,
        "+c6eps",
        "+n_eps",
        q=n & ((pl.col("kind") == "+c6eps") | pl.col("tag").is_in(["est", "yoy"])),
    )
    rel = D.events("release", "8-K", "+n_eps").filter((pl.col("kind") != "8-K") | pl.col("flag"))
    fresh = (
        E.once(rel).select("d", "j", t0="t").filter(pl.col("t0") > -5)
    )  # nothing known at the open
    r = E.once(r.join(fresh, on=["d", "j"], how="semi")).with_columns(what=pl.lit("results"))
    g = M.ev(D, "+n_geps", "+n_grev", q=n & (pl.col("tag") == "est")).with_columns(
        what=pl.lit("outlook")
    )
    v = pl.col("value")
    cut = pl.col("tag") == "cut"
    big = ((pl.col("tag") == "raise") & (v >= 0.10)) | (cut & (v <= -0.10))
    b = M.ev(D, "+div", q=big).with_columns(
        what=pl.lit("dividend"), side=pl.when(cut).then(-1).otherwise(1)
    )
    c = ["d", "j", "t", "side", "what"]
    e = pl.concat(
        [x.select(c).cast({"side": pl.Float64, "d": pl.Int64, "j": pl.Int64}) for x in (r, g, b)]
    )
    e = e.filter(pl.col("t").is_between(15, 315)).sort("d", "j", "t", "what")
    return e.unique(["d", "j"], keep="first", maintain_order=True).sort("d", "t", "j")


def noon(D, agree=True, z=0.5, top=2000, lo=0):
    e = _items(D)
    d, j, t, s, what = E.cols(e, "d", "j", "t", "side", "what")
    res = what == "results"
    old = E.lately(E.mask(D, D.events("release")), 5)[d, j]
    n = E.member(D, d, j, top, lo) & (res | (~old & ~M.results(D, d, j, t, 5)))
    d, j, t, s, what, res = (x[n] for x in (d, j, t, s, what, res))
    t = t.astype(np.int64)
    if not d.size:
        return D.frame([], [], 0, [], k_z=[])
    px, vol = np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
    i, r = np.arange(390), np.arange(d.size)
    etf = D.sector[d, j]
    beta = np.where(etf >= 0, D.pre["beta_sec"][d, j], np.nan)
    etf = np.where(np.isfinite(beta), etf, D.etf["SPY"])
    beta = np.where(np.isfinite(beta), beta, np.nan_to_num(D.pre["beta"][d, j], nan=1.0))
    h = np.asarray(D.m.px[d, etf], np.float64)

    def carried(x):
        return x[r[:, None], np.maximum.accumulate(np.where(np.isfinite(x), i, 0), axis=1)]

    p, q = carried(px), carried(h)
    norm = np.repeat(np.asarray(D.dv20[d, :, j], np.float64), 5, axis=1) / 5
    var = np.repeat(np.asarray(D.rvr[d, :, j], np.float64), 30, axis=1) / 5
    m = np.zeros_like(p)
    with np.errstate(invalid="ignore", divide="ignore"):
        m[:, 1:] = p[:, 1:] / p[:, :-1] - 1
        hit = (np.nan_to_num(px * vol) >= 10 * norm) & (np.abs(m) >= 3 * np.sqrt(var))
    hit &= (i >= np.maximum(t - 30, 1)[:, None]) & (i <= np.minimum(t + 30, 379)[:, None])
    b = np.where(hit.any(axis=1), hit.argmax(axis=1), -1)
    at = np.where(res, np.maximum(b + 1, t), t) + 5
    base = np.where(res & (b >= 1), np.minimum(b, t - 2), t - 2)
    ok = (~res | (b >= 1)) & (at <= 380)
    at = np.minimum(at, 389)
    with np.errstate(invalid="ignore", divide="ignore"):
        # minute i ends at i + 1: the last price known at a time is that of the minute before it
        x = p[r, at - 1] / p[r, base - 1] - 1 - beta * (q[r, at - 1] / q[r, base - 1] - 1)
        u = x / np.sqrt(var[r, base] * (at - base))
        ok &= np.abs(u) >= z
        ok &= (np.sign(u) == s) == agree
    d, j, at, u, what, t = (y[ok] for y in (d, j, at, u, what, t))
    return D.frame(d, j, at, np.sign(u), k_z=np.abs(u), k_what=what, k_t=t)


def P(**kw):
    return sector(partial(noon, **kw))


DAY = Spec()
VARIANTS = [
    Variant("TR-03", "main: figure and first minutes agree, to the closing auction", P(), DAY, minutes=True),
    Variant("TR-03", "control: figure and price disagree, with the price", P(agree=False), DAY, minutes=True),
    Variant("TR-03", "held an hour", P(), hold(60), minutes=True),
    Variant("TR-03", "control: disagree, with the price, held an hour", P(agree=False), hold(60), minutes=True),
    Variant("TR-03", "ranks 1-1000, to the closing auction", P(top=1000), DAY, minutes=True),
]  # fmt: skip
DIFFS = [
    ("TR-03 main: figure and first minutes agree, to the closing auction",
     "TR-03 control: figure and price disagree, with the price"),
    ("TR-03 held an hour", "TR-03 control: disagree, with the price, held an hour"),
]  # fmt: skip
