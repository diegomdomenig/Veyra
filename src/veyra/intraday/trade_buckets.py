"""Per-5-minute order-flow and trade-mix features from Massive's trades flat files.

The second product of ``veyra.intraday.trades`` (same streaming, scope and resume logic, its
own folder and manifest): one row per security, session and 5-minute bucket that had a trade.

Buckets (New York time, SIP timestamps): bucket *k* = 0..77 holds trades public in
[09:30 + 5k, 09:30 + 5(k + 1)) and is known at its end, 09:30 + 5(k + 1) (on early closes the
session ends at 13:00, bucket 41). ``PRE`` (-1) holds every trade before 09:30 (known at
09:30); ``POST`` (78) every trade from the close on (known the next session).

Which trades (see ``trades_features`` for the eligibility rules):

- Every column uses valid (uncorrected), volume-eligible trades that are not opening- or
  closing-auction prints: auctions are in the session features.
- ``first``/``high``/``low``/``last``/``vwap`` use price-eligible trades only (no odd lots
  before their 2013-12-09 tape change, no out-of-sequence, average-price, contingent or
  form-T prints).
- Trade sign: price-eligible trades take the tick rule over the day's continuous
  price-eligible trades (``trades_features``' ``ofi_tick`` convention: a zero tick carries
  the previous sign). Every other trade (odd lots, contingent trades, form-T) is signed
  against the last price-eligible trade before it: up-tick buy, down-tick sell, equal
  unsigned. ``buy_vol``/``sell_vol`` cover price-eligible trades; ``odd_*`` the odd lots
  with their own signs; ``block_*`` and ``iso_*`` each trade by its sign.
- Odd lot: under 100 shares. Block: at least 10,000 shares or $200,000. TRF: reported to a
  FINRA trade reporting facility (exchange 4). Retail: TRF prints with a sub-penny price
  (Boehmer, Jones, Zhang and Zhang: fraction in (0, 0.4) cent a sell, above 0.6 a buy).
- ``iso_*``: trades carrying the intermarket-sweep condition (14). ``qct_vol``: contingent or
  qualified contingent trades (52, 53), unsigned in ``qct_vol``.
- ``sec01_vol``/``sec3031_vol``: volume in seconds 0-1 and 30-31 of each minute.
- ``n_reopen``: market-center reopening prints (18, 28): a halt or pause ended in the bucket.
  Short-sale-restriction states are quote conditions and are not on trades.

Run ``uv run python -m veyra.intraday.trade_buckets --help``.
"""

from __future__ import annotations

import argparse
import logging
from collections.abc import Mapping, Sequence
from pathlib import Path

import polars as pl

from veyra import config
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF

log = logging.getLogger(__name__)

OUT_DIR = config.DATA_DIR / "clean" / "intraday" / "trade_buckets"
VERSION = "b1"
BUCKET_MIN = 5
PRE = -1
POST = 78
SEC = 1_000_000_000

# 2011 gives the 5-minute panel's first year; research years first, then the sealed holdout
PRIORITY_YEARS: tuple[int, ...] = (*range(2023, 2010, -1), *range(2024, 2027))

F32 = pl.Float32()
I32 = pl.Int32()
SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "session_date": pl.Date(),
    "bucket": pl.Int8(),
    "n_trades": I32,
    "volume": F32,
    "dollar_volume": F32,
    "first": F32,
    "high": F32,
    "low": F32,
    "last": F32,
    "vwap": F32,
    "buy_vol": F32,
    "sell_vol": F32,
    "max_size": F32,
    "odd_n": I32,
    "odd_vol": F32,
    "odd_buy_vol": F32,
    "odd_sell_vol": F32,
    "block_n": I32,
    "block_buy_vol": F32,
    "block_sell_vol": F32,
    "block_trf_vol": F32,
    "trf_n": I32,
    "trf_vol": F32,
    "retail_buy_n": I32,
    "retail_sell_n": I32,
    "retail_buy_vol": F32,
    "retail_sell_vol": F32,
    "iso_buy_vol": F32,
    "iso_sell_vol": F32,
    "qct_vol": F32,
    "sec01_vol": F32,
    "sec3031_vol": F32,
    "n_reopen": pl.Int16(),
}


def bucket_features(
    trades: pl.DataFrame, s: TF.Session, primary: Mapping[str, int] | None = None
) -> pl.DataFrame:
    """One row per security and bucket with a trade (see the module docstring). ``primary``
    is unused (auction prints are excluded by condition code, on any venue)."""
    if trades.is_empty():
        return pl.DataFrame(schema=SCHEMA)
    t = pl.col("ts")
    o, c = s.open_ns, s.close_ns
    bit = TF._bit
    df = trades.sort("security_id", "ts", "seq")
    valid = pl.col("correction") == 0
    vol_ok = valid & bit(TF.VOL)
    auction = bit(TF.OPEN_X) | bit(TF.CLOSE_X)
    cont = vol_ok & bit(TF.PX) & (pl.col("price") > 0) & ~auction

    # signs: tick rule on continuous price-eligible trades, else against the last of them
    df = df.with_columns(
        cont.alias("_px"),
        pl.when(cont).then(pl.col("price")).otherwise(None).alias("_cp"),
    ).with_columns(pl.col("_cp").forward_fill().shift(1).over("security_id").alias("_prev"))
    dp = (pl.col("price") - pl.col("_prev")).sign()
    df = df.with_columns(
        pl.when(pl.col("_px") & (dp != 0)).then(dp).otherwise(None).alias("_tick")
    ).with_columns(
        pl.when(pl.col("_px"))
        .then(pl.col("_tick").forward_fill().over("security_id").fill_null(0.0))
        .otherwise(dp.fill_null(0.0))
        .alias("_s")
    )

    df = df.filter(vol_ok & ~auction)
    if df.is_empty():
        return pl.DataFrame(schema=SCHEMA)
    k = ((t - o) // (BUCKET_MIN * TF.MIN)).clip(0, POST - 1)
    df = df.with_columns(
        pl.when(t < o).then(PRE).when(t >= c).then(POST).otherwise(k).cast(pl.Int8).alias("bucket"),
        (pl.col("price") * pl.col("size")).alias("_usd"),
        ((t % TF.MIN) // SEC).alias("_sec"),
    )
    px = pl.col("_px")
    size, usd, sg = pl.col("size"), pl.col("_usd"), pl.col("_s")
    buy, sell = sg > 0, sg < 0
    odd = size < TF.ODD_LOT
    block = (size >= TF.BLOCK_SHARES) | (usd >= TF.BLOCK_DOLLARS)
    trf = pl.col("exchange") == TF.TRF_EXCHANGE
    sub = (pl.col("price") * 10_000).round(0).cast(pl.Int64) % 100
    r_sell = trf & (sub > 0) & (sub < 40)
    r_buy = trf & (sub > 60)
    iso = bit(TF.ISO)
    sec = pl.col("_sec")

    def vsum(mask: pl.Expr) -> pl.Expr:
        return size.filter(mask).sum()

    def n(mask: pl.Expr) -> pl.Expr:
        return mask.sum()

    out = (
        df.group_by("security_id", "bucket")
        .agg(
            pl.len().alias("n_trades"),
            size.sum().alias("volume"),
            usd.sum().alias("dollar_volume"),
            pl.col("price").filter(px).first().alias("first"),
            pl.col("price").filter(px).max().alias("high"),
            pl.col("price").filter(px).min().alias("low"),
            pl.col("price").filter(px).last().alias("last"),
            TF._ratio(usd.filter(px).sum(), size.filter(px).sum()).alias("vwap"),
            vsum(px & buy).alias("buy_vol"),
            vsum(px & sell).alias("sell_vol"),
            size.max().alias("max_size"),
            n(odd).alias("odd_n"),
            vsum(odd).alias("odd_vol"),
            vsum(odd & buy).alias("odd_buy_vol"),
            vsum(odd & sell).alias("odd_sell_vol"),
            n(block).alias("block_n"),
            vsum(block & buy).alias("block_buy_vol"),
            vsum(block & sell).alias("block_sell_vol"),
            vsum(block & trf).alias("block_trf_vol"),
            n(trf).alias("trf_n"),
            vsum(trf).alias("trf_vol"),
            n(r_buy).alias("retail_buy_n"),
            n(r_sell).alias("retail_sell_n"),
            vsum(r_buy).alias("retail_buy_vol"),
            vsum(r_sell).alias("retail_sell_vol"),
            vsum(iso & buy).alias("iso_buy_vol"),
            vsum(iso & sell).alias("iso_sell_vol"),
            vsum(bit(TF.QCT)).alias("qct_vol"),
            vsum(sec < 2).alias("sec01_vol"),
            vsum((sec >= 30) & (sec < 32)).alias("sec3031_vol"),
            n(bit(TF.REOPEN)).alias("n_reopen"),
        )
        .with_columns(pl.lit(s.day).alias("session_date"))
    )
    return out.select([pl.col(name).cast(dt) for name, dt in SCHEMA.items()]).sort(
        "security_id", "bucket"
    )


def _finish(df: pl.DataFrame, plan: T.Plan) -> pl.DataFrame:
    return df.select(list(SCHEMA)).sort("session_date", "security_id", "bucket")


PRODUCT = T.Product("buckets", VERSION, OUT_DIR, bucket_features, SCHEMA, _finish)


def scan(years: Sequence[int] | None = None, root: Path | None = None) -> pl.LazyFrame:
    """Research years (before the holdout; the holdout too when it is open)."""
    root = root or OUT_DIR
    stop = config.HOLDOUT_END.year + 1 if config.HOLDOUT_OPEN else T.HOLDOUT_START_YEAR
    files = sorted(
        f
        for y in (years if years is not None else range(2004, stop))
        if y < stop
        for f in T.parts_dir(y, root).glob("*.parquet")
    )
    return pl.scan_parquet(files) if files else pl.LazyFrame(schema=SCHEMA)


def main(argv: Sequence[str] | None = None) -> None:
    from veyra.intraday import minute as M

    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.trade_buckets", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run", help="stream trades and write 5-minute features")
    p.add_argument("--years", help="e.g. 2019 or 2011-2023; default: priority order")
    p.add_argument("--workers", type=int, default=T.MAX_GETS)
    p.add_argument("--max-minutes", type=float)
    sub.add_parser("status")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for noisy in ("botocore", "boto3", "urllib3", "s3transfer", "httpx"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    if args.cmd == "status":
        with pl.Config(tbl_rows=40, tbl_cols=12):
            print(T.status(OUT_DIR))
        return
    if args.years:
        years = M._years(args.years)
    else:
        years = M.years_through(PRIORITY_YEARS, M.trading_sessions()[-1])
    print(T.run(years, workers=args.workers, max_minutes=args.max_minutes, product=PRODUCT))


if __name__ == "__main__":
    main()
