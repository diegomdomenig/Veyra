"""Point-in-time monthly top-N universe of US common stocks (Phase 3).

At the close of the last session of each month (the *formation date*) every common stock is
ranked by its median daily dollar volume over the trailing 60 sessions, using only bars up to
and including that close. The membership chosen then holds for every session of the
following month: a signal computed on day d may only trade names that are members on day d.

Eligibility at formation:
- security type CS (from the clean security master; ADRs, ETFs, funds, preferreds, units,
  warrants and rights are excluded), and the ticker that day has no non-common suffix
  (lower-case ``pA``/``w``, or ``.U``/``.WS``/``.P``; share classes like BRK.B are kept);
- a bar on the formation date with a close of at least $5 (raw, not split-adjusted);
- traded on at least 50 of the last 60 sessions and 240 of the last 252 (about a year of
  history, needed to estimate betas and pair relationships);
- no ``ret_suspect`` bar in the last 60 sessions (an unexplained >5x move).

Selection keeps the size fixed while limiting turnover: a member stays while it ranks within
``buffer`` (1200); the remaining seats go to the best-ranked non-members.
"""

from __future__ import annotations

import logging
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.clean import identity, prices
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

UNIVERSE_DIR = config.DATA_DIR / "universe"

SIZE = 1000
BUFFER = 1200
TYPES = ("CS",)
MIN_PRICE = 5.0
ADV_WINDOW = 60  # sessions
ADV_MIN_BARS = 50
HISTORY_WINDOW = 252  # sessions
HISTORY_MIN_BARS = 240
SUSPECT_WINDOW = 60  # sessions
# Ticker suffixes that mark something other than a common share: lower-case Massive suffixes
# (pA preferred, w when-issued, r rights) and dotted ones (.U units, .WS warrants, .P
# preferred, .R rights, .CL called). Share classes such as BRK.B or BF.A are kept.
NON_COMMON_TICKER = r"[a-z]|\.(U|UN|WS|WT|P|PR|R|RT|CL)$"


def path(size: int = SIZE) -> Path:
    return UNIVERSE_DIR / f"top{size}.parquet"


# --------------------------------------------------------------------------- formation dates


def formation_dates(cal: pl.DataFrame) -> pl.DataFrame:
    """Last session of every complete month in the data calendar ``cal`` (date, di), with the
    session range its membership covers (the whole next month, by the NYSE calendar)."""
    data_end = cal["date"].max()
    last = cal.group_by(pl.col("date").dt.strftime("%Y-%m").alias("ym")).agg(
        pl.col("date").max(), pl.col("di").max()
    )
    rows = []
    for d, di in last.sort("date").select("date", "di").iter_rows():
        if d == data_end and d != nyse_calendar.last_session_of_month(d.year, d.month):
            continue  # month still in progress
        nxt = nyse_calendar.next_session(d)
        rows.append(
            {
                "formation_date": d,
                "di": di,
                "effective_start": nxt,
                "effective_end": nyse_calendar.last_session_of_month(nxt.year, nxt.month),
            }
        )
    return pl.DataFrame(
        rows,
        schema={
            "formation_date": pl.Date,
            "di": pl.UInt32,
            "effective_start": pl.Date,
            "effective_end": pl.Date,
        },
    )


# --------------------------------------------------------------------------- candidates


def trailing_stats(bars: pl.LazyFrame) -> pl.LazyFrame:
    """Per-bar trailing statistics. ``bars`` has security_id, di, dollar_volume, ret_suspect,
    one row per traded session; windows count sessions, so missing bars shrink the counts."""
    one = pl.col("di").is_not_null().cast(pl.Int32)  # a column of 1s
    return bars.sort("security_id", "di").with_columns(
        pl.col("dollar_volume")
        .rolling_median_by("di", window_size=f"{ADV_WINDOW}i")
        .over("security_id")
        .alias("adv"),
        one.rolling_sum_by("di", window_size=f"{ADV_WINDOW}i")
        .over("security_id")
        .alias("adv_bars"),
        one.rolling_sum_by("di", window_size=f"{HISTORY_WINDOW}i")
        .over("security_id")
        .alias("history_bars"),
        pl.col("ret_suspect")
        .fill_null(False)
        .cast(pl.Int32)
        .rolling_max_by("di", window_size=f"{SUSPECT_WINDOW}i")
        .over("security_id")
        .cast(pl.Boolean)
        .alias("suspect_recent"),
    )


def exclusion_reason() -> pl.Expr:
    """First failed eligibility rule, or null for an eligible row."""
    return (
        pl.when(pl.col("ticker").str.contains(NON_COMMON_TICKER))
        .then(pl.lit("ticker_suffix"))
        .when(pl.col("close").is_null() | (pl.col("close") < MIN_PRICE))
        .then(pl.lit("price"))
        .when(pl.col("history_bars") < HISTORY_MIN_BARS)
        .then(pl.lit("history"))
        .when(pl.col("adv_bars") < ADV_MIN_BARS)
        .then(pl.lit("thin_trading"))
        .when(pl.col("suspect_recent"))
        .then(pl.lit("suspect_return"))
        .when(pl.col("adv").is_null() | (pl.col("adv") <= 0))
        .then(pl.lit("no_volume"))
    )


def candidates(
    cal: pl.DataFrame, forms: pl.DataFrame, master: pl.DataFrame, end: date | None = None
) -> pl.DataFrame:
    """Every security of an allowed type that traded on a formation date, with its stats,
    exclusion reason and rank among the eligible. ``end`` hides bars after that date."""
    ids = master.filter(pl.col("type").is_in(TYPES)).select("security_id", "cik", "name")
    lf = prices.scan()
    if end is not None:
        lf = lf.filter(pl.col("date") <= end)
    bars = (
        lf.select("date", "security_id", "ticker", "close_clean", "dollar_volume", "ret_suspect")
        .join(ids.lazy().select("security_id"), on="security_id", how="semi")
        .join(cal.lazy(), on="date")
    )
    stats = (
        trailing_stats(bars)
        .join(forms.lazy().select("di", "formation_date"), on="di")
        .rename({"close_clean": "close"})
        .collect()
    )
    return rank(stats.join(ids, on="security_id", how="left"))


def rank(stats: pl.DataFrame) -> pl.DataFrame:
    """Add ``reason`` and ``rank`` (1 = highest ADV among eligible rows of a formation date)."""
    return (
        stats.with_columns(exclusion_reason().alias("reason"))
        .with_columns(pl.col("reason").is_null().alias("eligible"))
        .sort(
            "formation_date",
            "eligible",
            "adv",
            "security_id",
            descending=[False, True, True, False],
        )
        .with_columns(
            pl.when(pl.col("eligible"))
            .then(pl.int_range(1, pl.len() + 1).over("formation_date"))
            .cast(pl.Int32)
            .alias("rank")
        )
    )


# --------------------------------------------------------------------------- selection


def select_members(ranked: pl.DataFrame, size: int = SIZE, buffer: int = BUFFER) -> pl.DataFrame:
    """Add ``member`` and ``new_member``, walking formation dates in order.

    Members of the previous month that rank within ``buffer`` keep their seat (the best
    ``size`` of them if there are more); the rest of the ``size`` seats go to the best-ranked
    eligible non-members."""
    keys = ranked.filter(pl.col("eligible")).select("formation_date", "security_id", "rank")
    prev: set[str] = set()
    out_f, out_s, out_new = [], [], []
    for (f,), grp in keys.sort("formation_date", "rank").group_by(
        "formation_date", maintain_order=True
    ):
        ids = grp["security_id"].to_list()
        ranks = grp["rank"].to_list()
        kept = [s for s, r in zip(ids, ranks, strict=True) if s in prev and r <= buffer][:size]
        kept_set = set(kept)
        fill = [s for s in ids if s not in kept_set][: size - len(kept)]
        members = kept_set | set(fill)
        out_f += [f] * len(members)
        out_s += list(members)
        out_new += [s not in prev for s in members]
        prev = members
    sel = pl.DataFrame(
        {"formation_date": out_f, "security_id": out_s, "new_member": out_new},
        schema={"formation_date": pl.Date, "security_id": pl.String, "new_member": pl.Boolean},
    )
    return ranked.join(sel, on=["formation_date", "security_id"], how="left").with_columns(
        pl.col("new_member").is_not_null().alias("member"),
        pl.col("new_member").fill_null(False),
    )


# --------------------------------------------------------------------------- build / load

OUT_COLS = [
    "formation_date",
    "effective_start",
    "effective_end",
    "security_id",
    "ticker",
    "cik",
    "name",
    "close",
    "adv",
    "adv_bars",
    "history_bars",
    "suspect_recent",
    "reason",
    "eligible",
    "rank",
    "member",
    "new_member",
]


def compute(
    size: int = SIZE, buffer: int = BUFFER, end: date | None = None, first: date | None = None
) -> pl.DataFrame:
    """The universe table, from bars up to ``end`` (default: all). It starts at ``first``
    (default: the first month with ``size`` eligible names; 2004 lacks a year of history)."""
    cal = identity.load_calendar()
    if end is not None:
        cal = cal.filter(pl.col("date") <= end)
    forms = formation_dates(cal)
    log.info("universe: ranking %d formation dates", forms.height)
    ranked = candidates(cal, forms, identity.load_master(), end)
    if first is None:
        n_elig = ranked.group_by("formation_date").agg(pl.col("eligible").sum())
        first = n_elig.filter(pl.col("eligible") >= size)["formation_date"].min()
        if first is None:
            raise ValueError(f"no formation date has {size} eligible securities")
    forms = forms.filter(pl.col("formation_date") >= first)
    ranked = ranked.filter(pl.col("formation_date") >= first)
    return (
        select_members(ranked, size, buffer)
        .join(forms.drop("di"), on="formation_date")
        .select(OUT_COLS)
        .sort("formation_date", pl.col("rank").fill_null(1 << 30), "security_id")
    )


CHECK_CUTOFFS = (date(2008, 9, 17), date(2016, 3, 15), date(2024, 11, 20))


def check_point_in_time(
    size: int = SIZE, buffer: int = BUFFER, cutoffs: tuple[date, ...] = CHECK_CUTOFFS
) -> dict:
    """Rebuild the universe from bars up to each cutoff and compare it with the stored one
    (built with the same size and buffer): every month formed before the cutoff must come
    out identical, i.e. no future data was used."""
    full = load(size)
    k = ["formation_date", "security_id", "rank", "member", "new_member", "reason"]
    out = {}
    for cut in cutoffs:
        part = compute(size, buffer, end=cut, first=full["formation_date"].min()).select(k)
        ref = full.filter(pl.col("formation_date") <= part["formation_date"].max()).select(k)
        diff = (
            part.join(ref, on=k, how="anti", nulls_equal=True).height
            + ref.join(part, on=k, how="anti", nulls_equal=True).height
        )
        out[str(cut)] = {"formations": part["formation_date"].n_unique(), "differences": diff}
    return out


def build(size: int = SIZE, buffer: int = BUFFER) -> dict:
    out = compute(size, buffer)
    write_parquet_atomic(out, path(size))
    per = (
        out.filter("member")
        .group_by("formation_date")
        .agg(pl.len().alias("n"), pl.col("new_member").sum().alias("new"))
    )
    return {
        "path": str(path(size)),
        "formation_dates": per.height,
        "first": str(per["formation_date"].min()),
        "last": str(per["formation_date"].max()),
        "securities_ever_member": out.filter("member")["security_id"].n_unique(),
        "min_members": per["n"].min(),
        "mean_monthly_new": round(per.sort("formation_date")["new"][1:].mean(), 1),
    }


def load(size: int = SIZE) -> pl.DataFrame:
    """All candidates of every formation date; filter on ``member`` for the universe."""
    return pl.read_parquet(path(size))


def members(on: date, size: int = SIZE) -> pl.DataFrame:
    """Members tradable on session ``on``: those of the latest formation date before it."""
    u = load(size).filter(pl.col("member"))
    f = u.filter(pl.col("formation_date") < on)["formation_date"].max()
    if f is None:
        return u.clear()
    out = u.filter(pl.col("formation_date") == f)
    if on > out["effective_end"][0]:
        log.warning("universe: %s is past the last formation's month (%s)", on, f)
    return out


def daily(size: int = SIZE) -> pl.DataFrame:
    """(date, security_id, formation_date) for every data session a security is a member."""
    cal = identity.load_calendar().select("date")
    u = (
        load(size)
        .filter(pl.col("member"))
        .select("formation_date", "effective_start", "effective_end", "security_id")
    )
    forms = u.select("formation_date", "effective_start", "effective_end").unique()
    days = (
        cal.sort("date")
        .join_asof(forms.sort("effective_start"), left_on="date", right_on="effective_start")
        .filter(pl.col("date") <= pl.col("effective_end"))
        .select("date", "formation_date")
    )
    return days.join(u.select("formation_date", "security_id"), on="formation_date").sort(
        "date", "security_id"
    )
