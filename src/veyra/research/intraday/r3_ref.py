"""Reference tables of the round-3 engine (``r3``): what it needs besides the minutes.

``build()`` writes to ``data/research/intraday/r3/``:

- ``days/<year>.parquet``: one row per session and security (every name that is on a 5-minute
  grid in any built year, on all its sessions, plus the ETFs):

  - ``s``: session number (0 = the first session of 2011); ``j``: column on the year's
    ``bars``/``minute_panel`` grid (-1 when the name is not on it that year);
  - ``member`` (a member on that session, not ``suspect``), ``etf`` (its ticker, else null);
  - ``close`` (clean official close), ``open`` (opening auction price, else the daily open),
    ``open_ok`` (an auction print, not the first trade), ``open_t`` (minutes after 09:30 by which
    it was printed, at least 1; null if unknown), ``open_vol``/``close_vol`` (auction shares);
  - ``split``, ``div``: taking effect on that session; ``pc``: the close of the name's previous
    bar, as traded; ``tr``: total-return index at the close, ``trp``: at the previous bar;
  - ``dlret``: on a name's last bar, the delisting return booked after it (``clean.delistings``;
    known only later: for pricing exits, never for signals);
  - ``ref``: the previous close in this session's shares (``pc / split``), what Rule 201
    compares with; ``ssr_prev``: the previous bar's low was 10% or more below its own ``ref``;
  - ``sigma`` (daily volatility, 63 sessions), ``adv`` (dollars, 21 sessions), ``rank`` (by
    ADV among members, 0 = most liquid): all through the previous session;
  - ``ret`` (close to close), ``r_on`` (previous close to the opening price), both total returns;
    ``sig_on`` / ``sig_id``: 63-session volatility of ``r_on`` / of open to close, ``beta``: to SPY
    over 252 sessions, ``sector``: the sector SPDR of the name's SIC code (:func:`sector_etf`) and
    ``beta_sec``: to it, ``open_vol20`` / ``close_vol20``: median auction shares of 20 sessions.
    The norms all end with the previous session;
  - ``borrow``: the yearly rate known that session; ``cutoff``: minute of day by which
    closing-auction orders must be in; ``sic2`` and ``sic`` (4 digits, text): industry; ``mcap``: market
    value at the previous close; ``early``: 13:00 close;

- ``hs/<year>.npy``: ``(D, 13, N)`` half-spread by half hour (return units) of the ``quote2``
  model on the year's grid. ETFs use their own measured effective half-spread instead: the
  year's median over the sampled sessions, times the median ETF's half-hour profile
  (``quote_spreads_u2000.parquet``).

Everything stops at ``config.SEALED_END``. Run ``uv run python -m
veyra.research.intraday.r3_ref``; it needs about 5 GB while the daily panel is loaded.
"""

from __future__ import annotations

import logging
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.clean import delistings, prices
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import trades as TR
from veyra.research import borrow, ops
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E

log = logging.getLogger(__name__)

ROOT = config.DATA_DIR / "research" / "intraday" / "r3"
QUOTES = config.DATA_DIR / "clean" / "intraday" / "quote_spreads_u2000.parquet"
FIRST_YEAR = 2011
SSR_DROP = 0.9  # Rule 201 triggers at 10% below the previous close


def days_path(year: int):
    return ROOT / "days" / f"{year}.parquet"


def hs_path(year: int):
    return ROOT / "hs" / f"{year}.npy"


def sector_etf(sic: str | None) -> str | None:
    """The sector SPDR of a 4-digit SIC code (a coarse map; none for unknown codes).
    Communication services stay in XLK / XLY, their homes for most of 2012-2018."""
    try:
        k = int(sic or "")
    except ValueError:
        return None
    for lo, hi, etf in SIC_ETF:
        if lo <= k <= hi:
            return etf
    return None


# first match wins
SIC_ETF = (
    (2830, 2836, "XLV"), (3841, 3851, "XLV"), (8000, 8099, "XLV"), (8731, 8734, "XLV"),
    (5122, 5122, "XLV"), (5047, 5047, "XLV"), (6324, 6324, "XLV"),
    (1220, 1389, "XLE"), (2910, 2999, "XLE"), (4610, 4619, "XLE"), (4922, 4922, "XLE"),
    (5170, 5179, "XLE"), (3533, 3533, "XLE"), (6792, 6792, "XLE"),
    (4900, 4999, "XLU"),
    (3570, 3579, "XLK"), (3660, 3699, "XLK"), (3820, 3829, "XLK"), (7370, 7379, "XLK"),
    (4800, 4829, "XLK"), (4890, 4899, "XLK"), (4830, 4841, "XLY"), (5045, 5045, "XLK"),
    (5065, 5065, "XLK"),
    (6000, 6999, "XLF"),
    (2000, 2199, "XLP"), (2840, 2844, "XLP"), (5140, 5199, "XLP"), (5400, 5499, "XLP"),
    (5912, 5912, "XLP"), (100, 299, "XLP"), (5331, 5331, "XLP"),
    (1000, 1099, "XLB"), (1400, 1499, "XLB"), (2600, 2699, "XLB"), (2800, 2899, "XLB"),
    (3200, 3399, "XLB"), (800, 899, "XLB"), (2400, 2499, "XLB"),
    (1520, 1531, "XLY"), (2200, 2399, "XLY"), (2500, 2599, "XLY"), (2700, 2799, "XLY"),
    (3000, 3199, "XLY"), (3630, 3659, "XLY"), (3710, 3716, "XLY"), (3750, 3751, "XLY"),
    (3900, 3999, "XLY"), (5000, 5099, "XLI"), (5200, 5999, "XLY"), (7000, 7299, "XLY"),
    (7500, 7999, "XLY"), (8200, 8299, "XLY"),
    (1500, 1799, "XLI"), (3400, 3599, "XLI"), (3700, 3799, "XLI"), (3800, 3819, "XLI"),
    (4000, 4799, "XLI"), (7300, 7399, "XLI"), (8700, 8799, "XLI"),
)  # fmt: skip


def sic_by_month(ids: list[str]) -> pl.DataFrame:
    """``security_id``, ``date`` (first session of effect), ``sic`` (the last known code)."""
    return (
        pl.scan_parquet(config.universe_path())
        .filter(pl.col("security_id").is_in(ids) & (pl.col("effective_start") <= config.RESEARCH_END))
        .select("security_id", pl.col("effective_start").alias("date"),
                pl.col("sic_code").replace("", None).alias("sic"))
        .collect().sort("security_id", "date")
        .with_columns(pl.col("sic").forward_fill().over("security_id"))
        .drop_nulls("sic").sort("date")
    )  # fmt: skip


def norms(x: pl.DataFrame, etfs: dict[str, str], opens: pl.DataFrame) -> pl.DataFrame:
    """Add the trailing norms to :func:`daily_rows` (``etfs``: ticker -> security id; ``opens``:
    auction prices and volumes per name and session)."""
    me = "security_id"
    x = x.join(opens, on=["security_id", "date"], how="left", maintain_order="left").with_columns(
        pl.coalesce("open_auction_price", "open_d").alias("open"),
        pl.col("open_ok").fill_null(False),
    )
    x = x.with_columns(
        ((pl.col("open") * pl.col("split") + pl.col("div")) / pl.col("pc") - 1).alias("r_on"),
        (pl.col("close") / pl.col("open") - 1).alias("_id"),
    )
    tick = {v: k for k, v in etfs.items()}
    e = x.filter(pl.col(me).is_in(list(tick))).select(
        "date", pl.col(me).replace_strict(tick).alias("sector"), pl.col("ret").alias("_rs"))  # fmt: skip
    spy = e.filter(pl.col("sector") == "SPY").select("date", pl.col("_rs").alias("_rm"))
    x = x.join(spy, on="date", how="left", maintain_order="left").sort("date")
    x = x.join_asof(sic_by_month(x[me].unique().to_list()), on="date", by=me,
                    check_sortedness=False)  # fmt: skip
    codes = {c: sector_etf(c) for c in x["sic"].drop_nulls().unique().to_list()}
    x = x.with_columns(
        pl.col("sic").replace_strict(codes, default=None, return_dtype=pl.String).alias("sector")
    )
    x = x.join(e, on=["date", "sector"], how="left").sort(me, "date")

    def beta(f: str) -> pl.Expr:
        b = pl.rolling_cov(pl.col("ret"), pl.col(f), window_size=252, min_samples=60)
        a = pl.when(pl.col("ret").is_not_null()).then(pl.col(f))
        return (b / a.rolling_var(252, min_samples=60)).shift(1).over(me)

    def med(c: str) -> pl.Expr:
        return pl.col(c).rolling_median(20, min_samples=10).shift(1).over(me)

    return x.with_columns(
        pl.col("r_on").rolling_std(63, min_samples=20).shift(1).over(me).alias("sig_on"),
        pl.col("_id").rolling_std(63, min_samples=20).shift(1).over(me).alias("sig_id"),
        beta("_rm").alias("beta"), beta("_rs").alias("beta_sec"),
        med("open_vol").alias("open_vol20"), med("close_vol").alias("close_vol20"),
    ).drop("_id", "_rm", "_rs", "open_auction_price", "open_d")  # fmt: skip


def daily_rows(ids: list[str]) -> pl.DataFrame:
    """Prices, corporate actions, total-return chain and trailing risk per name and session."""
    x = (
        prices.scan_research()
        .filter(pl.col("security_id").is_in(ids) & (pl.col("date") >= date(FIRST_YEAR - 1, 6, 1)))
        .select("security_id", "date", pl.col("open").alias("open_d"), "low", "dollar_volume",
                "ret", pl.col("close_clean").alias("close"), pl.col("tr_index").alias("tr"),
                pl.col("split_factor").fill_null(1.0).alias("split"),
                pl.col("dividend").fill_null(0.0).alias("div"))
        .collect()
        .sort("security_id", "date")
    )  # fmt: skip
    dl = delistings.load()
    if dl is None:
        raise FileNotFoundError("no delisting table")
    dl = dl.select("security_id", pl.col("last_date").alias("date"), "dlret")
    x = x.join(dl.unique(["security_id", "date"]), on=["security_id", "date"], how="left",
               maintain_order="left")  # fmt: skip
    me = "security_id"
    x = x.with_columns(
        pl.col("close").shift(1).over(me).alias("pc"), pl.col("tr").shift(1).over(me).alias("trp")
    ).with_columns((pl.col("pc") / pl.col("split")).alias("ref"))
    x = x.with_columns((pl.col("low") <= SSR_DROP * pl.col("ref")).alias("_ssr"))
    return x.with_columns(
        pl.col("_ssr").shift(1).over(me).fill_null(False).alias("ssr_prev"),
        pl.col("ret").rolling_std(63, min_samples=20).shift(1).over(me).alias("sigma"),
        pl.col("dollar_volume").rolling_mean(21, min_samples=5).shift(1).over(me).alias("adv"),
    ).drop("_ssr", "low", "dollar_volume")


def etf_spreads(years: list[int]) -> tuple[dict[tuple[str, int], float], np.ndarray]:
    """Measured effective half-spread (return units) per ETF id and year, and the (13,) profile
    by half hour relative to the day (median over ETFs and sessions)."""
    q = pl.scan_parquet(QUOTES).filter(
        pl.col("is_etf") & pl.col("session_date").dt.year().is_in(years) & (pl.col("eff_hs_bps") > 0)
    )  # fmt: skip
    q = q.select("session_date", "security_id", "bucket", "eff_hs_bps", "eff_volume").collect()
    day = q.filter(pl.col("bucket") == -1)
    lvl = day.group_by("security_id", pl.col("session_date").dt.year().alias("y")).agg(
        pl.col("eff_hs_bps").median()
    )
    hh = (
        q.filter(pl.col("bucket") >= 0)
        .group_by("session_date", "security_id", (pl.col("bucket") // 6).alias("hh"))
        .agg((pl.col("eff_hs_bps") * pl.col("eff_volume")).sum() / pl.col("eff_volume").sum())
        .join(day.select("session_date", "security_id", pl.col("eff_hs_bps").alias("d")),
              on=["session_date", "security_id"])
        .group_by("hh").agg((pl.col("eff_hs_bps") / pl.col("d")).median()).sort("hh")
    )  # fmt: skip
    return (
        {(a, y): v / 1e4 for a, y, v in lvl.iter_rows()},
        hh["eff_hs_bps"].to_numpy().astype(np.float64),
    )


def build(years: list[int] | None = None) -> None:
    from veyra.research.alphas import Ctx

    built = [y for y in B.years_built() if FIRST_YEAR <= y <= config.RESEARCH_END.year]
    grids = {y: B.load_year(y, fields=()) for y in built}
    ids = sorted(set().union(*(g.ids for g in grids.values())))
    all_dates = np.concatenate([np.asarray(g.dates) for g in grids.values()])
    all_dates = np.unique(all_dates.astype("datetime64[D]"))
    snum = pl.DataFrame({"date": all_dates, "s": np.arange(all_dates.size, dtype=np.int32)})
    a = TR.scan(built).filter(pl.col("security_id").is_in(ids)).select(
        "security_id", pl.col("session_date").alias("date"), "open_auction_price",
        pl.col("open_auction_source").is_in(["print", "official"]).alias("open_ok"),
        pl.col("open_auction_volume").alias("open_vol"),
        ((pl.col("open_auction_time").dt.replace_time_zone(None)
          - pl.col("session_date").cast(pl.Datetime("ms"))).dt.total_milliseconds() / 60_000 - 570)
        .ceil().clip(1, None).cast(pl.Int32).alias("open_t"),
        pl.col("close_auction_volume").alias("close_vol"),
    ).collect().unique(["security_id", "date"], keep="first", maintain_order=True)  # fmt: skip
    etfs = {k: g.ids[j] for g in grids.values() for k, j in g.etf.items()}
    x = norms(daily_rows(ids), etfs, a).join(snum, on="date", how="inner")
    del a
    p = P.cached()
    risk = C.daily_risk(p)
    ctx = Ctx(p)
    rates = borrow.rates(p, ctx)
    mcap = ops.delay(np.asarray(ctx.fund("mcap"), dtype=np.float64), 1)
    etf_lvl, etf_prof = etf_spreads(built)
    prev = None
    for y in built:
        b = B.load_year(y, fields=("close", "ar_num", "ar_n"))
        if years is not None and y not in years:
            prev = b
            continue
        dts = np.asarray(b.dates).astype("datetime64[D]")
        rank = C.liquidity_rank(b, p, adv=risk[1])
        hs = C.spread_table(b, prev, p, "quote2", rank=rank)
        name_of = {v: k for k, v in b.etf.items()}
        for j in name_of:
            # a year without samples (the holdout) takes the ETF's last measured one
            v = next((etf_lvl[b.ids[j], q] for q in range(y, FIRST_YEAR - 1, -1) if (b.ids[j], q) in etf_lvl), None) if y > config.SEALED_END.year else etf_lvl.get((b.ids[j], y))
            if v is not None:
                hs[:, :, j] = (v * etf_prof)[None, :]
        hs_path(y).parent.mkdir(parents=True, exist_ok=True)
        np.save(hs_path(y), hs)
        member = b.daily(p, p.member, False) & ~b.daily(p, p.suspect, True)
        n, dd = b.N, b.D
        sic = np.asarray(p.sic2)
        sic_col = b.daily(p, sic if sic.ndim == 2 else np.broadcast_to(sic, p.member.shape), -1)
        grid = pl.DataFrame({
            "date": np.repeat(dts, n), "security_id": np.tile(np.array(b.ids), dd),
            "j": np.tile(np.arange(n, dtype=np.int32), dd), "member": member.reshape(-1),
            "rank": np.where(member, rank, -1).reshape(-1).astype(np.int32),
            "borrow": b.daily(p, rates).reshape(-1).astype(np.float32),
            "mcap": b.daily(p, mcap).reshape(-1),
            "cutoff": E.moc_cutoff(b).reshape(-1).astype(np.int32),
            "sic2": np.asarray(sic_col).reshape(-1).astype(np.int32),
            "etf": pl.Series([name_of.get(j) for j in range(n)] * dd, dtype=pl.String),
        })  # fmt: skip
        out = (
            x.filter(pl.col("date").dt.year() == y)
            .join(grid, on=["date", "security_id"], how="left")
            .join(pl.DataFrame({"date": dts, "early": np.asarray(b.early)}), on="date", how="left")
            .with_columns(
                pl.col("j").fill_null(-1), pl.col("rank").fill_null(-1),
                pl.col("member").fill_null(False),
                pl.col("mcap").fill_nan(None),
                pl.col("borrow").fill_nan(None).fill_null(borrow.GC_RATE),
            )
            .sort("s", "security_id")
        )  # fmt: skip
        if out.select("s", "security_id").is_duplicated().any():
            raise ValueError(f"{y}: a name has two rows on one session")
        write_parquet_atomic(out, days_path(y))
        log.info("r3 ref %d: %d rows, %d member name-days", y, out.height, out["member"].sum())
        prev = b


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
