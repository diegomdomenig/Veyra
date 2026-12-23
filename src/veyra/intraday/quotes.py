"""Quoted and effective half-spreads from Massive's NBBO quotes, on a sample of sessions.

``us_stocks_sip/quotes_v1/YYYY/MM/YYYY-MM-DD.csv.gz`` holds every NBBO update of one day
(``ticker,ask_exchange,ask_price,ask_size,bid_exchange,bid_price,bid_size,conditions,
indicators,participant_timestamp,sequence_number,sip_timestamp,tape,trf_timestamp``; 1-4 GB
gzipped a day in 2012-2021, sorted by ticker then ``sip_timestamp``). Only a sample is used:
one regular (not early-close) session per month of 2012-2021, drawn with a fixed seed
(``sample_sessions``). For each sampled day the trades file (``trades_v1``) is streamed
from S3 first and its regular-session trades of the securities in scope are held in memory
(the trades file is not in the quotes file's ticker order), then the quotes file is streamed
and reduced a few thousand tickers at a time. Both are filtered at once to the universe
members of that session (the daily panel's ``member``) and the ETFs, under the ticker they
had then. One S3 GET is open per day in flight. Nothing raw is kept.

**Quotes.** A quote is *two-sided* when bid > 0, ask > 0 and its condition codes are all
regular (``OK_CODES``; no codes before about 2015). Two-sided quotes are *crossed* (bid > ask),
*absurd* (half-spread above ``CAP_BPS``) or *valid* (the rest, locked quotes included). Each
quote is in force from its ``sip_timestamp`` to the next one; the last quote before 09:30 is
in force from 09:30. Measures are weighted by that time, cut at the 5-minute bucket
boundaries.

**Buckets.** As in ``veyra.research.intraday.bars``: bucket k covers
[09:30 + 5k, 09:30 + 5k + 5) New York time on ``sip_timestamp``, k = 0..77. ``bucket = -1``
is the whole regular session (09:30-16:00).

**Columns** (one row per security, session and bucket):

- ``quoted_hs_bps``: time-weighted (ask - bid) / 2 / mid over valid quotes, in bps;
- ``mid_tw``: time-weighted mid of valid quotes; ``mid_end``: mid of the quote in force at
  the end of the bucket (null if that quote is not valid);
- ``valid_share``, ``locked_share``, ``crossed_share``: share of the bucket's quoted time
  (time with any quote in force) with a valid / locked / crossed quote;
- ``bid_depth``, ``ask_depth``: time-weighted sizes (shares) of valid quotes;
- ``n_quotes``: quote updates in the bucket;
- ``eff_hs_bps``: volume-weighted |price - mid| / mid in bps over lit (non-TRF), continuous,
  price-eligible trades, against the valid quote in force at ``sip_timestamp - LAG_NS``
  (``eff_hs_bps_lag0``: against the quote in force at the trade's own timestamp);
  ``eff_volume``: the matched volume;
- ``n_trades``, ``volume``: continuous volume-eligible regular-session trades (TRF included).

Layout under ``data/clean/intraday/quote_spreads/``: ``_days/<YYYY-MM-DD>.parquet`` (one per
session, the resume unit) and ``_manifest.parquet``; ``combine`` writes them all to
``data/clean/intraday/quote_spreads.parquet``. Sessions from ``config.HOLDOUT_START`` (the
holdout, 2024 on) are refused.

Run ``uv run python -m veyra.intraday.quotes --help``.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import logging
import threading
import time
from collections.abc import Iterator, Sequence
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any, BinaryIO

import numpy as np
import polars as pl
import pyarrow as pa
import pyarrow.compute as pc

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import flat as FL
from veyra.intraday import minute as M
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF

log = logging.getLogger(__name__)

PREFIX = "us_stocks_sip/quotes_v1"
ROOT = config.DATA_DIR / "clean" / "intraday" / "quote_spreads"
OUT = config.DATA_DIR / "clean" / "intraday" / "quote_spreads.parquet"
VERSION = "1"
HOLDOUT_START = config.HOLDOUT_START
SAMPLE_YEARS = tuple(range(2012, 2022))
SEED = 20261212
MAX_DAYS = 6  # days in flight (one S3 GET open per day: trades first, then quotes)
FLUSH_ROWS = 2_000_000  # quote rows reduced at once

BUCKET_MIN = 5
NB = (M.REG_CLOSE_MIN - M.REG_OPEN_MIN) // BUCKET_MIN  # 78
BUCKET_NS = BUCKET_MIN * TF.MIN
CAP_BPS = 500.0  # half-spreads above this are treated as bad quotes / bad trades
LAG_NS = 1_000_000  # 1 ms: trades are matched to the quote in force just before them
# quote conditions of a regular two-sided NBBO: 1 regular two-sided open, 82 SIP generated,
# 84/85 crossed/locked market (measured here from the prices), 94 CQS generated, and 81: every
# CTA (tape A/B) quote carries "1,81" from November 2017 on (between the 2017-10-13 and
# 2017-11-07 samples; Massive names 81 "Corrected Price Indication", a UTP code, but on CTA
# quotes it marks the new SIP format, not corrections). Quotes with any other code are not
# valid; their share is in the manifest (``n_bad_cond``, ``bad_codes``).
OK_CODES = frozenset({1, 81, 82, 84, 85, 94})

CSV_COLUMNS = {
    "ticker": pa.string(),
    "ask_price": pa.float64(),
    "ask_size": pa.float64(),
    "bid_price": pa.float64(),
    "bid_size": pa.float64(),
    "conditions": pa.string(),
    "sip_timestamp": pa.int64(),
}

QUOTE_SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "ts": pl.Int64(),
    "bid": pl.Float64(),
    "ask": pl.Float64(),
    "bid_size": pl.Float64(),
    "ask_size": pl.Float64(),
    "conditions": pl.String(),
}

F32, I32 = pl.Float32(), pl.Int32()
SPREAD_SCHEMA: dict[str, pl.DataType] = {
    "session_date": pl.Date(),
    "security_id": pl.String(),
    "ticker": pl.String(),
    "is_etf": pl.Boolean(),
    "bucket": pl.Int16(),
    "quoted_hs_bps": F32,
    "mid_tw": pl.Float64(),
    "mid_end": pl.Float64(),
    "valid_share": F32,
    "locked_share": F32,
    "crossed_share": F32,
    "bid_depth": F32,
    "ask_depth": F32,
    "n_quotes": I32,
    "eff_hs_bps": F32,
    "eff_hs_bps_lag0": F32,
    "eff_volume": pl.Float64(),
    "n_trades": I32,
    "volume": pl.Float64(),
}

MANIFEST_SCHEMA: dict[str, pl.DataType] = {
    "session_date": pl.Date(),
    "spec": pl.String(),
    "status": pl.String(),  # ok | missing | error
    "n_quotes": pl.Int64(),  # quote rows in the file
    "n_quotes_scope": pl.Int64(),
    "n_trades": pl.Int64(),  # trade rows read (the stream stops after the last scope ticker)
    "n_securities": pl.Int32(),
    "n_bad_cond": pl.Int64(),  # regular-session quotes with a condition code not in OK_CODES
    "bad_codes": pl.String(),  # the 10 most common such combinations, "codes:count;..."
    "gz_quotes": pl.Int64(),
    "gz_trades": pl.Int64(),
    "seconds": pl.Float64(),
    "error": pl.String(),
    "fetched_at": pl.Datetime("us", "UTC"),
}


def day_key(d: date) -> str:
    return f"{PREFIX}/{d:%Y}/{d:%m}/{d.isoformat()}.csv.gz"


def day_path(d: date, root: Path = ROOT) -> Path:
    return root / "_days" / f"{d.isoformat()}.parquet"


def _check_day(d: date) -> None:
    if d >= HOLDOUT_START:
        raise PermissionError(f"{d} is in the holdout")


# --------------------------------------------------------------------------- sample


def sample_sessions(
    sessions: Sequence[date], years: Sequence[int] = SAMPLE_YEARS, seed: int = SEED
) -> list[date]:
    """One regular (not early-close) session per month of ``years``, drawn with ``seed``."""
    rng = np.random.default_rng(seed)
    early = M.early_closes(min(years), max(years)) if years else set()
    out = []
    for y in years:
        for m in range(1, 13):
            days = [s for s in sessions if s.year == y and s.month == m and s not in early]
            if days:
                out.append(days[int(rng.integers(len(days)))])
    for d in out:
        _check_day(d)
    return out


# --------------------------------------------------------------------------- reduction


def _codes_ok(conditions: pl.Series) -> pl.Series:
    """True where every condition code of the quote is regular (an empty list is regular)."""
    uniq = conditions.unique().to_list()
    ok = {c: all(x in OK_CODES for x in TF.parse_codes(c)) for c in uniq}
    keys = [c for c in uniq if c is not None]
    return conditions.replace_strict(
        keys, [ok[c] for c in keys], default=ok.get(None, True), return_dtype=pl.Boolean
    )


def quote_states(q: pl.DataFrame, s: TF.Session) -> pl.DataFrame:
    """Quotes of one session (QUOTE_SCHEMA, several securities) -> the quote states in force
    over [open, close): one row per quote update or bucket start, with its duration ``dur``
    (ns), bucket ``k`` and ``is_quote`` (a real update, not a bucket start or the carried
    pre-open quote)."""
    o, c = s.open_ns, s.close_ns
    q = q.filter(pl.col("ts") < c)
    q = q.with_columns(_codes_ok(q["conditions"]).alias("ok"))
    two = pl.col("ok") & (pl.col("bid") > 0) & (pl.col("ask") > 0)
    mid = (pl.col("bid") + pl.col("ask")) / 2
    hs = (pl.col("ask") - pl.col("bid")) / 2 / mid * 1e4
    q = q.with_columns(
        two.alias("two"),
        (two & (pl.col("bid") > pl.col("ask"))).alias("crossed"),
        (two & (pl.col("bid") == pl.col("ask"))).alias("locked"),
        pl.when(two).then(mid).alias("mid"),
        pl.when(two).then(hs).alias("hs"),
    ).with_columns(
        (pl.col("two") & ~pl.col("crossed") & (pl.col("hs") <= CAP_BPS)).alias("valid"),
    )
    state = ["two", "crossed", "locked", "valid", "mid", "hs", "bid_size", "ask_size"]
    reg = q.filter(pl.col("ts") >= o).with_columns(pl.lit(True).alias("is_quote"))
    pre = (
        q.filter(pl.col("ts") < o)
        .group_by("security_id", maintain_order=True)
        .last()
        .with_columns(pl.lit(o).alias("ts"), pl.lit(False).alias("is_quote"))
    )
    sids = q.select("security_id").unique(maintain_order=True)
    grid = sids.join(
        pl.DataFrame({"ts": [o + k * BUCKET_NS for k in range(NB)]}, schema={"ts": pl.Int64}),
        how="cross",
    ).with_columns(pl.lit(False).alias("is_quote"), pl.lit(True).alias("_grid"))
    cols = ["security_id", "ts", "is_quote", *state]
    ev = pl.concat(
        [
            pre.select(cols).with_columns(pl.lit(False).alias("_grid")),
            reg.select(cols).with_columns(pl.lit(False).alias("_grid")),
            grid,
        ],
        how="diagonal_relaxed",
    )
    # a pre-open quote carried to 09:30 sorts before the 09:30 bucket start, so it is in force
    ev = ev.sort("security_id", "ts", "_grid", maintain_order=True)
    ev = ev.with_columns(pl.col(state).forward_fill().over("security_id"))
    nxt = pl.col("ts").shift(-1).over("security_id")
    return ev.with_columns(
        pl.col("two").is_not_null().alias("has"),
        (pl.coalesce(nxt, pl.lit(c)) - pl.col("ts")).alias("dur"),
        ((pl.col("ts") - o) // BUCKET_NS).cast(pl.Int32).alias("k"),
        pl.col(["two", "crossed", "locked", "valid"]).fill_null(False),
    ).drop("_grid")


def quote_sums(ev: pl.DataFrame) -> pl.DataFrame:
    """Per (security_id, k): the time-weighted sums of the quote measures."""
    d = pl.col("dur").cast(pl.Float64)
    v = pl.col("valid")
    return ev.group_by("security_id", "k", maintain_order=True).agg(
        d.filter(pl.col("has")).sum().alias("w_any"),
        d.filter(v).sum().alias("w_valid"),
        d.filter(pl.col("locked") & v).sum().alias("w_locked"),
        d.filter(pl.col("crossed")).sum().alias("w_crossed"),
        (d * pl.col("hs")).filter(v).sum().alias("s_hs"),
        (d * pl.col("mid")).filter(v).sum().alias("s_mid"),
        (d * pl.col("bid_size")).filter(v).sum().alias("s_bsz"),
        (d * pl.col("ask_size")).filter(v).sum().alias("s_asz"),
        pl.col("is_quote").sum().cast(pl.Int64).alias("n_quotes"),
        pl.when(v.last()).then(pl.col("mid").last()).alias("mid_end"),
    )


def _eligible_trades(t: pl.DataFrame, s: TF.Session) -> pl.DataFrame:
    f = pl.col("flags")

    def bit(b: int) -> pl.Expr:
        return (f & b) != 0

    cont = (
        (pl.col("correction") == 0)
        & bit(TF.VOL)
        & ~bit(TF.OPEN_X)
        & ~bit(TF.CLOSE_X)
        & (pl.col("ts") >= s.open_ns)
        & (pl.col("ts") < s.close_ns)
    )
    return t.filter(cont).with_columns(
        (bit(TF.PX) & (pl.col("price") > 0) & (pl.col("exchange") != TF.TRF_EXCHANGE)).alias("lit"),
        ((pl.col("ts") - s.open_ns) // BUCKET_NS).cast(pl.Int32).alias("k"),
    )


def trade_sums(
    t: pl.DataFrame, ev: pl.DataFrame, s: TF.Session, lag_ns: int = LAG_NS
) -> pl.DataFrame:
    """Per (security_id, k): trade count and volume, and the volume-weighted effective
    half-spread sums of lit trades against the quote in force ``lag_ns`` before each trade
    (and at the trade's own timestamp)."""
    tr = _eligible_trades(t, s)
    base = tr.group_by("security_id", "k").agg(
        pl.len().cast(pl.Int64).alias("n_trades"), pl.col("size").sum().alias("volume")
    )
    lit = tr.filter(pl.col("lit")).with_row_index("_i")
    if lit.is_empty() or ev.is_empty():
        return base.with_columns(
            pl.lit(0.0).alias(c) for c in ("s_eff", "v_eff", "s_eff0", "v_eff0")
        )
    right = (
        ev.select("security_id", "ts", "valid", "mid")
        .sort("security_id", "ts")
        .unique(["security_id", "ts"], keep="last", maintain_order=True)
        .sort("ts")
    )
    out = []
    for lag, sfx in ((lag_ns, ""), (0, "0")):
        left = lit.with_columns((pl.col("ts") - lag).alias("_t")).sort("_t")
        m = left.join_asof(
            right.rename({"ts": "_t"}),
            on="_t",
            by="security_id",
            strategy="backward",
            check_sortedness=False,
        )
        e = (pl.col("price") - pl.col("mid")).abs() / pl.col("mid") * 1e4
        m = m.with_columns(e.alias("e")).filter(
            pl.col("valid").fill_null(False) & (pl.col("e") <= CAP_BPS)
        )
        out.append(
            m.group_by("security_id", "k").agg(
                (pl.col("e") * pl.col("size")).sum().alias(f"s_eff{sfx}"),
                pl.col("size").sum().alias(f"v_eff{sfx}"),
            )
        )
    res = base.join(out[0], on=["security_id", "k"], how="left").join(
        out[1], on=["security_id", "k"], how="left"
    )
    return res.with_columns(pl.col("s_eff", "v_eff", "s_eff0", "v_eff0").fill_null(0.0))


def finish(qs: pl.DataFrame, ts: pl.DataFrame) -> pl.DataFrame:
    """Sums per (security_id, k) -> the measures, plus the whole-session row (k = -1)."""
    keys = ["security_id", "k"]
    num = ["w_any", "w_valid", "w_locked", "w_crossed", "s_hs", "s_mid", "s_bsz", "s_asz"]
    tcols = ["n_trades", "volume", "s_eff", "v_eff", "s_eff0", "v_eff0"]
    if ts.is_empty():
        ts = pl.DataFrame(
            schema={"security_id": pl.String, "k": pl.Int32, **{c: pl.Float64 for c in tcols}}
        )
    b = qs.join(ts.with_columns(pl.col("k").cast(pl.Int32)), on=keys, how="full", coalesce=True)
    b = b.with_columns(pl.col([*num, "n_quotes", *tcols]).fill_null(0))
    day = (
        b.sort(keys)
        .group_by("security_id", maintain_order=True)
        .agg(
            pl.col([*num, "n_quotes", *tcols]).sum(),
            pl.col("mid_end").sort_by("k").last(),
        )
        .with_columns(pl.lit(-1, pl.Int32).alias("k"))
    )
    b = pl.concat([b.select(day.columns), day])

    def ratio(a: str, w: str) -> pl.Expr:
        return pl.when(pl.col(w) > 0).then(pl.col(a) / pl.col(w))

    return b.select(
        "security_id",
        pl.col("k").cast(pl.Int16).alias("bucket"),
        ratio("s_hs", "w_valid").alias("quoted_hs_bps"),
        ratio("s_mid", "w_valid").alias("mid_tw"),
        "mid_end",
        ratio("w_valid", "w_any").alias("valid_share"),
        ratio("w_locked", "w_any").alias("locked_share"),
        ratio("w_crossed", "w_any").alias("crossed_share"),
        ratio("s_bsz", "w_valid").alias("bid_depth"),
        ratio("s_asz", "w_valid").alias("ask_depth"),
        "n_quotes",
        ratio("s_eff", "v_eff").alias("eff_hs_bps"),
        ratio("s_eff0", "v_eff0").alias("eff_hs_bps_lag0"),
        pl.col("v_eff").alias("eff_volume"),
        "n_trades",
        "volume",
    ).sort("security_id", "bucket")


def reduce_frames(q: pl.DataFrame, t: pl.DataFrame, s: TF.Session) -> pl.DataFrame:
    """Quotes (QUOTE_SCHEMA) and trades (TRADE_SCHEMA) of several securities -> measures."""
    if q.is_empty():
        return pl.DataFrame()
    ev = quote_states(q, s)
    return finish(quote_sums(ev), trade_sums(t, ev, s))


# --------------------------------------------------------------------------- streaming


NotGroupedError = T.NotGroupedError


@dataclass
class _Count:
    rows: int = 0
    scope: int = 0


def ticker_groups(reader: Any, scope: pa.Array, count: _Count) -> Iterator[tuple[str, pa.Table]]:
    """(ticker, rows) of the in-scope tickers of a CSV stream grouped by ticker, in file order.
    Raises ``NotGroupedError`` if a ticker comes back after another one started."""
    cur: str | None = None
    parts: list[pa.RecordBatch] = []
    done: set[str] = set()
    for batch in reader:
        count.rows += batch.num_rows
        if batch.num_rows == 0:
            continue
        sub = batch.filter(pc.is_in(batch.column("ticker"), value_set=scope))
        if not sub.num_rows:
            continue
        count.scope += sub.num_rows
        col = sub.column("ticker")
        change = np.flatnonzero(
            np.asarray(pc.not_equal(col[1:], col[:-1]).to_numpy(zero_copy_only=False))
        )
        starts = [0, *(change + 1).tolist()]
        ends = [*(change + 1).tolist(), sub.num_rows]
        for a, b in zip(starts, ends, strict=True):
            t = col[a].as_py()
            if t != cur:
                if cur is not None:
                    yield cur, pa.Table.from_batches(parts)
                    done.add(cur)
                if t in done:
                    raise NotGroupedError(f"ticker {t!r} reappears")
                cur, parts = t, []
            parts.append(sub.slice(a, b - a))
    if cur is not None and parts:
        yield cur, pa.Table.from_batches(parts)


@dataclass
class DayResult:
    day: date
    frame: pl.DataFrame | None
    q: _Count = field(default_factory=_Count)
    t: _Count = field(default_factory=_Count)
    gz_quotes: int = 0
    gz_trades: int = 0
    bad: dict[str | None, int] = field(default_factory=dict)
    seconds: float = 0.0


def _quotes_frame(tbl: pa.Table, sid: str) -> pl.DataFrame:
    df = pl.from_arrow(tbl)
    assert isinstance(df, pl.DataFrame)
    return df.select(
        pl.lit(sid).alias("security_id"),
        pl.col("sip_timestamp").alias("ts"),
        pl.col("bid_price").alias("bid"),
        pl.col("ask_price").alias("ask"),
        "bid_size",
        "ask_size",
        "conditions",
    ).cast(QUOTE_SCHEMA)  # type: ignore[arg-type]


HELD_SCHEMA: dict[str, pl.DataType] = {
    "ts": pl.Int64(),
    "price": pl.Float64(),
    "size": pl.Float64(),
    "exchange": pl.Int16(),
    "flags": pl.Int16(),
}


def load_trades(
    raw: BinaryIO,
    s: TF.Session,
    allowed: pl.DataFrame,
    rules: dict[int, tuple[bool, bool, bool]],
    count: _Count,
) -> dict[str, pl.DataFrame]:
    """The uncorrected regular-session trades of the securities in ``allowed`` from one
    day's gzipped trades CSV, by security_id (``HELD_SCHEMA``, about 32 bytes a trade; see
    ``held_to_trades``). The trades file is not in the quotes file's ticker order (it puts
    ``AGOpF`` before ``AGOL``), so it is read whole first."""
    scope = pa.array(allowed["ticker"].to_list(), pa.string())
    sid_of = dict(allowed.select("ticker", "security_id").iter_rows())
    combos: dict[str | None, int] = {}
    parts: dict[str, list[pl.DataFrame]] = {}
    for batch in T._reader(raw):
        count.rows += batch.num_rows
        if batch.num_rows == 0:
            continue
        ts = batch.column("sip_timestamp")
        corr = pc.fill_null(batch.column("correction"), 0)
        keep = pc.and_(
            pc.and_(pc.is_in(batch.column("ticker"), value_set=scope), pc.equal(corr, 0)),
            pc.and_(pc.greater_equal(ts, s.open_ns), pc.less(ts, s.close_ns)),
        )
        sub = batch.filter(keep)
        if not sub.num_rows:
            continue
        count.scope += sub.num_rows
        df = pl.from_arrow(pa.Table.from_batches([sub]))
        assert isinstance(df, pl.DataFrame)
        for c in df["conditions"].unique().to_list():
            if c not in combos:
                combos[c] = TF.combo_flags(c, rules)
        cf = pl.DataFrame(
            {"conditions": list(combos), "flags": list(combos.values())},
            schema={"conditions": pl.String, "flags": pl.Int32},
        )
        df = df.join(cf, on="conditions", how="left", nulls_equal=True).select(
            "ticker", pl.col("sip_timestamp").alias("ts"), "price", "size", "exchange", "flags"
        )
        for (tk,), g in df.partition_by("ticker", as_dict=True).items():
            parts.setdefault(sid_of[tk], []).append(
                g.drop("ticker").cast(HELD_SCHEMA)  # type: ignore[arg-type]
            )
    return {sid: pl.concat(v) if len(v) > 1 else v[0] for sid, v in parts.items()}


def held_to_trades(held: pl.DataFrame, sid: str) -> pl.DataFrame:
    """A held trades frame -> ``TF.TRADE_SCHEMA`` for ``sid``."""
    return held.select(
        pl.lit(sid).alias("security_id"),
        pl.lit(None, pl.String).alias("ticker"),
        "ts",
        pl.lit(0).alias("seq"),
        "price",
        "size",
        "exchange",
        pl.lit(0).alias("correction"),
        "flags",
    ).cast(TF.TRADE_SCHEMA)  # type: ignore[arg-type]


def reduce_quotes(
    raw: BinaryIO,
    d: date,
    allowed: pl.DataFrame,
    trades: dict[str, pl.DataFrame],
    res: DayResult,
    flush_rows: int = FLUSH_ROWS,
) -> pl.DataFrame:
    """Stream one day's gzipped quotes CSV (grouped by ticker) and reduce it, ``flush_rows``
    quotes at a time, with each security's trades."""
    _check_day(d)
    s = TF.Session.of(d, TF.early_close_day(d))
    sid_of = dict(allowed.select("ticker", "security_id").iter_rows())
    scope = pa.array(sorted(sid_of), pa.string())
    qbuf: list[pl.DataFrame] = []
    tbuf: list[pl.DataFrame] = []
    n = 0
    outs: list[pl.DataFrame] = []

    def flush() -> None:
        if qbuf:
            tf = pl.concat(tbuf) if tbuf else pl.DataFrame(schema=TF.TRADE_SCHEMA)
            q = pl.concat(qbuf)
            reg = q.filter((pl.col("ts") >= s.open_ns) & (pl.col("ts") < s.close_ns))
            bad = reg.filter(~_codes_ok(reg["conditions"]))
            for c, k in bad.group_by("conditions").len().iter_rows():
                res.bad[c] = res.bad.get(c, 0) + k
            r = reduce_frames(q, tf, s)
            if r.height:
                outs.append(r)
        qbuf.clear()
        tbuf.clear()

    for tk, tbl in ticker_groups(T._reader(raw, CSV_COLUMNS), scope, res.q):
        sid = sid_of[tk]
        qbuf.append(_quotes_frame(tbl, sid))
        if sid in trades:
            tbuf.append(held_to_trades(trades.pop(sid), sid))
        n += tbl.num_rows
        if n >= flush_rows:
            flush()
            n = 0
    flush()
    if "is_etf" not in allowed.columns:
        allowed = allowed.with_columns(pl.lit(False).alias("is_etf"))
    tick = allowed.select("security_id", "ticker", "is_etf").unique("security_id", keep="first")
    if not outs:
        return pl.DataFrame(schema=SPREAD_SCHEMA)
    df = (
        pl.concat(outs)
        .join(tick, on="security_id", how="left")
        .with_columns(pl.lit(d).alias("session_date"))
    )
    return df.select([pl.col(c).cast(t) for c, t in SPREAD_SCHEMA.items()])


def reduce_day(
    quotes_raw: BinaryIO,
    trades_raw: BinaryIO,
    d: date,
    allowed: pl.DataFrame,
    rules: dict[int, tuple[bool, bool, bool]],
    flush_rows: int = FLUSH_ROWS,
) -> DayResult:
    """Measures of every security in ``allowed`` (ticker, security_id[, is_etf]) from one
    day's gzipped trades and quotes CSVs (trades read first, then quotes streamed)."""
    _check_day(d)
    t0 = time.monotonic()
    res = DayResult(d, None)
    s = TF.Session.of(d, TF.early_close_day(d))
    trades = load_trades(trades_raw, s, allowed, rules, res.t)
    res.frame = reduce_quotes(quotes_raw, d, allowed, trades, res, flush_rows)
    res.seconds = time.monotonic() - t0
    return res


def process_day(
    s3: Any, d: date, allowed: pl.DataFrame, rules: dict[int, tuple[bool, bool, bool]]
) -> DayResult:
    """Stream one day's trades, then its quotes, from S3 (one GET open at a time) and reduce
    them; ``frame`` is None if either file does not exist."""
    from botocore.exceptions import ClientError

    _check_day(d)
    t0 = time.monotonic()
    res = DayResult(d, None)
    s = TF.Session.of(d, TF.early_close_day(d))
    try:
        traw = T.S3Stream(s3, T.day_key(d))
        try:
            trades = load_trades(io.BufferedReader(traw, 8 << 20), s, allowed, rules, res.t)
            res.gz_trades = traw.pos
        finally:
            traw.close()
        qraw = T.S3Stream(s3, day_key(d))
    except ClientError as e:
        if e.response.get("Error", {}).get("Code") in ("NoSuchKey", "404"):
            return DayResult(d, None)
        raise
    try:
        res.frame = reduce_quotes(io.BufferedReader(qraw, 8 << 20), d, allowed, trades, res)
        res.gz_quotes = qraw.pos
    finally:
        qraw.close()
    res.seconds = time.monotonic() - t0
    return res


# --------------------------------------------------------------------------- planning


@dataclass
class Plan:
    windows: pl.DataFrame
    sessions: list[date]
    etf_ids: set[str]
    members: dict[date, set[str]]
    rules: dict[int, tuple[bool, bool, bool]]

    def allowed(self, d: date) -> pl.DataFrame:
        """(ticker, security_id, is_etf) in scope on ``d``: the panel's members that day and
        the ETFs, under the ticker they had then."""
        keep = self.members.get(d, set()) | self.etf_ids
        a = self.windows.filter(
            (pl.col("start") <= d)
            & (pl.col("end") >= d)
            & pl.col("security_id").is_in(sorted(keep))
        ).select("ticker", "security_id")
        a = a.unique("ticker", keep="first", maintain_order=True)
        return a.with_columns(pl.col("security_id").is_in(sorted(self.etf_ids)).alias("is_etf"))

    def spec(self, d: date) -> str:
        h = hashlib.sha1(VERSION.encode())
        h.update(f"{CAP_BPS}|{LAG_NS}|{sorted(OK_CODES)}".encode())
        for tk, sid, _ in self.allowed(d).sort("ticker").iter_rows():
            h.update(f"{tk}|{sid};".encode())
        return f"v{VERSION}:{h.hexdigest()[:16]}"


def load_plan(days: Sequence[date]) -> Plan:
    from veyra.research import panel as P

    windows, sessions, end_cap = FL.all_windows()
    tmap = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    etf_ids = set(M.etf_windows(tmap, end_cap)["security_id"].to_list())
    p = P.cached()
    members: dict[date, set[str]] = {}
    for d in days:
        i = p.index(d)
        if p.dates[i] != np.datetime64(d, "D"):
            raise ValueError(f"{d} is not in the daily panel")
        members[d] = {p.ids[j] for j in np.flatnonzero(p.member[i])}
    return Plan(windows, sessions, etf_ids, members, TF.condition_rules(T.load_conditions()))


def read_manifest(root: Path = ROOT) -> pl.DataFrame:
    p = root / "_manifest.parquet"
    return pl.read_parquet(p) if p.exists() else pl.DataFrame(schema=MANIFEST_SCHEMA)


def _write_manifest(done: dict[date, dict[str, Any]], root: Path) -> None:
    df = pl.DataFrame(list(done.values()), schema=MANIFEST_SCHEMA, orient="row")
    write_parquet_atomic(df.sort("session_date"), root / "_manifest.parquet")


# --------------------------------------------------------------------------- run


def run(
    days: Sequence[date] | None = None,
    workers: int = MAX_DAYS,
    max_minutes: float | None = None,
    root: Path = ROOT,
    s3: Any = None,
) -> dict[str, Any]:
    """Process every pending sampled session, ``workers`` days at a time (one S3 GET each).
    Finished days are kept, so a rerun resumes."""
    workers = max(1, min(workers, MAX_DAYS))
    if days is None:
        days = sample_sessions(M.trading_sessions())
    for d in days:
        _check_day(d)
    plan = load_plan(days)
    done: dict[date, dict[str, Any]] = {
        r["session_date"]: r for r in read_manifest(root).iter_rows(named=True)
    }
    todo = []
    for d in days:
        spec = plan.spec(d)
        rec = done.get(d)
        if (
            rec
            and rec["spec"] == spec
            and (
                (rec["status"] == "ok" and day_path(d, root).exists())
                or (rec["status"] == "missing" and FL.missing_is_final(d, rec["fetched_at"]))
            )
        ):
            continue
        todo.append((d, spec))
    log.info("quotes: %d of %d sessions to process", len(todo), len(days))
    stats: dict[str, Any] = {"days": 0, "gz_quotes": 0, "gz_trades": 0, "errors": 0}
    if not todo:
        stats["remaining"] = 0
        return stats
    s3 = s3 or FL.s3_client(workers)
    deadline = time.monotonic() + max_minutes * 60 if max_minutes else None
    t0 = last_log = time.monotonic()
    it = iter(todo)
    inflight: dict[Future[DayResult], tuple[date, str]] = {}
    lock = threading.Lock()
    stop = False

    def submit(pool: ThreadPoolExecutor) -> None:
        nonlocal stop
        while not stop and len(inflight) < workers:
            if deadline and time.monotonic() > deadline:
                stop = True
                return
            nxt = next(it, None)
            if nxt is None:
                stop = True
                return
            d, _ = nxt
            inflight[pool.submit(process_day, s3, d, plan.allowed(d), plan.rules)] = nxt

    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            submit(pool)
            while inflight:
                fin, _ = wait(inflight, timeout=10, return_when=FIRST_COMPLETED)
                for f in fin:
                    d, spec = inflight.pop(f)
                    rec: dict[str, Any] = {
                        "session_date": d,
                        "spec": spec,
                        "status": "ok",
                        "n_quotes": 0,
                        "n_quotes_scope": 0,
                        "n_trades": 0,
                        "n_securities": 0,
                        "n_bad_cond": 0,
                        "bad_codes": "",
                        "gz_quotes": 0,
                        "gz_trades": 0,
                        "seconds": 0.0,
                        "error": None,
                        "fetched_at": datetime.now(UTC),
                    }
                    try:
                        res = f.result()
                    except Exception as e:
                        log.exception("%s failed", d)
                        stats["errors"] += 1
                        rec.update(status="error", error=str(e)[:500])
                    else:
                        if res.frame is None:
                            rec["status"] = "missing"
                        else:
                            write_parquet_atomic(res.frame, day_path(d, root))
                            rec.update(
                                n_quotes=res.q.rows,
                                n_quotes_scope=res.q.scope,
                                n_trades=res.t.rows,
                                n_securities=res.frame.filter(pl.col("bucket") == -1).height,
                                n_bad_cond=sum(res.bad.values()),
                                bad_codes=";".join(
                                    f"{k}:{v}"
                                    for k, v in sorted(res.bad.items(), key=lambda x: -x[1])[:10]
                                ),
                                gz_quotes=res.gz_quotes,
                                gz_trades=res.gz_trades,
                                seconds=res.seconds,
                            )
                            stats["days"] += 1
                            stats["gz_quotes"] += res.gz_quotes
                            stats["gz_trades"] += res.gz_trades
                            log.info(
                                "%s: %d names, %.0fM quotes (%.0fM in scope), %.2f+%.2f GB, %.0fs",
                                d, rec["n_securities"], res.q.rows / 1e6, res.q.scope / 1e6,
                                res.gz_quotes / 1e9, res.gz_trades / 1e9, res.seconds,
                            )  # fmt: skip
                            if rec["n_bad_cond"] > 0.01 * max(res.q.scope, 1):
                                log.warning(
                                    "%s: %d quotes with irregular codes: %s",
                                    d, rec["n_bad_cond"], rec["bad_codes"],
                                )  # fmt: skip
                    with lock:
                        done[d] = rec
                        _write_manifest(done, root)
                submit(pool)
                now = time.monotonic()
                if now - last_log > 120:
                    _log(stats, now - t0, len(todo))
                    last_log = now
    finally:
        _write_manifest(done, root)
    stats["seconds"] = time.monotonic() - t0
    _log(stats, stats["seconds"], len(todo))
    stats["remaining"] = len(todo) - stats["days"]
    return stats


def _log(s: dict[str, Any], elapsed: float, total: int) -> None:
    gb = (s["gz_quotes"] + s["gz_trades"]) / 1e9
    log.info(
        "%d/%d sessions, %.1f GB gz (%.1f MB/s), %d errors, %.1f min",
        s["days"], total, gb, gb * 1e3 / max(elapsed, 1e-9), s["errors"], elapsed / 60,
    )  # fmt: skip


def combine(root: Path = ROOT, out: Path = OUT) -> pl.DataFrame:
    """All finished days -> ``quote_spreads.parquet`` (sorted by session, security, bucket)."""
    files = sorted((root / "_days").glob("*.parquet"))
    df = (
        pl.concat([pl.read_parquet(f) for f in files])
        if files
        else pl.DataFrame(schema=SPREAD_SCHEMA)
    )
    df = df.sort("session_date", "security_id", "bucket")
    write_parquet_atomic(df, out)
    return df


def status(root: Path = ROOT) -> pl.DataFrame:
    man = read_manifest(root)
    return (
        man.group_by(pl.col("session_date").dt.year().alias("year"))
        .agg(
            (pl.col("status") == "ok").sum().alias("ok"),
            (pl.col("status") == "missing").sum().alias("missing"),
            (pl.col("status") == "error").sum().alias("error"),
            (pl.col("gz_quotes").sum() / 1e9).alias("gz_quotes_gb"),
            (pl.col("gz_trades").sum() / 1e9).alias("gz_trades_gb"),
            (pl.col("n_quotes").sum() / 1e6).alias("quotes_m"),
            (pl.col("n_quotes_scope").sum() / pl.col("n_quotes").sum()).alias("scope_share"),
            pl.col("n_securities").mean().alias("securities"),
            pl.col("seconds").mean().alias("sec_per_day"),
        )
        .sort("year")
    )


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.quotes", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run", help="stream the sampled sessions and write spreads")
    p.add_argument("--workers", type=int, default=MAX_DAYS, help=f"days in flight, <= {MAX_DAYS}")
    p.add_argument("--max-minutes", type=float, help="start no new session after this long")
    p.add_argument("--days", help="comma-separated sessions (default: the fixed sample)")
    p.add_argument("--years", help="sample years, e.g. 2012-2023 (default: SAMPLE_YEARS)")
    for name in ("status", "combine"):
        sub.add_parser(name)
    sp = sub.add_parser("sample", help="print the sampled sessions")
    sp.add_argument("--years", help="sample years, e.g. 2012-2023")
    ap.add_argument("--root", type=Path, default=ROOT, help="day files and manifest")
    ap.add_argument("--out", type=Path, default=OUT, help="combined file")
    args = ap.parse_args(argv)
    years = tuple(M._years(args.years)) if getattr(args, "years", None) else SAMPLE_YEARS
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for noisy in ("botocore", "boto3", "urllib3", "s3transfer", "httpx"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    if args.cmd == "status":
        with pl.Config(tbl_rows=40, tbl_cols=12):
            print(status(args.root))
    elif args.cmd == "combine":
        df = combine(args.root, args.out)
        print(f"{df.height} rows, {df['session_date'].n_unique()} sessions -> {args.out}")
    elif args.cmd == "sample":
        print("\n".join(d.isoformat() for d in sample_sessions(M.trading_sessions(), years)))
    else:
        days = (
            [date.fromisoformat(x) for x in args.days.split(",")]
            if args.days
            else sample_sessions(M.trading_sessions(), years)
        )
        print(run(days, workers=args.workers, max_minutes=args.max_minutes, root=args.root))
        combine(args.root, args.out)


if __name__ == "__main__":
    main()
