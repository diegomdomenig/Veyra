"""Security master: permanent security IDs that survive ticker changes and keep reused tickers
apart.

Raw bars are keyed by ticker, which is not a security identifier:
- a ticker can be reused (WM = Washington Mutual, later Waste Management; COIN, BL, Q, ...);
- a security can change ticker (FB -> META).

Pipeline
1. **Segments.** Cut each ticker's bar history where a different security takes over the
   symbol. A cut needs evidence at a gap in trading:
     - ownership changed between snapshots (different FIGI, or different CIK with a
       dissimilar name), cut at the largest gap in that transition window; or
     - a long gap (>= LONG_GAP trading days) where ownership on either side is unknown; or
     - a gap (>= PRICE_GAP_MIN days) across which the price jumps more than PRICE_JUMP x with
       no split recorded (e.g. old equity cancelled in bankruptcy, new equity listed).
   A change of company with no gap at all (e.g. Google -> Alphabet) is a reorganisation,
   not a cut.
2. **Links.** Join a segment that ends to one that starts 1..LINK_MAX_GAP trading days later
   under another ticker, when there is evidence: FIGI ticker-change events, the same FIGI,
   the same CIK, or a matching name. One-to-one, highest score first.
3. **Master.** One row per security with identifiers, names, tickers and an inferred type.
"""

from __future__ import annotations

import logging
import math
from datetime import date

import polars as pl

from veyra import config
from veyra.clean import names
from veyra.ingest import bulk, events, grouped_daily, tickers
from veyra.ingest.storage import read_columns, write_parquet_atomic

log = logging.getLogger(__name__)

CLEAN_DIR = config.DATA_DIR / "clean"
MASTER_PATH = CLEAN_DIR / "security_master.parquet"
TICKER_MAP_PATH = CLEAN_DIR / "ticker_map.parquet"
ADJUSTMENTS_PATH = CLEAN_DIR / "derived_adjustments.parquet"

LONG_GAP = 60  # trading days
PRICE_GAP_MIN = 5  # trading days
PRICE_JUMP = 3.0  # x
LINK_MAX_GAP = 5  # trading days
SIDELINE_BARS = 40  # segments shorter than this are side lines (when-issued, units, ...)
PRICE_CONT_TOL = 0.08  # next-day open within 8% of last close
PRICE_CONT_DV = 4.0  # dollar volume within 4x
SPINOFF_MIN, SPINOFF_MAX = 1.01, 10.0  # sane range for parent / ex-distribution price
RELIABLE_TYPE_FROM = date(2016, 1, 1)  # snapshot `type` is unreliable before this

OBS_COLS = [
    "ticker",
    "name",
    "type",
    "cik",
    "composite_figi",
    "share_class_figi",
    "primary_exchange",
]
ID_COLS = ["name", "cik", "composite_figi", "share_class_figi"]


# --------------------------------------------------------------------------- inputs


def load_calendar() -> pl.DataFrame:
    days = grouped_daily.trading_days()
    return pl.DataFrame({"date": days}).with_row_index("di")


def load_bar_keys(cal: pl.DataFrame) -> pl.DataFrame:
    """(ticker, date, di, open, close, dv) for every bar; dv = dollar volume."""
    return (
        pl.scan_parquet(grouped_daily.DIR / "*" / "*.parquet")
        .select(
            "ticker",
            "date",
            "open",
            "close",
            (pl.coalesce("vwap", "close") * pl.col("volume")).alias("dv"),
        )
        .join(cal.lazy(), on="date")
        .sort("ticker", "date")
        .collect()
    )


def _blank_to_null(df: pl.DataFrame, cols: list[str]) -> pl.DataFrame:
    return df.with_columns(
        [
            pl.when(pl.col(c).str.strip_chars() == "").then(None).otherwise(pl.col(c)).alias(c)
            for c in cols
        ]
    )


def load_observations(data_end: date) -> pl.DataFrame:
    """Every (ticker, date) -> identity record we have: month-end snapshots plus the current
    master (active names observed at the data end, inactive names at their delisting date)."""
    snaps = read_columns(sorted(tickers.SNAP_DIR.glob("*.parquet")), ["snapshot_date", *OBS_COLS])
    snaps = snaps.with_columns(
        pl.col("snapshot_date").str.to_date().alias("obs_date"), pl.lit("snapshot").alias("source")
    ).drop("snapshot_date")

    mdir = tickers.latest_master_dir()
    active = read_columns([mdir / "active.parquet"], OBS_COLS).with_columns(
        pl.lit(data_end).alias("obs_date"), pl.lit("master_active").alias("source")
    )
    inactive = (
        read_columns([mdir / "inactive.parquet"], [*OBS_COLS, "delisted_utc"])
        .with_columns(
            pl.col("delisted_utc").str.slice(0, 10).str.to_date(strict=False).alias("obs_date"),
            pl.lit("master_inactive").alias("source"),
        )
        .drop("delisted_utc")
        .filter(pl.col("obs_date").is_not_null())
    )
    obs = pl.concat([snaps, active, inactive], how="diagonal_relaxed")
    obs = _blank_to_null(obs, OBS_COLS)
    # One record per (ticker, date); snapshots win over master records.
    order = pl.col("source").replace_strict(
        {"snapshot": 0, "master_active": 1, "master_inactive": 2}, return_dtype=pl.Int8
    )
    return (
        obs.with_columns(order.alias("_o"))
        .sort("ticker", "obs_date", "_o")
        .unique(["ticker", "obs_date"], keep="first", maintain_order=True)
        .drop("_o")
    )


def load_split_days() -> pl.DataFrame:
    s = pl.read_parquet(bulk.path_for("splits"), columns=["ticker", "execution_date"])
    return (
        s.with_columns(pl.col("execution_date").str.to_date(strict=False).alias("date"))
        .select("ticker", "date")
        .drop_nulls()
        .unique()
    )


# --------------------------------------------------------------------------- identity compare


def _compare(df: pl.DataFrame, a: str, b: str) -> pl.DataFrame:
    """Add `verdict` in {same, different, unknown} comparing identity columns suffixed a/b."""
    sim_cache: dict[tuple[str | None, str | None], bool | None] = {}
    pairs = df.select(f"name{a}", f"name{b}").unique().rows()
    for na, nb in pairs:
        sim_cache[(na, nb)] = names.names_similar(na, nb)
    sim = pl.Series(
        "name_sim",
        [sim_cache[(na, nb)] for na, nb in df.select(f"name{a}", f"name{b}").rows()],
        dtype=pl.Boolean,
    )
    df = df.with_columns(sim)

    def both(c: str) -> pl.Expr:
        return pl.col(f"{c}{a}").is_not_null() & pl.col(f"{c}{b}").is_not_null()

    def eq(c: str) -> pl.Expr:
        return both(c) & (pl.col(f"{c}{a}") == pl.col(f"{c}{b}"))

    def ne(c: str) -> pl.Expr:
        return both(c) & (pl.col(f"{c}{a}") != pl.col(f"{c}{b}"))

    missing = pl.col(f"obs_date{a}").is_null() | pl.col(f"obs_date{b}").is_null()
    verdict = (
        pl.when(missing)
        .then(pl.lit("unknown"))
        .when(eq("composite_figi"))
        .then(pl.lit("same"))
        .when(ne("composite_figi") & eq("cik") & pl.col("name_sim").fill_null(False))
        .then(pl.lit("same"))
        .when(ne("composite_figi"))
        .then(pl.lit("different"))
        .when(eq("cik"))
        .then(pl.lit("same"))
        .when(ne("cik"))
        .then(
            pl.when(pl.col("name_sim").fill_null(False))
            .then(pl.lit("same"))
            .otherwise(pl.lit("different"))
        )
        .when(pl.col("name_sim") == True)  # noqa: E712
        .then(pl.lit("same"))
        .when(pl.col("name_sim") == False)  # noqa: E712
        .then(pl.lit("different"))
        .otherwise(pl.lit("unknown"))
    )
    return df.with_columns(verdict.alias("verdict"))


# --------------------------------------------------------------------------- step 1: segments


def find_breaks(bars: pl.DataFrame, obs: pl.DataFrame, split_days: pl.DataFrame) -> pl.DataFrame:
    """Return (ticker, date, break_reason): the first bar of each new segment."""
    gaps = (
        bars.with_columns(
            pl.col("date").shift(1).over("ticker").alias("prev_date"),
            pl.col("di").shift(1).over("ticker").alias("prev_di"),
            pl.col("close").shift(1).over("ticker").alias("prev_close"),
        )
        .filter(pl.col("prev_di").is_not_null() & (pl.col("di") - pl.col("prev_di") > 1))
        .with_columns((pl.col("di") - pl.col("prev_di")).cast(pl.Int64).alias("gap"))
        .select("ticker", "prev_date", "date", "gap", "prev_close", "close")
    )
    log.info("identity: %d gaps in ticker histories", gaps.height)

    o = obs.select("ticker", "obs_date", *ID_COLS)
    before = gaps.sort("prev_date").join_asof(
        o.rename({c: f"{c}_b" for c in [*ID_COLS, "obs_date"]}).sort("obs_date_b"),
        left_on="prev_date",
        right_on="obs_date_b",
        by="ticker",
        strategy="backward",
        check_sortedness=False,
    )
    both = before.sort("date").join_asof(
        o.rename({c: f"{c}_a" for c in [*ID_COLS, "obs_date"]}).sort("obs_date_a"),
        left_on="date",
        right_on="obs_date_a",
        by="ticker",
        strategy="forward",
        check_sortedness=False,
    )
    both = _compare(both, "_b", "_a")

    # (a) Ownership changed: cut once per transition, at its largest gap.
    owner = (
        both.filter(pl.col("verdict") == "different")
        .sort("gap", descending=True)
        .unique(["ticker", "obs_date_b", "obs_date_a"], keep="first")
        .select("ticker", "date", pl.lit("owner_change").alias("break_reason"))
    )
    # (b) Long gap, ownership unknown.
    long_gap = both.filter((pl.col("verdict") == "unknown") & (pl.col("gap") >= LONG_GAP)).select(
        "ticker", "date", pl.lit("long_gap").alias("break_reason")
    )
    # (c) Price discontinuity across a gap with no split recorded inside the gap.
    jump = both.filter(
        (pl.col("verdict") != "different")
        & (pl.col("gap") >= PRICE_GAP_MIN)
        & ((pl.col("close") / pl.col("prev_close")).log().abs() > math.log(PRICE_JUMP))
    ).select("ticker", "prev_date", "date")
    if jump.height:
        has_split = (
            jump.join(split_days.rename({"date": "split_date"}), on="ticker", how="inner")
            .filter(
                (pl.col("split_date") > pl.col("prev_date"))
                & (pl.col("split_date") <= pl.col("date"))
            )
            .select("ticker", "date")
            .unique()
        )
        jump = jump.join(has_split, on=["ticker", "date"], how="anti")
    jump = jump.select("ticker", "date", pl.lit("price_jump").alias("break_reason"))

    breaks = (
        pl.concat([owner, long_gap, jump])
        .group_by("ticker", "date")
        .agg(pl.col("break_reason").sort().str.join("+"))
    )
    stats = breaks.group_by("break_reason").len().sort("len", descending=True)
    log.info("identity: breaks by reason\n%s", stats)
    return breaks


def build_segments(bars: pl.DataFrame, breaks: pl.DataFrame) -> pl.DataFrame:
    seg = (
        bars.join(breaks, on=["ticker", "date"], how="left")
        .sort("ticker", "date")  # joins do not guarantee row order
        .with_columns(
            pl.col("break_reason")
            .is_not_null()
            .cast(pl.Int32)
            .cum_sum()
            .over("ticker")
            .alias("seg_no")
        )
        .group_by("ticker", "seg_no")
        .agg(
            pl.col("date").min().alias("start_date"),
            pl.col("date").max().alias("end_date"),
            pl.col("di").min().alias("start_di"),
            pl.col("di").max().alias("end_di"),
            pl.len().alias("n_bars"),
            pl.col("break_reason").first().alias("break_reason"),
            # Bars are sorted by date within ticker, so first/last/head/tail are by date.
            pl.col("open").first().alias("first_open"),
            pl.col("close").last().alias("last_close"),
            pl.col("dv").head(5).median().alias("head_dv"),
            pl.col("dv").tail(20).median().alias("tail_dv"),
        )
        .sort("ticker", "seg_no")
        .with_row_index("seg_id")
    )
    log.info("identity: %d segments from %d tickers", seg.height, seg["ticker"].n_unique())
    return seg


def segment_identity(seg: pl.DataFrame, obs: pl.DataFrame) -> pl.DataFrame:
    """Attach identity fields to each segment from the observations that fall inside it."""
    j = seg.select("seg_id", "ticker", "start_date", "end_date").join(obs, on="ticker", how="inner")
    inside_snap = (pl.col("source") == "snapshot") & pl.col("obs_date").is_between(
        pl.col("start_date"), pl.col("end_date")
    )
    near_master = (pl.col("source") != "snapshot") & (
        (pl.col("obs_date") - pl.col("end_date")).dt.total_days().abs() <= 10
    )
    j = j.filter(inside_snap | near_master).sort("seg_id", "obs_date")
    reliable = pl.col("type").filter(
        pl.col("type").is_not_null() & (pl.col("obs_date") >= RELIABLE_TYPE_FROM)
    )
    agg = j.group_by("seg_id").agg(
        *[
            pl.col(c).drop_nulls().last().alias(c)
            for c in ["name", "cik", "composite_figi", "share_class_figi", "primary_exchange"]
        ],
        reliable.last().alias("type_reliable"),
        pl.col("type").drop_nulls().last().alias("type_any"),
        pl.len().alias("n_obs"),
    )
    return seg.join(agg, on="seg_id", how="left")


# --------------------------------------------------------------------------- step 2: links


def event_changes() -> pl.DataFrame:
    """(old_ticker, new_ticker, change_date, figi) from FIGI ticker-change histories."""
    if not events.PATH.exists():
        return pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        )
    ev = (
        pl.read_parquet(events.PATH)
        .filter(pl.col("event_type") == "ticker_change")
        .with_columns(pl.col("event_date").str.to_date(strict=False))
        .sort("composite_figi", "event_date")
    )
    return (
        ev.with_columns(pl.col("ticker").shift(1).over("composite_figi").alias("old_ticker"))
        .filter(pl.col("old_ticker").is_not_null() & (pl.col("old_ticker") != pl.col("ticker")))
        .select(
            "old_ticker",
            pl.col("ticker").alias("new_ticker"),
            pl.col("event_date").alias("change_date"),
            "composite_figi",
        )
    )


def find_links(seg: pl.DataFrame, max_di: int, exd_pairs: pl.DataFrame) -> pl.DataFrame:
    """Link segments into chains. ``exd_pairs`` (exd_seg_id, parent_seg_id) are ex-distribution
    lines and their parents: the parent continues wherever the ex-distribution line continues
    (KFT -> MDLZ, via MDLZV), and the ex-distribution line itself gets no successor."""
    ends = seg.filter(pl.col("end_di") < max_di)
    starts = seg.filter(pl.col("start_di") > 0)
    cols = [
        "seg_id",
        "ticker",
        "start_date",
        "end_date",
        "start_di",
        "end_di",
        "n_bars",
        "first_open",
        "last_close",
        "head_dv",
        "tail_dv",
        *ID_COLS,
    ]
    a = ends.select(cols).rename({c: f"{c}_a" for c in cols})
    b = starts.select(cols).rename({c: f"{c}_b" for c in cols})
    cand = pl.concat(
        [
            a.with_columns((pl.col("end_di_a") + k).alias("join_di"))
            .join(b, left_on="join_di", right_on="start_di_b")
            .with_columns(pl.lit(k).alias("gap"))
            for k in range(1, LINK_MAX_GAP + 1)
        ]
    ).filter(pl.col("ticker_a") != pl.col("ticker_b"))

    ev = event_changes()
    cand = cand.join(
        ev.select("old_ticker", "new_ticker", "change_date"),
        left_on=["ticker_a", "ticker_b"],
        right_on=["old_ticker", "new_ticker"],
        how="left",
    ).with_columns(
        (
            pl.col("change_date").is_not_null()
            & ((pl.col("change_date") - pl.col("start_date_b")).dt.total_days().abs() <= 7)
        ).alias("ev_match")
    )
    cand = cand.group_by([c for c in cand.columns if c not in ("change_date", "ev_match")]).agg(
        pl.col("ev_match").any()
    )
    cand = _compare(
        cand.with_columns(
            pl.col("start_date_a").alias("obs_date_a"), pl.col("start_date_b").alias("obs_date_b")
        ),
        "_a",
        "_b",
    )

    def eq(c: str) -> pl.Expr:
        return (pl.col(f"{c}_a") == pl.col(f"{c}_b")).fill_null(False)

    def ne(c: str) -> pl.Expr:
        return (pl.col(f"{c}_a") != pl.col(f"{c}_b")).fill_null(False)

    # Price continuity: the new line opens near the old line's last close with similar dollar
    # volume, on the very next trading day. Only trusted when the pair is unambiguous.
    price_ok = (
        (pl.col("gap") == 1)
        & (
            (pl.col("first_open_b") / pl.col("last_close_a")).log().abs()
            < math.log(1 + PRICE_CONT_TOL)
        )
        & ((pl.col("head_dv_b") / pl.col("tail_dv_a")).log().abs() < math.log(PRICE_CONT_DV))
        & (pl.col("n_bars_a") >= SIDELINE_BARS)
        & (pl.col("n_bars_b") >= 5)
    ).fill_null(False)
    cand = cand.with_columns(price_ok.alias("price_ok")).with_columns(
        (
            pl.col("price_ok")
            & (pl.col("price_ok").sum().over("seg_id_a") == 1)
            & (pl.col("price_ok").sum().over("seg_id_b") == 1)
        ).alias("price_cont")
    )
    conflict = ne("composite_figi") | (ne("cik") & ~pl.col("name_sim").fill_null(False))
    evidence = (
        pl.col("ev_match").cast(pl.Int32) * 8
        + eq("composite_figi").cast(pl.Int32) * 8
        + eq("cik").cast(pl.Int32) * 6
        + pl.col("name_sim").fill_null(False).cast(pl.Int32) * 2
        + pl.col("price_cont").cast(pl.Int32) * 3
        - pl.col("gap") * 0.5
    )
    # A short side line (when-issued, ex-distribution, units) loses to a real history.
    score = evidence - (pl.col("n_bars_a") < SIDELINE_BARS).cast(pl.Int32) * 12
    reason = (
        pl.when(pl.col("ev_match"))
        .then(pl.lit("figi_event"))
        .when(eq("composite_figi"))
        .then(pl.lit("same_figi"))
        .when(eq("cik"))
        .then(pl.lit("same_cik"))
        .when(pl.col("name_sim").fill_null(False))
        .then(pl.lit("name_match"))
        .otherwise(pl.lit("price_continuity"))
    )
    cand = cand.with_columns(
        evidence.alias("evidence"),
        score.alias("score"),
        reason.alias("link_reason"),
        conflict.alias("conflict"),
    )

    # Ex-distribution lines: the parent inherits the line's best successor; the line gets none.
    forced = (
        cand.filter((pl.col("evidence") >= 1.5) & ~pl.col("conflict"))
        .join(exd_pairs, left_on="seg_id_a", right_on="exd_seg_id")
        .sort(["evidence", "seg_id_b"], descending=[True, False])
        .unique("seg_id_a", keep="first", maintain_order=True)
        .join(
            seg.select(pl.col("seg_id").alias("parent_seg_id"), pl.col("end_di").alias("p_end_di")),
            on="parent_seg_id",
        )
        # Only when the parent itself stops trading right before the successor starts.
        # (join_di is segment b's start_di; the join consumed start_di_b.)
        .filter((pl.col("join_di") - pl.col("p_end_di")).is_between(1, LINK_MAX_GAP))
        .select(
            pl.col("parent_seg_id").alias("seg_id_a"),
            "seg_id_b",
            pl.lit(1000.0).alias("score"),
            pl.lit(float("inf")).alias("tail_dv_a"),
            pl.lit("ex_distribution").alias("link_reason"),
        )
    )
    cand = cand.filter(
        (pl.col("score") >= 1.5)
        # A hard identity conflict needs an event or unambiguous price continuity.
        & (pl.col("ev_match") | pl.col("price_cont") | ~pl.col("conflict"))
        & ~pl.col("seg_id_a").is_in(exd_pairs["exd_seg_id"].implode())
    ).select(
        "seg_id_a",
        "seg_id_b",
        pl.col("score").cast(pl.Float64),
        pl.col("tail_dv_a").cast(pl.Float64).fill_null(0.0),
        "link_reason",
    )
    # A total order, so equal scores resolve the same way on every run: the busier
    # predecessor wins (a stock over its own warrant or unit line), then segment order.
    cand = pl.concat([forced.cast(cand.schema), cand]).sort(
        ["score", "tail_dv_a", "seg_id_a", "seg_id_b"], descending=[True, True, False, False]
    )

    used_a: set[int] = set()
    used_b: set[int] = set()
    picked = []
    for sa, sb, why in cand.select("seg_id_a", "seg_id_b", "link_reason").iter_rows():
        if sa in used_a or sb in used_b:
            continue
        used_a.add(sa)
        used_b.add(sb)
        picked.append((sa, sb, why))
    links = pl.DataFrame(
        picked,
        schema={"prev_seg": pl.UInt32, "seg_id": pl.UInt32, "link_reason": pl.String},
        orient="row",
    )
    log.info(
        "identity: %d links\n%s",
        links.height,
        links.group_by("link_reason").len().sort("len", descending=True),
    )
    return links


# --------------------------------------------------------------------------- step 3: master


def assign_securities(seg: pl.DataFrame, links: pl.DataFrame) -> pl.DataFrame:
    nxt = dict(zip(links["prev_seg"].to_list(), links["seg_id"].to_list(), strict=True))
    has_prev = set(links["seg_id"].to_list())
    info = {r[0]: (r[1], r[2]) for r in seg.select("seg_id", "ticker", "start_date").iter_rows()}
    sec_of: dict[int, str] = {}
    order_of: dict[int, int] = {}
    for head in info:
        if head in has_prev:
            continue
        t, d = info[head]
        sid = f"{t}@{d.isoformat()}"
        cur, k = head, 0
        while cur is not None:
            sec_of[cur] = sid
            order_of[cur] = k
            cur, k = nxt.get(cur), k + 1
    assert len(sec_of) == seg.height, "every segment must belong to exactly one security"
    m = pl.DataFrame(
        {
            "seg_id": list(sec_of),
            "security_id": list(sec_of.values()),
            "seg_order": [order_of[s] for s in sec_of],
        },
        schema={"seg_id": pl.UInt32, "security_id": pl.String, "seg_order": pl.Int32},
    )
    return seg.join(m, on="seg_id").join(
        links.select("seg_id", "link_reason"), on="seg_id", how="left"
    )


EX_DISTRIBUTION = r"(?i)EX[- ]?DISTRIB"


def exdist_parents(bars: pl.DataFrame, seg: pl.DataFrame) -> pl.DataFrame:
    """Pair each ex-distribution line with its regular-way parent.

    Before a spinoff, the parent can trade both regular-way (with the right to the spun-off
    shares) and "ex-distribution" (without it) under a separate symbol, e.g. KFT and MDLZV in
    2012. On their last common day e, parent_close / ex_distribution_close is the value of the
    distribution per parent share, expressed as a price factor.

    Returns (exd_seg_id, parent_seg_id, e, factor, exd_ticker, p_ticker).
    """
    schema = {
        "exd_seg_id": pl.UInt32,
        "parent_seg_id": pl.UInt32,
        "e": pl.Date,
        "factor": pl.Float64,
        "exd_ticker": pl.String,
        "p_ticker": pl.String,
    }
    is_exd = (pl.col("n_bars") < SIDELINE_BARS) & (
        pl.col("name").str.contains(EX_DISTRIBUTION).fill_null(False)
        # Unnamed lines: NYSE marks ex-distribution trading with a trailing V (MIDDV, HONIV).
        | (pl.col("name").is_null() & pl.col("ticker").str.contains(r"^[A-Z]{3,5}V$"))
    )
    exd = seg.filter(is_exd).select(
        pl.col("seg_id").alias("exd_seg_id"),
        pl.col("ticker").alias("exd_ticker"),
        pl.col("end_date").alias("e"),
        pl.col("last_close").alias("exd_close"),
        pl.col("cik").alias("exd_cik"),
        pl.col("name").alias("exd_name"),
    )
    if exd.is_empty():
        return pl.DataFrame(schema=schema)
    parents = seg.filter(pl.col("n_bars") >= SIDELINE_BARS).select(
        pl.col("seg_id").alias("parent_seg_id"),
        pl.col("ticker").alias("p_ticker"),
        "start_date",
        "end_date",
        pl.col("cik").alias("p_cik"),
        pl.col("name").alias("p_name"),
    )
    cand = exd.join(parents, how="cross").filter(
        (pl.col("start_date") <= pl.col("e"))
        & (pl.col("end_date") >= pl.col("e"))
        & (pl.col("p_ticker") != pl.col("exd_ticker"))
    )
    tok = {
        n: names.name_tokens(n) for n in set(cand["exd_name"].to_list() + cand["p_name"].to_list())
    }

    def jacc(a: str | None, b: str | None) -> float:
        ta, tb = tok.get(a, frozenset()), tok.get(b, frozenset())
        return len(ta & tb) / len(ta | tb) if ta and tb else 0.0

    cand = cand.with_columns(
        pl.Series(
            "name_score",
            [jacc(a, b) for a, b in cand.select("exd_name", "p_name").rows()],
            dtype=pl.Float64,
        ),
        (pl.col("exd_cik") == pl.col("p_cik")).fill_null(False).alias("cik_eq"),
        pl.col("exd_ticker").str.starts_with(pl.col("p_ticker")).alias("prefix"),
    ).filter(pl.col("cik_eq") | (pl.col("name_score") >= 0.5) | pl.col("prefix"))
    pclose = bars.select(
        pl.col("ticker").alias("p_ticker"),
        pl.col("date").alias("e"),
        pl.col("close").alias("p_close"),
    )
    cand = (
        cand.join(pclose, on=["p_ticker", "e"], how="inner")
        .with_columns((pl.col("p_close") / pl.col("exd_close")).alias("factor"))
        .filter(pl.col("factor").is_between(SPINOFF_MIN, SPINOFF_MAX))
    )
    best = cand.sort(
        ["cik_eq", "prefix", "name_score", "factor", "parent_seg_id"],
        descending=[True, True, True, False, False],
    ).unique("exd_seg_id", keep="first", maintain_order=True)
    log.info("identity: %d ex-distribution lines, %d paired with a parent", exd.height, best.height)
    return best.select(list(schema)).cast(schema)


def spinoff_adjustments(
    bars: pl.DataFrame, segs: pl.DataFrame, exd_pairs: pl.DataFrame, split_days: pl.DataFrame
) -> pl.DataFrame:
    """Turn ex-distribution pairs into price factors on the parent security's first bar after
    e, unless Massive already records a split/spinoff there."""
    schema = {
        "security_id": pl.String,
        "date": pl.Date,
        "factor": pl.Float64,
        "source": pl.String,
        "detail": pl.String,
    }
    if exd_pairs.is_empty():
        return pl.DataFrame(schema=schema)
    best = exd_pairs.join(
        segs.select(pl.col("seg_id").alias("parent_seg_id"), "security_id"), on="parent_seg_id"
    )
    sec_bars = (
        segs.filter(pl.col("security_id").is_in(best["security_id"].implode()))
        .select("security_id", "ticker", "start_date", "end_date")
        .join(bars.select("ticker", "date"), on="ticker")
        .filter(pl.col("date").is_between(pl.col("start_date"), pl.col("end_date")))
        .select("security_id", "ticker", "date")
    )
    eff = (
        best.select("security_id", "e", "factor", "exd_ticker", "p_ticker")
        .join(sec_bars, on="security_id")
        .filter(pl.col("date") > pl.col("e"))
        .sort("date", "exd_ticker")  # two ex-distribution lines on one day: first by ticker
        .group_by("security_id", "e", maintain_order=True)
        .first()
    )
    # Skip when Massive already has a split/spinoff record near the effective bar.
    near_split = (
        eff.join(split_days.rename({"date": "split_date"}), on="ticker")
        .filter((pl.col("split_date") - pl.col("date")).dt.total_days().abs() <= 3)
        .select("security_id", "date")
        .unique()
    )
    eff = eff.join(near_split, on=["security_id", "date"], how="anti")
    out = eff.select(
        "security_id",
        "date",
        "factor",
        pl.lit("ex_distribution").alias("source"),
        pl.format("{} / {} on {}", "p_ticker", "exd_ticker", "e").alias("detail"),
    )
    log.info("identity: %d spinoff factors from ex-distribution lines", out.height)
    return out.cast(schema)


def _infer_type(row: dict) -> tuple[str, str]:
    t_rel, t_any, name, ticker = row["type_reliable"], row["type_any"], row["name"], row["ticker"]
    if names.is_test_ticker(ticker):
        return "TEST", "ticker_pattern"
    from_name = names.type_from_name(name)
    if t_rel:
        # A few delisted ADRs carry a CS label in the 2016 snapshots; an explicit
        # "ADR"/"ADS" in the name wins.
        if t_rel == "CS" and from_name == "ADRC":
            return "ADRC", "name_pattern_over_cs"
        return t_rel, "snapshot_2016+"
    if t_any and t_any != "INDEX":
        # Old CS labels are fine, but old records label many funds/ADRs poorly.
        if t_any == "CS" and from_name in ("ETF", "ETN", "ADRC"):
            return from_name, "name_pattern"
        return t_any, "snapshot_pre2016"
    if t_any == "INDEX":
        return "ETF", "snapshot_index_label"
    if from_name:
        return from_name, "name_pattern"
    if name:
        return "CS", "default_named"
    return "UNKNOWN", "none"


def build_master(segs: pl.DataFrame, data_end: date) -> pl.DataFrame:
    s = segs.sort("security_id", "seg_order")
    master = s.group_by("security_id", maintain_order=True).agg(
        pl.col("ticker").last().alias("ticker"),
        pl.col("ticker").alias("tickers"),
        pl.col("start_date").min().alias("first_date"),
        pl.col("end_date").max().alias("last_date"),
        pl.col("n_bars").sum().alias("n_bars"),
        *[
            pl.col(c).drop_nulls().last().alias(c)
            for c in [
                "name",
                "cik",
                "composite_figi",
                "share_class_figi",
                "primary_exchange",
                "type_reliable",
                "type_any",
            ]
        ],
    )
    inferred = [
        _infer_type(r)
        for r in master.select("type_reliable", "type_any", "name", "ticker").iter_rows(named=True)
    ]
    master = master.with_columns(
        pl.Series("type", [t for t, _ in inferred]),
        pl.Series("type_source", [s for _, s in inferred]),
        (pl.col("last_date") == data_end).alias("active"),
        pl.col("tickers")
        .list.eval(pl.element().str.contains(r"[a-z]"))
        .list.any()
        .alias("class_suffix"),
    ).drop("type_reliable", "type_any")
    return master


def build() -> dict[str, int]:
    cal = load_calendar()
    data_end = cal["date"].max()
    max_di = cal.height - 1
    log.info("identity: loading bars")
    bars = load_bar_keys(cal)
    obs = load_observations(data_end)
    splits = load_split_days()

    breaks = find_breaks(bars, obs, splits)
    seg = build_segments(bars, breaks)
    seg = segment_identity(seg, obs)
    exd_pairs = exdist_parents(bars, seg)
    links = find_links(seg, max_di, exd_pairs)
    segs = assign_securities(seg, links)
    adjustments = spinoff_adjustments(bars, segs, exd_pairs, splits)
    del bars
    master = build_master(segs, data_end)

    tmap = segs.select(
        "security_id",
        "ticker",
        "start_date",
        "end_date",
        "n_bars",
        "seg_order",
        "break_reason",
        "link_reason",
        "name",
        "cik",
        "composite_figi",
        "type_reliable",
        "type_any",
        "n_obs",
    ).sort("security_id", "seg_order")
    write_parquet_atomic(tmap, TICKER_MAP_PATH)
    write_parquet_atomic(master, MASTER_PATH)
    write_parquet_atomic(adjustments, ADJUSTMENTS_PATH)
    return {
        "segments": tmap.height,
        "securities": master.height,
        "links": links.height,
        "breaks": breaks.height,
        "spinoff_factors": adjustments.height,
    }


def load_ticker_map() -> pl.DataFrame:
    return pl.read_parquet(TICKER_MAP_PATH)


def load_master() -> pl.DataFrame:
    return pl.read_parquet(MASTER_PATH)
