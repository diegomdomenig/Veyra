"""Analyst items for F144-F146: actions, price targets and rating levels, timed, with each broker's
previous target on the name. Headlines are read in memory by fixed patterns; no text is kept."""

from __future__ import annotations

import re
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _cross as X

BUY = "strong buy|buy|overweight|outperform|sector outperform|market outperform|accumulate|positive|add|top pick|conviction buy"
SELL = "strong sell|sell|underweight|underperform|sector underperform|market underperform|reduce|negative"
HOLD = ("hold|neutral|equal[- ]weight|market perform|sector perform|perform|in[- ]line|peer perform|sector weight|"
        "market weight|fair value|mixed")  # fmt: skip
_ANY = re.compile(rf"\b(?:(?P<h>{HOLD})|(?P<s>{SELL})|(?P<b>{BUY}))\b", re.I)
_TO = re.compile(rf"\bto (?:an? )?(?:(?P<h>{HOLD})|(?P<s>{SELL})|(?P<b>{BUY}))\b", re.I)


def level(title: str) -> int | None:
    """1 buy, 0 hold, -1 sell: the rating after "to", else the first one named."""
    t = re.sub(r"best buy", " ", title or "", flags=re.I)
    m = _TO.search(t) or _ANY.search(t)
    return None if m is None else (0 if m.group("h") else -1 if m.group("s") else 1)


@lru_cache(maxsize=1)
def _all() -> pl.DataFrame:
    """One row per single-ticker analyst article that was not revised over 30 minutes after it
    appeared: name, broker, action, target, level, session and minute it is known, the split factor and
    the previous close then (``ref``), and the same broker's previous target on the name (in today's shares),
    its level, and the price then."""
    return previous(told(), prices(R.FIRST_YEAR))


def told() -> pl.DataFrame:
    """The articles themselves, those revised late too (``late``)."""
    a = pl.read_parquet(
        config.DATA_DIR / "research" / "intraday" / "r2_earnings" / "analyst_articles.parquet"
    )
    n = pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet").filter(
        pl.col("published").dt.date() < X.END).select("id", "title", "published", "last_updated")  # fmt: skip
    n = n.join(a.lazy().select("id").unique(), on="id", how="semi").collect().unique("id")
    late = (pl.col("last_updated") - pl.col("published")) > pl.duration(minutes=30)
    n = n.with_columns(
        pl.Series("lev", [level(s) for s in n["title"].to_list()], pl.Int8),
        late=late.fill_null(False),
    )
    a = a.join(n.select("id", "lev", "late", ts="published"), on="id")
    a = a.filter(pl.col("ts").dt.date() < X.END)
    return RD._on_session(a.with_columns(pl.col("ts").cast(pl.Datetime("us", "UTC")))).filter(
        pl.col("session") < X.END
    )


def prices(first: int) -> pl.DataFrame:
    """The previous close in the session's shares, and the session's split, from the year ``first`` on."""
    return pl.concat([
        RD._days(y).select("security_id", pl.col("date").alias("session"), "ref", "split")
        for y in range(first, config.RESEARCH_END.year + 1) if R.days_path(y).exists()
    ]).sort("security_id", "session")  # fmt: skip


def previous(e: pl.DataFrame, px: pl.DataFrame) -> pl.DataFrame:
    """The articles ``e`` (``told``) with what the same broker had said before. ``px``: ``prices``, sorted."""
    px = px.with_columns(F=pl.col("split").fill_null(1.0).cum_prod().over("security_id")).drop(
        "split"
    )
    e = e.join(px, on=["security_id", "session"], how="inner").sort(
        "security_id", "broker", "session", "t", "id"
    )
    e = e.with_columns(pl.col("pt_new").fill_nan(None), pl.col("pt_old").fill_nan(None))
    key = ["security_id", "broker"]
    has = pl.col("pt_new").is_not_null()

    def before(c, on=has):
        v = pl.when(on).then(c)
        return v.shift(1).forward_fill().over(key)

    e = e.with_columns(
        pt0=before(pl.col("pt_new")), F0=before(pl.col("F")), ref0=before(pl.col("ref")), s0=before(pl.col("session")),
        lev0=before(pl.col("lev"), pl.col("lev").is_not_null()),
    )  # fmt: skip
    adj = pl.col("F0") / pl.col("F")
    fresh = (pl.col("session") - pl.col("s0")).dt.total_days() <= 730
    known = (pl.col("broker") != "") & fresh
    e = e.with_columns(
        pt0=pl.when(known).then(pl.col("pt0") * adj), ref0=pl.when(known).then(pl.col("ref0") * adj),
        side=pl.when(pl.col("action").is_in([1, -1])).then(pl.col("action")).otherwise(0).cast(pl.Int8),
    )  # fmt: skip
    return e.select("security_id", "session", "t", "broker", "action", "side", "pt_dir", "pt_new", "pt0", "ref0", "lev",
                    "lev0", "late", "id", "ref")  # fmt: skip


def items(D) -> pl.DataFrame:
    """The year's items with ``d`` and ``j``, by time; those revised late are left out."""
    e = _all().filter(~pl.col("late"))
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    di = pl.DataFrame({"session": D.dates, "d": np.arange(D.D)})
    return (
        e.join(pos, on="security_id")
        .join(di, on="session")
        .drop("security_id")
        .sort("d", "t", "j", "id")
    )


def past(D, years=3) -> pl.DataFrame:
    """Items on the year's names from ``years`` years before it to its end, with ``j`` and ``session``."""
    e = _all().filter(pl.col("session").dt.year().is_between(D.year - years, D.year))
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    return e.join(pos, on="security_id").sort("session", "t", "j", "id")


def after_results(D, k=2):
    """(D, N) results in this session (known before the open) or in the ``k`` before."""
    from . import _events as E

    m = E.mask(D, D.events("release"))
    return E.lately(m, k) | E.mask(D, E.releases(D))
