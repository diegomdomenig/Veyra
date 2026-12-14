"""Clean daily bars keyed by security, with split/dividend-adjusted total returns.

For each bar (security, date):
- ``close`` and the other OHLCV fields are the raw, unadjusted values.
- ``close_clean`` is ``close`` with bad prints repaired (see ``_repair_bad_closes``) and, from
  2010 where the tick-trade features have a closing-auction print, set to that print when the
  daily close is more than 1% away from it (``close_from_auction``; see ``_auction_closes``).
- ``split_factor`` is the number of new shares per old share taking effect on this bar:
  Massive splits (spinoffs appear there as fractional splits), derived spinoff factors from
  ex-distribution lines, and inferred splits Massive is missing (e.g. GOOG on 2014-04-03).
- ``dividend`` is the USD cash per share going ex on this bar.
- ``ret = (close_clean * split_factor + dividend) / prev_close_clean - 1``: the total return
  from the previous bar of the same security. ``ret_price`` excludes the dividend.
- ``tr_index`` = cumulative product of (1 + ret), starting at 1 on the first bar. Only past
  data goes into it, so it is safe for point-in-time use.
- ``ret_suspect`` flags moves beyond 5x either way that no corporate action explains: real
  (biotech, meme spikes, collapses) or an unrecorded share exchange (bankruptcy emergence).
  Downstream code should not hold positions across them.

Raw dollar volume (``dollar_volume = vwap * volume``) needs no adjustment.
Layout: ``data/clean/bars/YYYY/part-N.parquet``; read with ``scan()``.
"""

from __future__ import annotations

import logging
import math
from datetime import date

import polars as pl

from veyra.clean import identity
from veyra.ingest import bulk, grouped_daily
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

BARS_DIR = identity.CLEAN_DIR / "bars"
EVENTS_PATH = identity.CLEAN_DIR / "price_events.parquet"

ASOF_DAYS = 7  # a corporate action dated on a non-trading day applies to the next bar
ASOF_GAP_DAYS = 60  # ... or, if the stock traded just before it and then paused, the next bar
SPIKE = math.log(1.75)  # a reverting move this large is a bad print
SPIKE_NET = math.log(1.25)  # ... if it nets out to less than this over two days
VWAP_BAD = math.log(2.0)  # close this far from VWAP, contradicted by the next close
REPAIR_VWAP_OK = math.log(1.5)
INFER_MIN = math.log(1.8)  # smallest move considered for an inferred split
INFER_TOL = math.log(1.015)  # ratio must be within 1.5% of a round split ratio
INFER_REVERT = math.log(1.4)  # ... and the next bar must not undo it
INFER_DV_MAX = 3.0  # ... and dollar volume must look normal (a crash spikes it)
INFER_MIN_PRICE = 0.10  # ... and both prices above a dime (penny warrants move a tick at a time)
DIV_CHECK_YIELD = 0.25  # dividends above 25% of the price must be confirmed by the price ...
DIV_REJECT_WITH = math.log(1.5)  # ... i.e. not turn the day into a >1.5x move
SPLIT_REJECT_WITH = math.log(3.0)  # a split record that creates a >3x move ...
SPLIT_REJECT_WITHOUT = math.log(1.5)  # ... on a day that is normal (<1.5x) without it is wrong
AUCTION_FIX = math.log(1.01)  # daily close this far from the closing-auction print is replaced
AUCTION_FROM_YEAR = 2010  # auction prints are identified on >99% of sessions from 2010
SUSPECT = math.log(5.0)  # unexplained moves beyond 5x either way are flagged ret_suspect

# Corporate actions that neither Massive nor the derived spinoff factors record, checked by hand
# against our own prices. ``factor`` multiplies the bar's split factor (new shares per old, a
# spinoff as (ex price + value distributed) / ex price). (security_id, bar date, factor, note).
MANUAL_FACTORS: tuple[tuple[str, str, float, str], ...] = (
    ("DWDP@2017-09-01", "2019-04-02", (36.49 + 56.25 / 3) / 36.49,
     "Dow Inc. spinoff, 1 DOW per 3 DWDP (DOW closed 56.25)"),
    ("DWDP@2017-09-01", "2019-06-03", 1 + 24.81 / 76.1,
     "Corteva spinoff, 1 CTVA per 3 DWDP (CTVA closed 24.81), on top of the 1:3 reverse split"),
    ("ASCA@2004-01-02", "2016-12-02", 0.334,
     "Envision Healthcare Holdings into AmSurg (Envision Healthcare Corp), 0.334 per share"),
)  # fmt: skip


def manual_factors() -> pl.DataFrame:
    """``MANUAL_FACTORS`` as rows of the derived-factor table."""
    return pl.DataFrame(
        {
            "security_id": [r[0] for r in MANUAL_FACTORS],
            "bar_date": [date.fromisoformat(r[1]) for r in MANUAL_FACTORS],
            "k_derived": [float(r[2]) for r in MANUAL_FACTORS],
        }
    )


# Integer ratios only: fractional ratios (3:2, 5:2) are too easily confused with real moves
# (ITCI 2016 fell to 1/2.5 of its price on trial results).
NICE_RATIOS = [
    float(n) for n in (2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 100, 200, 1000)
]


# --------------------------------------------------------------------------- inputs


def load_bars() -> pl.DataFrame:
    tmap = identity.load_ticker_map().select("security_id", "ticker", "start_date", "end_date")
    bars = (
        pl.scan_parquet(grouped_daily.DIR / "*" / "*.parquet")
        .select("date", "ticker", "open", "high", "low", "close", "volume", "vwap", "transactions")
        .collect()
        .sort("date")
    )
    bars = bars.join_asof(
        tmap.sort("start_date"),
        left_on="date",
        right_on="start_date",
        by="ticker",
        strategy="backward",
        check_sortedness=False,
    )
    missing = bars.filter(pl.col("security_id").is_null() | (pl.col("date") > pl.col("end_date")))
    if missing.height:
        raise RuntimeError(f"{missing.height} bars not covered by the ticker map; rebuild identity")
    return bars.drop("start_date", "end_date").sort("security_id", "date")


def _resolve_security(events: pl.DataFrame, tmap: pl.DataFrame) -> pl.DataFrame:
    """(_eid, ticker, event_date) -> (_eid, security_id, via).

    Usually the ticker's own segment around the date (``via = "ticker"``; the nearest one when
    a reused symbol has two). Massive also files many historical actions under the company's
    *current* ticker (ArcBest's 2004-2013 dividends are under ARCB, though it traded as ABFS):
    those go to the security that later carries the ticker and was trading on the date
    (``via = "current_ticker"``), if exactly one did, and only into a ticker period with no
    records of its own. Otherwise a reverse merger imports the other party's history: MCHB's
    2012 dividends are the old Mechanics Bank's, not HomeStreet's, which became MCHB in 2025."""
    seg = tmap.select("security_id", "ticker", "start_date", "end_date")

    def near(lo: str, hi: str) -> pl.Expr:
        return (pl.col("event_date") >= pl.col(lo) - pl.duration(days=ASOF_DAYS)) & (
            pl.col("event_date") <= pl.col(hi) + pl.duration(days=ASOF_GAP_DAYS)
        )

    dist = (
        pl.when(pl.col("event_date") < pl.col("start_date"))
        .then((pl.col("start_date") - pl.col("event_date")).dt.total_days())
        .when(pl.col("event_date") > pl.col("end_date"))
        .then((pl.col("event_date") - pl.col("end_date")).dt.total_days())
        .otherwise(0)
    )
    own = (
        events.join(seg, on="ticker")
        .filter(near("start_date", "end_date"))
        .with_columns(dist.alias("_dist"))
        .sort("_eid", "_dist", "start_date")
        .unique("_eid", keep="first", maintain_order=True)
        .select("_eid", "security_id", "start_date", pl.lit("ticker").alias("via"))
    )
    rest = events.join(own, on="_eid", how="anti")
    has_own = own.select("security_id", "start_date").unique()
    holders = seg.select("ticker", "security_id").unique()
    later = (
        rest.join(holders, on="ticker")
        .join(seg.drop("ticker"), on="security_id")
        .filter(near("start_date", "end_date"))
        .select("_eid", "security_id", "start_date")
        .unique()
        .filter(pl.len().over("_eid") == 1)
        .join(has_own, on=["security_id", "start_date"], how="anti")
        .with_columns(pl.lit("current_ticker").alias("via"))
    )
    return pl.concat([own, later]).drop("start_date")


def _asof_to_bars(
    events: pl.DataFrame, bars: pl.DataFrame, tmap: pl.DataFrame, value_cols: list[str]
) -> tuple[pl.DataFrame, dict]:
    """Move (ticker, event_date, values...) onto a security's bar: its first bar on/after the
    date, within ASOF_DAYS, or within ASOF_GAP_DAYS when it traded in the ASOF_DAYS before the
    event and then paused (FNSR's 2009 reverse split fell in a month without bars). Matching
    goes through the security, so an action dated during a temporary ticker (AGEN's 2011
    reverse split, traded as AGEND) lands on that ticker's bar."""
    ev = events.with_row_index("_eid")
    sec = _resolve_security(ev.select("_eid", "ticker", "event_date"), tmap)
    keys = bars.select("security_id", pl.col("date").alias("bar_date")).sort("bar_date")
    prev = keys.select(
        "security_id",
        pl.col("bar_date").alias("prev_bar"),
        (pl.col("bar_date") + pl.duration(days=1)).alias("_after"),
    )
    out = (
        ev.join(sec, on="_eid")
        .sort("event_date")
        .join_asof(
            keys,
            left_on="event_date",
            right_on="bar_date",
            by="security_id",
            strategy="forward",
            check_sortedness=False,
            tolerance=f"{ASOF_GAP_DAYS}d",
        )
        .join_asof(  # the security's last bar strictly before the event date
            prev.sort("_after"),
            left_on="event_date",
            right_on="_after",
            by="security_id",
            strategy="backward",
            check_sortedness=False,
        )
    )
    near = (pl.col("bar_date") - pl.col("event_date")).dt.total_days() <= ASOF_DAYS
    paused = (pl.col("event_date") - pl.col("prev_bar")).dt.total_days() <= ASOF_DAYS
    out = out.filter((near | paused).fill_null(False) & pl.col("bar_date").is_not_null())
    stats = {
        "unmatched": ev.height - out.height,
        "via_current_ticker": out.filter(pl.col("via") == "current_ticker").height,
    }
    return out.select("security_id", "ticker", "event_date", "bar_date", *value_cols), stats


def load_split_events(bars: pl.DataFrame, tmap: pl.DataFrame) -> tuple[pl.DataFrame, dict]:
    """Per (security, bar_date): candidate split factors from Massive. Duplicates (also the
    same split filed under an old and a new ticker) are dropped; conflicting records on one
    day are resolved later against the observed price ratio."""
    s = (
        pl.read_parquet(
            bulk.path_for("splits"), columns=["ticker", "execution_date", "split_from", "split_to"]
        )
        .with_columns(
            pl.col("execution_date").str.to_date(strict=False).alias("event_date"),
            (pl.col("split_to") / pl.col("split_from")).alias("k"),
        )
        .filter(pl.col("k").is_finite() & (pl.col("k") > 0) & (pl.col("k") != 1))
        .select("ticker", "event_date", "k")
    )
    s, st = _asof_to_bars(s, bars, tmap, ["k"])
    s = s.unique(["security_id", "event_date", "k"])
    # Sorted, so the choice among unverifiable records (a first bar) is the same every run.
    cands = s.group_by("security_id", "bar_date").agg(pl.col("k").sort())
    return cands, {
        "split_records_unmatched": st["unmatched"],
        "split_records_via_current_ticker": st["via_current_ticker"],
    }


def load_dividend_events(bars: pl.DataFrame, tmap: pl.DataFrame) -> tuple[pl.DataFrame, dict]:
    d = pl.read_parquet(
        bulk.path_for("dividends"),
        columns=["ticker", "ex_dividend_date", "cash_amount", "currency", "distribution_type"],
    )
    non_usd = d.filter(pl.col("currency") != "USD").height
    d = (
        d.filter(pl.col("currency") == "USD")
        .with_columns(pl.col("ex_dividend_date").str.to_date(strict=False).alias("event_date"))
        .select("ticker", "event_date", "cash_amount", "distribution_type")
    )
    d, st = _asof_to_bars(d, bars, tmap, ["cash_amount", "distribution_type"])
    d = (
        # Exact duplicates are the same payment (also when filed under an old and a new
        # ticker); different payments on one day are summed.
        d.unique(["security_id", "event_date", "cash_amount", "distribution_type"])
        .group_by("security_id", "bar_date")
        .agg(pl.col("cash_amount").sort().sum().alias("dividend"))  # sorted: exact same sum
    )
    return d, {
        "dividends_non_usd_skipped": non_usd,
        "dividend_records_unmatched": st["unmatched"],
        "dividend_records_via_current_ticker": st["via_current_ticker"],
    }


# --------------------------------------------------------------------------- per-security logic


def _pick_split(ratio: float | None, cands: list[float] | None) -> float:
    """Among conflicting split records for one day, pick what best explains the price move."""
    if not cands:
        return 1.0
    if len(cands) == 1 or ratio is None or not ratio > 0:
        return cands[0]
    options = set(cands) | {math.prod(cands)}
    return min(options, key=lambda k: abs(math.log(ratio * k)))


def _nearest_nice(x: float) -> float | None:
    """x is old/new price; return the round split ratio within tolerance, else None."""
    for n in NICE_RATIOS:
        for k in (n, 1.0 / n):
            if abs(math.log(x / k)) < INFER_TOL:
                return k
    return None


N_PARTITIONS = 8  # securities are independent; process them in chunks to bound memory


def build() -> dict[str, int]:
    log.info("prices: loading bars")
    bars = load_bars()
    tmap = identity.load_ticker_map()
    split_cands, s_stats = load_split_events(bars, tmap)
    divs, d_stats = load_dividend_events(bars, tmap)
    auctions = _auction_closes()
    derived = pl.read_parquet(identity.ADJUSTMENTS_PATH).select(
        "security_id", pl.col("date").alias("bar_date"), pl.col("factor").alias("k_derived")
    )
    derived = (
        pl.concat([derived, manual_factors()], how="vertical_relaxed")
        .group_by("security_id", "bar_date")
        .agg(pl.col("k_derived").product())
    )

    parts = bars.with_columns(
        (pl.col("security_id").hash(seed=0) % N_PARTITIONS).alias("_p")
    ).partition_by("_p", include_key=False)
    del bars

    BARS_DIR.mkdir(parents=True, exist_ok=True)
    for old in BARS_DIR.glob("*/*.parquet"):
        old.unlink()
    stats: dict[str, int] = {**s_stats, **d_stats}
    event_logs = []
    while parts:
        i = N_PARTITIONS - len(parts)
        part = parts.pop()
        log.info("prices: partition %d/%d (%d bars)", i + 1, N_PARTITIONS, part.height)
        df = _process(part, split_cands, divs, derived, auctions)
        _write(df, part_no=i)
        event_logs.append(_event_log(df))
        for k, v in _stats(df).items():
            stats[k] = stats.get(k, 0) + v
        del df, part
    write_parquet_atomic(pl.concat(event_logs).sort("date"), EVENTS_PATH)
    log.info("prices: %s", stats)
    return stats


def _stats(df: pl.DataFrame) -> dict[str, int]:
    return {
        "bars": df.height,
        "securities": df["security_id"].n_unique(),
        "massive_split_days": df.filter(pl.col("k_api") != 1).height,
        "massive_splits_rejected": df.filter(pl.col("split_rejected")).height,
        "ret_suspect": df.filter(pl.col("ret_suspect")).height,
        "derived_spinoff_days": df.filter(pl.col("k_derived") != 1).height,
        "inferred_splits": df.filter(pl.col("split_inferred")).height,
        "bad_closes_repaired": df.filter(pl.col("bad_close")).height,
        "closes_from_auction": df.filter(pl.col("close_from_auction")).height,
        "dividend_days": df.filter(pl.col("dividend") > 0).height,
        "dividends_dropped": df.filter(pl.col("dividend_dropped")).height,
    }


def _process(
    bars: pl.DataFrame,
    split_cands: pl.DataFrame,
    divs: pl.DataFrame,
    derived: pl.DataFrame,
    auctions: pl.DataFrame | None = None,
) -> pl.DataFrame:
    df = (
        bars.join(
            split_cands.rename({"bar_date": "date", "k": "k_cands"}),
            on=["security_id", "date"],
            how="left",
        )
        .join(divs.rename({"bar_date": "date"}), on=["security_id", "date"], how="left")
        .join(derived.rename({"bar_date": "date"}), on=["security_id", "date"], how="left")
        .sort("security_id", "date")
        .with_columns(
            pl.col("dividend").fill_null(0.0),
            pl.col("k_derived").fill_null(1.0),
            pl.col("close").shift(1).over("security_id").alias("prev_close"),
        )
    )

    # 1) Massive splits. Conflicting records on one day (rare) are resolved against the
    #    observed price ratio, in Python, on those rows only.
    df = df.with_columns(
        pl.when(pl.col("k_cands").is_null())
        .then(1.0)
        .otherwise(pl.col("k_cands").list.first())
        .alias("k_api")
    )
    conflicts = df.filter(pl.col("k_cands").list.len() > 1).select(
        "security_id", "date", "close", "prev_close", "k_cands"
    )
    if conflicts.height:
        fixed = pl.DataFrame(
            {
                "security_id": conflicts["security_id"],
                "date": conflicts["date"],
                "k_fix": [
                    _pick_split(c / p if c and p else None, ks)
                    for c, p, ks in conflicts.select("close", "prev_close", "k_cands").iter_rows()
                ],
            }
        )
        df = (
            df.join(fixed, on=["security_id", "date"], how="left")
            .with_columns(pl.coalesce("k_fix", "k_api").alias("k_api"))
            .drop("k_fix")
        )
    # Reject split records the prices contradict: applying the factor would turn a normal day
    # into a huge move (e.g. TOT scrip dividends recorded as 1 -> 91.6 instead of 91.6 -> 92.6,
    # or a record dated weeks before the price actually changes).
    r_raw = (pl.col("close") / pl.col("prev_close")).log()
    reject = (
        (pl.col("k_api") != 1)
        & ((r_raw + pl.col("k_api").log()).abs() > SPLIT_REJECT_WITH)
        & (r_raw.abs() < SPLIT_REJECT_WITHOUT)
    ).fill_null(False)
    df = (
        df.sort("security_id", "date")
        .with_columns(reject.alias("split_rejected"))
        .with_columns(
            pl.when(pl.col("split_rejected")).then(1.0).otherwise(pl.col("k_api")).alias("k_api")
        )
        .with_columns((pl.col("k_api") * pl.col("k_derived")).alias("k"))
        .drop("k_cands")
    )

    # 2) Bad closes, judged on split-adjusted moves around each bar.
    df = _repair_bad_closes(df)
    df = _fix_from_auction(df, auctions)

    # 3) Inferred splits on the repaired series.
    df = _infer_splits(df)

    # 4) Dividends: reject large amounts the price contradicts. A real special dividend shows
    #    up as an ex-date price drop of about the same size; a unit error does not.
    prev_clean = pl.col("close_clean").shift(1).over("security_id")
    df = df.with_columns(prev_clean.alias("prev_clean"))
    r_with = (
        (pl.col("close_clean") * pl.col("split_factor") + pl.col("dividend")) / pl.col("prev_clean")
    ).log()
    r_without = (pl.col("close_clean") * pl.col("split_factor") / pl.col("prev_clean")).log()
    div_bad = (
        (pl.col("dividend") > DIV_CHECK_YIELD * pl.col("prev_clean"))
        & (r_with.abs() > DIV_REJECT_WITH)
        & (r_without.abs() < r_with.abs())
    ).fill_null(False)
    df = df.with_columns(div_bad.alias("dividend_dropped")).with_columns(
        pl.when(pl.col("dividend_dropped"))
        .then(0.0)
        .otherwise(pl.col("dividend"))
        .alias("dividend")
    )

    # 5) Returns.
    df = df.with_columns(
        (
            (pl.col("close_clean") * pl.col("split_factor") + pl.col("dividend"))
            / pl.col("prev_clean")
            - 1
        ).alias("ret"),
        (pl.col("close_clean") * pl.col("split_factor") / pl.col("prev_clean") - 1).alias(
            "ret_price"
        ),
        (pl.col("date") - pl.col("date").shift(1).over("security_id"))
        .dt.total_days()
        .alias("gap_cal_days"),
        (pl.coalesce("vwap", "close_clean") * pl.col("volume")).alias("dollar_volume"),
    ).with_columns(
        # Moves this large with no corporate action to explain them are either real (biotech,
        # meme spikes, collapses) or unrecorded share exchanges (bankruptcy emergence: WLL
        # 2020, WOLF 2025). The data cannot tell which; downstream code decides.
        ((1 + pl.col("ret")).log().abs() > SUSPECT).fill_null(False).alias("ret_suspect"),
        (1 + pl.col("ret").fill_null(0.0)).cum_prod().over("security_id").alias("tr_index"),
        pl.col("split_factor").cum_prod().over("security_id").alias("split_cum"),
    )
    return df


def _repair_bad_closes(df: pl.DataFrame) -> pl.DataFrame:
    k_next = pl.col("k").shift(-1).over("security_id")
    close_next = pl.col("close").shift(-1).over("security_id")
    a = (pl.col("close") * pl.col("k") / pl.col("prev_close")).log()  # move into this bar
    b = (close_next * k_next / pl.col("close")).log()  # move out of it
    vw_in = (pl.col("vwap") * pl.col("k") / pl.col("prev_close")).log()
    # A reverting spike is a bad print unless the day's VWAP went there too: one stray trade
    # does not move VWAP, a real crash-and-rebound does (UPL 2016-02-19).
    vwap_follows = (pl.col("close") / pl.col("vwap")).log().abs() < vw_in.abs() / 2
    spike = (
        (a.abs() > SPIKE)
        & (b.abs() > SPIKE)
        & (a.sign() != b.sign())
        & ((a + b).abs() < SPIKE_NET)
        & ~vwap_follows.fill_null(False)
    )
    # Close far from VWAP, and the next close sides with VWAP, not with the close.
    # Massive's daily VWAP includes extended hours, so after-hours news can drag VWAP far from
    # a correct 4pm close (ITCI 2016-09-28). Only distrust the close when it is the outlier
    # relative to the previous close, not the VWAP (WB 2008-09-29 printed $0.01).
    vwap_bad = (
        pl.col("vwap").is_not_null()
        & ((pl.col("close") / pl.col("vwap")).log().abs() > VWAP_BAD)
        & (a.abs() > vw_in.abs())
        & (
            pl.when(close_next.is_not_null())
            .then(
                (close_next * k_next / pl.col("vwap")).log().abs()
                < (close_next * k_next / pl.col("close")).log().abs()
            )
            .otherwise(vw_in.abs() < a.abs() / 2)
        )
    )
    bad = (spike | vwap_bad).fill_null(False) | (pl.col("close") <= 0)
    repaired = (
        pl.when(vwap_bad | (vw_in.abs() < REPAIR_VWAP_OK))
        .then(pl.col("vwap"))
        .otherwise(pl.col("prev_close") / pl.col("k"))
    )
    return df.with_columns(bad.alias("bad_close")).with_columns(
        pl.when(pl.col("bad_close")).then(repaired).otherwise(pl.col("close")).alias("close_clean")
    )


def _auction_closes() -> pl.DataFrame | None:
    """Closing-auction prints from the tick-trade features (``veyra.intraday.trades``), from
    ``AUCTION_FROM_YEAR``, or None when none have been built. The holdout parts are read too:
    the rule is fixed in advance and only cleans prices, so every year is cleaned alike."""
    from veyra.intraday import trades as T

    frames = []
    for lf in (T.scan(range(AUCTION_FROM_YEAR, T.HOLDOUT_START_YEAR)), _holdout_auctions(T)):
        if lf is None:
            continue
        frames.append(
            lf.filter(pl.col("close_auction_source") == "print")
            .select("security_id", pl.col("session_date").alias("date"), "close_auction_price")
            .filter(pl.col("close_auction_price") > 0)
            .collect()
        )
    df = pl.concat(frames) if frames else pl.DataFrame()
    return df.unique(["security_id", "date"], keep="last") if df.height else None


def _holdout_auctions(T) -> pl.LazyFrame | None:  # noqa: N803
    return T.scan_holdout() if any((T.OUT_DIR / "parts_holdout").glob("*/*.parquet")) else None


def _fix_from_auction(df: pl.DataFrame, auctions: pl.DataFrame | None) -> pl.DataFrame:
    """Replace the daily close with the closing-auction print where they differ by more than
    1%. Massive's daily close is occasionally some other print, typically on news days (HPQ
    2010-08-06 shows an after-hours price; PCG 2019-01-24 9.98 against a 13.95 auction that is
    also the last regular trade): about 15 bars a year in 2010-2016, none since 2020."""
    if auctions is None:
        return df.with_columns(pl.lit(False).alias("close_from_auction"))
    df = df.join(auctions, on=["security_id", "date"], how="left")
    fix = (
        pl.col("close_auction_price").is_not_null()
        & ((pl.col("close") / pl.col("close_auction_price")).log().abs() > AUCTION_FIX)
    ).fill_null(False)
    return (
        df.with_columns(fix.alias("close_from_auction"))
        .with_columns(
            pl.when(pl.col("close_from_auction"))
            .then(pl.col("close_auction_price"))
            .otherwise(pl.col("close_clean"))
            .alias("close_clean"),
            (pl.col("bad_close") | pl.col("close_from_auction")).alias("bad_close"),
        )
        .drop("close_auction_price")
    )


def _infer_splits(df: pl.DataFrame) -> pl.DataFrame:
    prev_clean = pl.col("close_clean").shift(1).over("security_id")
    next_clean = pl.col("close_clean").shift(-1).over("security_id")
    k_next = pl.col("k").shift(-1).over("security_id")
    dv = pl.coalesce("vwap", "close") * pl.col("volume")
    df = df.with_columns(
        (pl.col("close_clean") * pl.col("k") / prev_clean).alias("_ratio"),
        (dv / dv.shift(1).rolling_median(20, min_samples=5).over("security_id")).alias("_dv_rel"),
        (next_clean * k_next / pl.col("close_clean")).alias("_next_ratio"),
        (pl.col("vwap") * pl.col("k") / pl.col("vwap").shift(1).over("security_id")).alias(
            "_vw_ratio"
        ),
        # No Massive split or derived factor within 3 bars either side.
        (pl.col("k") != 1)
        .cast(pl.Int8)
        .rolling_max(7, center=True, min_samples=1)
        .over("security_id")
        .alias("_near_split"),
    )
    cand = (
        (pl.col("_ratio").log().abs() > INFER_MIN)
        & (pl.col("_near_split") == 0)
        & (pl.col("_next_ratio").log().abs() < INFER_REVERT).fill_null(True)
        & (pl.col("_dv_rel") < INFER_DV_MAX).fill_null(False)
        & (pl.min_horizontal(pl.col("close_clean"), prev_clean) >= INFER_MIN_PRICE)
        & ((pl.col("_vw_ratio") / pl.col("_ratio")).log().abs() < math.log(1.15)).fill_null(True)
    ).fill_null(False)
    df = df.with_columns(cand.alias("_cand"))
    picks = (
        df.filter(pl.col("_cand"))
        .select(
            "security_id",
            "date",
            pl.col("_ratio")
            .map_elements(
                lambda r: _nearest_nice(1.0 / r) if r and r > 0 else None, return_dtype=pl.Float64
            )
            .alias("k_inferred"),
        )
        .drop_nulls("k_inferred")
    )
    df = (
        df.join(picks, on=["security_id", "date"], how="left")
        .with_columns(
            pl.col("k_inferred").is_not_null().alias("split_inferred"),
            (pl.col("k") * pl.col("k_inferred").fill_null(1.0)).alias("split_factor"),
        )
        .drop("_ratio", "_dv_rel", "_next_ratio", "_vw_ratio", "_near_split", "_cand")
        .sort("security_id", "date")
    )
    return df


# --------------------------------------------------------------------------- output


OUT_COLS = [
    "date",
    "security_id",
    "ticker",
    "open",
    "high",
    "low",
    "close",
    "close_clean",
    "vwap",
    "volume",
    "transactions",
    "dollar_volume",
    "split_factor",
    "split_inferred",
    "dividend",
    "ret",
    "ret_price",
    "ret_suspect",
    "gap_cal_days",
    "bad_close",
    "close_from_auction",
    "tr_index",
    "split_cum",
]


def _write(df: pl.DataFrame, part_no: int) -> None:
    """Layout: data/clean/bars/YYYY/part-N.parquet (one part per security partition)."""
    out = df.select(OUT_COLS).with_columns(pl.col("date").dt.year().alias("_y"))
    for (year,), part in out.group_by("_y"):
        write_parquet_atomic(
            part.drop("_y").sort("date", "security_id"),
            BARS_DIR / f"{year}" / f"part-{part_no}.parquet",
        )


def _event_log(df: pl.DataFrame) -> pl.DataFrame:
    """Every non-routine adjustment, for review."""
    return (
        df.filter(
            pl.col("bad_close")
            | pl.col("split_inferred")
            | pl.col("dividend_dropped")
            | pl.col("split_rejected")
            | pl.col("ret_suspect")
            | (pl.col("k_derived") != 1)
            | (pl.col("k_api") != 1)
        )
        .select(
            "date",
            "security_id",
            "ticker",
            "prev_close",
            "close",
            "close_clean",
            "vwap",
            "k_api",
            "k_derived",
            "k_inferred",
            "split_factor",
            "bad_close",
            "close_from_auction",
            "split_inferred",
            "split_rejected",
            "dividend_dropped",
            "ret_suspect",
            "ret",
            (pl.col("close") * pl.col("volume")).alias("raw_dv"),
        )
        .sort("date")
    )


def scan() -> pl.LazyFrame:
    """Lazy view over all clean bars."""
    return pl.scan_parquet(BARS_DIR / "*" / "*.parquet")
