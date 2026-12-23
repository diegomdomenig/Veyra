"""Per security-session order-flow and auction features from a frame of trades.

The pure part of ``veyra.intraday.trades``: no I/O, so it is tested on synthetic trades.

Input (``TRADE_SCHEMA``): one row per trade of the securities in scope on one session, with
``ts`` = SIP timestamp (ns since the epoch, UTC: when the trade became public, which is what a
decision at a given time could have seen), ``seq`` = SIP sequence number, and ``flags``, the
bit set of ``condition_flags`` for the trade's condition codes.

Trade eligibility (from Massive's ``/v3/reference/conditions`` consolidated update rules):

- ``valid``: ``correction == 0`` (corrected and cancelled trades are dropped).
- volume-eligible (``VOL``): every condition updates consolidated volume. Volumes and counts use
  these trades (odd lots included).
- price-eligible (``PX``): volume-eligible and every condition updates the consolidated
  high/low, and none is out-of-sequence (13, 32, 33) or average-price (2). VWAPs, highs/lows,
  last prices and the tick rule use these trades. Odd lots (37) are not price-eligible, so they
  are in volumes but not in VWAPs (before 2013-12-09 odd lots were not on the tape at all).
  ``vwap_all`` / ``vwap_last30_all`` weight every volume-eligible trade instead: that is
  Massive's bar VWAP definition (they match its REST minute VWAP to float precision).
- auction prints: opening (17 Market Center Opening Trade, 25 Opening Prints) and closing
  (8 Closing Prints, 19 Market Center Closing Trade) conditions. "Continuous" trading excludes
  them; the official records (15 Official Close, 16 Official Open) carry no volume.

Session clock (New York time, 13:00 close on early-close days): ``open`` 09:30, ``close``
16:00, ``cutoff`` = close - 30 min (15:30, the decision time; 12:30 on early closes).
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import date, datetime, time

import polars as pl

from veyra import config

# condition-combination flag bits
VOL = 1
PX = 2
LAST = 4
OPEN_X = 8
CLOSE_X = 16
OFF_OPEN = 32
OFF_CLOSE = 64
UNKNOWN = 128
ISO = 256  # intermarket sweep (14)
QCT = 512  # contingent or qualified contingent trade (52, 53)
REOPEN = 1024  # market center reopening trade or prints (18, 28): a halt or pause ended

OPEN_AUCTION_CODES = frozenset({17, 25})
CLOSE_AUCTION_CODES = frozenset({8, 19})
OFFICIAL_OPEN_CODES = frozenset({16})
OFFICIAL_CLOSE_CODES = frozenset({15})
OUT_OF_SEQUENCE_CODES = frozenset({13, 32, 33})
AVERAGE_PRICE_CODES = frozenset({2})
ISO_CODES = frozenset({14})
QCT_CODES = frozenset({52, 53})
REOPEN_CODES = frozenset({18, 28})

TRF_EXCHANGE = 4
ODD_LOT = 100
BLOCK_SHARES = 10_000
BLOCK_DOLLARS = 200_000.0
MIN = 60 * 1_000_000_000  # one minute in ns

# listing venue (security master MIC) -> Massive exchange id, the fallback when a session has
# no auction prints to tell the listing exchange
MIC_TO_EXCHANGE = {"XNYS": 10, "XNAS": 12, "ARCX": 11, "XASE": 1, "BATS": 19}
# exchanges that list US stocks and ETFs and run their own opening/closing auctions (NYSE
# American, NYSE, NYSE Arca, Nasdaq, IEX, Cboe BZX); other venues' auction prints are ignored
LISTING_VENUES = frozenset({1, 10, 11, 12, 15, 19})

TRADE_SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "ticker": pl.String(),
    "ts": pl.Int64(),
    "seq": pl.Int64(),
    "price": pl.Float64(),
    "size": pl.Float64(),
    "exchange": pl.Int32(),
    "correction": pl.Int32(),
    "flags": pl.Int32(),
}


@dataclass(frozen=True)
class Session:
    day: date
    open_ns: int
    close_ns: int
    early: bool

    @property
    def cutoff_ns(self) -> int:
        return self.close_ns - 30 * MIN

    @classmethod
    def of(cls, d: date, early: bool) -> Session:
        def ns(t: time) -> int:
            return int(datetime.combine(d, t, tzinfo=config.NY).timestamp()) * 1_000_000_000

        close = time(13, 0) if early else time(16, 0)
        return cls(d, ns(time(9, 30)), ns(close), early)


# --------------------------------------------------------------------------- conditions


def condition_rules(table: pl.DataFrame) -> dict[int, tuple[bool, bool, bool]]:
    """Trade condition id -> (updates volume, updates high/low, updates open/close), from the
    stored conditions table (consolidated rules, trade conditions only)."""
    t = table.filter(pl.col("is_trade"))
    return {
        int(r["id"]): (bool(r["cons_volume"]), bool(r["cons_high_low"]), bool(r["cons_open_close"]))
        for r in t.iter_rows(named=True)
    }


def parse_codes(s: str | None) -> list[int]:
    if not s:
        return []
    return [int(x) for x in s.replace('"', "").split(",") if x.strip()]


def combo_flags(combo: str | None, rules: Mapping[int, tuple[bool, bool, bool]]) -> int:
    """Flag bits of one ``conditions`` string ("12,37"; empty or null = regular sale).
    An unknown code makes the trade ineligible (and sets ``UNKNOWN``)."""
    codes = parse_codes(combo)
    vol = hl = oc = True
    f = 0
    for c in codes:
        r = rules.get(c)
        if r is None:
            f |= UNKNOWN
            vol = hl = oc = False
            continue
        vol, hl, oc = vol and r[0], hl and r[1], oc and r[2]
    cs = set(codes)
    if vol:
        f |= VOL
        if hl and not cs & (OUT_OF_SEQUENCE_CODES | AVERAGE_PRICE_CODES):
            f |= PX
        if oc:
            f |= LAST
    if cs & OPEN_AUCTION_CODES:
        f |= OPEN_X
    if cs & CLOSE_AUCTION_CODES:
        f |= CLOSE_X
    if cs & OFFICIAL_OPEN_CODES:
        f |= OFF_OPEN
    if cs & OFFICIAL_CLOSE_CODES:
        f |= OFF_CLOSE
    if cs & ISO_CODES:
        f |= ISO
    if cs & QCT_CODES:
        f |= QCT
    if cs & REOPEN_CODES:
        f |= REOPEN
    return f


# --------------------------------------------------------------------------- features


def _bit(b: int) -> pl.Expr:
    return (pl.col("flags") & b) != 0


def _ratio(a: pl.Expr, b: pl.Expr) -> pl.Expr:
    return pl.when(b > 0).then(a / b).otherwise(None)


def _vwap(mask: pl.Expr) -> pl.Expr:
    return _ratio(
        (pl.col("price") * pl.col("size")).filter(mask).sum(), pl.col("size").filter(mask).sum()
    )


def _sum(mask: pl.Expr, col: str = "size") -> pl.Expr:
    return pl.col(col).filter(mask).sum()


def _ofi(mask: pl.Expr) -> pl.Expr:
    """Tick-rule (buy - sell) volume over all price-eligible continuous volume in ``mask``."""
    return _ratio(_sum(mask, "_sv"), _sum(mask))


def _oib(buy: pl.Expr, sell: pl.Expr) -> pl.Expr:
    return _ratio(buy - sell, buy + sell)


def listing_exchanges(
    df: pl.DataFrame, s: Session, primary: Mapping[str, int] | None = None
) -> pl.DataFrame:
    """(security_id, listing_exchange, listing_source): among the listing venues, the
    exchange with the most shares in its largest opening and its largest closing record that
    session (``auction``; auction prints or official open/close records: the latter carry the
    cross size and are the only trace of Nasdaq's crosses before about 2006), else the security
    master's current primary exchange (``primary``), else the exchange of the largest official
    open/close record on any venue (``official``).

    The largest record, not the sum: a venue can republish another's official close many times
    (Arca did for every NYSE name from 2016-03-30 to 2016-04-22). On a tie the venue that
    printed the auction wins over one that only reported it."""
    t = pl.col("ts")
    valid = pl.col("correction") == 0
    auc = df.filter(
        valid
        & pl.col("exchange").is_in(sorted(LISTING_VENUES))
        & (
            ((_bit(OPEN_X) | _bit(OFF_OPEN)) & (t >= s.open_ns - 5 * MIN) & (t < s.close_ns))
            | ((_bit(CLOSE_X) | _bit(OFF_CLOSE)) & (t >= s.close_ns - 5 * MIN))
        )
    )
    is_open = _bit(OPEN_X) | _bit(OFF_OPEN)
    at_open, at_close = pl.col("size").filter(is_open), pl.col("size").filter(~is_open)
    by_auction = (
        auc.group_by("security_id", "exchange")
        .agg(
            (at_open.max().fill_null(0) + at_close.max().fill_null(0)).alias("v"),
            pl.col("size").filter(_bit(OPEN_X) | _bit(CLOSE_X)).sum().alias("printed"),
        )
        .sort(
            "security_id", "v", "printed", "exchange", descending=[False, True, True, False]
        )
        .group_by("security_id", maintain_order=True)
        .first()
        .select("security_id", pl.col("exchange").alias("listing_exchange"))
        .with_columns(pl.lit("auction").alias("listing_source"))
    )
    sids = df.select("security_id").unique()
    rest = sids.join(by_auction, on="security_id", how="anti")
    parts = [by_auction]
    if primary and rest.height:
        prim = pl.DataFrame(
            {"security_id": list(primary), "listing_exchange": list(primary.values())},
            schema={"security_id": pl.String, "listing_exchange": pl.Int32},
        )
        p = rest.join(prim, on="security_id", how="inner").with_columns(
            pl.lit("primary").alias("listing_source")
        )
        parts.append(p)
        rest = rest.join(p, on="security_id", how="anti")
    if rest.height:
        off = (
            df.join(rest, on="security_id", how="semi")
            .filter(valid & (_bit(OFF_OPEN) | _bit(OFF_CLOSE)))
            .sort("security_id", "size", "ts", descending=[False, True, False])
            .group_by("security_id", maintain_order=True)
            .first()
            .select("security_id", pl.col("exchange").alias("listing_exchange"))
            .with_columns(pl.lit("official").alias("listing_source"))
        )
        parts.append(off)
    return pl.concat([p.cast({"listing_exchange": pl.Int32}) for p in parts])


def session_features(
    trades: pl.DataFrame, s: Session, primary: Mapping[str, int] | None = None
) -> pl.DataFrame:
    """One row per security from one session's trades (see the module docstring)."""
    if trades.is_empty():
        return pl.DataFrame(schema=FEATURE_SCHEMA)
    lst = listing_exchanges(trades, s, primary)
    t = pl.col("ts")
    o, c, k = s.open_ns, s.close_ns, s.cutoff_ns
    df = (
        trades.join(lst, on="security_id", how="left")
        .sort("security_id", "ts", "seq")
        .with_columns(
            (pl.col("correction") == 0).alias("_valid"),
            (pl.col("exchange") == pl.col("listing_exchange")).fill_null(False).alias("_lx"),
        )
    )
    valid, lx = pl.col("_valid"), pl.col("_lx")
    vol_ok = valid & _bit(VOL)
    px_ok = vol_ok & _bit(PX) & (pl.col("price") > 0)
    auction_cond = _bit(OPEN_X) | _bit(CLOSE_X)
    reg = (t >= o) & (t < c)
    open_x = valid & _bit(OPEN_X) & lx & (t >= o - 5 * MIN) & (t < c)
    close_x = valid & _bit(CLOSE_X) & lx & (t >= c - 5 * MIN)
    cont = px_ok & ~auction_cond  # continuous, price-eligible (any time of day)
    cont_v = vol_ok & ~auction_cond & reg  # continuous, volume-eligible, regular hours

    # tick rule over the day's continuous price-eligible trades, per security
    df = df.with_columns(
        pl.when(cont).then(pl.col("price")).otherwise(None).alias("_cp"),
    ).with_columns(
        pl.col("_cp").forward_fill().shift(1).over("security_id").alias("_prev"),
    )
    dp = pl.col("price") - pl.col("_prev")
    sign = pl.when(cont & (dp != 0)).then(dp.sign()).otherwise(None)
    df = df.with_columns(sign.alias("_s")).with_columns(
        pl.when(cont)
        .then(pl.col("_s").forward_fill().over("security_id"))
        .otherwise(None)
        .fill_null(0.0)
        .alias("_s")
    )
    df = df.with_columns((pl.col("_s") * pl.col("size")).alias("_sv"))

    # retail (BJZZ): TRF prints with a sub-penny fraction
    sub = (pl.col("price") * 10_000).round(0).cast(pl.Int64) % 100
    trf = vol_ok & reg & (pl.col("exchange") == TRF_EXCHANGE)
    r_sell = trf & (sub > 0) & (sub < 40)
    r_buy = trf & (sub > 60)
    pre = t < k
    usd = pl.col("price") * pl.col("size")
    block = (pl.col("size") >= BLOCK_SHARES) | (usd >= BLOCK_DOLLARS)
    snap = px_ok & (t >= o) & (t <= k) & ~(_bit(CLOSE_X))
    snap_v = vol_ok & (t >= o) & (t <= k) & ~(_bit(CLOSE_X))
    sess_px = px_ok & (reg | close_x)
    sess_v = vol_ok & (reg | close_x)
    last30 = cont & (t >= k) & (t < c)
    last30_v = cont_v & (t >= k)

    def first_of(mask: pl.Expr, col: str) -> pl.Expr:
        return pl.col(col).filter(mask).first()

    def last_of(mask: pl.Expr, col: str) -> pl.Expr:
        return pl.col(col).filter(mask).last()

    off_open = valid & _bit(OFF_OPEN) & lx & (t >= o - 5 * MIN) & (t < c)
    off_close = valid & _bit(OFF_CLOSE) & lx & (t >= c - 5 * MIN)
    # fallbacks when the listing exchange printed no auction-coded trade (early years)
    fb_open = px_ok & lx & reg & (t < o + 30 * MIN)
    fb_close = px_ok & lx & (t >= c - MIN) & (t < c + 30 * MIN)

    out = df.group_by("security_id", maintain_order=True).agg(
        pl.col("ticker").first(),
        pl.col("listing_exchange").first(),
        pl.col("listing_source").first(),
        # opening auction
        _vwap(open_x).alias("_ox_p"),
        _sum(open_x).alias("_ox_v"),
        first_of(open_x, "ts").alias("_ox_t"),
        first_of(off_open, "price").alias("open_official"),
        first_of(off_open, "size").alias("_oo_v"),
        first_of(fb_open, "price").alias("_fo_p"),
        first_of(fb_open, "size").alias("_fo_v"),
        first_of(fb_open, "ts").alias("_fo_t"),
        # closing auction
        _vwap(close_x).alias("_cx_p"),
        _sum(close_x).alias("_cx_v"),
        first_of(close_x, "ts").alias("_cx_t"),
        first_of(off_close, "price").alias("close_official"),
        first_of(off_close, "size").alias("_oc_v"),
        last_of(fb_close, "price").alias("_fc_p"),
        last_of(fb_close, "size").alias("_fc_v"),
        last_of(fb_close, "ts").alias("_fc_t"),
        # regular session
        _sum(sess_v).alias("volume"),
        _vwap(sess_px).alias("vwap"),
        _vwap(sess_v).alias("vwap_all"),
        pl.col("price").filter(sess_px).max().alias("high"),
        pl.col("price").filter(sess_px).min().alias("low"),
        last_of(cont & reg, "price").alias("last_regular"),
        _sum(vol_ok).alias("volume_all"),
        _sum(vol_ok & ~reg & (t < o)).alias("volume_pre"),
        _sum(vol_ok & (t >= c) & ~close_x).alias("volume_post"),
        # 15:30-16:00
        _vwap(last30).alias("vwap_last30"),
        _vwap(last30_v).alias("vwap_last30_all"),
        _sum(last30_v).alias("volume_last30"),
        _sum(last30).alias("_l30_v"),
        (usd.filter(last30).sum()).alias("_l30_usd"),
        # tick-rule signed volume
        _ofi(cont & reg).alias("ofi_tick"),
        _ofi(cont & (t >= o) & (t < o + 30 * MIN)).alias("ofi_tick_first30"),
        _ofi(cont & (t >= o) & (t < k)).alias("ofi_tick_1530"),
        _ofi(cont & (t >= k - 30 * MIN) & (t < k)).alias("ofi_tick_1500_1530"),
        _ofi(last30).alias("ofi_tick_last30"),
        # trade sizes (continuous, regular hours, volume-eligible)
        cont_v.sum().cast(pl.Int64).alias("n_trades"),
        (cont_v & (pl.col("size") < ODD_LOT)).sum().cast(pl.Int64).alias("_n_odd"),
        _sum(cont_v & (pl.col("size") < ODD_LOT)).alias("_v_odd"),
        (cont_v & block).sum().cast(pl.Int64).alias("n_block"),
        _sum(cont_v & block).alias("_v_block"),
        _sum(cont_v).alias("_v_cont"),
        # off-exchange and retail
        _sum(trf).alias("_v_trf"),
        _sum(vol_ok & reg).alias("_v_reg"),
        _sum(trf & pre).alias("_v_trf_1530"),
        _sum(vol_ok & reg & pre).alias("_v_reg_1530"),
        _sum(r_buy).alias("retail_buy_volume"),
        _sum(r_sell).alias("retail_sell_volume"),
        r_buy.sum().cast(pl.Int64).alias("retail_buy_trades"),
        r_sell.sum().cast(pl.Int64).alias("retail_sell_trades"),
        _sum(r_buy & pre).alias("retail_buy_volume_1530"),
        _sum(r_sell & pre).alias("retail_sell_volume_1530"),
        (r_buy & pre).sum().cast(pl.Int64).alias("retail_buy_trades_1530"),
        (r_sell & pre).sum().cast(pl.Int64).alias("retail_sell_trades_1530"),
        # snapshot at the 15:30 cutoff
        last_of(snap, "price").alias("last_1530"),
        _vwap(snap).alias("vwap_1530"),
        _sum(snap_v).alias("volume_1530"),
        pl.col("price").filter(snap).max().alias("high_1530"),
        pl.col("price").filter(snap).min().alias("low_1530"),
        (cont_v & pre).sum().cast(pl.Int64).alias("n_trades_1530"),
        # data quality
        (~valid).sum().cast(pl.Int64).alias("n_corrected"),
        _bit(UNKNOWN).sum().cast(pl.Int64).alias("n_unknown_cond"),
        pl.len().cast(pl.Int64).alias("n_records"),
    )

    has_ox = pl.col("_ox_v") > 0
    has_cx = pl.col("_cx_v") > 0
    has_oo = pl.col("open_official").is_not_null()
    has_oc = pl.col("close_official").is_not_null()

    def pick(a: str, b: str, fb: str, cond_a: pl.Expr, cond_b: pl.Expr) -> pl.Expr:
        return pl.when(cond_a).then(pl.col(a)).when(cond_b).then(pl.col(b)).otherwise(pl.col(fb))

    def src(cond_a: pl.Expr, cond_b: pl.Expr, fb: str, fb_ok: pl.Expr) -> pl.Expr:
        return (
            pl.when(cond_a)
            .then(pl.lit("print"))
            .when(cond_b)
            .then(pl.lit("official"))
            .when(fb_ok)
            .then(pl.lit(fb))
            .otherwise(None)
        )

    oo_v = pl.when(pl.col("_oo_v") > 0).then(pl.col("_oo_v")).otherwise(None)
    oc_v = pl.when(pl.col("_oc_v") > 0).then(pl.col("_oc_v")).otherwise(None)
    out = out.with_columns(
        pick("_ox_p", "open_official", "_fo_p", has_ox, has_oo).alias("open_auction_price"),
        pl.when(has_ox)
        .then(pl.col("_ox_v"))
        .when(has_oo)
        .then(oo_v)
        .otherwise(pl.col("_fo_v"))
        .alias("open_auction_volume"),
        pl.when(has_ox).then(pl.col("_ox_t")).otherwise(pl.col("_fo_t")).alias("_ot"),
        src(has_ox, has_oo, "first_print", pl.col("_fo_p").is_not_null()).alias(
            "open_auction_source"
        ),
        pick("_cx_p", "close_official", "_fc_p", has_cx, has_oc).alias("close_auction_price"),
        pl.when(has_cx)
        .then(pl.col("_cx_v"))
        .when(has_oc)
        .then(oc_v)
        .otherwise(pl.col("_fc_v"))
        .alias("close_auction_volume"),
        pl.when(has_cx).then(pl.col("_cx_t")).otherwise(pl.col("_fc_t")).alias("_ct"),
        src(has_cx, has_oc, "last_print", pl.col("_fc_p").is_not_null()).alias(
            "close_auction_source"
        ),
    ).with_columns(
        _ratio(pl.col("close_auction_volume"), pl.col("volume")).alias("close_auction_share"),
        _ratio(
            pl.col("_l30_usd") + pl.col("_cx_p").fill_null(0.0) * pl.col("_cx_v"),
            pl.col("_l30_v") + pl.col("_cx_v"),
        ).alias("vwap_last30_auction"),
        (pl.col("volume_last30") + pl.col("_cx_v")).alias("volume_last30_auction"),
        _ratio(pl.col("_v_cont"), pl.col("n_trades").cast(pl.Float64)).alias("mean_trade_size"),
        _ratio(pl.col("_n_odd").cast(pl.Float64), pl.col("n_trades").cast(pl.Float64)).alias(
            "odd_lot_trade_share"
        ),
        _ratio(pl.col("_v_odd"), pl.col("_v_cont")).alias("odd_lot_volume_share"),
        _ratio(pl.col("_v_block"), pl.col("_v_cont")).alias("block_volume_share"),
        _ratio(pl.col("_v_trf"), pl.col("_v_reg")).alias("trf_volume_share"),
        _ratio(pl.col("_v_trf_1530"), pl.col("_v_reg_1530")).alias("trf_volume_share_1530"),
        _oib(pl.col("retail_buy_volume"), pl.col("retail_sell_volume")).alias("retail_oib"),
        _oib(
            pl.col("retail_buy_trades").cast(pl.Float64),
            pl.col("retail_sell_trades").cast(pl.Float64),
        ).alias("retail_oib_trades"),
        _oib(pl.col("retail_buy_volume_1530"), pl.col("retail_sell_volume_1530")).alias(
            "retail_oib_1530"
        ),
        ((pl.col("retail_buy_volume") + pl.col("retail_sell_volume")) / pl.col("_v_reg")).alias(
            "retail_volume_share"
        ),
        _ts_col("_ot").alias("open_auction_time"),
        _ts_col("_ct").alias("close_auction_time"),
        pl.lit(s.day).alias("session_date"),
        pl.lit(s.early).alias("early_close"),
    )
    out = out.with_columns(pl.lit(None, pl.Date).alias("known"))
    return out.select([pl.col(n).cast(t) for n, t in FEATURE_SCHEMA.items()])


def _ts_col(c: str) -> pl.Expr:
    return (
        pl.from_epoch(pl.col(c), time_unit="ns")
        .dt.cast_time_unit("ms")
        .dt.replace_time_zone("UTC")
        .dt.convert_time_zone(str(config.NY))
    )


F32 = pl.Float32()
F64 = pl.Float64()
I64 = pl.Int64()
FEATURE_SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "ticker": pl.String(),
    "session_date": pl.Date(),
    "known": pl.Date(),
    "early_close": pl.Boolean(),
    "listing_exchange": pl.Int32(),
    "listing_source": pl.String(),
    # auctions
    "open_auction_price": F64,
    "open_auction_volume": F64,
    "open_auction_time": pl.Datetime("ms", str(config.NY)),
    "open_auction_source": pl.String(),
    "open_official": F64,
    "close_auction_price": F64,
    "close_auction_volume": F64,
    "close_auction_time": pl.Datetime("ms", str(config.NY)),
    "close_auction_source": pl.String(),
    "close_official": F64,
    "close_auction_share": F64,
    # regular session
    "volume": F64,
    "vwap": F64,
    "vwap_all": F64,
    "high": F64,
    "low": F64,
    "last_regular": F64,
    "volume_all": F64,
    "volume_pre": F64,
    "volume_post": F64,
    "vwap_last30": F64,
    "vwap_last30_all": F64,
    "volume_last30": F64,
    "vwap_last30_auction": F64,
    "volume_last30_auction": F64,
    # tick-rule order flow
    "ofi_tick": F32,
    "ofi_tick_first30": F32,
    "ofi_tick_1530": F32,
    "ofi_tick_1500_1530": F32,
    "ofi_tick_last30": F32,
    # sizes
    "n_trades": I64,
    "mean_trade_size": F32,
    "odd_lot_trade_share": F32,
    "odd_lot_volume_share": F32,
    "n_block": I64,
    "block_volume_share": F32,
    # off-exchange and retail
    "trf_volume_share": F32,
    "trf_volume_share_1530": F32,
    "retail_buy_volume": F64,
    "retail_sell_volume": F64,
    "retail_buy_trades": I64,
    "retail_sell_trades": I64,
    "retail_oib": F32,
    "retail_oib_trades": F32,
    "retail_volume_share": F32,
    "retail_buy_volume_1530": F64,
    "retail_sell_volume_1530": F64,
    "retail_buy_trades_1530": I64,
    "retail_sell_trades_1530": I64,
    "retail_oib_1530": F32,
    # snapshot at 15:30
    "last_1530": F64,
    "vwap_1530": F64,
    "volume_1530": F64,
    "high_1530": F64,
    "low_1530": F64,
    "n_trades_1530": I64,
    # data quality
    "n_corrected": I64,
    "n_unknown_cond": I64,
    "n_records": I64,
}

# columns computed only from trades public before the cutoff (15:30; 12:30 on early closes):
# usable by a decision on ``session_date`` itself. Every other column is ``known`` the next
# session.
USABLE_SAME_DAY: tuple[str, ...] = (
    "open_auction_price", "open_auction_volume", "open_auction_time", "open_auction_source",
    "open_official", "ofi_tick_first30", "ofi_tick_1530", "ofi_tick_1500_1530",
    "trf_volume_share_1530", "retail_buy_volume_1530", "retail_sell_volume_1530",
    "retail_buy_trades_1530", "retail_sell_trades_1530", "retail_oib_1530", "last_1530",
    "vwap_1530", "volume_1530", "high_1530", "low_1530", "n_trades_1530",
)  # fmt: skip


def next_sessions(days: Iterable[date], calendar: list[date]) -> dict[date, date | None]:
    """Each day -> the next session in ``calendar`` (None past its end)."""
    import bisect

    out: dict[date, date | None] = {}
    for d in days:
        i = bisect.bisect_right(calendar, d)
        out[d] = calendar[i] if i < len(calendar) else None
    return out


def early_close_day(d: date) -> bool:
    from veyra.intraday import minute as M

    return d in M.early_closes(d.year, d.year)


__all__ = [
    "FEATURE_SCHEMA",
    "TRADE_SCHEMA",
    "USABLE_SAME_DAY",
    "Session",
    "combo_flags",
    "condition_rules",
    "listing_exchanges",
    "next_sessions",
    "session_features",
]
