"""Typed, timed company events for round-3 rules (``r3/events.parquet``, read by ``Data.events``).

One row per event and security: ``security_id``, ``kind``, ``session`` and ``t`` (minutes after
09:30 of the first session that can use it, see ``r3_data.build_news``; one minute after the source's
time), ``side`` (+1 / -1 / 0), ``value``, ``flag``, ``tag``, ``ref``. No text is kept. Kinds:

- ``story``: a Benzinga article on at most two tickers, outside the analyst and list channels, and
  not revised more than 30 minutes after publication (nor are the ``list`` ones).
  ``flag``: the first on the name in 24 hours. ``tag``: ``guidance``, ``offerings``, ``earnings``,
  ``m&a``, ``fda`` or ``other``; ``value``: tickers.
- ``list``: the name appears in a movers or pre-market list article (``value``: tickers in it).
- ``release``: quarterly results, at the time ``news.earnings_releases`` settles on. ``side``: sign
  of the EPS surprise and ``value`` its percentage, from Benzinga's estimate, of which only the
  latest version is stored; ``tag``: where the time comes from.
- ``8-K``: original 8-K filings. ``tag``: item numbers, ``flag``: item 2.02 among them.
- ``rating``: upgrades (+1) and downgrades (-1), one per broker and session; ``tag``: broker.
- ``insider``: Form 4 open-market purchases by officers and directors, no 10b5-1 plan. ``value``:
  dollars; ``tag``: ``cxo`` / ``officer`` / ``director``; ``flag``: another insider of the company
  bought in the 14 days before; ``day``: the trade date.
- ``13D``: original Schedule 13D without a deal. ``flag``: the filer's third or later.
- ``offering``: 424B prospectuses that are not a bank's note programme. ``tag``: form.
"""

from __future__ import annotations

import logging
from datetime import date

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

EVENTS = R.ROOT / "events.parquet"
ANALYST = ("analyst ratings", "price target", "upgrades", "downgrades", "initiation",
           "reiteration", "analyst color")  # fmt: skip
LISTS = ("movers", "pre-market outlook", "after-hours center", "intraday update", "markets",
         "movers & shakers")  # fmt: skip
COLS = {"security_id": pl.String, "kind": pl.String, "ts": pl.Datetime("us", "UTC"),
        "side": pl.Int8, "value": pl.Float64, "flag": pl.Boolean, "tag": pl.String,
        "ref": pl.String, "day": pl.Date}  # fmt: skip


def _cols(x: pl.DataFrame, kind: str, **new) -> pl.DataFrame:
    new = {"kind": pl.lit(kind), **new}
    x = x.with_columns(**new)
    fill = {"side": 0, "value": None, "flag": False, "tag": "", "ref": "", "day": None}
    x = x.with_columns(*[pl.lit(v).alias(k) for k, v in fill.items() if k not in x.columns])
    return x.select([pl.col(c).cast(t) for c, t in COLS.items()])


def _has(names) -> pl.Expr:
    return pl.col("channels").list.eval(pl.element().is_in(list(names))).list.any().fill_null(False)


def _articles(lo: date, hi: date) -> list[pl.DataFrame]:
    bz = config.DATA_DIR / "clean" / "benzinga"
    win = pl.col("published").dt.date().is_between(lo, hi)
    tag = pl.lit("other")
    for c in ("fda", "m&a", "earnings", "offerings", "guidance"):
        tag = pl.when(_has([c])).then(pl.lit(c)).otherwise(tag)
    ch = (
        pl.scan_parquet(bz / "news.parquet").filter(win)
        .select("id", ana=_has(ANALYST), lst=_has(LISTS), pre=_has(LISTS[:2]), tag=tag,
                late=(pl.col("last_updated") - pl.col("published")) > pl.duration(minutes=30))
        .collect()
    )  # fmt: skip
    nt = (
        pl.scan_parquet(bz / "news_tickers.parquet")
        .filter(win & pl.col("security_id").is_not_null())
        .select("id", "security_id", pl.col("published").alias("ts"), "n_tickers").collect()
        .unique(["id", "security_id"]).join(ch, on="id")
        .with_columns(ref=pl.col("id").cast(pl.String), value=pl.col("n_tickers"))
    )  # fmt: skip
    s = nt.filter(~pl.col("ana") & ~pl.col("lst") & (pl.col("n_tickers") <= 2))
    s = s.sort("security_id", "ts", "id")
    gap = pl.col("ts") - pl.col("ts").shift(1).over("security_id")
    s = s.with_columns(flag=(gap > pl.duration(hours=24)).fill_null(True))
    # an article revised later may have been changed because of what happened since: it counts as
    # an earlier story, but does not trigger
    ok = ~pl.col("late").fill_null(False)
    return [_cols(s.filter(ok), "story"), _cols(nt.filter(pl.col("pre") & ok), "list")]


def _ratings(lo: date, hi: date) -> pl.DataFrame:
    from veyra.research.intraday.alphas import r2_earnings as RE

    bz = config.DATA_DIR / "clean" / "benzinga"
    win = pl.col("published").dt.date().is_between(lo, hi)
    x = (
        pl.scan_parquet(bz / "news_tickers.parquet")
        .filter(win & pl.col("security_id").is_not_null() & (pl.col("n_tickers") == 1))
        .select("id", "security_id", pl.col("published").alias("ts"))
        .join(pl.scan_parquet(bz / "news.parquet").filter(win & _has(ANALYST[:6]))
              .select("id", "title"), on="id")
        .collect()
    )  # fmt: skip
    p = [RE.parse_rating(s or "") for s in x["title"].to_list()]
    x = x.drop("title").with_columns(
        pl.Series("side", [q["action"] for q in p], pl.Int8),
        pl.Series("tag", [q["broker"] or "" for q in p]),
        ref=pl.col("id").cast(pl.String),
    )
    return _cols(x.filter(pl.col("side").is_in([1, -1])), "rating")


def _releases(lo: date, hi: date) -> pl.DataFrame:
    from veyra.research.intraday.alphas import news as N

    e = N.earnings_releases(lo, hi)
    ts = pl.col("rel_ny").dt.replace_time_zone("America/New_York", ambiguous="earliest",
                                               non_existent="null")  # fmt: skip
    return _cols(
        e, "release", ts=ts.dt.convert_time_zone("UTC").cast(pl.Datetime("us", "UTC")),
        side=pl.col("eps_surprise_percent").sign().fill_nan(0).fill_null(0),
        value=pl.col("eps_surprise_percent"), tag=pl.col("time_src"),
        ref=pl.col("benzinga_id").cast(pl.String),
    ).drop_nulls("ts")  # fmt: skip


def _eightk(lo: date, hi: date) -> pl.DataFrame:
    d = config.DATA_DIR / "clean" / "sec"
    c = pl.read_parquet(d / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    day = pl.col("accepted").dt.date()
    x = (
        pl.scan_parquet(d / "filings.parquet")
        .filter((pl.col("form") == "8-K") & pl.col("accepted").is_not_null() & day.is_between(lo, hi))
        .select("cik", "accn", "accepted", "items").collect().join(c, on="cik")
        .filter(day.is_between(pl.col("first") - pl.duration(days=400),
                               pl.col("last") + pl.duration(days=100)))
        .unique(["security_id", "accn"])
    )  # fmt: skip
    items = pl.col("items").fill_null("")
    return _cols(x, "8-K", ts=pl.col("accepted"), tag=items, ref=pl.col("accn"),
                 flag=items.str.contains("2.02", literal=True))  # fmt: skip


def _insiders() -> pl.DataFrame:
    from veyra.research.intraday.alphas import r2_edgar as ED

    x = ED.insider_buys(min_value=50_000, min_cxo=50_000)
    x = x.with_columns(flag=ED.second_insider(x, days=14))
    role = (
        pl.when("cxo").then(pl.lit("cxo")).when("is_officer").then(pl.lit("officer"))
        .otherwise(pl.lit("director"))
    )  # fmt: skip
    return _cols(x, "insider", side=pl.lit(1), tag=role, ref=pl.col("accn"),
                 day=pl.col("trans_date"))  # fmt: skip


def _filings() -> list[pl.DataFrame]:
    from veyra.research.intraday.alphas import r2_edgar as ED

    a = ED.activist_events().filter(pl.col("rung") == "orig").drop_nulls("security_id")
    o = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "events.parquet").filter(
        pl.col("event_type").is_in(["offering", "resale_offering"]),
        ~pl.col("note_program").fill_null(False),
        pl.col("accepted").is_not_null() & pl.col("security_id").is_not_null(),
    )
    return [
        _cols(a, "13D", flag=pl.col("serial"), ref=pl.col("accn")),
        _cols(o, "offering", ts=pl.col("accepted"), tag=pl.col("form"), ref=pl.col("accn")),
    ]


def build() -> None:
    lo, hi = date(R.FIRST_YEAR - 1, 12, 25), config.RESEARCH_END
    day = pl.col("ts").dt.date()
    parts = [*_articles(lo, hi), _ratings(lo, hi), _releases(lo, hi), _eightk(lo, hi),
             _insiders(), *_filings()]  # fmt: skip
    e = pl.concat([x.filter(day.is_between(lo, hi)) for x in parts])
    e = RD._on_session(e).filter(pl.col("session") <= hi)
    # the first item of a broker in a session window; one row per filing or article otherwise
    r = e.filter(pl.col("kind") == "rating").sort("ts").unique(
        ["security_id", "session", "tag", "side"], keep="first", maintain_order=True)  # fmt: skip
    e = pl.concat([e.filter(pl.col("kind") != "rating"), r]).drop("ts")
    e = e.sort("session", "security_id", "t", "kind", "ref")
    write_parquet_atomic(e, EVENTS)
    for k, n in e["kind"].value_counts(sort=True).iter_rows():
        log.info("r3 events: %s %d", k, n)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
