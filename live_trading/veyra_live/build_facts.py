"""What the event trades need for one session: ``python -m veyra_live.build_facts [--session 2027-01-04]``.

Run it after the norms of that session: it takes their names and the clean bars they left. ``facts_tables.py`` reads the four
parts, and each is made on its own: one that fails is reported and costs only its trade.

- ``pins`` (UD-03): the table of pinned stocks, by ``facts_pinned.build``.
- ``brokers`` (EV129): who had an analyst headline on each name in the 252 sessions before. From research's table,
  and from Massive for the days after it, which ``build_links.new_articles`` keeps for both programs: number, time, tickers and
  broker of an article, no text. Names go by the ticker of the article's day.
- ``paid`` (EV34): the last cash dividends of each name. Not from Massive's list but from the clean bars, where research's
  own cleaning has already settled currency, ticker and whose dividend it is: two years of them, the last one before that
  from research's bars, and today's from the norms.
- ``papers`` (LW-01, FI-13): the releases and reports of the last weeks, by ``facts_store.FilingFacts``. Every company's page is
  read again, which closes any gap that the days before left. What is not done within ``--minutes`` goes on in the next run.

Not before 22:15 New York time: EDGAR's index of the day, which the pins need, comes at about 22:10. A second run asks only for
what is missing.

An offline tool: it imports ``veyra``, and writes nothing into research's folders. The exit code is 1 if a part failed.
"""

from __future__ import annotations

import argparse
import json
import logging
import time
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock

import polars as pl

from veyra.qa import nyse_calendar as cal

from . import build_links as L
from . import facts as F
from . import facts_pinned, facts_reports, supervise
from . import facts_tables as T
from . import norms as N
from .facts_store import FilingFacts
from .news import norm_ticker
from .settings import NY, ROOT, research_keys

log = logging.getLogger(__name__)

MINUTES = 45.0  # for the papers; the first run needs more
AT_ONCE = 4  # requests to the SEC under way; ``edgar.py`` limits how many go out in a second
PAGE_AGE = timedelta(hours=8)  # a company's page is not read again within this, so that a second run goes on where the first ended
ROUND = 60.0  # seconds between two looks at how many old reports are still wanted
PAUSE = 30.0  # seconds before the companies' pages that did not come are asked for again
LOST = 0.02  # of the companies or filings may be unread: each costs only trades in its own name


class Night:
    """The names and clean bars of the norms of ``session``."""

    def __init__(self, session: date, minutes: float = MINUTES) -> None:
        file = N.MARKET / "clean.parquet"
        if (of := pl.read_parquet_metadata(file).get("session")) != str(session):
            raise ValueError(f"the clean bars are those of {of}: build the norms of {session} first")
        self.session, self.minutes = session, minutes
        self.bars = pl.read_parquet(file)
        self.days = [*self.bars["date"].unique().sort(), session]
        x = pl.read_parquet(N.norms_path(session), columns=["security_id", "ticker", "rank", "dps", "ciks"])
        self.names = x.filter(pl.col("rank") >= 0)

    # ---- the parts

    def pins(self) -> str:
        early = cal.early_closes(self.days[0].year, self.session.year)
        ciks = dict(self.names.select("security_id", "ciks").iter_rows())
        bars = self.bars.filter(pl.col("security_id").is_in(list(ciks)))
        x = facts_pinned.build(self.session, bars, self.days, early, ciks)
        return f"{x.height} stocks, {x['paper'].sum()} by paper, {x['tape'].sum()} by tape"

    def brokers(self) -> str:
        first, last = (datetime.combine(self.days[k], clock(16), tzinfo=NY) for k in (-F.BACK - 2, -2))
        minute = timedelta(minutes=1)  # an article is known one after it appeared
        old = pl.scan_parquet(L.RATINGS).filter(pl.col("broker") != "").select("security_id", "ny", "broker").collect()
        # the same start as in ``build_links``, for the articles are kept once
        news = pl.scan_parquet(L.BASE / "clean" / "benzinga" / "news_tickers.parquet")
        after = news.select(pl.col("published").max()).collect().item()
        if after < last:
            old = pl.concat([old, self._named(L.new_articles(after, last.astimezone(UTC))).cast(dict(old.schema))])
        lo, hi = (t.replace(tzinfo=None) - minute for t in (first, last))
        x = old.filter(pl.col("ny") > lo, pl.col("ny") <= hi, pl.col("security_id").is_in(self.names["security_id"].implode()))
        x = x.select("security_id", "broker").unique().sort("security_id", "broker")
        if not x.height:
            raise ValueError("no analyst headline in a year")
        N._write(x, T.path("brokers", self.session))
        return f"{x.height} brokers of {x['security_id'].n_unique()} names"

    def _named(self, articles: pl.DataFrame) -> pl.DataFrame:
        """The brokers' articles on one stock, by security."""
        x = articles.filter(pl.col("broker") != "")
        x = x.select("broker", ny=pl.col("published").dt.convert_time_zone(NY.key).dt.replace_time_zone(None),
                     ticker=pl.Series([norm_ticker(t[0]) for t in x["tickers"]], dtype=pl.String))  # fmt: skip
        x = x.join(L.tickers(self.names), on="ticker")
        x = x.filter(pl.col("ny").dt.date().is_between("start_date", "end_date"))
        return x.select("security_id", "ny", "broker")

    def paid(self) -> str:
        ids = pl.col("security_id").is_in(self.names["security_id"].implode())
        rows = pl.col("security_id"), pl.col("date").alias("ex"), pl.col("dividend").alias("usd")
        first = self.days[0]  # its bar also got the dividends of the months before, so it is taken from research
        new = self.bars.filter(ids, pl.col("dividend") > 0, pl.col("date") > first).select(rows)
        files = [f for y in range(2004, first.year + 1) for f in (ROOT / "data" / "clean" / "bars" / str(y)).glob("*.parquet")]
        old = pl.scan_parquet(files).filter(ids, pl.col("dividend") > 0, pl.col("date") <= first).select(rows)
        old = old.sort("ex").group_by("security_id").agg(pl.all().last()).collect()
        today = self.names.filter(pl.col("dps") > 0).select("security_id", ex=pl.lit(self.session), usd="dps")
        x = pl.concat([y.select(list(T.PAID)).cast(T.PAID) for y in (old, new, today)]).sort("security_id", "ex")
        if not new.height:
            raise ValueError("no dividend in two years")
        N._write(x, T.path("paid", self.session))
        return f"{x.height} dividends of {x['security_id'].n_unique()} names, {old.height} of them up to {first}"

    def papers(self) -> str:
        end = time.monotonic() + 60 * self.minutes
        ciks = {c for cs in self.names["ciks"] for c in cs}
        f = FilingFacts(ciks, at_once=AT_ONCE)
        try:
            failed = f.catch_up(PAGE_AGE)
            for _ in range(2):  # it asks only for those that failed: after a refusal the SEC does not answer for a while
                if failed:
                    time.sleep(PAUSE)
                    failed = f.catch_up(PAGE_AGE)
            left = f.wanted()
            while left and time.monotonic() < end:
                f.poll(min(ROUND, end - time.monotonic()))
                if (now := f.wanted()) >= left:  # only those that fail are left
                    break
                left = now
            left, releases, reports = f.wanted(), len(f.releases()), sum(r.c is not None for r in f.reports())
        finally:
            f.close()
        lacks = []
        if len(failed) > LOST * len(ciks):
            lacks.append(f"the pages of {len(failed)} of {len(ciks)} companies did not come")
        if left > LOST * (left + releases):
            lacks.append(f"{left} filings are not read yet")
        if reports < facts_reports.BEFORE:
            lacks.append(f"only {reports} reports to compare with, {facts_reports.BEFORE} are needed")
        file = T.path("papers", self.session)
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps({"lacks": "; ".join(lacks)}), encoding="utf-8")
        if lacks:
            raise ValueError("; ".join(lacks))
        return f"{releases} releases and {reports} reports with figures, {left} not read, {len(failed)} companies without a page"


PARTS: dict[str, Callable[[Night], str]] = {
    "brokers": Night.brokers, "paid": Night.paid, "pins": Night.pins, "papers": Night.papers}  # fmt: skip


def build(night: Night) -> tuple[dict[str, str], bool]:
    """Every part with what it has and how long it took, and whether all are there."""
    out, good = {}, True
    for part, make in PARTS.items():
        t0 = time.monotonic()
        try:
            said = make(night)
        except Exception as e:  # noqa: BLE001 - the other parts are still wanted
            log.exception("%s of %s", part, night.session)
            said, good = f"FAILED: {type(e).__name__}: {e}", False
        out[part] = f"{said} ({time.monotonic() - t0:.0f} s)"
    return out, good


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    research_keys()
    logging.getLogger("httpx").setLevel(logging.WARNING)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", type=date.fromisoformat, help="default: the next session")
    ap.add_argument("--minutes", type=float, default=MINUTES, help="at most, for the releases and reports")
    args = ap.parse_args()
    session = args.session or N.next_session()
    if session < datetime.now(NY).date():
        raise SystemExit("past sessions are not built: the rules must not run on them")
    supervise.alone(supervise.TABLES)
    said, good = build(Night(session, args.minutes))
    print(json.dumps({"session": str(session), **said}, indent=1))
    raise SystemExit(0 if good else 1)


if __name__ == "__main__":
    main()
