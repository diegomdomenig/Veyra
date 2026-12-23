"""Research's raw tables of 2011-2021, read with the live readers of facts: what ``replay_events.py`` feeds to the live rules."""

from __future__ import annotations

import gzip
import json
import math
from bisect import bisect_left
from collections import Counter, defaultdict
from collections.abc import Sequence
from concurrent.futures import ProcessPoolExecutor
from datetime import date, datetime, timedelta
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

import polars as pl
import pyarrow.parquet as pq

from veyra.intraday import trade_buckets
from veyra.qa import nyse_calendar
from veyra.research.intraday import bars as B
from veyra.sec import events as SE
from veyra.sec import insider

from . import facts as F
from . import facts_pinned as P
from . import facts_releases as FR
from . import facts_reports as FP
from . import news as N
from . import replay as R
from .model import NewsEvent, Norm
from .settings import NY, ROOT

R3 = R.R3
CLEAN = ROOT / "data" / "clean"
SEC = CLEAN / "sec"
WORKERS = 3
FIRST_READ = date(2010, 12, 25)  # research's events start here


def noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=NY)


@lru_cache(maxsize=1)
def calendar() -> list[date]:
    """The last session of 2010 and every one of 2011-2021."""
    x = pl.scan_parquet([R3 / "days" / f"{y}.parquet" for y in range(2011, R.LAST + 1)])
    x = x.select(pl.col("date").unique().sort()).collect()["date"]
    return [date(2010, 12, 31), *x.to_list()]


@lru_cache(maxsize=1)
def early() -> list[date]:
    return sorted(nyse_calendar.early_closes(2010, R.LAST))


def names(y: R.Year, s: date) -> dict[str, Norm]:
    return {r["security_id"]: R.norm(r) for r in y.table.filter(pl.col("date") == s).iter_rows(named=True)}


@lru_cache(maxsize=1)
def _owners() -> pl.DataFrame:
    return insider.security_map().rename({"issuer_cik": "cik"})


def owned(x: pl.DataFrame, day: str) -> pl.DataFrame:
    """Rows of ``cik`` for the securities it stood for on ``day``, a column."""
    lo, hi = pl.col("lo"), pl.col("hi")
    x = x.join(_owners(), on="cik")
    return x.filter(lo.is_null() | (pl.col(day) >= lo), hi.is_null() | (pl.col(day) <= hi)).drop("lo", "hi")


# --------------------------------------------------------------------------- headlines: EV34, EV129


@lru_cache(maxsize=4)
def articles(year: int) -> list[SimpleNamespace]:
    """The year's dividend and analyst articles as the feed would keep them, by time. ``tickers`` are securities."""
    day = pl.col("published").dt.date()
    win = (pl.col("published").dt.year() == year) & day.is_between(FIRST_READ, date(R.LAST, 12, 31))
    of = pl.col("channels").list.eval(pl.element().is_in([*F.RATED, "dividends"])).list.any()
    x = pl.scan_parquet(CLEAN / "benzinga" / "news.parquet").filter(win & of)
    x = x.select("id", "published", "last_updated", "title", "channels", "tickers")
    t = pl.scan_parquet(CLEAN / "benzinga" / "news_tickers.parquet").filter(win & pl.col("security_id").is_not_null())
    x = x.join(t.group_by("id").agg("security_id"), on="id").sort("published", "id").collect()
    out = []
    for i, at, updated, title, channels, tickers, ids in x.iter_rows():
        raw = {"benzinga_id": i, "published": at.isoformat(), "last_updated": updated and updated.isoformat(),
               "title": title, "channels": channels, "tickers": tickers}  # fmt: skip
        a = vars(N.read_article(raw)) | F.headline(raw) | {"tickers": tuple(ids)}
        out.append(SimpleNamespace(**a))
    return out


def who(ticker: str, _: date) -> str:
    return ticker


@lru_cache(maxsize=1)
def paid() -> F.Paid:
    x = pl.scan_parquet([R3 / "days" / f"{y}.parquet" for y in range(2011, R.LAST + 1)])
    return F.paid_by(x.filter(pl.col("div") > 0).select("security_id", "date", "div").collect().iter_rows())


def compare_headlines(days: Sequence[date]) -> dict[str, int]:
    """How many facts of the headlines of those days are the same in research's tables, and how many are not. Research keeps
    no table of levels, so its own function reads them from the same titles."""
    from veyra.research.intraday.rules._ratings import level

    x = pl.scan_parquet(R3 / "events_more.parquet").filter(pl.col("kind") == "+div", pl.col("session").is_in(days))
    x = x.select("ref", "security_id", "tag", "side", "value").collect()
    theirs = {("dividend", int(r), i): (t, s, v) for r, i, t, s, v in x.iter_rows()}
    x = pl.scan_parquet(R3.parent / "r2_earnings" / "analyst_articles.parquet").filter(pl.col("ny").dt.date().is_in(days))
    x = x.select("id", "security_id", "broker", "action").collect()
    titles = pl.scan_parquet(CLEAN / "benzinga" / "news.parquet").filter(pl.col("id").is_in(x["id"].implode()))
    levels = {i: level(t) for i, t in titles.select("id", "title").collect().iter_rows()}
    theirs |= {("rating", k, i): (b, a, levels[k]) for k, i, b, a in x.iter_rows()}

    ours = {}
    for year in sorted({y for d in days for y in (d.year - 1, d.year)}):
        for e in F.dividend_events(articles(year), who, paid()):
            ours["dividend", int(e.ref), e.security_id] = e.tag, e.side, None if math.isnan(e.value) else round(e.value, 9)
        ours |= {("rating", a.id, i): (a.broker, a.action, a.level) for a in articles(year) for i in a.tickers}
    out = Counter()
    for key, (*said, last) in theirs.items():
        said.append(round(last, 9) if isinstance(last, float) else last)
        out[f"{key[0]}: {'same' if ours.get(key) == tuple(said) else 'other'}"] += 1
    return dict(out)


# --------------------------------------------------------------------------- pinned stocks: UD-03


@lru_cache(maxsize=1)
def papers() -> pl.DataFrame:
    """The merger papers of 2011-2021 out of EDGAR's indexes, by security. Whom a tender offer is about is research's
    word: it read the pages of only some."""
    index = pl.concat([pl.read_parquet(SE._index_path(f"{y}Q{q}"), columns=list(P.INDEX))
                       for y in range(2010, R.LAST + 1) for q in range(1, 5)])  # fmt: skip
    index = index.filter(pl.col("form").is_in(P.PROXY + P.TENDER + P.SHARES)).unique()
    x = pl.scan_parquet(SE.EVENTS_PATH).filter(pl.col("accn").is_in(index["accn"].implode()))
    x = x.with_columns(about=pl.when(pl.col("role") == "subject").then("cik"))
    headers = x.group_by("accn").agg(pl.col("accepted").first(), subject=pl.col("about").drop_nulls().unique())
    x = owned(P.papers(index, headers.collect(), early()), "known")
    return x.filter(pl.col("known") >= date(R.FIRST - 1, 6, 1)).select("security_id", "known")


def _bars(*columns: str) -> pl.LazyFrame:
    """The clean daily bars of 2011-2021."""
    x = pl.scan_parquet([CLEAN / "bars" / str(y) / "*.parquet" for y in range(R.FIRST - 1, R.LAST + 1)])
    return x.select("security_id", "date", "close", "dollar_volume", *columns)


@lru_cache(maxsize=1)
def bars() -> pl.DataFrame:
    """Those of the stocks that could be pinned at all: with a paper or a jump."""
    ids = pl.concat([papers()["security_id"], still()["security_id"]]).unique()
    return _bars("high", "low", "ret").filter(pl.col("security_id").is_in(ids.implode())).collect()


@lru_cache(maxsize=1)
def still() -> pl.DataFrame:
    """The jumps from 2012 on, where research begins, that stood still, by its 5-minute buckets of trades."""
    j = P.jumps(_bars("ticker", "open", "split_factor").collect()).filter(pl.col("date") >= date(R.FIRST, 1, 1))
    out = []
    for y in range(R.FIRST, R.LAST + 1):
        x = trade_buckets.scan([y]).filter(pl.col("bucket").is_between(6, 11), pl.col("high").is_not_null())
        x = x.select("security_id", "high", "low", date="session_date").join(j.lazy(), on=["security_id", "date"])
        out.append(x.group_by("security_id", "date").agg("high", "low").collect())
    x = pl.concat(out)
    ok = [P.stood_still(zip(h, q, strict=True)) for h, q in x.select("high", "low").iter_rows()]
    return x.filter(pl.Series(ok)).select("security_id", "date")


@lru_cache(maxsize=1)
def _bars_for(year: int) -> pl.DataFrame:
    return bars().filter(pl.col("date").is_between(date(year, 1, 1) - timedelta(days=P.WINDOW), date(year, 12, 31)))


def table(s: date) -> pl.DataFrame:
    """The pinned stocks of a session as the live builder finds them."""
    return P.pinned(_bars_for(s.year), papers(), still(), calendar(), s)


def pins(y: R.Year, s: date) -> dict[str, P.Pin]:
    x = table(s)
    half = _half(y)
    i = y.d[s] - 1
    out = {}
    for name, s10, paper, tape in x.iter_rows():
        q = float("nan")  # research has no yesterday on the first session of a year
        if i >= 0 and name in half.where:
            j = half.where[name]
            c = half.close.get((y.sessions[i], name)) or 0
            q = P.lean(zip(half.volume[i, 72:78, j].tolist(), half.vwap[i, 72:78, j].tolist(), strict=True), c)
        out[name] = P.Pin("+".join(k for k, v in (("paper", paper), ("tape", tape)) if v), s10, q)
    return out


@lru_cache(maxsize=1)
def _half(y: R.Year) -> SimpleNamespace:
    b = B.load_year(y.sessions[0].year, fields=("volume", "vwap"))
    close = {(d, k): c for d, k, c in y.table.select("date", "security_id", "close").iter_rows()}
    return SimpleNamespace(volume=b.volume, vwap=b.vwap, where={k: j for j, k in enumerate(b.ids)}, close=close)


# --------------------------------------------------------------------------- filings: LW-01, FI-13


@lru_cache(maxsize=1)
def securities() -> dict[str, list[tuple[str, date, date]]]:
    """By CIK the securities and the days between which its filings count for them, as in ``r4_calls``. A CIK without dates
    counts for none."""
    out = defaultdict(list)
    x = pl.read_parquet(SEC / "security_ciks.parquet").select(
        "cik", "security_id", pl.col("first") - pl.duration(days=400), pl.col("last") + pl.duration(days=100))  # fmt: skip
    for cik, i, a, z in x.unique(maintain_order=True).iter_rows():
        out[cik] += [(i, a, z)] if a and z else []
    return dict(out)


def _releases(year: int) -> list[FR.Release]:
    items = pl.scan_parquet(SEC / "filings.parquet").filter(
        pl.col("form") == "8-K", pl.col("items").fill_null("").str.contains("2.02", literal=True)).select("cik", "accn")
    results, out = set(items.unique().collect().iter_rows()), []
    for x in pq.ParquetFile(SEC / "text" / "sections" / f"year={year}" / "8-K.parquet").iter_batches(
        500, columns=["cik", "accn", "accepted", "text"]
    ):  # a year of texts at once would be gigabytes
        out += [FR.of_text(accn, cik, at, text or "") for cik, accn, at, text in pl.from_arrow(x).iter_rows()
                if at and (cik, accn) in results]  # fmt: skip
    return out


@lru_cache(maxsize=1)
def releases() -> list[FR.Release]:
    """The releases of 2010-2021 from research's texts, which it cut out of the same submissions (381 of 382 by
    our own reader have the same words; the other is a PDF)."""
    with ProcessPoolExecutor(WORKERS) as pool:
        return [r for x in pool.map(_releases, range(R.FIRST - 2, R.LAST + 1)) for r in x]


def calls(s: date) -> dict[str, list[FR.Release]]:
    """The releases of each security that name a call of that day or the evening before."""
    return _calls_by_day().get(s, {})


@lru_cache(maxsize=1)
def _calls_by_day() -> dict[date, dict[str, list[FR.Release]]]:
    cal, out = calendar(), defaultdict(lambda: defaultdict(list))
    for r in releases():
        if r.start and r.start.date() <= cal[-1]:
            filed = r.at.astimezone(NY).date()
            for i, a, z in securities().get(r.cik, ()):
                if a <= filed <= z:
                    for s in cal[bisect_left(cal, r.start.date()) :][:2]:
                        out[s][i].append(r)
    return out


def _reports_of(path: Path) -> list[FP.Report]:
    cik = path.name[3:13]
    order = _accepted().get(cik)
    if not order:
        return []
    at = {a: t for a, t, _ in order}
    form = {a: f for a, _, f in order}
    got = FP.accruals(json.loads(gzip.decompress(path.read_bytes())), at)
    return [FP.Report(a, cik, form[a], at[a], end, c) for a, (end, c) in got.items()]


@lru_cache(maxsize=1)
def _accepted() -> dict[str, list[tuple[str, datetime, str]]]:
    x = pl.scan_parquet(SEC / "filings.parquet").filter(pl.col("form").is_in(FP.FORMS), pl.col("accepted").is_not_null())
    out = defaultdict(list)
    for cik, *rest in x.select("cik", "accn", "accepted", "form").unique(["cik", "accn"]).collect().iter_rows():
        out[cik].append(tuple(rest))
    return dict(out)


@lru_cache(maxsize=1)
def reports() -> list[FP.Report]:
    """The reports of 2009-2021 of companies that were ever in the universe by then, under all their CIKs, from the SEC's
    tables."""
    x = pl.scan_parquet([R3 / "days" / f"{y}.parquet" for y in range(R.FIRST - 1, R.LAST + 1)])
    ever = x.filter("member").select("security_id").unique()
    x = pl.scan_parquet(SEC / "security_ciks.parquet").join(ever, on="security_id", how="semi")
    ciks = x.select(pl.col("cik").unique().sort()).collect()["cik"]
    files = [f for c in ciks if (f := ROOT / "data" / "raw" / "sec" / "companyfacts" / f"CIK{c}.json.gz").exists()]
    with ProcessPoolExecutor(WORKERS) as pool:
        out = [r for x in pool.map(_reports_of, files, chunksize=20) for r in x]
    return [r for r in out if r.at.year <= R.LAST]


@lru_cache(maxsize=1)
def _listed() -> dict[str, date]:
    x = pl.read_parquet(SEC / "security_ciks.parquet").group_by("security_id").agg(pl.col("first").min())
    return dict(x.iter_rows())


def reports_begin(security_id: str) -> date:
    """From when on research gives a stock the reports of its company (``r3_events_more._by_security``): 400 days before the
    first month its list has them together, which for some names is years late. The live map has no such gap."""
    return _listed()[security_id] - timedelta(days=400)


@lru_cache(maxsize=1)
def report_events() -> list[NewsEvent]:
    return FP.late_events(reports(), releases(), {c: [i for i, _, _ in x] for c, x in securities().items()})
