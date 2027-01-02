"""From which session on a row of a clean table may be used, by either kind of daily alpha.

The tables carry ``known``: the first day whose 15:30 decision may use the row (published after
15:30 of the day before, or by 15:30 of that day). That was the hour of the alphas before 2027. The
ideas of the lab decide

- for the **closing auction at 15:45** (``"close"``; 12:45 on an early close): orders must be in
  before 15:50. What came out from 15:30 on is theirs on the same day, though its ``known`` is the
  next: where a row has the time it came out. Without one ``known`` stands (:func:`_sooner`);
- for the **opening auction at 09:25** (``"open"``), and ``known`` does not say whether the row was
  out by then.

(``"close_1530"`` is the older hour, for a context that is not the lab's.) For both :data:`TABLES`
has the time a row came out, in one of three ways:

- a **stamp**: the row has the time it came out (EDGAR's acceptance, the publication of an
  article), itself or through its filing (``lookup``): at the open early when before 09:25 New York of
  the day ``known``;
- a **day of publication** before ``known`` (``posted``), or a builder's rule by which the row was
  out the evening before (``evening``): FINRA's files of 18:00, filings without a time that count
  from the day after;
- neither: nobody can prove it was out at 09:25, so it counts one session later. So does a table
  that is not in the list.

Columns that a row gets later than the rest of it (``Table.late``: the value of a patent, a week after
its grant) count from the session after their own date. What EDGAR's data sets date
:data:`EDGAR_CLOSED` came out the next business day.

A row whose ``known`` is a weekend or holiday was out before the next session's 09:25.

Two readers share these rules, so that they cannot drift apart: :func:`events` (``ctx.events``)
gives an idea the rows with the session that may use them, and ``real_leak`` cuts its worlds with
:func:`usable` (09:25) and :func:`between` (15:30 to 15:45) and leaves rows out with :func:`without`.
An idea of the lab has no other way to a table with a rule (``lab.guard``).

**Arrays that are there already.** ``ctx.fund``, ``ctx.news_count`` and ``ctx.macro`` give each kind
what it knows (the end of this file). What the library's helpers return has on row t:

- what was known at 15:30 of t, or less (``research.fund.load``: reports a day after filing), which
  is right for the closing auction: ``alphas.dx._fl_data.news_count`` (take ``ctx.news_count``),
  ``macro.asof`` (``ctx.macro``), ``research.fund.load`` (``ctx.fund``), and the graphs of customers,
  suppliers, competitors and similar reports (``relations.from_links`` of ``customer`` and
  ``supplier``, ``alphas.rx``), which move with the 10-Ks of the day: for the open kind one session
  later (``ctx.by_now``), which costs little as they change once a year. Or ``relations.from_edges``
  with the session ``ctx.events`` gives;
- what was out the evening before, right for both kinds: ``_fl_data.short_interest``, the other
  links;
- the whole day t (``_fl_data.finra``, ``svr``, ``trades``, ``ix._ix_data``): ``ops.delay(x, 1)`` in
  both kinds.

``real_leak`` finds the wrong use of any of them, if something came out in between on a day it cuts.

**Odd stamps**, looked up in the data of 2008-2023 (2027-01-01):

- EDGAR's ``accepted`` are true times (UTC). Accepted between 17:30 and 22:00, a filing gets the
  next business day as ``filed`` and is public from 6:00 of that day. 5% or less of a year's rows
  (``EFFECT`` notices) carry 00:15 of the next day: real too. A few hundred filings were accepted
  days before EDGAR showed them (``filed`` much later): no stamp then.
- A stamp of exactly 00:00:00 New York is a date, not a time (2% of Benzinga's articles of 2009,
  almost none since 2011; some SEC rows of 2009): not early by it. Midnight UTC is 19:00 or 20:00 of the evening
  before, which is right for an article, and for the FTD files (a date; ``known`` is later still).
- Benzinga's article times hold: of those stamped before 09:25 only 0.1-1.3% a year have an id
  that was given after 09:25. Articles put in later with an old date have a later ``known``.
- Benzinga's earnings times are full hours (97-99% of the morning ones of 2014-2018: 8:00, 7:00,
  9:00), and before 2015 often wrong: the open moved by 0.9-1.1% (median) on mornings that no 8-K
  confirms, 1.5-1.9% on the others. So a release counts as out when its 8-K was accepted before 09:25, or, from
  2015 on, when Benzinga says before 9:00; 9:00 itself may be a rounded 9:30.
- Massive's articles count from ``available_utc``, the end of the hourly batch.
- FRED series have no time per row, but their release has one: 8:15 to 9:15 is early on the day
  of publication (``MORNING_RELEASE``). The Philadelphia Fed's survey came at 10:00 in earlier
  years: early from 2016 only.
"""

from __future__ import annotations

import fnmatch
import os
import re
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday.preclose import BEFORE_CLOSE
from veyra.qa import nyse_calendar

OPEN_MINUTE = 9 * 60 + 25  # the decision for the opening auction, New York, also on half days
# Minutes that the decision for the closing auction lies after the one behind ``known`` (15:30)
LATER = {"close": nyse_calendar.DECISION_LEAD_MIN - BEFORE_CLOSE, "close_1530": 0}
LATEST_HOUR = 9 * 60  # of Benzinga's rounded earnings times: from here on maybe after 09:25
EARNINGS_TIMES_FROM = date(2015, 1, 1)  # = ``benzinga.earnings.TIMES_RELIABLE_FROM``
MORNING_RELEASE = "09:15"  # the latest scheduled release that is out at 09:25
PHILADELPHIA_FROM = date(2016, 1, 1)
# Daily series whose value of day d is public on the evening of d, whenever FRED loads it: the
# Treasury's yield curve (about 18:00) and what is the difference of two of its points, and the
# volatility indexes
EVENING_SERIES = (r"^(DGS\d+(MO)?|DFII\d+|T10Y2Y|T10Y3M|T5YIE|T10YIE|T5YIFR"
                  r"|(VIX|VXV|VXN|RVX|OVX|GVZ|EVZ)CLS)$")  # fmt: skip
# The first Juneteenth: EDGAR was closed and New York traded. The SEC's data sets (``fsds``) still date
# a filing of the evening before by it, EDGAR's index by the Monday after
EDGAR_CLOSED = date(2021, 6, 18)
FILINGS = "clean/sec/filings.parquet"
FUND = "clean/sec/fundamentals.parquet"


@dataclass(frozen=True)
class Table:
    """How the rows of a table become known. ``known``: the column with the first day for a 15:30
    decision. ``stamp``: the time the row came out (UTC; ``ny``: New York, without a zone).
    ``lookup``: (column, table, column there): the stamp is that table's. ``filed``: the day EDGAR
    gives a filing (bounds a stamp from below). ``posted``: days by whose end the row was out.
    ``evening``: always out before the day ``known``, or from the ``known`` ``evening_from`` on.
    ``late``: (columns, date): they got their value by the end of that date, later than the row
    came out. ``rule``: one of the special cases below. ``why`` is the reason, in a line."""

    known: str = "known"
    stamp: str = ""
    lookup: tuple[str, str, str] | tuple = ()
    filed: str = ""
    posted: tuple[str, ...] = ()
    evening: bool = False
    evening_from: date | None = None
    late: tuple[tuple[tuple[str, ...], str], ...] = ()
    ny: bool = False
    rule: str = ""
    why: str = ""


def _by_accn(filed: str = "filed", why: str = "the filing's acceptance, by accn") -> Table:
    return Table(lookup=("accn", FILINGS, "accn"), filed=filed,
                 posted=(filed,) if filed else (), why=why)  # fmt: skip


_ACCEPTED = Table(stamp="accepted", filed="filed", posted=("filed",),
                  why="EDGAR's acceptance; without one it counts from the day after filing")  # fmt: skip
_FILED = Table("filed", lookup=("accn", FILINGS, "accn"), rule="filed",
               why="the filing's acceptance, by accn; without one the day after filing")  # fmt: skip
_XI = ((("xi_nominal", "xi_real"), "xi_known"),)  # a patent's value: the returns of the days after it
_NEXT_DAY = "counts from the session after this date, and is out by the end of it"
# First match wins; patterns are relative to the data root.
TABLES: list[tuple[str, Table]] = [
    # prices: whole days are known after the day, an alpha reads the panel for today
    ("clean/bars/*/*.parquet", Table("date", rule="day", why="a whole session")),
    ("clean/intraday/*", Table("session_date", rule="day", why="a whole session")),
    ("clean/price_events.parquet", Table("date", rule="after", why="holds the close of its day")),
    ("clean/delistings.parquet", Table("first_missing", why="a bar that did not come")),
    ("raw/dividends.parquet",
     Table("ex_dividend_date", rule="declared",
           why="the day after the declaration (no time of day); the ex-date at the latest")),
    ("universe/top*.parquet",
     Table("formation_date", rule="after", why="formed at the close, counts from the next day")),
    # SEC
    (FILINGS, Table("filed", stamp="accepted", rule="filed", why="EDGAR's acceptance")),
    ("clean/sec/facts.parquet", _FILED),
    ("clean/sec/facts_ext.parquet", _FILED),
    ("clean/sec/events_parties.parquet", _FILED),
    ("clean/sec/fsds/statement_values.parquet", _FILED),
    ("clean/sec/events.parquet", _ACCEPTED),
    ("clean/sec/stakes_filings.parquet", _ACCEPTED),
    ("clean/sec/insider_*.parquet", _ACCEPTED),
    ("clean/sec/merger_terms.parquet", Table(stamp="accepted", why="EDGAR's acceptance")),
    ("clean/sec/fsds/segments.parquet", _ACCEPTED),
    ("clean/sec/fsds/class_shares.parquet", _ACCEPTED),
    ("clean/sec/fsds/class_map.parquet", _by_accn()),
    ("clean/sec/text/sections/*/*.parquet", _ACCEPTED),
    ("clean/sec/text/release_lines/*.parquet", _ACCEPTED),
    ("clean/sec/text/*", _by_accn()),
    ("clean/sec/fundamentals.parquet",
     Table("avail", rule="report",
           why="the acceptance of the report, or of the 8-K for what a release dates")),
    ("clean/sec/fundamentals_ext.parquet",
     Table("avail", rule="report", why="the acceptance of the report")),
    ("clean/sec/ftd.parquet",
     Table(stamp="published", why="the file's time; else a date before known")),
    ("clean/sec/events_sp500.parquet",
     Table(posted=("announced",), late=((("trade_day", "trade_basis", "trade_volume_ratio"), "trade_day"),),
           why="announced at 17:15 of the day before known")),
    ("clean/sec/events_ipos.parquet", Table("first_date", why="a first day of trading")),
    ("clean/sec/filings_13f.parquet", Table(posted=("filed",), why=_NEXT_DAY)),
    ("clean/sec/holdings_13f.parquet", Table(posted=("filed",), why=_NEXT_DAY)),
    ("clean/sec/13f_text/filings_13f_text.parquet", _ACCEPTED),
    ("clean/sec/13f_text/holdings_13f_text.parquet",
     Table(lookup=("accession", "clean/sec/13f_text/filings_13f_text.parquet", "accession"),
           filed="filed", posted=("filed",), why="the filing's acceptance")),
    ("clean/sec/adv/filer_class_13f.parquet",
     Table(lookup=("accession", "clean/sec/13f_text/filings_13f_text.parquet", "accession"),
           filed="filed", posted=("filed",), why="the 13F filing's acceptance, or a day before")),
    ("clean/sec/adv/adv_filings.parquet", Table(posted=("submitted",), why=_NEXT_DAY)),
    ("clean/sec/nport_fit.parquet",
     Table(evening=True, why="from filings that count from the day after filing")),
    ("clean/sec/nport_*", Table(posted=("filed",), why=_NEXT_DAY)),
    # FINRA
    ("clean/finra/short_volume/*.parquet",
     Table(posted=("date",), why="posted by 18:00 of the day itself")),
    ("clean/finra/threshold.parquet",
     Table(posted=("date", "generated"), why="made at 21:05 to 23:00 of the day itself")),
    ("clean/finra/short_interest.parquet",
     Table(posted=("publication_date",), why="published in the evening before known")),
    ("clean/finra/ats_weekly.parquet", Table(posted=("initial_published",), why=_NEXT_DAY)),
    # news and earnings
    ("clean/benzinga/news.parquet", Table(stamp="published", why="time of publication")),
    ("clean/benzinga/news_tickers.parquet", Table(stamp="published", why="time of publication")),
    ("clean/benzinga/earnings.parquet",
     Table("known_best", rule="earnings", why="the 8-K before 09:25, or Benzinga before 9:00")),
    ("clean/news/massive_article*.parquet",
     Table(stamp="available_utc", why="end of the hourly batch")),
    # links between firms
    ("clean/links/edges_customer.parquet", _by_accn("", "the 10-K's acceptance, by accn")),
    ("clean/links/tenk_words/*.parquet", _by_accn("", "the 10-K's acceptance, by accn")),
    # (up to the first quarter of 2013 each has 5 to 21 reports that came after 09:25 of its day)
    ("clean/links/edges_own13f.parquet",
     Table(evening=True, evening_from=date(2013, 6, 1), why="from 13F reports of the days before")),
    ("clean/links/edges_*.parquet",
     Table(evening=True, why="made from what was known at the session before, or months ago")),
    ("clean/links/fic_industries.parquet",
     Table(evening=True, why="counts from July, its filings are due in April")),
    ("clean/links/mcap_quarter_end.parquet", Table("period", rule="after", why="holds the close of its day")),
    # macro
    ("clean/macro/cboe*.parquet", Table(posted=("date",), why="values of 16:15 of the day")),
    ("clean/macro/surveys.parquet", Table(posted=("released",), why="released at 10:00 or 11:00")),
    ("clean/macro/finra_margin.parquet",
     Table(posted=("realtime_start",), why="counts from the day after the latest release date")),
    ("clean/macro/vintages.parquet",
     Table(rule="macro", why="a release of 9:15 or earlier, an evening series, or a day before")),
    # other sources
    ("clean/alt/bea/io_links.parquet",
     Table("known_est", evening=True, why="an estimate with months of margin")),
    ("clean/alt/fda/recalls.parquet", Table(posted=("report_date",), why=_NEXT_DAY)),
    ("clean/alt/fda/device_510k.parquet",
     Table(evening=True, why="a week after the decision, posted weekly")),
    ("clean/alt/fda/faers_quarterly.parquet",
     Table(evening=True, why="120 days after the quarter, out after two or three months")),
    # (approvals, CRLs, PMAs: that the company announced it at once is an assumption)
    ("clean/alt/trials/events.parquet", Table(posted=("event_date",), why=_NEXT_DAY)),
    ("clean/alt/trials/studies.parquet", Table("first_post_date", rule="after", why=_NEXT_DAY, late=((
        ("status", "why_stopped", "start_date", "primary_completion_date", "primary_completion_type",
         "completion_date", "enrollment", "enrollment_type", "collaborators", "collaborator_classes",
         "has_results", "last_update_post_date", "last_update_submit_date", "status_verified_month"),
        "last_update_post_date"),
        (("results_first_post_date", "results_first_submit_date"), "results_first_post_date")))),
    *((f"clean/alt/patents/{k}.parquet",
       Table(evening=True, late=_XI, why="the Patent Office issues at 00:01 of the day itself"))
      for k in ("patent_firms", "weekly")),
    ("clean/alt/patents/*.parquet",
     Table(evening=True, why="the Patent Office issues at 00:01 of the day itself")),
    ("clean/alt/gov/dod_contracts.parquet",
     Table(posted=("release_date",), why="released at 17:00 of the day before known")),
    ("clean/alt/gov/usaspending_actions.parquet",
     Table(evening=True, why="counts from the session after an estimated day of posting")),
    ("clean/alt/gov/lobbying.parquet",
     Table(posted=("filing_date",), why="public on receipt, counts from the session after")),
    ("clean/alt/gov/committee_membership.parquet", Table(posted=("snapshot",), why=_NEXT_DAY)),
    ("clean/alt/gov/vv_*.parquet", Table(posted=("date",), why=_NEXT_DAY)),
    # (congress_*: the search index can lag the filing)
    ("clean/alt/wikipedia/pageviews.parquet",
     Table(rule="views", why="posted in the night or morning of the day after")),
    # tables of earlier research
    ("research/r2_edgar/typed_events.parquet", Table("", stamp="ts", why="EDGAR's acceptance")),
    ("research/news_jev/*.parquet", Table("", stamp="published", why="time of publication")),
    ("research/intraday/r2_earnings/paths.parquet", Table("session", why="a session")),
    ("research/intraday/r2_earnings/analyst_articles.parquet",
     Table("", stamp="ny", ny=True, why="time of publication")),
]  # fmt: skip

# where ``events`` reads
_TABLES_IN = re.compile(r"(clean|raw|universe|research/(r2_edgar|news_jev|llm|intraday/r2_earnings))/")
_BY_OPEN = re.compile(r"_0925$|^split_factor$|^dividend$|^early_close$|^listing_exchange$|^year$")
_BY_CLOSE = re.compile(
    r"0925|1530|1545|first30|^open|^r_on|official_open|^split|^dividend$|_e$|^r_cut$|^r_pre_cut$|^vs_"
    r"|^vhhi$|^range_cut$|^clv_cut$|_pre$|^pre_volume$|^daily_open$|^listing_exchange$"
)
_AFTER_CLOSE = re.compile(r"post|_all$")


def known_same_day(column: str, at: str) -> bool:
    """Whether a column of a session table (bars, minute features, trade features, the market before
    the open) holds of its own day only what the decision ``at`` knows, by its name. Of the day
    itself 09:25 knows the columns ``_0925``, and the splits and dividends that take effect;
    ``pre_volume`` runs to 09:30."""
    if at == "open":
        return _BY_OPEN.search(column) is not None
    if "1545" in column:
        return at == "close"
    return not _AFTER_CLOSE.search(column) and _BY_CLOSE.search(column) is not None


# --------------------------------------------------------------------------- times


def moment(day: date, at: str = "close") -> datetime:
    """The decision time of session ``day`` in UTC: 15:45 New York (12:45 on an early close), 09:25
    for ``at="open"``, 15:30 (12:30) for ``"close_1530"``."""
    m = OPEN_MINUTE if at == "open" else nyse_calendar.cutoff_minute(day) + LATER[at]
    t = datetime(day.year, day.month, day.day, tzinfo=config.NY) + timedelta(minutes=m)
    return t.astimezone(UTC)


def clock(at: str = "close", day: date = date(2023, 6, 1)) -> str:
    """The decision time of a kind in New York as text, "09:25": of an ordinary day, or of ``day``."""
    return f"{moment(day, at).astimezone(config.NY):%H:%M}"


def _morning(day: pl.Expr, minute: int = OPEN_MINUTE) -> pl.Expr:
    """09:25 New York of a Date expression, as UTC without a zone."""
    t = day.cast(pl.Datetime("us")) + pl.duration(minutes=minute)
    return t.dt.replace_time_zone("America/New_York").dt.convert_time_zone("UTC").dt.replace_time_zone(None)  # fmt: skip  # noqa: E501


def _new_york(col: str, dtype, ny: bool = False) -> pl.Expr:
    """A time column as New York time. Without a zone it is UTC, or New York with ``ny``."""
    c = pl.col(col)
    if getattr(dtype, "time_zone", None) is None:
        c = c.dt.replace_time_zone("America/New_York" if ny else "UTC",
                                   ambiguous="latest", non_existent="null")  # fmt: skip
    return c.dt.convert_time_zone("America/New_York")


def _is_time(stamp: pl.Expr) -> pl.Expr:
    """Whether a New York time is one: midnight sharp is a date, not a time."""
    return (stamp.dt.time() != pl.time(0, 0, 0)).fill_null(False)


def _in_time(stamp: pl.Expr, day: pl.Expr, filed: pl.Expr | None = None,
             minute: int = OPEN_MINUTE) -> pl.Expr:  # fmt: skip
    """Whether a New York time lies before 09:25 of ``day``. A filing accepted more than two
    business days before its date was held back (see above)."""
    ok = (stamp.dt.replace_time_zone(None).cast(pl.Datetime("us"))
          < day.cast(pl.Datetime("us")) + pl.duration(minutes=minute))  # fmt: skip
    ok = ok & _is_time(stamp)
    if filed is not None:
        gap = pl.business_day_count(stamp.dt.date(), pl.max_horizontal(filed, stamp.dt.date()))
        ok = ok & (gap <= 2)
    return ok.fill_null(False)


_HOLIDAYS = sorted(nyse_calendar.holidays_between(date(1990, 1, 1), date(2045, 12, 31)))


def _sooner(known: pl.Expr, stamp: pl.Expr, at: str, filed: pl.Expr | None = None) -> pl.Expr:
    """Whether a row whose ``known`` is the session after its New York time ``stamp`` belongs to
    the day of the stamp: it came out from 15:30 to before the decision of that day. A later
    ``known`` has another reason (an article put in days after its date, a filing held back)."""
    if not LATER.get(at):
        return pl.lit(False)
    day = stamp.dt.date()
    m = stamp.dt.hour().cast(pl.Int32) * 60 + stamp.dt.minute().cast(pl.Int32)
    m = m - nyse_calendar.cutoff_minute_expr(day)
    after = (day + pl.duration(days=1)).dt.add_business_days(0, holidays=_HOLIDAYS, roll="forward")
    ok = (m >= 0) & (m < LATER[at]) & (known > day) & (known <= after)
    if filed is not None:
        ok = ok & (filed <= day).fill_null(True)
    return ok.fill_null(False)


def from_time(stamp: pl.Expr, at: str) -> pl.Expr:
    """The first day whose decision ``at`` comes after a New York time."""
    day, one = stamp.dt.date(), pl.duration(days=1)
    if at == "open":
        return pl.when(stamp.dt.time() < pl.time(*divmod(OPEN_MINUTE, 60))).then(day).otherwise(day + one)
    known = nyse_calendar.known_date_expr(stamp)
    return pl.when(_sooner(known, stamp, at)).then(day).otherwise(known)


# --------------------------------------------------------------------------- the rule of a table


def relative(path) -> str:
    """``path`` (absolute, or relative to the data root) as the rules write it."""
    p = Path(os.fspath(path))
    if p.is_absolute():
        root = os.path.normcase(os.path.abspath(config.DATA_DIR)) + os.sep
        full = os.path.abspath(p)
        if not os.path.normcase(full).startswith(root):
            raise ValueError(f"{path} is not under the data root")
        return full[len(root) :].replace(os.sep, "/")
    return p.as_posix()


def table_of(rel: str, columns: Iterable[str] = ()) -> Table | None:
    """The rule of a table (path relative to the data root, or a pattern). One that is not in
    ``TABLES`` is known from its ``known`` or ``avail`` on, never by 09:25; None without such a
    column."""
    for pat, t in TABLES:
        if fnmatch.fnmatch(rel, pat):
            return t
    for c in ("known", "avail"):
        if c in columns:
            return Table(c, why="no proof that it was out in the morning")
    return None


def _morning_series() -> pl.Series:
    """The FRED series released at ``MORNING_RELEASE`` or earlier."""
    f = config.DATA_DIR / "clean" / "macro" / "series.parquet"
    if not f.exists():
        return pl.Series([], dtype=pl.String)
    s = pl.read_parquet(f, columns=["series_id", "release_et"])
    return s.filter(pl.col("release_et") <= MORNING_RELEASE)["series_id"]


def _early(t: Table, schema, day: pl.Expr, stamp: str = "", ends: bool = False) -> pl.Expr:
    """Whether a row was out at 09:25 of ``day``, its day ``known``. ``stamp``: the column where a
    looked-up time stands. ``ends`` (macro): whether the value that replaces the row was."""
    if t.evening_from:
        return (pl.col(t.known) >= t.evening_from).fill_null(False)
    if t.evening or t.rule in ("day", "declared", "after"):  # (``_known`` is a day later)
        return pl.lit(True)
    posted = (t.known,) if t.rule == "filed" else t.posted
    out = pl.lit(bool(posted) and all(c in schema for c in posted))
    for c in posted:
        if c in schema:
            out = out & (pl.col(c).cast(pl.Date) < day)
    col = stamp or t.stamp
    if col and col in schema:  # the time decides where there is one
        a = _new_york(col, schema[col], t.ny)
        filed = pl.col(t.known if t.rule == "filed" else t.filed) if (
            t.rule == "filed" or t.filed in schema) else None  # fmt: skip
        out = pl.when(_is_time(a)).then(_in_time(a, day, filed)).otherwise(out)
    if t.rule == "earnings":
        sec = pl.col("known_best_source") == "sec"
        form = _in_time(_new_york("sec_accepted", schema["sec_accepted"]), day)
        said = _in_time(_new_york("announced_at", schema["announced_at"]), day, None, LATEST_HOUR)
        said = said & (pl.col("date") >= EARNINGS_TIMES_FROM)
        out = form | (~sec & (said | (pl.col("date") < day)))
    elif t.rule == "macro":
        name, first = pl.col("series_id"), pl.col("realtime_start")
        if ends:
            first = pl.col("realtime_end") + pl.duration(days=1)
        early = name.is_in(_morning_series().implode()) & (
            ~name.str.contains("FRBPHI") | (day >= PHILADELPHIA_FROM))  # fmt: skip
        out = (first < day) | (early & (first == day))
        out = out | (name.str.contains(EVENING_SERIES) & (pl.col("date") < day))
    elif t.rule == "views":
        out = pl.col("date") + pl.duration(days=1) < day
    return out.fill_null(False)


def _stamped(t: Table, schema, stamp: str = "") -> tuple[pl.Expr, pl.Expr | None] | None:
    """(the New York time a row came out, its filing date) where the rule has one."""
    col = "sec_accepted" if t.rule == "earnings" else stamp or t.stamp
    if not col or col not in schema:
        return None
    a = _new_york(col, schema[col], t.ny)
    if t.rule == "earnings":  # (only where ``known_best`` is from that 8-K)
        a = pl.when(pl.col("known_best_source") == "sec").then(a)
    filed = t.known if t.rule == "filed" else t.filed
    return a, pl.col(filed) if filed and filed in schema else None


def _known(t: Table, schema, stamp: str = "", at: str = "close_1530") -> pl.Expr:
    """The first day whose decision for the closing auction may use a row (for the opening one see
    ``_early``)."""
    day, out = _stamped(t, schema, stamp), _known_1530(t, schema, stamp)
    if day is None or not LATER.get(at):
        return out
    return pl.when(_sooner(out, day[0], at, day[1])).then(day[0].dt.date()).otherwise(out)


def _known_1530(t: Table, schema, stamp: str = "") -> pl.Expr:
    out = _known_by_rule(t, schema, stamp)
    if t.filed and t.filed in schema and t.rule != "filed":
        out = pl.when(pl.col(t.filed) == EDGAR_CLOSED).then(
            pl.max_horizontal(out, pl.lit(EDGAR_CLOSED + timedelta(days=1)))).otherwise(out)  # fmt: skip
    return out


def _known_by_rule(t: Table, schema, stamp: str) -> pl.Expr:
    col = stamp or t.stamp
    if t.rule == "filed":
        d = pl.col(t.known)
        late = d + pl.duration(days=1)
        if col not in schema:
            return late
        a = _new_york(col, schema[col])
        return pl.when(a.is_null()).then(late).otherwise(pl.max_horizontal(from_time(a, "close_1530"), d))
    if t.rule in ("day", "after"):
        return pl.col(t.known).cast(pl.Date) + pl.duration(days=1)
    if t.rule == "declared":  # dates as text
        said, ex = (pl.col(c).str.to_date(strict=False)
                    for c in ("declaration_date", "ex_dividend_date"))  # fmt: skip
        return pl.min_horizontal(said + pl.duration(days=1), ex)
    if not t.known:
        return from_time(_new_york(t.stamp, schema[t.stamp], t.ny), "close_1530")
    return pl.col(t.known).cast(pl.Date)


def _needs(t: Table) -> tuple[str, ...]:
    """The columns the rule of a table reads."""
    out = [t.known, t.stamp, t.filed, *t.posted, *t.lookup[:1]]
    out += {"earnings": ["known_best_source", "sec_accepted", "announced_at", "date"],
            "macro": ["series_id", "realtime_start", "date"], "views": ["date"],
            "declared": ["declaration_date"], "report": ["item", "filed", "cik"]}.get(t.rule, [])  # fmt: skip
    out += [by for _, by in t.late]
    return tuple(dict.fromkeys(c for c in out if c))


# --------------------------------------------------------------------------- the look-ahead check


def early_keys(table: str, key: str, day: date) -> tuple[pl.Series, pl.Series]:
    """Of the rows of ``table`` (a table of filings) filed or accepted in the ten days to ``day``:
    the keys of those that were out at 09:25 of ``day``, and of those that were not."""
    none = pl.Series([], dtype=pl.String)
    f = config.DATA_DIR / table
    if not f.exists():
        return none, none
    lf = pl.scan_parquet(f)
    schema, d = lf.collect_schema(), pl.lit(day)
    t = table_of(table)
    a, filed = _new_york(t.stamp, schema[t.stamp]), pl.col("filed")
    # (one held back is late on the day of its date only)
    late = ~_in_time(a, d) | ((filed == d) & ~_in_time(a, d, filed))
    got = (
        lf.filter((filed <= day) & _is_time(a) & (
            pl.max_horizontal(filed, a.dt.date()) >= day - timedelta(days=10)))
        .select(key, late.alias("late")).collect()
    )  # fmt: skip
    return got.filter(~pl.col("late"))[key].unique(), got.filter("late")[key].unique()


def by_report(rel: str) -> bool:
    """Whether the rows of a table count by ``fund_ontime.on_time``."""
    t = table_of(rel)
    return t is not None and t.rule == "report"


def usable(lf: pl.LazyFrame, rel: str, day: date, keys=early_keys, times=None) -> pl.LazyFrame:
    """The rows of table ``rel`` that an alpha deciding at 09:25 of session ``day`` may use.
    ``keys``: :func:`early_keys`, or the same with a memory; ``times``: see ``on_time``."""
    if by_report(rel):
        from veyra.research import fund_ontime

        return fund_ontime.on_time(lf, "open", times).filter(pl.col("_day") <= day).drop("_day")
    return lf.filter(usable_expr(lf.collect_schema(), rel, day, keys=keys))


def usable_expr(schema, rel: str, day: date, known: str = "", keys=early_keys) -> pl.Expr:
    """:func:`usable` as an expression. ``known``: the column to go by instead of the rule's
    (estimated dates)."""
    t = table_of(rel, schema.names())
    if t is None:
        raise ValueError(f"no rule says when a row of {rel} became known")
    d = pl.lit(day)
    if t.rule == "filed" and not t.stamp:
        keep = pl.col(t.known) < d
        if t.lookup[0] in schema:
            early, late = keys(t.lookup[1], t.lookup[2], day)
            k = pl.col(t.lookup[0])
            keep = (keep & ~k.is_in(late.implode())) | (
                (pl.col(t.known) == d) & k.is_in(early.implode()))  # fmt: skip
        return keep.fill_null(False)
    k = pl.col(known) if known else _known(t, schema)
    early = _early(t, schema, d, ends=known == "known_end")
    if t.lookup and t.lookup[0] in schema:
        out, late = keys(t.lookup[1], t.lookup[2], day)
        key = pl.col(t.lookup[0])
        early = (early & ~key.is_in(late.implode())) | key.is_in(out.implode())
    return ((k < d) | ((k == d) & early)).fill_null(False)


def keys_between(table: str, key: str, day: date) -> pl.Series:
    """The keys of the filings in ``table`` accepted on ``day`` from 15:30 to before 15:45."""
    f = config.DATA_DIR / table
    if not f.exists():
        return pl.Series([], dtype=pl.String)
    lf = pl.scan_parquet(f)
    t = table_of(table)
    a = _new_york(t.stamp, lf.collect_schema()[t.stamp])
    ok = (a.dt.date() == day) & _sooner(from_time(a, "close_1530"), a, "close")
    return lf.filter(ok & (pl.col("filed") <= day)).select(pl.col(key).unique()).collect()[key]


def between(schema, rel: str, day: date, keys=keys_between) -> pl.Expr:
    """Whether a row whose ``known`` is the session after ``day`` may be used at 15:45 of ``day``: what
    ``events`` brings forward. ``keys``: :func:`keys_between`, or the same with a memory."""
    t, no = table_of(rel, schema.names()), pl.lit(False)
    if t is None or t.rule == "filed":  # (no ``known``: the caller goes by the acceptance)
        return no
    if t.lookup:
        if t.lookup[0] not in schema:
            return no
        after = nyse_calendar.next_session(day)
        known = _known_1530(t, schema)
        return ((known > day) & (known <= after)
                & pl.col(t.lookup[0]).is_in(keys(t.lookup[1], t.lookup[2], day).implode()))  # fmt: skip
    if (got := _stamped(t, schema)) is None:
        return no
    return (got[0].dt.date() == day).fill_null(False) & _sooner(
        _known_1530(t, schema), got[0], "close", got[1])  # fmt: skip


# --------------------------------------------------------------------------- what an idea reads


def _days(x) -> np.ndarray:
    """Dates of any sort as datetime64[D]."""
    if isinstance(x, pl.Series):
        x = x.cast(pl.Date).to_numpy() if x.dtype != pl.String else x.str.to_date().to_numpy()
    return np.atleast_1d(np.asarray(x, dtype="datetime64[D]"))


def _utc(x) -> np.ndarray:
    """Times as UTC without a zone (datetime64[us]). One without a zone is taken as UTC."""
    if isinstance(x, pl.Series):
        if getattr(x.dtype, "time_zone", None):
            x = x.dt.convert_time_zone("UTC").dt.replace_time_zone(None)
        x = x.cast(pl.Datetime("us")).to_numpy()
    elif isinstance(x, datetime):
        x = x.astimezone(UTC).replace(tzinfo=None) if x.tzinfo else x
    elif isinstance(x, list | tuple):
        return _utc(pl.Series(x, dtype=None)) if len(x) else np.empty(0, "datetime64[us]")
    return np.atleast_1d(np.asarray(x, dtype="datetime64[us]"))


def _first_row(dates: np.ndarray, known: np.ndarray, early: np.ndarray, at: str) -> np.ndarray:
    """Row of the first session whose decision may use something known from ``known`` on."""
    d = np.asarray(dates).astype("datetime64[D]")
    no = np.isnat(known)
    t = np.searchsorted(d, np.where(no, d[-1] if len(d) else known, known), side="left")
    if at == "open":  # on the day itself only with proof
        t = t + ((t < len(d)) & (d[np.minimum(t, len(d) - 1)] == known) & ~early)
    return np.where(no, len(d), t).astype(np.int64)


def row_of(dates: np.ndarray, known, stamp=None, at: str = "close") -> np.ndarray:
    """The first row of the panel (sessions ``dates``) whose decision may use each event;
    ``len(dates)`` when that is after the last one, or ``known`` is missing.

    At the close: the first session on or after ``known``, or the day of ``stamp`` (when it came out,
    UTC) when that is from 15:30 to before 15:45 and ``known`` the session after. At the open: the
    first on or after ``known`` when ``stamp`` is before its 09:25 or ``known`` is no session (it was
    out before), else the next one; without a stamp, or with one of midnight sharp (a date), always
    the next one. What is out the evening
    before, and every other case, ``events`` knows by the table."""
    k = _days(known)
    early = np.zeros(len(k), dtype=bool)
    if stamp is None:
        return _first_row(dates, k, early, at)
    s = np.broadcast_to(_utc(stamp), k.shape)
    if at != "open":
        df = pl.DataFrame({"k": pl.Series(k).cast(pl.Date), "s": pl.Series(s)})
        a = _new_york("s", df.schema["s"])
        k = df.select(pl.when(_sooner(pl.col("k"), a, at)).then(a.dt.date()).otherwise("k"))
        k = k.to_series().to_numpy().astype("datetime64[D]")
    else:
        df = pl.DataFrame({"k": pl.Series(k).cast(pl.Date), "s": pl.Series(s)})
        out = _is_time(_new_york("s", df.schema["s"])) & (pl.col("s") < _morning(pl.col("k")))
        early = df.select(out.fill_null(False)).to_series().to_numpy()
    return _first_row(dates, k, early, at)


def files(rel: str) -> list[str]:
    """The files that a pattern, a folder or a path relative to the data root stands for."""
    root = Path(config.DATA_DIR)
    if any(ch in rel for ch in "*?["):
        found = root.glob(rel)
    elif (root / rel).is_dir():
        found = (root / rel).rglob("*.parquet")
    else:
        return [rel]
    return sorted(g.relative_to(root).as_posix() for g in found if g.is_file()) or [rel]


def rule_for(path, names: Sequence[str]) -> tuple[str, Table]:
    """(path, rule) of a table, or of several files with the same rule (a list, a folder or a
    pattern), whose columns are ``names``. An error where no row says when it was known."""
    rels = [relative(x) for x in (path if isinstance(path, list | tuple) else [path])]
    found = {g: table_of(g, names) for rel in rels for g in files(rel)}
    rules = set(found.values())
    if len(rules) > 1:
        raise ValueError(f"{rels[0]}: these files have different rules of timing: read them one by one")
    t = next(iter(rules))
    if t is None or (t.known or t.stamp) not in names:
        raise ValueError(f"{rels[0]} has no date of knowledge: join it to a table that has one")
    return next(iter(found)), t


def dated(lf: pl.LazyFrame, t: Table, at: str) -> pl.LazyFrame:
    """A table with ``_first``, the first day (weekends included) whose decision ``at`` may use the
    row. Columns of ``Table.late`` are empty where their date is missing."""
    one, schema, stamp = pl.duration(days=1), lf.collect_schema(), ""
    lf = lf.with_columns(pl.when(pl.col(by).is_not_null()).then(pl.col(c)).alias(c)
                         for cols, by in t.late for c in cols if c in schema and c != by)  # fmt: skip
    if t.rule == "report":  # (the day is the decision's own: out before its time)
        from veyra.research import fund_ontime

        return fund_ontime.on_time(lf, at).rename({"_day": "_first"})
    if t.lookup and t.lookup[0] in schema:
        col, table, key = t.lookup
        src, stamp = table_of(table).stamp, "_stamp"
        times = pl.scan_parquet(config.DATA_DIR / table).select(
            pl.col(key).alias(col), pl.col(src).alias(stamp)).unique(col)  # fmt: skip
        lf = lf.join(times, on=col, how="left", maintain_order="left")
        schema = lf.collect_schema()
    lf = lf.with_columns(_known(t, schema, stamp, at).alias("_first"))
    if at == "open":
        early = _early(t, schema, pl.col("_first"), stamp)
        lf = lf.with_columns(pl.when(early).then("_first").otherwise(pl.col("_first") + one).alias("_first"))
    return lf.drop(stamp) if stamp else lf


def _dates_of(rels: list[str], names: list[str]) -> Table | None:
    """The rule of a table (``rels``: its files), None when nothing says when its rows were known."""
    try:
        _, t = rule_for(rels, names)
    except ValueError:
        return None
    return None if t.rule and not set(_needs(t)) - set(t.lookup[:1]) <= set(names) else t


def without(lf: pl.LazyFrame, rels: list[str], at: str,
            late: Callable[[pl.Expr], pl.Expr]) -> pl.LazyFrame:  # fmt: skip
    """A table (``rels``: its files) without the rows, and the values of ``Table.late``, for whose first day
    ``late`` is true (``real_leak``). As it is when no row says when it was known."""
    names = lf.collect_schema().names()
    if (t := _dates_of(rels, names)) is None:
        return lf
    out, day = dated(lf, t, at), pl.duration(days=1)
    return out.filter(~late(pl.col("_first")).fill_null(False)).with_columns(
        pl.when(~late(pl.col(by).cast(pl.Date) + day)).then(pl.col(c)).alias(c)
        for cols, by in t.late for c in cols if c in names and by in names).select(names)  # fmt: skip


def late_days(dates: np.ndarray, rels: list[str], at: str) -> np.ndarray:
    """Per session, how many rows of a table (``rels``: its files) have a date or a time on it in any
    column, and count from the next session on: who goes by that column uses them too early."""
    lf, d = pl.scan_parquet([config.DATA_DIR / r for r in rels]), dates.astype("datetime64[D]")
    s, n = lf.collect_schema(), np.zeros(len(d), dtype=np.int64)
    if (t := _dates_of(rels, s.names())) is None:
        return n
    days = [(pl.col(c) if x == pl.Date else _new_york(c, x, t.ny).dt.date()).alias(f"_{c}")
            for c, x in s.items() if x == pl.Date or isinstance(x, pl.Datetime)]  # fmt: skip
    e = dated(lf, t, at).select("_first", *days).group_by(pl.all()).len().collect(engine="streaming")
    first = np.searchsorted(d, e["_first"].to_numpy().astype("datetime64[D]"))
    ok = e["_first"].is_not_null().to_numpy() & (first > 1) & (first < len(d))
    e, c = e.filter(pl.Series(ok)), first[ok] - 1
    hit = np.zeros(len(c), dtype=bool)
    for name in e.columns[1:-1]:
        x = e[name].to_numpy().astype("datetime64[D]")
        hit |= (x > d[c - 1]) & (x <= d[c])
    np.add.at(n, c[hit], e["len"].to_numpy()[hit])
    return n


def events(p, at: str, path, columns: Sequence[str] = (), where: pl.Expr | None = None) -> pl.DataFrame:
    """The rows of a table with the session from which on an alpha may use them: see
    ``Ctx.events``."""
    paths = list(path) if isinstance(path, list | tuple) else [path]
    for rel in map(relative, paths):
        if not _TABLES_IN.match(rel):
            raise ValueError(f"{rel}: the tables are in clean/, raw/ and universe/")
    lf = pl.scan_parquet([config.DATA_DIR / relative(x) for x in paths] if len(paths) > 1
                         else config.DATA_DIR / relative(paths[0]))  # fmt: skip
    names = lf.collect_schema().names()
    rel, t = rule_for(paths, names)
    slow = {c: by for cols, by in t.late for c in cols}
    asked = where.meta.root_names() if where is not None else []
    columns = list(dict.fromkeys(columns)) or [c for c in names if c not in slow]
    for c in (*columns, *asked):
        if c not in names:
            raise KeyError(f"{rel} has no column {c!r}; it has {', '.join(names)}")
    ids = [c for c in ("security_id", "src_id", "dst_id") if c in names]
    mine = pl.DataFrame({"_id": pl.Series(p.ids, dtype=pl.String),
                         "_n": np.arange(len(p.ids), dtype=np.int64)})  # fmt: skip
    for c in ids:
        lf = lf.filter(pl.col(c).is_in(mine["_id"].implode()))
    need = [*columns, *asked, *ids, *(c for c in _needs(t) if c in names)]
    lf = dated(lf.select(list(dict.fromkeys(need))), t, at)
    if where is not None:
        lf = lf.filter(where)
    # of a session table, only what the decision of the day itself knows: from that day on
    today = [c for c in (*columns, *asked) if c not in (t.known, "security_id", "ticker")]
    if t.rule == "day" and today and all(known_same_day(c, at) for c in today):
        lf = lf.with_columns(pl.col(t.known).cast(pl.Date).alias("_first"))
    for by in {slow[c] for c in (*columns, *asked) if c in slow}:
        lf = lf.with_columns(pl.max_horizontal("_first", pl.col(by) + pl.duration(days=1)).alias("_first"))
    last = np.asarray(p.dates[-1]).astype("datetime64[D]").item()
    df = lf.filter(pl.col("_first") <= last).collect()
    days = np.asarray(p.dates).astype("datetime64[D]")
    df = df.with_columns(pl.Series("_t", np.searchsorted(days, _days(df["_first"])), dtype=pl.Int64))
    for c, n in zip(ids, ("_i",) if ids == ["security_id"] else ("_i", "_j", "_k"), strict=False):
        df = df.with_columns(
            pl.col(c).replace_strict(mine["_id"], mine["_n"], return_dtype=pl.Int64).alias(n)
        )
    new = [c for c in ("_t", "_i", "_j", "_k") if c in df.columns]
    return df.select(*columns, *new)


# --------------------------------------------------------------------------- arrays of each kind
# ``ctx.news_count`` and ``ctx.macro`` (``ctx.fund``: ``fund_ontime``): the arrays of the library have
# on row t what was out by 15:30 of t. These have what was out by the decision (no series of FRED
# comes out between 15:30 and 15:45).


def news_count(p, at: str, max_tickers: int = 3) -> np.ndarray:
    """(T, N) number of Benzinga articles about a stock since the last decision: row t has those
    that count from the decision of t on. Only articles that name at most ``max_tickers`` stocks;
    0 where there are none, NaN before the archive (May 2009)."""
    e = events(p, at, "clean/benzinga/news_tickers.parquet", ["id", "n_tickers"])
    e = e.filter(pl.col("n_tickers") <= max_tickers).group_by("id", "_i").agg(pl.col("_t").min())
    e = e.group_by("_t", "_i").agg(pl.len().alias("n"))
    x = np.zeros(p.ret.shape, dtype=p.ret.dtype)
    x[e["_t"].to_numpy(), e["_i"].to_numpy()] = e["n"].to_numpy()
    x[: np.searchsorted(p.dates, np.datetime64("2009-05-01"))] = np.nan
    return x


def macro(dates: np.ndarray, at: str, series_id: str, lag: int = 0,
          backfill: bool | None = None) -> np.ndarray:  # fmt: skip
    """(T,) the latest value of a FRED series that the decision of each session knows
    (``veyra.macro.asof``, which has the arguments; that gives what is out at 15:30)."""
    from veyra.macro import asof as A

    v = None
    if at == "open":
        v = A.load(series_id)
        t, one = table_of("clean/macro/vintages.parquet"), pl.duration(days=1)
        v = v.with_columns(
            pl.when(_early(t, v.schema, pl.col(c), ends=c == "known_end")).then(pl.col(c))
            .otherwise(pl.col(c) + one).alias(c)
            for c in ("known", "known_est", "known_end") if c in v.columns
        )  # fmt: skip
    days = pl.Series(np.asarray(dates).astype("datetime64[D]")).cast(pl.Date)
    got = A.asof(series_id, days, lag=lag, backfill=backfill, vintages=v)["value"]
    return got.cast(pl.Float64).fill_null(np.nan).to_numpy()
