"""Round 6, family "openings" (F424-F428): evening moves, the size of opening auctions, siblings of a print,
fair opening prices. Everything returned is known at the minute named in each docstring."""

import warnings

import numpy as np
import polars as pl

from veyra.intraday import trade_buckets as TB
from veyra.intraday import trades as TR
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3

from . import _events as E
from . import ratio
from ._macro import last_ext

DAY = np.timedelta64(1, "D")


def normal_spread(D, half_hour: int) -> np.ndarray:
    """(D, N) the cost model's half-spread of that half hour, estimated from earlier sessions only: known
    before the open."""
    full = np.asarray(MP.load_year(D.year, ()).dates).astype("datetime64[D]")
    d = np.searchsorted(full, D.dates.astype("datetime64[D]"))
    return np.asarray(r3._hs(D.year)[d, half_hour], np.float64)


def since_close(D) -> np.ndarray:
    """(D,) the minute (after 09:30 of the session) of the previous session's 16:00: -1050 after an
    ordinary night, a day earlier for each day without a session."""
    x = D.dates.astype("datetime64[D]")
    n = np.concatenate([[1], np.diff(x) // DAY]).astype(np.int64)
    return 390 - 1440 * n


# ---------------------------------------------------------------------- the evening before (F424)


def results_near(D, sessions: int = 1) -> np.ndarray:
    """(D, N) results between the close before the previous session and 09:25 (``sessions`` = 1)."""
    e = D.events("release").filter(pl.col("t") <= -5)
    now = E.mask(D, e)
    return now | E.lately(E.mask(D, D.events("release")), sessions)


def evening_results(D) -> pl.DataFrame:
    """The first results item of a name since the last close: ``d``, ``j``, ``t``, ``what``."""
    e = E.once(D.events("release"))
    return e.select("d", "j", "t", pl.lit("results").alias("what"))


def evening_news(D) -> pl.DataFrame:
    """The first evening item of names whose evening held no results: a story that is the first in 24
    hours, or an 8-K. Left out: names with results since the close before yesterday or an 8-K under 2.02, and
    names with a deal, an offering or an earnings story since the last close to 09:25. ``what``: the story's tag,
    or 8-K."""
    c = since_close(D)
    e = D.events("story", "8-K", "offering").filter(pl.col("t") <= -5)
    e = e.filter(pl.col("t") >= pl.Series(c[e["d"].to_numpy()]))
    bad = e.filter(
        (pl.col("kind") == "offering")
        | ((pl.col("kind") == "8-K") & pl.col("flag"))
        | ((pl.col("kind") == "story") & pl.col("tag").is_in(["m&a", "offerings", "earnings"]))
    )
    out = E.mask(D, bad) | results_near(D)
    e = e.filter(
        ((pl.col("kind") == "8-K") & ~pl.col("flag"))
        | ((pl.col("kind") == "story") & pl.col("flag"))
    )
    e = E.once(e)
    d, j = E.cols(e, "d", "j")
    e = e.filter(pl.Series(~out[d, j]))
    what = pl.when(pl.col("kind") == "8-K").then(pl.lit("8-K")).otherwise(pl.col("tag"))
    return e.select("d", "j", "t", what.alias("what"))


def first_move(D, e: pl.DataFrame, top: int = 2000) -> pl.DataFrame:
    """Events of 16:00-19:59 the evening before, with what 09:25 shows: ``m`` the move from the official
    close to the last price 10-15 minutes after the event, ``z`` the same over the daily volatility, ``gap``
    the last pre-market price over the previous close, ``far`` whether the night was longer than one."""
    c = since_close(D)
    d, j, t = E.cols(e, "d", "j", "t")
    after = t.astype(np.int64) - c[d]
    early = np.concatenate([[True], D.early[:-1]])  # no evening clock after a 13:00 close
    n = (d > 0) & (after >= 0) & (after < 240) & ~early[d] & E.member(D, d, j, top)
    e, d, j, after = e.filter(pl.Series(n)), d[n], j[n], after[n]
    b = 66 + after // 5
    p = np.asarray(D.m.ext_close[d - 1, j], np.float64)
    r, x = np.arange(d.size), np.full(d.size, np.nan)
    for q in range(3):
        g = np.minimum(b + q, 113)
        x = np.where(np.isfinite(p[r, g]), p[r, g], x)
    m = ratio(x, D.after["close"][d - 1, j]) - 1
    gap = ratio(last_ext(D, 0, 65)[d, j], D.pre["pc"][d, j]) - 1
    return e.with_columns(m=pl.Series(m), z=pl.Series(ratio(m, D.pre["sigma"][d, j])), gap=pl.Series(gap),
                          far=pl.Series(c[d] < -1050))  # fmt: skip


# ---------------------------------------------------------------------- opening auctions (F425)


def prints(D, t: int) -> dict[str, np.ndarray]:
    """At minute ``t``, for names that have opened: ``g`` the gap less beta x the sector fund's, ``z`` over the
    daily volatility, ``v`` the opening auction's shares over their usual number, ``s`` the same over the median
    ``v`` of the names of its size (ranks 1-500, 501-1000, 1001-2000) that have opened."""
    g = D.resid(D.opening("r_on", t))
    v = ratio(D.opening("open_vol", t), D.pre["open_vol20"])
    v = np.where(D.opening("open_ok", t), v, np.nan)
    s = np.full(v.shape, np.nan)
    for lo, hi in ((0, 500), (500, 1000), (1000, 2000)):
        q = D.top(hi, lo)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            m = np.nanmedian(np.where(q, v, np.nan), axis=1, keepdims=True)
        s = np.where(q, ratio(v, m), s)
    return {"g": g, "z": ratio(g, D.pre["sigma"]), "v": v, "s": s}


def crowded_day(D) -> np.ndarray:
    """(D,) expiry, index-review and Russell sessions: every auction is large."""
    c = D.cal
    return (c["opex"] | c["russell"] | c["msci"]).to_numpy()


def witness(
    D, d, j, z, w: int = 60, twin: float = 0.6, k: int = 5
) -> tuple[np.ndarray, np.ndarray]:
    """For rows (d, j): the residual gap (in ``z``, over daily volatility) of the name's twin, the neighbour
    whose residual returns of the last ``w`` sessions correlate most and over ``twin``; without one, the median
    of its ``k`` most correlated siblings (from the correlation and text graphs) that have opened. And how
    many stood behind it (NaN and under 3: no witness)."""
    parts = [D.linked(d, j, kind, 10)[:2] for kind in ("corr", "tnic3")]
    r, o = (np.concatenate(x) for x in zip(*parts, strict=True))
    x = pl.DataFrame({"r": r, "o": o}).unique(maintain_order=True)
    r, o = x["r"].to_numpy(), x["o"].to_numpy()
    a, b = D.history(d[r], j[r], w), D.history(d[r], o, w)
    ok = np.isfinite(a) & np.isfinite(b)
    n = ok.sum(axis=1)
    a, b = (
        np.where(ok, q - np.nanmean(np.where(ok, q, np.nan), axis=1, keepdims=True), 0)
        for q in (a, b)
    )
    rho = ratio((a * b).sum(axis=1), np.sqrt((a * a).sum(axis=1) * (b * b).sum(axis=1)))
    x = pl.DataFrame({"r": r, "rho": np.where(n >= w // 2, rho, np.nan), "z": z[d[r], o]})
    x = x.filter(pl.col("rho").is_finite() & pl.col("z").is_finite())
    x = x.sort("r", "rho", descending=[False, True]).with_columns(
        i=pl.int_range(pl.len()).over("r")
    )
    g = x.filter(pl.col("i") < k).group_by("r").agg(
        pl.col("z").median().alias("med"), pl.len().alias("n"),
        pl.col("z").filter(pl.col("i") == 0).first().alias("z1"), pl.col("rho").max().alias("top"))  # fmt: skip
    out, cnt = np.full(d.size, np.nan), np.zeros(d.size, np.int64)
    i = g["r"].to_numpy()
    has = (g["top"] > twin).to_numpy()
    out[i] = np.where(has, g["z1"].to_numpy(), g["med"].to_numpy())
    cnt[i] = np.where(has, 3, g["n"].to_numpy())
    return np.where(cnt >= 3, out, np.nan), cnt


# ---------------------------------------------------------------------- fair opening prices (F426)


def fair_open(D) -> np.ndarray:
    """(D, N) at 09:25: the opening price to expect, the previous close moved by beta x the sector fund's
    pre-market change since the last close (its last price from 09:00 on, brought up to 09:25 with SPY); NaN
    where the fund has not traded since 09:00."""
    pc, spy = D.pre["pc"], D.etf["SPY"]
    x = np.asarray(D.m.ext_close[:, :, 60:65], np.float64)
    cols = np.array(sorted(D.etf.values()))
    s = ratio(x[:, [spy]], pc[:, [spy], None]) - 1  # (D, 1, 5)
    for k in range(1, 5):
        s[:, 0, k] = np.where(np.isfinite(s[:, 0, k]), s[:, 0, k], s[:, 0, k - 1])
    now = s[:, 0, 4]
    r = np.full(pc.shape, np.nan)
    for j in cols:
        y = ratio(x[:, j], pc[:, [j]]) - 1
        b = np.nan_to_num(D.pre["beta"][:, j], nan=1.0)
        last = np.full(D.D, np.nan)
        for k in range(5):
            last = np.where(np.isfinite(y[:, k]), y[:, k] + b * (now - s[:, 0, k]), last)
        r[:, j] = last
    r[:, spy] = now
    sec = np.where(D.sector >= 0, D.sector, spy)
    b = np.where(D.sector >= 0, D.pre["beta_sec"], D.pre["beta"])
    return pc * (1 + np.nan_to_num(b, nan=1.0) * np.take_along_axis(r, sec, axis=1))


def usual_miss(D, fair: np.ndarray, w: int = 60, least: int = 20) -> np.ndarray:
    """(D, N) robust deviation (1.48 x the median absolute value) of the opening print less ``fair`` over the
    previous ``w`` sessions of the year; none in its first ``least``."""
    e = np.abs(ratio(np.where(D.at_open["open_ok"], D.at_open["open"], np.nan), fair) - 1)
    out = np.full(e.shape, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for d in range(least, D.D):
            y = e[max(d - w, 0) : d]
            out[d] = np.where(
                np.isfinite(y).sum(axis=0) >= least, 1.4826 * np.nanmedian(y, axis=0), np.nan
            )
    return out


def morning_share(D) -> np.ndarray:
    """(D, N) dollars traded from 04:00 to 09:25 over a normal day's: known at 09:25."""
    v = np.asarray(D.m.ext_volume[:, :, :65], np.float64) * np.asarray(
        D.m.ext_px[:, :, :65], np.float64
    )
    return ratio(np.nansum(v, axis=2), D.pre["adv"])


# ---------------------------------------------------------------------- pinned targets (F426)

PINNED = r3.R.ROOT.parent / "r6" / "tables" / "openings_pinned.parquet"
PAPER = ("merger_proxy", "tender_offer_response", "tender_offer_third_party")


def _buckets(year: int) -> list:
    """The year's files of ``trade_buckets``. They lie in another folder from 2022 on."""
    d = TR.parts_dir(year, TB.OUT_DIR)
    if not (fs := sorted(d.glob("*.parquet"))):
        raise FileNotFoundError(f"no trade buckets of {year} in {d}")
    return fs


def build_pinned(first: int = 2012, last: int = 2023) -> None:
    """``PINNED``: (security_id, session, ``kind``, ``s10``), known before the open of ``session``.

    ``deal``: targets whose price hangs on a bid. *By paper:* merger proxy (as target), 14D-9 or third-party
    tender offer (as subject) public before the session and in the last 200 days, and a deviation of the ten
    daily returns before the session under 50 bp. *By tape:* a session opened 10-150% above the last close and
    moved under 60 bp from 10:00 to 10:30; from the next session until the first daily range over 250 bp, that
    session included, at most 250 days. ``calm``: the same ten-day deviation, neither paper nor tape. Median
    dollar volume over $1m, last close over $5. Volatility, volume, range and close all end the session before."""
    from datetime import date

    from veyra import config
    from veyra.ingest.storage import write_parquet_atomic

    if last > config.RESEARCH_END.year:
        raise PermissionError("2012-2023 only")
    clean, me = config.DATA_DIR / "clean", "security_id"
    ev = (
        pl.scan_parquet(clean / "sec" / "events.parquet")
        .filter(pl.col("event_type").is_in(PAPER) & ~pl.col("amendment").fill_null(False))
        .filter(pl.when(pl.col("event_type") == "merger_proxy").then(pl.col("side") == "target")
                .otherwise(pl.col("role") == "subject"))
        .filter(pl.col("known").is_between(date(first - 1, 6, 1), date(last, 12, 31)))
        .select(me, pl.col("known").alias("k")).drop_nulls().collect().unique().sort("k")
    )  # fmt: skip
    fs = [
        f
        for y in range(first - 1, last + 1)
        for f in sorted((clean / "bars" / str(y)).glob("*.parquet"))
    ]
    b = (
        pl.scan_parquet(fs)
        .select(me, "date", "open", "high", "low", "close", "ret", "dollar_volume", "split_factor")
        .collect().sort(me, "date")
        .with_columns(
            pc=pl.col("close").shift(1).over(me),
            dv=pl.col("dollar_volume").rolling_median(20).shift(1).over(me),
            s10=pl.col("ret").rolling_std(10).shift(1).over(me),
            range_=pl.col("high") / pl.col("low") - 1,
            split=pl.col("split_factor").fill_null(1) != 1,
        )
        .with_columns(gap=pl.col("open") / pl.col("pc") - 1)
        .filter(pl.col("date") >= date(first, 1, 1))
    )  # fmt: skip
    ok = (pl.col("pc") > 5) & (pl.col("dv") > 1e6)
    low = b.filter(ok & (pl.col("s10") < 0.005)).sort("date")
    low = low.join_asof(ev, left_on="date", right_on="k", by=me, allow_exact_matches=False,
                        check_sortedness=False)  # fmt: skip
    paper = (pl.col("date") - pl.col("k")).dt.total_days() <= 200
    low = low.with_columns(paper=paper.fill_null(False))
    jump = b.filter(ok & pl.col("gap").is_between(0.10, 1.5) & ~pl.col("split")).select(me, "date")
    still = []
    for y in range(first, last + 1):
        for f in _buckets(y):
            still.append(
                pl.scan_parquet(f).filter(pl.col("bucket").is_between(6, 11))
                .select(me, pl.col("session_date").alias("date"), "high", "low")
                .join(jump.lazy(), on=[me, "date"])
                .group_by(me, "date").agg(r=pl.col("high").max() / pl.col("low").min() - 1, n=pl.len()).collect()
            )  # fmt: skip
    still = pl.concat(still).filter((pl.col("r") < 0.006) & (pl.col("n") >= 5))
    tape = (
        b.join(still.select(me, pl.col("date").alias("d0")), on=me)
        .filter((pl.col("date") > pl.col("d0")) & ((pl.col("date") - pl.col("d0")).dt.total_days() <= 250))
        .sort(me, "d0", "date")
        .with_columns(over=(pl.col("range_") > 0.025).cast(pl.Int32).cum_sum().shift(1).over(me, "d0").fill_null(0))
        .filter(ok & (pl.col("over") == 0)).select(me, "date", "s10").unique([me, "date"])
    )  # fmt: skip
    deal = pl.concat([low.filter("paper").select(me, "date", "s10"), tape]).unique([me, "date"])
    calm = (
        low.filter(~pl.col("paper"))
        .select(me, "date", "s10")
        .join(deal, on=[me, "date"], how="anti")
    )
    out = pl.concat(
        [deal.with_columns(kind=pl.lit("deal")), calm.with_columns(kind=pl.lit("calm"))]
    )
    PINNED.parent.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(out.rename({"date": "session"}).sort("session", me), PINNED)


def pinned(D, kind: str) -> tuple[np.ndarray, np.ndarray]:
    """(D, N) names of ``kind`` (``deal`` or ``calm``) on the session, and their ten-day deviation."""
    x = pl.read_parquet(PINNED).filter(
        (pl.col("kind") == kind) & (pl.col("session").dt.year() == D.year)
    )
    x = x.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    x = x.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}).with_columns(pl.col("session").cast(pl.Date)),
               on="session")  # fmt: skip
    ok, s = np.zeros((D.D, D.N), bool), np.full((D.D, D.N), np.nan)
    d, j = x["d"].to_numpy(), x["j"].to_numpy()
    ok[d, j], s[d, j] = True, x["s10"].to_numpy()
    return ok, s


if __name__ == "__main__":
    build_pinned()
