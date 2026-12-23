"""Per-5-minute details of off-exchange retail prints, from Massive's trades flat files.

The third product of ``veyra.intraday.trades`` (own folder and manifest). Rows, buckets and
eligibility as in ``trade_buckets`` (``PRE`` -1, 0..77, ``POST`` 78; auctions left out), but only
buckets with a sub-penny off-exchange print or a print at the auction price. It holds what the
other two products can't tell:

- **Retail by the tick rule** (``tick_*``). Retail prints are recognised by a sub-penny price
  (fraction under 0.4 cent a sell, above 0.6 a buy), all other flow is signed by the tick rule. The
  two disagree on part of the same prints, so "all flow less retail" needs retail signed like the
  rest: ``trade_buckets.buy_vol - tick_buy_vol`` (price-eligible prints) and, for odd lots,
  ``odd_buy_vol - tick_odd_buy_vol``. ``nn_ab``: prints by sub-penny sign a and tick sign b.
- **The middle** (``mid_*``): fractions of 0.4 to 0.6 cent, not counted as retail.
- **Price improvement** (``imp_buy``, ``imp_sell``): sum of shares x improvement in tenths of a
  cent, over ``retail_buy_vol`` / ``retail_sell_vol`` of ``trade_buckets``.
- **Ticket size**: retail prints under 100 shares (``odd``) and of at least ``LARGE`` dollars.
- **Prints at the auction price** (``op_*``): small off-exchange prints at exactly the price of the
  listing exchange's opening auction in the five minutes from that auction on, and one cent off it
  (``op1_*``, the control); ``op_big_vol`` the same for blocks. On the row of the auction's bucket.
  ``cl_*``: the same for the closing auction, 30 minutes from it on, on the ``POST`` row.

Run ``uv run python -m veyra.intraday.retail_prints run --years 2012-2021``.
"""

from __future__ import annotations

import argparse
import logging
from collections.abc import Mapping, Sequence
from pathlib import Path

import polars as pl

from veyra import config
from veyra.intraday import trade_buckets as TB
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF

OUT_DIR = config.DATA_DIR / "clean" / "intraday" / "retail_prints"
VERSION = "p1"
LARGE = 20_000.0
AFTER_OPEN, AFTER_CLOSE = 5 * TF.MIN, 30 * TF.MIN

F32, I32 = pl.Float32(), pl.Int32()
SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "session_date": pl.Date(),
    "bucket": pl.Int8(),
    "tick_buy_vol": F32, "tick_sell_vol": F32, "tick_buy_n": I32, "tick_sell_n": I32,
    "tick_odd_buy_vol": F32, "tick_odd_sell_vol": F32,
    "nn_bb": I32, "nn_bs": I32, "nn_sb": I32, "nn_ss": I32,
    "mid_n": I32, "mid_vol": F32,
    "imp_buy": F32, "imp_sell": F32,
    "odd_buy_n": I32, "odd_sell_n": I32,
    "large_buy_n": I32, "large_sell_n": I32, "large_buy_vol": F32, "large_sell_vol": F32,
    "op_n": I32, "op_vol": F32, "op1_n": I32, "op1_vol": F32, "op_big_vol": F32,
    "cl_n": I32, "cl_vol": F32, "cl1_n": I32, "cl1_vol": F32, "cl_big_vol": F32,
}  # fmt: skip


def _auctions(df: pl.DataFrame, s: TF.Session, primary: Mapping[str, int] | None) -> pl.DataFrame:
    """Price and time of the listing exchange's largest opening and closing auction print."""
    t = pl.col("ts")
    a = df.filter(
        (pl.col("correction") == 0)
        & (
            (TF._bit(TF.OPEN_X) & (t >= s.open_ns - 5 * TF.MIN) & (t < s.close_ns))
            | (TF._bit(TF.CLOSE_X) & (t >= s.close_ns - 5 * TF.MIN))
        )
    ).with_columns(TF._bit(TF.OPEN_X).alias("_o"))
    a = a.join(TF.listing_exchanges(df, s, primary), on="security_id").filter(
        pl.col("exchange") == pl.col("listing_exchange")
    )
    a = a.sort("size", "ts", descending=[True, False])

    def first(c: str, is_open: pl.Expr) -> pl.Expr:
        return pl.col(c).filter(is_open).first()

    o = pl.col("_o")
    return a.group_by("security_id").agg(
        first("price", o).alias("_op"), first("ts", o).alias("_ot"),
        first("price", ~o).alias("_cp"), first("ts", ~o).alias("_ct"),
    )  # fmt: skip


def print_features(
    trades: pl.DataFrame, s: TF.Session, primary: Mapping[str, int] | None = None
) -> pl.DataFrame:
    if trades.is_empty():
        return pl.DataFrame(schema=SCHEMA)
    t, me = pl.col("ts"), "security_id"
    df = trades.sort(me, "ts", "seq")
    vol_ok = (pl.col("correction") == 0) & TF._bit(TF.VOL)
    auction = TF._bit(TF.OPEN_X) | TF._bit(TF.CLOSE_X)
    cont = vol_ok & TF._bit(TF.PX) & (pl.col("price") > 0) & ~auction
    # the signs of ``trade_buckets``
    df = df.with_columns(
        cont.alias("_px"), pl.when(cont).then(pl.col("price")).alias("_c")
    ).with_columns(pl.col("_c").forward_fill().shift(1).over(me).alias("_prev"))
    dp = (pl.col("price") - pl.col("_prev")).sign()
    df = df.with_columns(
        pl.when(pl.col("_px") & (dp != 0)).then(dp).alias("_tick")
    ).with_columns(
        pl.when(pl.col("_px"))
        .then(pl.col("_tick").forward_fill().over(me).fill_null(0.0))
        .otherwise(dp.fill_null(0.0))
        .alias("_s")
    )
    auc = _auctions(trades, s, primary)
    df = df.filter(vol_ok & ~auction & (pl.col("exchange") == TF.TRF_EXCHANGE))
    df = df.join(auc, on=me, how="left", maintain_order="left")
    ten = (pl.col("price") * 10_000).round(0).cast(pl.Int64)
    k = (t - s.open_ns) // (TB.BUCKET_MIN * TF.MIN)
    ko = ((pl.col("_ot") - s.open_ns) // (TB.BUCKET_MIN * TF.MIN)).clip(0, TB.POST - 1)
    df = df.with_columns(
        (ten % 100).alias("_sub"),
        (ten - (pl.col("_op") * 10_000).round(0).cast(pl.Int64)).abs().alias("_do"),
        (ten - (pl.col("_cp") * 10_000).round(0).cast(pl.Int64)).abs().alias("_dc"),
        (pl.col("price") * pl.col("size")).alias("_usd"),
        pl.when(t < s.open_ns).then(TB.PRE).when(t >= s.close_ns).then(TB.POST)
        .otherwise(k.clip(0, TB.POST - 1)).cast(pl.Int8).alias("bucket"),
        ko.cast(pl.Int8).alias("_ko"),
        ((t >= pl.col("_ot")) & (t < pl.col("_ot") + AFTER_OPEN)).fill_null(False).alias("_wo"),
        ((t >= pl.col("_ct")) & (t < pl.col("_ct") + AFTER_CLOSE)).fill_null(False).alias("_wc"),
    )  # fmt: skip
    size, sub, sg = pl.col("size"), pl.col("_sub"), pl.col("_s")
    block = (size >= TF.BLOCK_SHARES) | (pl.col("_usd") >= TF.BLOCK_DOLLARS)

    def vol(m: pl.Expr) -> pl.Expr:
        return size.filter(m).sum()

    r_buy, r_sell = sub > 60, (sub > 0) & (sub < 40)
    r, px, odd = r_buy | r_sell, pl.col("_px"), size < TF.ODD_LOT
    mid = (sub >= 40) & (sub <= 60)
    large = pl.col("_usd") >= LARGE
    a = df.filter(r | mid).group_by(me, "bucket").agg(
        vol(r & px & (sg > 0)).alias("tick_buy_vol"),
        vol(r & px & (sg < 0)).alias("tick_sell_vol"),
        (r & (sg > 0)).sum().alias("tick_buy_n"),
        (r & (sg < 0)).sum().alias("tick_sell_n"),
        vol(r & odd & (sg > 0)).alias("tick_odd_buy_vol"),
        vol(r & odd & (sg < 0)).alias("tick_odd_sell_vol"),
        (r_buy & (sg > 0)).sum().alias("nn_bb"),
        (r_buy & (sg < 0)).sum().alias("nn_bs"),
        (r_sell & (sg > 0)).sum().alias("nn_sb"),
        (r_sell & (sg < 0)).sum().alias("nn_ss"),
        mid.sum().alias("mid_n"),
        vol(mid).alias("mid_vol"),
        (size * (100 - sub) / 10).filter(r_buy).sum().alias("imp_buy"),
        (size * sub / 10).filter(r_sell).sum().alias("imp_sell"),
        (r_buy & odd).sum().alias("odd_buy_n"),
        (r_sell & odd).sum().alias("odd_sell_n"),
        (r_buy & large).sum().alias("large_buy_n"),
        (r_sell & large).sum().alias("large_sell_n"),
        vol(r_buy & large).alias("large_buy_vol"),
        vol(r_sell & large).alias("large_sell_vol"),
    )  # fmt: skip

    def near(win: str, dist: str, pre: str, at: pl.Expr) -> pl.DataFrame:
        d = pl.col(dist)
        return (
            df.filter(pl.col(win) & (d <= 100)).with_columns(at.cast(pl.Int8).alias("bucket"))
            .group_by(me, "bucket").agg(
                ((d == 0) & ~block).sum().alias(f"{pre}_n"),
                vol((d == 0) & ~block).alias(f"{pre}_vol"),
                ((d == 100) & ~block).sum().alias(f"{pre}1_n"),
                vol((d == 100) & ~block).alias(f"{pre}1_vol"),
                vol((d == 0) & block).alias(f"{pre}_big_vol"),
            )
        )  # fmt: skip

    key = [me, "bucket"]
    out = a.join(near("_wo", "_do", "op", pl.col("_ko")), on=key, how="full", coalesce=True)
    out = out.join(near("_wc", "_dc", "cl", pl.lit(TB.POST)), on=key, how="full", coalesce=True)
    out = out.with_columns(pl.lit(s.day).alias("session_date"))
    return out.select([
        (pl.col(n) if n in (me, "session_date", "bucket") else pl.col(n).fill_null(0)).cast(dt)
        for n, dt in SCHEMA.items()
    ]).sort(me, "bucket")  # fmt: skip


def _finish(df: pl.DataFrame, plan: T.Plan) -> pl.DataFrame:
    return df.select(list(SCHEMA)).sort("session_date", "security_id", "bucket")


PRODUCT = T.Product("retail prints", VERSION, OUT_DIR, print_features, SCHEMA, _finish)


def scan(years: Sequence[int] | None = None, root: Path | None = None) -> pl.LazyFrame:
    return TB.scan(years, root or OUT_DIR)


def main(argv: Sequence[str] | None = None) -> None:
    from veyra.intraday import minute as M

    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.retail_prints")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run", help="stream trades and write the retail details")
    p.add_argument("--years", required=True, help="e.g. 2019 or 2012-2021")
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
    print(T.run(M._years(args.years), workers=args.workers, max_minutes=args.max_minutes,
                product=PRODUCT))  # fmt: skip


if __name__ == "__main__":
    main()
