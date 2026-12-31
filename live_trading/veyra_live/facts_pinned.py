"""Which stocks are pinned to a bid, for UD-03: a table for one session, made the night before it.

It follows ``build_pinned`` in research's ``rules/_open6.py``. No agreed price is read anywhere, there or here: a stock counts
as pinned by its paper or by its tape.

- *Paper*: in the last 200 days a merger proxy of the stock's own company (unless that filed an S-4 or F-4 in the 180 days
  before: then it is the buyer), its answer to a tender offer or somebody's tender offer for it. And the ten last daily
  returns scatter by less than 50 bp.
- *Tape*: in the last 250 days it once opened 10% to 150% up and stood still from 10:00 to 10:30, under 60 bp from top to
  bottom, and since then no day had a range over 2.5%.

A bid that is raised or called off shows in the same way, by a day with a wide range, which ends the tape; paper ends with the
scatter of the returns, up to ten sessions later. So for a day or two after a broken deal a stock can still be pinned
here, as in research; what keeps the order back then is its own news (``decide_events.pinned``).

**Sources.** Daily bars: those ``norms.py`` has cleaned, 300 days back. The filings: EDGAR's daily index, there at about 22:10
New York time, and one small page per filing for the time of its acceptance and whom it is about. The half hours of 10:00 and
15:30: Massive's bars. What does not answer raises: then there is no table, and no order of UD-03.
"""

from __future__ import annotations

import gzip
import logging
import math
import re
from collections.abc import Collection, Iterable, Mapping, Sequence
from datetime import date, datetime, timedelta
from datetime import time as clock
from pathlib import Path
from typing import NamedTuple

import polars as pl

from . import edgar
from . import prices as px
from .edgar import SEC
from .settings import LIVE, NY

log = logging.getLogger(__name__)

HERE = LIVE / "pinned"
PROXY = ("PREM14A", "DEFM14A", "PREM14C", "DEFM14C")
TENDER = ("SC 14D9", "SC TO-T")
SHARES = ("S-4", "S-4/A", "F-4", "F-4/A")  # who files these pays with its own shares
PAPER_DAYS, TAPE_DAYS, BUYER_DAYS = 200, 250, 180
WINDOW = 300  # calendar days of bars that a session needs
CALM, STILL, WIDE = 0.005, 0.006, 0.025
JUMP = 0.10, 1.5
PRICE, DOLLARS = 5.0, 1e6  # previous close and median of 20 days: more than this
HALF_HOUR = clock(10), clock(10, 30)
LAST_HALF_HOUR = clock(15, 30), clock(16)
QUARTER_LONGEST = 90.0  # seconds; the index of a quarter has several megabytes
INDEX = {"cik": pl.String, "form": pl.String, "filed": pl.Date, "accn": pl.String}
HEADERS = {"accn": pl.String, "accepted": pl.Datetime("us", "UTC"), "subject": pl.List(pl.String)}
PINS = {"security_id": pl.String, "s10": pl.Float64, "paper": pl.Boolean, "tape": pl.Boolean}


class Pin(NamedTuple):
    why: str  # paper, tape or both
    s10: float  # deviation of the ten last daily returns
    lean: float  # the average price of yesterday's last half hour over its close, less 1; NaN: no such half hour, as after a close at 13:00


# --------------------------------------------------------------------------- filings


def read_index(text: str) -> pl.DataFrame:
    """The filings that matter here, one row a party, of a daily index (``master.YYYYMMDD.idx``) or a quarter's (``master.gz``)."""
    if not re.search(r"^CIK\|Company Name\|Form Type\|Date Filed\|File ?[Nn]ame", text, re.M):
        raise ValueError("daily index: unknown layout")
    rows = (x.split("|") for x in text.splitlines() if x.count("|") == 4)
    out = [(c.zfill(10), form, day.replace("-", ""), re.search(r"(\d{10}-\d{2}-\d{6})", file)[1])
           for c, _, form, day, file in rows if form in PROXY + TENDER + SHARES]  # fmt: skip
    x = pl.DataFrame(out, schema=INDEX | {"filed": pl.String}, orient="row")
    return x.with_columns(pl.col("filed").str.to_date("%Y%m%d"))


def from_quarter(text: str, day: date) -> pl.DataFrame:
    """The same of one day, out of the index of its quarter. It raises if that does not reach the day yet."""
    filed = re.findall(r"\|(\d{4}-\d\d-\d\d)\|edgar/", text)
    if not filed or max(filed) < str(day):
        raise ValueError(f"the quarter's index does not reach {day}")
    log.warning("%s out of the quarter's index: %d lines", day, filed.count(str(day)))
    return read_index(text).filter(pl.col("filed") == day)


def read_header(accn: str, doc: str) -> dict:
    """When a filing was accepted, and the companies it is about."""
    at = edgar.header_time(doc.encode())
    if at is None:
        raise ValueError(f"{accn}: no acceptance time")
    about = re.findall(r"<SUBJECT-COMPANY>(.*?)</SUBJECT-COMPANY>", doc, re.S)
    ciks = [m[1].zfill(10) for x in about if (m := re.search(r"<CIK>\s*(\d+)", x))]
    return {"accn": accn, "accepted": at, "subject": list(dict.fromkeys(ciks))}


def papers(index: pl.DataFrame, headers: pl.DataFrame, early: Collection[date]) -> pl.DataFrame:
    """``cik`` of the target and ``known``, the day on which a decision at 15:30 (12:30 before an early close) could know it, for
    each paper with a header. Research has the evening's filings a day later than one would think, and so have we."""
    wall = pl.col("accepted").dt.convert_time_zone("America/New_York")
    cutoff = pl.when(wall.dt.date().is_in(list(early))).then(clock(12, 30)).otherwise(clock(15, 30))
    day = wall.dt.date() + pl.when(wall.dt.time() < cutoff).then(pl.duration(days=0)).otherwise(pl.duration(days=1))
    x = index.join(headers, on="accn").with_columns(known=pl.max_horizontal(day, "filed"))
    buyers = index.filter(pl.col("form").is_in(SHARES)).select("cik", s4="filed")
    proxy = x.filter(pl.col("form").is_in(PROXY))
    before = pl.col("s4").is_between(pl.col("filed") - pl.duration(days=BUYER_DAYS), pl.col("filed"))
    bought = proxy.join(buyers, on="cik").filter(before).select("accn", "cik")
    proxy = proxy.join(bought, on=["accn", "cik"], how="anti")
    tender = x.filter(pl.col("form").is_in(TENDER)).drop("cik").explode("subject").rename({"subject": "cik"})
    return pl.concat([y.select("cik", "known") for y in (proxy, tender)]).drop_nulls().unique()


# --------------------------------------------------------------------------- the table


def jumps(bars: pl.DataFrame) -> pl.DataFrame:
    """(``security_id``, ``ticker`` of then, ``date``) of every session that opened 10% to 150% up, of stocks over $5 and $1m
    a day."""
    me = "security_id"
    x = bars.sort(me, "date").with_columns(
        pc=pl.col("close").shift(1).over(me), dv=pl.col("dollar_volume").rolling_median(20).shift(1).over(me)
    )
    return x.filter(
        pl.col("pc") > PRICE, pl.col("dv") > DOLLARS, pl.col("split_factor").fill_null(1) == 1,
        (pl.col("open") / pl.col("pc") - 1).is_between(*JUMP),
    ).select(me, "ticker", "date")  # fmt: skip


def stood_still(bars: Iterable[tuple[float, float]]) -> bool:
    """(high, low) of the 5-minute bars from 10:00 to 10:30: five at least, and hardly any range."""
    x = list(bars)
    return len(x) >= 5 and max(h for h, _ in x) / min(q for _, q in x) - 1 < STILL


def pinned(bars: pl.DataFrame, papers: pl.DataFrame, still: pl.DataFrame, days: Sequence[date], session: date) -> pl.DataFrame:
    """The pinned stocks of ``session`` (``PINS``). ``bars``: clean daily bars, at least ``WINDOW`` days of them;
    what is not before ``session`` is not looked at. ``papers``: (``security_id``, ``known``); ``still``: (``security_id``,
    ``date``) of the jumps that stood still; ``days``: the sessions."""
    me = "security_id"
    b = bars.filter(pl.col("date").is_between(session - timedelta(days=WINDOW), session, closed="left")).sort(me, "date")
    ok = b.group_by(me).agg(
        pl.col("close").last(), dv=pl.col("dollar_volume").tail(20).median(), n=pl.col("dollar_volume").tail(20).count(),
        s10=pl.when(pl.col("ret").tail(10).count() == 10).then(pl.col("ret").tail(10).std()),
    ).filter(pl.col("close") > PRICE, pl.col("dv") > DOLLARS, pl.col("n") == 20)  # fmt: skip
    past = pl.DataFrame({"on": [d for d in days if d < session]}, schema={"on": pl.Date}).sort("on")
    paper = papers.sort("known").join_asof(past, left_on="known", right_on="on", strategy="forward")
    paper = paper.filter(pl.col("on") >= session - timedelta(days=PAPER_DAYS)).select(me).unique()
    tape = still.filter(pl.col("date").is_between(session - timedelta(days=TAPE_DAYS), session, closed="left"))
    wide = b.filter(pl.col("high") / pl.col("low") - 1 > WIDE).group_by(me).agg(over=pl.col("date").max())
    tape = tape.join(wide, on=me, how="left").filter(pl.col("over").is_null() | (pl.col("over") <= pl.col("date")))
    calm = (pl.col("s10") < CALM).fill_null(False)
    return ok.select(
        me, "s10", paper=pl.col(me).is_in(paper[me].implode()) & calm, tape=pl.col(me).is_in(tape[me].implode())
    ).filter(pl.col("paper") | pl.col("tape")).sort(me)  # fmt: skip


def lean(bars: Iterable[tuple[float, float]], close: float) -> float:
    """(shares, average price) of the bars from 15:30 to 16:00 against the day's close."""
    x = [(v, p) for v, p in bars if v > 0 and math.isfinite(p)]
    v = sum(v for v, _ in x)
    return sum(v * p for v, p in x) / v / close - 1 if v and close > 0 else math.nan


# --------------------------------------------------------------------------- fetching


def _bars(symbol: str, day: date, minutes: int, span: tuple[clock, clock]) -> list[dict]:
    a, b = (int(datetime.combine(day, t, tzinfo=NY).timestamp() * 1000) for t in span)
    d = px.get(f"/v2/aggs/ticker/{symbol}/range/{minutes}/minute/{a}/{b - 1}", {"adjusted": "false", "limit": 5000})
    return [x for x in d.get("results") or [] if a <= x["t"] < b]


def _index(day: date, days: Sequence[date]) -> pl.DataFrame:
    url = f"{SEC}/Archives/edgar/daily-index/{day.year}/QTR{(day.month + 2) // 3}/master.{day:%Y%m%d}.idx"
    try:
        return edgar.shared().get(url, lambda a: read_index(a.text), edgar.INDEX_LONGEST)
    except edgar.Absent:
        if not edgar.no_index(day, days):
            raise
        if edgar.shut(day, days):
            return pl.DataFrame(schema=INDEX)
    # EDGAR was closed, or it was open and made no index of the day (29 December 2026): the quarter's tells
    url = f"{SEC}/Archives/edgar/full-index/{day.year}/QTR{(day.month + 2) // 3}/master.gz"
    return edgar.shared().get(url, lambda a: from_quarter(gzip.decompress(a.body).decode("latin-1"), day), QUARTER_LONGEST)


def _filings(days: Sequence[date], ciks: Collection[str]) -> tuple[pl.DataFrame, pl.DataFrame]:
    """The index of every one of ``days`` and the headers of the papers on ``ciks``, each asked for once."""
    x = []
    for d in days:
        path = HERE / "index" / f"{d}.parquet"
        if not path.exists():
            _keep(_index(d, days), path)
        x.append(pl.read_parquet(path))
    index, path = pl.concat(x), HERE / "headers.parquet"
    old = pl.read_parquet(path) if path.exists() else pl.DataFrame(schema=HEADERS)
    # a tender offer is listed under both sides
    want = index.filter(pl.col("form").is_in(PROXY + TENDER), pl.col("cik").is_in(list(ciks)))
    want = want.join(old, on="accn", how="anti").unique("accn").sort("accn")
    page = SEC + "/Archives/edgar/data/{}/{}/{}-index-headers.html"  # most filings before 2014 have none
    new = [edgar.shared().get(page.format(int(c), a.replace("-", ""), a), lambda x, a=a: read_header(a, x.text))
           for c, a in want.select("cik", "accn").iter_rows()]  # fmt: skip
    if new:
        old = pl.concat([old, pl.DataFrame(new, schema=HEADERS)])
        _keep(old, path)
    return index, old


def _still(found: pl.DataFrame) -> pl.DataFrame:
    """Those of the jumps that stood still. Each is looked up once."""
    path = HERE / "jumps.parquet"
    seen = pl.read_parquet(path) if path.exists() else found.clear().with_columns(still=pl.lit(True))
    todo = found.join(seen, on=["security_id", "date"], how="anti")
    new = [(i, t, d, stood_still((x["h"], x["l"]) for x in _bars(t, d, 5, HALF_HOUR))) for i, t, d in todo.iter_rows()]
    if new:
        seen = pl.concat([seen, pl.DataFrame(new, schema=seen.schema, orient="row")])
        _keep(seen, path)
    return seen.filter("still").select("security_id", "date")


def _keep(x: pl.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    x.write_parquet(tmp := path.with_suffix(".tmp"))
    px.swap(tmp, path)


def build(session: date, bars: pl.DataFrame, days: Sequence[date], early: Collection[date],
          ciks: Mapping[str, Collection[str]]) -> pl.DataFrame:  # fmt: skip
    """Fetch what is missing and write the table of ``session``. ``bars`` (of the members), ``days`` and ``early`` (sessions that
    end at 13:00) as ``norms.make`` has them; ``ciks``: the companies of each member, by security."""
    before = [d for d in days if session - timedelta(days=PAPER_DAYS + BUYER_DAYS + 10) <= d < session]
    index, headers = _filings(before, {c for cs in ciks.values() for c in cs})
    who = pl.DataFrame([(i, c) for i, cs in ciks.items() for c in cs], schema=["security_id", "cik"], orient="row")
    told = papers(index, headers, early).join(who, on="cik").select("security_id", "known")
    found = jumps(bars).filter(pl.col("date") >= session - timedelta(days=TAPE_DAYS))
    x = pinned(bars, told, _still(found), days, session)
    x = x.join(bars.filter(pl.col("date") == before[-1]).select("security_id", "ticker", "close"), on="security_id")
    # the average of a minute is (high + low + close) / 3, as in most of research's bars; after a close at 13:00 there are still trades
    half = [math.nan if before[-1] in early else
            lean(((b["v"], (b["h"] + b["l"] + b["c"]) / 3) for b in _bars(t, before[-1], 1, LAST_HALF_HOUR)), c)
            for t, c in x.select("ticker", "close").iter_rows()]  # fmt: skip
    x = x.select(*PINS, lean=pl.Series(half, dtype=pl.Float64))
    _keep(x, HERE / f"{session}.parquet")
    return x


def load(session: date) -> dict[str, Pin]:
    """The session's pinned stocks by security id. Without a file of that day it raises: that is not "none"."""
    x = pl.read_parquet(HERE / f"{session}.parquet")
    return {i: Pin("+".join(k for k, v in (("paper", p), ("tape", t)) if v), s, q)
            for i, s, p, t, q in x.select("security_id", "s10", "paper", "tape", "lean").iter_rows()}  # fmt: skip
