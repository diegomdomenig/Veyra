"""F224: where shares are dear to borrow, shorts are rented by the day: sold in the morning and bought back
by the close (FT22); a burst of short sales in a name with fails must be bought in by a known open
(CF28); lent shares are called back for the vote (CF26); trouble shows first in a company's preferred
shares (FT24).

The slow tables are read from outside ``Data``: fails by publication date, short volume one session late,
13F at the quarter's snapshot, preferreds and votes by the session before. ``Rule 201`` drops are the
engine's. The engine charges borrow for nights only."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, partial, ratio, sides, to_sector
from . import _events as E
from . import _levels as L
from . import _more as M
from . import _r4f as R
from .f183_threshold_list import days_on

T = 370


# --------------------------------------------------------------------------- FT22


def failing(D) -> np.ndarray:
    """(D, N) worst day's fails over shares outstanding in the last published file (0: not in it)."""
    if "_fails" not in D.__dict__:
        f = R.table("fails")
        x = M.asof(D, f.select("security_id", "day", value="top"), 25)
        with np.errstate(invalid="ignore", divide="ignore"):
            D.__dict__["_fails"] = np.nan_to_num(x) * D.pre["pc"] / D.pre["mcap"]
    return D.__dict__["_fails"]


def tight(D, fails=True, si=False) -> np.ndarray:
    """(D, N) mean rank among members of fails over shares, the short share of off-exchange volume (20
    sessions), low 13F ownership and, from 2018, short interest over shares."""
    key = f"_tight_{fails}_{si}"
    if key not in D.__dict__:
        ok = D.top(2000)
        own = M.asof(D, R.table("holders"), 200)
        parts = [L.short_volume(D, 20)[0], -own, L.short_interest(D)]
        if fails:
            parts.append(np.where(np.isfinite(D.pre["mcap"]), failing(D), np.nan))
        if si:
            parts = [L.short_interest(D)]
        x = np.stack([L.pct_rank(np.where(ok, p, np.nan)) for p in parts])
        n = np.isfinite(x).sum(axis=0)
        s = np.where(n >= min(2, len(parts)), np.nansum(x, axis=0) / np.maximum(n, 1), np.nan)
        D.__dict__[key] = L.pct_rank(s)
    return D.__dict__[key]


def week(D) -> np.ndarray:
    """(D, N) return of the 5 sessions before this one."""
    if "_week" not in D.__dict__:
        x = np.log1p(np.nan_to_num(L.hist(D, "ret", 5)))
        c = np.concatenate([np.zeros((1, D.N)), np.cumsum(x, axis=0)])
        D.__dict__["_week"] = c[5:-1] - c[:-6]
    return D.__dict__["_week"]


def rent(D, night=False, up=True, q=0.95, control=False, top=2000, **kw):
    """The tightest 5% that rose (``up`` False: fell) over the last 5 sessions, off the threshold list: sold from the
    open to the close; ``night``: bought at the close for the next open. ``control``: names of the looser
    half, weighted to the same volatility and size."""
    x = tight(D, **kw)
    w = week(D)
    with np.errstate(invalid="ignore"):
        base = D.top(top) & ((w > 0) if up else (w < 0)) & (days_on(D) == 0)
        a, b = base & (x >= q), base & (x < 0.5)
    if not control:
        out, wt = a, np.ones(a.shape)
    else:
        s = L.pct_rank(np.where(D.top(2000), D.pre["sigma"], np.nan))
        cell = np.where(np.isfinite(s), np.minimum(np.nan_to_num(s) * 10, 9).astype(int) * 4 + np.maximum(R.tier(D), 0), 0)
        key = np.arange(D.D)[:, None] * 40 + cell
        na, nb = (np.bincount(key[m], minlength=D.D * 40) for m in (a, b))
        wt = ratio(na, nb)[key]
        out = b & np.isfinite(wt) & (wt > 0)
    f = sides(D, out * (1.0 if night else -1.0), T if night else -5, weight=np.where(out, wt, 1.0),
              beta=R.night_beta(D) if night else R.day_beta(D))  # fmt: skip
    return f if night else to_sector(D, f)


# --------------------------------------------------------------------------- CF28


@lru_cache(maxsize=3)
def _bursts(year: int) -> pl.DataFrame:
    """Security-days with reported short volume over 4 times the mean of the 20 sessions before."""
    x = pl.concat([
        pl.scan_parquet(config.DATA_DIR / "clean" / "finra" / "short_volume" / f"{y}.parquet")
        .filter(pl.col("security_id").is_not_null()).group_by("security_id", "date")
        .agg(pl.col("short_volume").sum()).collect() for y in (year - 1, year)
    ]).sort("security_id", "date")  # fmt: skip
    m = pl.col("short_volume").rolling_mean(20, min_samples=15).shift(1).over("security_id")
    return x.with_columns(m=m).filter((pl.col("short_volume") > 4 * pl.col("m")) & (pl.col("m") > 0)).select(
        "security_id", "date")  # fmt: skip


T2 = np.datetime64("2017-09-05")  # trades from here on settle in two days


def closeout(D, shift=0, least=0.003, side=1, t=T, old=False, hard=True):
    """Names whose last published fails were over ``least`` of the shares (``hard`` False: under a hundredth of that)
    and whose short volume burst on session S: bought at the close of S+3 (S+2 from September 2017), the
    eve of the forced purchase. ``shift``: that many sessions off; ``old``: the old clock throughout."""
    b = _bursts(D.year)
    day = b["date"].to_numpy().astype("datetime64[D]")
    s = R.calendar_day(D, day) + np.where((day < T2) | old, 3, 2) + shift
    _, d, j = R.place(D, b["security_id"].to_list(), s)
    x = np.zeros((D.D, D.N), bool)
    x[d, j] = True
    f = failing(D)
    x &= D.top(2000) & ((f > least) if hard else (f < least / 100))
    return sides(D, side * x.astype(float), t, beta=R.night_beta(D) if side > 0 else R.day_beta(D))


# --------------------------------------------------------------------------- CF26


@lru_cache(maxsize=1)
def _meetings() -> pl.DataFrame:
    """Expected record dates: 57 days before the day a year after the last vote (8-K item 5.07)."""
    f = pl.scan_parquet(config.DATA_DIR / "clean" / "sec" / "filings.parquet").filter(
        (pl.col("form") == "8-K") & pl.col("items").str.contains("5.07", literal=True) & pl.col("report").is_not_null()
        & (pl.col("filed") <= M.r3_events_more.FIRST_HI)).select("cik", "accn", "filed", "report", "accepted").collect()  # fmt: skip
    f = M.r3_events_more._by_security(f.filter(pl.col("accepted").is_not_null()))
    f = f.filter((pl.col("filed") - pl.col("report")).dt.total_days().is_between(0, 10))
    return f.select("security_id", record=pl.col("report") + pl.duration(days=364 - 57)).unique()


@lru_cache(maxsize=1)
def _contested() -> pl.DataFrame:
    f = pl.scan_parquet(config.DATA_DIR / "clean" / "sec" / "filings.parquet").filter(
        pl.col("form").is_in(["DFAN14A", "PREC14A", "DEFC14A"]) & pl.col("accepted").is_not_null()
        & (pl.col("filed") <= M.r3_events_more.FIRST_HI)).select("cik", "accn", "filed", "accepted").collect()  # fmt: skip
    return M.r3_events_more._by_security(f).select("security_id", day="filed", value=pl.lit(1.0))


def recall(D, after=False, crowd=True, contested=False):
    """The most crowded tenth (short interest from 2018, short share of volume before): bought at the close 5
    sessions before the expected record date, or sold at the close of that date (``after``)."""
    e = _meetings()
    s = R.calendar_day(D, e["record"].to_numpy())
    _, d, j = R.place(D, e["security_id"].to_list(), s, 0 if after else -5)
    c = L.crowding(D)
    x = np.zeros((D.D, D.N), bool)
    x[d, j] = True
    with np.errstate(invalid="ignore"):
        x &= D.top(2000) & ((c >= 0.9) if crowd else (c < 0.7))
    if contested:
        x &= np.isfinite(M.asof(D, _contested(), 180))
    return to_sector(D, sides(D, (-1.0 if after else 1.0) * x, T, beta=R.day_beta(D)))


# --------------------------------------------------------------------------- FT24


def preferred(D, side=-1, z=2.0, calm=0.5, two=False, other=False):
    """The session before, the preferred shares of a company (at least $50,000 traded on both days, not ex
    dividend) fell ``z`` of their own deviations against the median preferred, with the common within half a
    daily deviation of its sector-free norm: the common is sold from the open. ``side`` 1: the preferred
    rose; ``other``: the names of the industry instead."""
    p = R.table("pref").filter((pl.col("dv") > 5e4) & (pl.col("dv0") > 5e4) & ~pl.col("ex") & pl.col("z").is_not_null())
    p = p.group_by("security_id", "s").agg(pl.col("z").mean(), n=(pl.col("z") * side >= z).sum(), e=pl.col("e").mean())
    p = p.filter((pl.col("z") * side >= z) & (pl.col("e").abs() >= 0.005))
    if two:
        p = p.filter(pl.col("n") >= 2)
    p = p.sort("s", "security_id")
    _, d, j = R.place(D, p["security_id"].to_list(), p["s"].to_numpy(), 1)
    if not d.size:
        return D.frame([], [], 0, [])
    h = D.history(d, j, 1, "z")[:, 0]
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (np.abs(h) < calm)
    d, j = d[k], j[k]
    x = np.zeros((D.D, D.N))
    if other:
        sic = D.pre["sic"]
        for a, b in zip(d, j, strict=True):
            x[a, D.top(2000)[a] & (sic[a] == sic[a, b])] = side
        x[d, j] = 0
    else:
        x[d, j] = side
    return to_sector(D, sides(D, x, -5, beta=R.day_beta(D)))


NIGHT = Spec(entry="moc", exit="open", days=1)


def AM(m):
    return Spec(entry="moc", exit="minute", at=m, days=1)


C5 = Spec(entry="moc", exit="close", days=5)
OLD = "after September 2017 the forced purchase moved a day: this clock should fail there"
VARIANTS = [
    Variant("FT22", "main: tight 5%, up on the week, short open to close", rent, M.MOO),
    Variant("FT22", "loose half, same volatility and size (control)", partial(rent, control=True), M.MOO),
    Variant("FT22", "tight 5%, down on the week, short open to close", partial(rent, up=False), M.MOO),
    Variant("FT22", "tight 5%, without fails", partial(rent, fails=False), M.MOO),
    Variant("FT22", "short interest alone, from 2018", partial(rent, si=True), M.MOO),
    Variant("FT22", "tight 5%, ranks 1-1000", partial(rent, top=1000), M.MOO),
    Variant("FT22", "tight 5%, up on the week, long close to open", partial(rent, night=True), NIGHT),
    Variant("FT22", "loose half (control), long close to open", partial(rent, night=True, control=True), NIGHT),
    Variant("CF28", "main: fails and a short burst, eve of the buy-in, to the open", closeout, NIGHT),
    Variant("CF28", "to 09:45", closeout, AM(15)),
    Variant("CF28", "to 10:30", closeout, AM(60)),
    Variant("CF28", "one session earlier (control)", partial(closeout, shift=-1), NIGHT),
    Variant("CF28", "one session later (control)", partial(closeout, shift=1), NIGHT),
    Variant("CF28", "the old clock throughout (control)", partial(closeout, old=True), NIGHT, OLD),
    Variant("CF28", "burst without fails (control)", partial(closeout, hard=False), NIGHT),
    Variant("CF28", "short from 10:30 of the buy-in to the close", partial(closeout, shift=1, side=-1, t=60), Spec()),
    Variant("CF26", "main: crowded, 5 sessions before the record date", recall, C5),
    Variant("CF26", "not crowded (control), before", partial(recall, crowd=False), C5),
    Variant("CF26", "crowded, short the 5 sessions after", partial(recall, after=True), C5),
    Variant("CF26", "not crowded (control), after", partial(recall, after=True, crowd=False), C5),
    Variant("CF26", "contested, crowded or not, before", partial(recall, contested=True, crowd=False), C5),
    Variant("FT24", "main: preferred down, common flat, short to the close", preferred, M.MOO),
    Variant("FT24", "3 sessions", preferred, Spec(entry="moo", exit="close", days=3)),
    Variant("FT24", "preferred up, common flat, long", partial(preferred, side=1), M.MOO),
    Variant("FT24", "same industry (control)", partial(preferred, other=True), M.MOO),
]  # fmt: skip
