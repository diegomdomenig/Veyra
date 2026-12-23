"""Index membership events: S&P 500 additions and deletions, and the Russell reconstitution
calendar.

**S&P 500** (``sp500_changes``). From Wikipedia's "Historical components of the S&P 500"
changes table (moved off "List of S&P 500 companies" in August 2026): effective date, added
and removed ticker and name, reason, and the citations, which are mostly S&P Dow Jones
Indices press releases ("X Set to Join S&P 500") dated the day of the announcement. The
announcement date is the earliest citation date from 60 days before the effective date to the
effective date. S&P DJI publishes index changes after the close (about 17:15 ET), so a
change is ``known`` the session after the announcement; without a usable citation date it
is known only on the effective date (conservative; ``announce_basis = 'none'``). A change is
effective before the open of the effective date, so index funds trade at the close of the
session before it. Tickers are mapped to our securities through ``ticker_map`` on the
session before the effective date. The raw page is kept gzipped in ``data/raw/events/sp500``.

**Russell reconstitution** (``russell_calendar``): rank day, the first preliminary list and the
effective date (after the close) of each annual (semi-annual from 2026) reconstitution,
from FTSE Russell's published calendars; ``source`` names the document. Rank day
membership is decided on data public that day; the lists are published after the US close.
"""

from __future__ import annotations

import gzip
import logging
import re
from datetime import date, datetime, timedelta

import polars as pl

from veyra import config
from veyra.ingest.atomic import write_gz
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

WIKI_URL = (
    "https://en.wikipedia.org/w/index.php?title=Historical_components_of_the_S%26P_500"
    "&action=render"
)
USER_AGENT = "Veyra-research/0.1 (research script)"
RAW_SP = config.RAW_DIR / "events" / "sp500"
SP500_PATH = config.DATA_DIR / "clean" / "sec" / "events_sp500.parquet"
RUSSELL_PATH = config.DATA_DIR / "clean" / "sec" / "events_russell.parquet"
ANNOUNCE_WINDOW = 60  # days before the effective date a citation date may be

_DATE = re.compile(
    r"(January|February|March|April|May|June|July|August|September|October|November|December)"
    r"\s+(\d{1,2}),\s+(\d{4})"
)


def _parse_date(s: str) -> date | None:
    m = _DATE.search(s)
    return datetime.strptime(" ".join(m.groups()), "%B %d %Y").date() if m else None


def fetch_wikipedia(client=None) -> bytes:
    """Download the page (one request) and keep it gzipped, dated, in ``RAW_SP``."""
    import httpx

    own = client is None
    client = client or httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=60,
                                    follow_redirects=True)  # fmt: skip
    try:
        r = client.get(WIKI_URL)
        r.raise_for_status()
        body = r.content
    finally:
        if own:
            client.close()
    path = RAW_SP / f"historical_components_{date.today():%Y%m%d}.html.gz"
    write_gz(path, body)
    return body


def latest_raw() -> bytes:
    files = sorted(RAW_SP.glob("historical_components_*.html.gz"))
    if not files:
        return fetch_wikipedia()
    return gzip.decompress(files[-1].read_bytes())


def citation_dates(html: str) -> dict[str, date | None]:
    """cite_note id -> the citation's publication date (the first date before
    "Retrieved")."""
    from selectolax.lexbor import LexborHTMLParser

    out: dict[str, date | None] = {}
    for li in LexborHTMLParser(html).css("ol.references li"):
        rid = li.attributes.get("id") or ""
        text = li.text(separator=" ", strip=True)
        out[rid] = _parse_date(text.split("Retrieved")[0])
    return out


def parse_changes(html: str) -> pl.DataFrame:
    """The changes table: one row per change (an addition, a removal or both), with the
    announcement date from its citations."""
    from selectolax.lexbor import LexborHTMLParser

    cites = citation_dates(html)
    doc = LexborHTMLParser(html)
    table = doc.css_first("table#changes")
    rows = []
    for tr in table.css("tr"):
        tds = tr.css("td")
        if len(tds) < 6:
            continue
        cells = [td.text(separator=" ", strip=True) for td in tds]
        eff = _parse_date(cells[0])
        if eff is None:
            continue
        refs = [a.attributes.get("href", "").lstrip("#") for a in tds[-1].css("a")]
        dates = [cites.get(r) for r in refs]
        ok = [d for d in dates if d and eff - timedelta(days=ANNOUNCE_WINDOW) <= d <= eff]
        rows.append(
            dict(
                effective=eff,
                added_ticker=cells[1] or None,
                added_name=cells[2] or None,
                removed_ticker=cells[3] or None,
                removed_name=cells[4] or None,
                reason=cells[5] or None,
                announced=min(ok) if ok else None,
                n_refs=len(refs),
            )
        )
    return pl.DataFrame(rows, infer_schema_length=None)


def _norm_ticker(col: str) -> pl.Expr:
    return pl.col(col).str.strip_chars().str.replace_all(r"[/\-]", ".").str.to_uppercase()


def sp500_changes(html: str | None = None, ticker_map: pl.DataFrame | None = None) -> pl.DataFrame:
    """Long table: one row per (change, side) with security_id, ticker, name, action
    ('add'/'delete'), effective, announced, known, announce_basis, reason."""
    from veyra.qa import nyse_calendar as cal
    from veyra.sec.events import _prev_session

    html = html if html is not None else latest_raw().decode("utf-8")
    ch = parse_changes(html)
    tm = ticker_map if ticker_map is not None else pl.read_parquet(
        config.DATA_DIR / "clean" / "ticker_map.parquet",
        columns=["security_id", "ticker", "start_date", "end_date"],
    )  # fmt: skip
    long = pl.concat([
        ch.select("effective", "announced", "reason", pl.lit("add").alias("action"),
                  pl.col("added_ticker").alias("ticker"), pl.col("added_name").alias("name")),
        ch.select("effective", "announced", "reason", pl.lit("delete").alias("action"),
                  pl.col("removed_ticker").alias("ticker"),
                  pl.col("removed_name").alias("name")),
    ]).filter(pl.col("ticker").is_not_null())  # fmt: skip
    long = long.with_columns(_norm_ticker("ticker").alias("ticker"))

    eff = long["effective"].unique().to_list()
    pv = pl.DataFrame({"effective": eff, "last_before": [_prev_session(d) for d in eff]},
                      schema={"effective": pl.Date, "last_before": pl.Date})  # fmt: skip
    long = long.join(pv, on="effective", how="left")
    # the ticker's holder on the session before the change (removed names are often delisted
    # right after; an added spin-off may start trading only on the effective date)
    cand = (
        long.with_row_index("rid")
        .join(tm, on="ticker", how="left")
        .with_columns(
            pl.when(pl.col("last_before").is_between(pl.col("start_date"), pl.col("end_date")))
            .then(0)
            .when(pl.col("effective").is_between(pl.col("start_date"), pl.col("end_date")))
            .then(1)
            .when(
                pl.col("end_date").is_between(
                    pl.col("last_before") - timedelta(days=30), pl.col("last_before")
                )
            )
            .then(2)
            .otherwise(None)
            .alias("rank")
        )  # fmt: skip
        .sort("rid", "rank", nulls_last=True)
        .unique("rid", keep="first")
        .with_columns(
            pl.when(pl.col("rank").is_not_null()).then(pl.col("security_id")).alias("security_id")
        )
    )

    def known(r: dict) -> date:
        if r["announced"] is not None:
            return min(cal.next_session(r["announced"]), r["effective"])
        return r["effective"]

    ks = [known(r) for r in cand.select("announced", "effective").iter_rows(named=True)]
    return (
        cand.with_columns(
            pl.Series("known", ks, dtype=pl.Date),
            pl.when(pl.col("announced").is_not_null())
            .then(pl.lit("citation"))
            .otherwise(pl.lit("none"))
            .alias("announce_basis"),
            pl.lit("wikipedia").alias("source"),
        )  # fmt: skip
        .select(
            "security_id",
            "ticker",
            "name",
            "action",
            "announced",
            "known",
            "effective",
            "last_before",
            "announce_basis",
            "reason",
            "source",
        )  # fmt: skip
        .sort("effective", "action")
    )


def add_trade_day(df: pl.DataFrame, volume: pl.DataFrame | None = None) -> pl.DataFrame:
    """Add ``trade_day``: the session index funds trade the change, at its close. Wikipedia's
    "effective date" is sometimes the first session under the new membership (effective
    before the open) and sometimes the last one before it (after the close: NFLX 2010-12-17,
    many pre-2012 rows), so of ``last_before`` and ``effective`` the one where the security's
    volume over its 20-session median is larger is taken (``trade_basis = 'volume'``; the
    announcement names the date, the volume only reads it back); without bars,
    ``last_before`` ('default'). ``volume``: (security_id, date, volume)."""
    if volume is None:
        import glob

        ids = df["security_id"].drop_nulls().unique().implode()
        files = glob.glob(str(config.DATA_DIR / "clean" / "bars" / "**" / "*.parquet"),
                          recursive=True)  # fmt: skip
        volume = (
            pl.scan_parquet(files).select("security_id", "date", "volume")
            .filter(pl.col("security_id").is_in(ids)).collect()
        )  # fmt: skip
    v = volume.sort("security_id", "date").with_columns(
        (pl.col("volume") / pl.col("volume").rolling_median(20).shift(1).over("security_id"))
        .alias("vr")
    )  # fmt: skip
    a = v.select("security_id", pl.col("date").alias("last_before"), pl.col("vr").alias("v0"))
    b = v.select("security_id", pl.col("date").alias("effective"), pl.col("vr").alias("v1"))
    out = df.join(a, on=["security_id", "last_before"], how="left").join(
        b, on=["security_id", "effective"], how="left"
    )
    pick_eff = pl.col("v1").fill_null(0) > pl.col("v0").fill_null(0)
    has = pl.col("v0").is_not_null() | pl.col("v1").is_not_null()
    return out.with_columns(
        pl.when(has & pick_eff).then(pl.col("effective")).otherwise(pl.col("last_before"))
        .alias("trade_day"),
        pl.when(has).then(pl.lit("volume")).otherwise(pl.lit("default")).alias("trade_basis"),
        pl.max_horizontal("v0", "v1").alias("trade_volume_ratio"),
    ).drop("v0", "v1")  # fmt: skip


def build_sp500(refresh: bool = False) -> pl.DataFrame:
    html = (fetch_wikipedia() if refresh else latest_raw()).decode("utf-8")
    df = add_trade_day(sp500_changes(html))
    write_parquet_atomic(df, SP500_PATH)
    log.info("sp500: %d changes, %d mapped", df.height, df["security_id"].is_not_null().sum())
    return df


# --------------------------------------------------------------------------- Russell

RULES_DOC = (
    "FTSE Russell, 'Russell US Equity Indexes: History of Ground Rule Updates' "
    "(lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/"
    "russell-us-equity-indexes-history-of-ground-rule-updates.pdf, read 2026-12-10)"
)
#: year -> rank day where it is not the rule's (2017-2022: a day in May)
_RANK_MAY = {2017: date(2017, 5, 10), 2018: date(2018, 5, 11), 2019: date(2019, 5, 10),
             2020: date(2020, 5, 8), 2021: date(2021, 5, 7), 2022: date(2022, 5, 6)}  # fmt: skip
#: dates confirmed in FTSE Russell's own schedule announcements / insights pages
_CONFIRMED = {
    2022: "lseg.com press release 2022-03-02 (rank day May 6)",
    2023: "lseg.com press release 2023-03-01 (rank day April 28, effective June 23)",
    2024: "lseg.com press release 2024-03-01 and ground-rule history (May 2024)",
    2025: "lseg.com insights (rank day April 30, effective June 27)",
    2026: "lseg.com press release 2026-03-02 (rank April 30, preliminary May 22, effective "
    "June 26)",
}


def _fridays(year: int, month: int) -> list[date]:
    d = date(year, month, 1)
    d += timedelta(days=(4 - d.weekday()) % 7)
    out = []
    while d.month == month:
        out.append(d)
        d += timedelta(days=7)
    return out


def _last_business_day(year: int, month: int) -> date:
    from veyra.qa import nyse_calendar as cal

    return cal.last_session_of_month(year, month)


def russell_effective(year: int) -> date:
    """June reconstitution, effective after the close: the last Friday of June until 2006;
    2007-2023 the previous Friday when the last falls on the 29th or 30th (a June 2007 rule,
    restated in 2017); from 2024 the fourth Friday of June."""
    fr = _fridays(year, 6)
    if year >= 2024:
        return fr[3]
    last = fr[-1]
    if year >= 2007 and last.day >= 29:
        return fr[-2]
    return last


def russell_calendar(first: int = 2004, last: int | None = None) -> pl.DataFrame:
    """One row per reconstitution of ``first`` to ``last`` (default: this year): rank_day,
    preliminary (first add/delete lists, after the close), effective (after the close;
    changes apply from the next session's open), basis
    ('confirmed' against FTSE Russell's schedule for that year, else 'rule' from the ground
    rules; 2017-2021 May rank days are as remembered and unverified) and source.

    - Rank day: May 31 (end of May; the last business day used here) to 2016; a day in May
      2017-2022; the last business day of April from 2023 (January 2023 notice); for the
      December 2026 semi-annual reconstitution, the last business day of October.
    - Preliminary lists: the fifth Friday before the effective date from 2017 (stated in the
      May 2024 notice; matches 2019-2026); before 2017, with a May 31 rank day, the second
      Friday of June (rule of thumb, unverified).
    """
    last = date.today().year if last is None else last
    rows = []
    for y in range(first, last + 1):
        eff = russell_effective(y)
        if y <= 2016:
            rank, prelim, basis = _last_business_day(y, 5), _fridays(y, 6)[1], "rule"
        else:
            rank = _RANK_MAY.get(y) or _last_business_day(y, 4)
            prelim, basis = eff - timedelta(weeks=5), "rule"
            if 2017 <= y <= 2021:
                basis = "recalled_unverified"
        if y in _CONFIRMED:
            basis = "confirmed"
        rows.append(dict(recon=f"{y}-06", rank_day=rank, preliminary=prelim, effective=eff,
                         basis=basis, source=_CONFIRMED.get(y, RULES_DOC)))  # fmt: skip
    if last >= 2026:
        rows.append(dict(recon="2026-12", rank_day=_last_business_day(2026, 10),
                         preliminary=None, effective=date(2026, 12, 11), basis="confirmed",
                         source="ground-rule history (November 2025 notice: effective after "
                         "the close of Friday 11 December 2026; rank day the last business "
                         "day of October)"))  # fmt: skip
    if last > 2026:
        log.warning("Russell: the dates of the December reconstitutions after 2026 are not in "
                    "the calendar; add them from FTSE Russell's schedule")  # fmt: skip
    return pl.DataFrame(rows, schema={"recon": pl.String, "rank_day": pl.Date,
                                      "preliminary": pl.Date, "effective": pl.Date,
                                      "basis": pl.String, "source": pl.String})  # fmt: skip


def build_russell() -> pl.DataFrame:
    df = russell_calendar()
    write_parquet_atomic(df, RUSSELL_PATH)
    return df
