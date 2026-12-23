"""Prices and volumes from Massive while we trade. REST only; symbols are Massive tickers.

Every result carries the time of its data, so the caller can refuse stale ones. A symbol whose
request failed is *missing* from the result, one without a trade has a NaN price: the rules treat
"no pre-market trade" as "no gap", so the two must not be mixed up.
"""

from __future__ import annotations

import json
import logging
import math
import time
from collections.abc import Callable, Iterable, Mapping
from concurrent.futures import ThreadPoolExecutor, wait
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from functools import cache, lru_cache
from pathlib import Path
from typing import NamedTuple

import httpx
import polars as pl

from .model import LAST_OPEN
from .settings import LIVE, MASSIVE_URL, NY, ROOT, secret

log = logging.getLogger(__name__)

OPENS = LIVE / "market" / "opens"  # one file per session, by ticker
TRADES = ROOT / "data" / "clean" / "intraday" / "trades"  # research's table, read only
WORKERS = 24
TIMEOUT = httpx.Timeout(5.0, connect=3.0)
TRIES = 3
LONGEST = 10.0  # seconds for one answer; TIMEOUT only limits the pause between two pieces of it
ONE = 2.0  # seconds for one small answer while we trade; the caller asks again
SNAPSHOT = "/v2/snapshot/locale/us/markets/stocks/tickers"
UNREAD = 0.05  # of the snapshot's records; with more of them that we do not understand, its form has changed
MAX_SPREAD = 0.02  # a wider quote has no usable mid
FAR = 0.02  # a pre-market bar further than this from the quote of now is doubtful
LAG = timedelta(minutes=10)  # and so is one that is older than a trade by more
OPENING_PRINT, OFFICIAL_OPEN = {17, 25}, {16}  # trade condition codes
# those that count for a minute's close (Massive's update rules; one that is not listed does not), and before the open
FOR_CLOSE = frozenset({1, 3, 4, 6, 8, 9, 11, 14, 17, 18, 19, 23, 24, 25, 27, 28, 30, 31, 34, 35, 36, 41, 55})
OUTSIDE = 12  # the code of every trade outside the session
VENUES = {"XNYS": 10, "XNAS": 12, "ARCX": 11, "XASE": 1, "BATS": 19, "IEXG": 15}  # Massive's ids
TEXAS = 23  # Texas Stock Exchange: Massive leaves the exchange of its names empty (December 2026)
OPENS_SCHEMA = {"ticker": pl.String, "price": pl.Float64, "shares": pl.Float64,
                "at": pl.Datetime("us", "UTC")}  # fmt: skip


@dataclass(frozen=True)
class Price:
    price: float  # NaN: no trade
    at: datetime | None  # end of the minute bar, or time of the quote (UTC)


class Bar(NamedTuple):
    start: datetime  # UTC
    open: float
    high: float
    low: float
    close: float
    volume: float


@dataclass(frozen=True, slots=True)
class Snap:
    """One name in the market's snapshot. Each part has a time of its own and can be days old, so a part from
    before the moment :func:`snapshot` was told is NaN or None."""

    bid: float
    ask: float
    quoted: datetime | None
    last: float  # the last trade, if it counts for a bar: odd lots and average prices do not
    traded: datetime | None
    bar: Bar | None  # the last minute with a trade, before the open too
    open: float  # of the regular session: its first trade, which is not always the auction
    high: float
    low: float
    volume: float  # 0: no trade in the session
    before: float  # the previous close as it was traded; our norms' ``ref`` is the one to compare with

    @property
    def mid(self) -> float:
        """NaN where the quote is missing or too wide."""
        m = (self.bid + self.ask) / 2
        return m if 0 <= self.ask - self.bid <= MAX_SPREAD * m else math.nan

    @property
    def price(self) -> Price | None:
        """The mid, else the last minute bar's close. Not the last trade: that can be a late report, such as the
        official close repeated at 20:00."""
        if math.isfinite(self.mid):
            return Price(self.mid, self.quoted)
        return Price(self.bar.close, self.bar.start + MINUTE) if self.bar else None


@dataclass(frozen=True)
class OpeningPrice:
    """What a name costs before the open. ``price`` is research's: the close of its last minute bar before the
    cut-off, NaN if it has not traded."""

    price: float
    at: datetime | None  # the bar's end
    quote: float  # the mid of now, NaN without a usable one
    doubtful: str = ""  # why ``price`` may not be the current one


@dataclass(frozen=True)
class Opening:
    """One opening auction. ``shares`` NaN: none found on a finished session."""

    price: float
    shares: float
    at: datetime | None


MINUTE = timedelta(minutes=1)


@lru_cache(maxsize=1)
def _client() -> httpx.Client:
    key = secret("MASSIVE_API_KEY")
    return httpx.Client(base_url=MASSIVE_URL, timeout=TIMEOUT,
                        # twice: names that hang must not hold up the next batch. Kept open between two rounds
                        limits=httpx.Limits(max_connections=2 * WORKERS, keepalive_expiry=30),
                        headers={"Authorization": f"Bearer {key}"})  # fmt: skip


def get(path: str, params: dict | None = None, tries: int = TRIES, longest: float = LONGEST) -> dict:
    """One GET, tried ``tries`` times on network errors, 429, 5xx and answers that are no answer: Massive can
    say "ERROR" under a 200. The key travels in a header, so it is in no address and no error text."""
    for i in range(tries):
        try:
            end = time.monotonic() + longest
            with _client().stream("GET", path, params=params, timeout=longest) as r:
                if r.status_code != 429 and r.status_code < 500:
                    r.raise_for_status()
                    body = bytearray()
                    for piece in r.iter_bytes():
                        body += piece
                        if time.monotonic() > end:
                            raise httpx.ReadTimeout("too slow")
                    d = json.loads(body)
                    if d.get("status") in ("OK", "DELAYED"):
                        return d
                    why = f"status {d.get('status')}"
                else:
                    why = f"HTTP {r.status_code}"
        except (httpx.TransportError, ValueError) as e:  # ValueError: half an answer
            why = type(e).__name__
        if i + 1 < tries:
            time.sleep(0.5 * 2**i)
    raise ConnectionError(f"Massive {path.split('?')[0]}: {why}")


def pages(path: str, params: dict) -> list[dict]:
    """All results of a paginated endpoint."""
    doc = get(path, params)
    out = list(doc.get("results") or [])
    while doc.get("next_url"):
        doc = get(doc["next_url"])
        out += doc.get("results") or []
    return out


_failed: set = set()  # what did not answer the last time


def _each(f: Callable, items: Iterable, within: float | None = None) -> dict:
    """``f`` of each item at once, for at most ``within`` seconds; what failed or is not done by then is logged and
    left out."""
    items = sorted(dict.fromkeys(items), key=_failed.__contains__)  # those that hang must not go first again
    pool = ThreadPoolExecutor(WORKERS)
    jobs = {pool.submit(f, x): x for x in items}
    done, late = wait(jobs, timeout=within)
    pool.shutdown(wait=False, cancel_futures=True)
    bad = [j for j in done if j.exception()]
    _failed.difference_update(jobs[j] for j in done)
    _failed.update(jobs[j] for j in [*bad, *late])
    if bad or late:
        why = sorted({type(j.exception()).__name__ for j in bad})
        names = [str(jobs[j]) for j in [*bad, *late]][:5]
        log.error("prices: of %d names %d failed %s, %d too slow: %s ...", len(jobs), len(bad), why, len(late), names)
    return {x: v for j, x in jobs.items() if j in done and not j.exception() and (v := j.result()) is not None}


def swap(new: Path, old: Path) -> None:
    """Replace a file, patiently: a virus scanner or another reader may hold it for a moment."""
    for i in range(20):
        try:
            new.replace(old)
            return
        except PermissionError:
            if i == 19:
                raise
            time.sleep(0.5)


def _utc(ns: float) -> datetime:
    return datetime.fromtimestamp(ns / 1e9, UTC)


def _ms(day: date, t: clock) -> int:
    return int(datetime.combine(day, t, tzinfo=NY).timestamp() * 1000)


def _cut(session: date, minute: int) -> datetime:
    """09:30 + ``minute``."""
    return datetime.combine(session, clock(9, 30), tzinfo=NY).astimezone(UTC) + minute * MINUTE


def premarket_last(symbols: Iterable[str], session: date, until: int = LAST_OPEN,
                   within: float | None = None) -> dict[str, Price]:  # fmt: skip
    """The last pre-market price as research has it: the close of the last minute bar that starts from 04:00 and
    before 09:30 + ``until``, as traded (not adjusted). One request each, tried once: time is short, and the caller asks
    again for the names that are missing."""
    a, b = _ms(session, clock(4)), int(_cut(session, until).timestamp() * 1000) - 1

    def one(s: str) -> Price:
        d = get(f"/v2/aggs/ticker/{s}/range/1/minute/{a}/{b}",
                {"adjusted": "false", "sort": "desc", "limit": 1}, 1, ONE)  # fmt: skip
        r = [x for x in d.get("results") or [] if a <= x["t"] <= b]
        if not r:
            return Price(math.nan, None)
        return Price(float(r[0]["c"]), _utc((r[0]["t"] + 60_000) * 1e6))

    return _each(one, symbols, within)


def _snap(x: dict, since: int, bell: int) -> Snap:
    """``since`` and ``bell`` (the open) in ns: what is older is left out."""
    nan = math.nan
    q, t, m, d = (x.get(k) or {} for k in ("lastQuote", "lastTrade", "min", "day"))
    quoted, traded, start = q.get("t") or 0, t.get("t") or 0, (m.get("t") or 0) * 10**6
    q = q if quoted >= max(since, 1) else {}
    t = t if traded >= max(since, 1) and set(t.get("c") or ()) <= FOR_CLOSE | {OUTSIDE} else {}
    # the day has no time of its own; it is today's if there was a trade since the open
    d = d if max(traded, start) >= bell and d.get("v") else {}
    return Snap(
        q.get("p") or nan, q.get("P") or nan, _utc(quoted) if q else None,
        t.get("p") or nan, _utc(traded) if t else None,
        Bar(_utc(start), m["o"], m["h"], m["l"], m["c"], m["v"]) if start >= max(since, 1) and m.get("c") else None,
        d.get("o") or nan, d.get("h") or nan, d.get("l") or nan, float(d.get("v") or 0),
        (x.get("prevDay") or {}).get("c") or nan,
    )  # fmt: skip


def snapshot(session: date, symbols: Iterable[str] | None = None, longest: float = ONE) -> dict[str, Snap]:
    """The market as it is now in one request: every stock (2 MB, half a second), or up to 200 ``symbols``. Of
    ``session`` from 04:00 on only. A name the answer lacks is missing."""
    want = None if symbols is None else ",".join(sorted(set(symbols)))
    d = get(SNAPSHOT, {"tickers": want} if want else None, 1, longest)
    since, bell = _ms(session, clock(4)) * 10**6, _ms(session, clock(9, 30)) * 10**6
    out, bad = {}, []
    for x in d.get("tickers") or []:
        try:
            out[x["ticker"]] = _snap(x, since, bell)
        except (KeyError, TypeError, ValueError, OverflowError, OSError, AttributeError) as e:  # one odd record is one name less
            bad.append(f"{x.get('ticker') if isinstance(x, dict) else x}: {type(e).__name__}")
    if bad:
        log.error("snapshot: %d records not understood: %s", len(bad), bad[:5])
        if len(bad) > UNREAD * len(out):
            raise ValueError(f"{len(bad)} records of the snapshot are not understood")
    return out


def opening_price(bar: Price, s: Snap | None, end: datetime) -> OpeningPrice:
    """A name's last bar before ``end`` against the market of now. Research decides on the bar whatever its age, so
    it is kept while nothing speaks against it."""
    if s is None:
        return OpeningPrice(bar.price, bar.at, math.nan, "nothing to compare it with")
    why = ""
    lo, hi = (s.mid, s.mid) if math.isfinite(s.mid) else (s.bid, s.ask)  # inside a wide quote is no contradiction
    if bar.price < lo * (1 - FAR) or bar.price > hi * (1 + FAR):
        why = f"{bar.price:g} is far from the quote, {s.bid:g} to {s.ask:g}"
    # a trade after ``end`` is no sign that a bar is missing
    elif s.traded and s.traded < end and (bar.at is None or s.traded - bar.at > LAG):
        why = f"older than the last trade: {bar.at} against {s.traded}"
    return OpeningPrice(bar.price, bar.at, s.mid, why)


def minute_volume(symbol: str, start: datetime, end: datetime) -> dict[datetime, float]:
    """Shares by minute (start of the minute, UTC) for minutes that start in [start, end). A
    minute without a trade is missing, and so is one Massive has not published yet."""
    a, b = int(start.timestamp() * 1000), int(end.timestamp() * 1000) - 1
    d = get(f"/v2/aggs/ticker/{symbol}/range/1/minute/{a}/{b}",
            {"adjusted": "false", "sort": "asc", "limit": 50_000}, 2, ONE)  # fmt: skip
    return {_utc(x["t"] * 1e6): float(x["v"]) for x in d.get("results") or [] if a <= x["t"] <= b}


# ---- opening auctions


def venue(primary: str | None) -> int:
    """The id of the ``primary_exchange`` in Massive's list of tickers (0 if unknown)."""
    return VENUES.get(primary, 0) if primary else TEXAS


@cache
def _venue(symbol: str) -> int:
    """The exchange that lists the name now (0 if unknown): the one whose auction counts."""
    d = get(f"/v3/reference/tickers/{symbol}").get("results")
    return venue(d.get("primary_exchange")) if d else 0


def _opening(symbol: str, session: date, venue: int) -> Opening:
    """The opening auction from the tape, by the rule of research's ``open_auction_volume``: the
    opening print of the listing exchange (others print openings of a few shares, often earlier);
    without one, its official opening record."""
    start, end = _ms(session, clock(9, 29)) * 10**6, _ms(session, clock(16)) * 10**6
    limit = 1000  # nearly always enough; more only for the busiest names and late openings
    while start < end:
        d = get(f"/v3/trades/{symbol}", {"timestamp.gte": start, "timestamp.lt": end,
                                         "order": "asc", "limit": limit})  # fmt: skip
        r = d.get("results") or []
        own = [x for x in r if x["exchange"] == venue and not x.get("correction")]
        for codes in (OPENING_PRINT, OFFICIAL_OPEN):
            for x in own:
                if codes & set(x.get("conditions") or ()):
                    shares = float(x["size"]) or math.nan
                    return Opening(float(x["price"]), shares, _utc(x["sip_timestamp"]))
        if len(r) < limit:
            break
        # from the last time stamp again: trades that share it may have been cut off
        start = max(r[-1]["sip_timestamp"], start + 1)
        limit = min(limit * 10, 50_000)
    return Opening(math.nan, math.nan, None)


def opens_path(session: date) -> Path:
    return OPENS / f"{session}.parquet"


def opens(symbols: Iterable[str], session: date,
          venues: Mapping[str, int] | None = None) -> dict[str, Opening]:  # fmt: skip
    """The opening auctions of many names on one session: from our cache, else fetched and kept.
    A name without an auction is kept as NaN, but only once the session is over. ``venues``: the
    listing exchanges where the caller knows them (else one more request a name)."""
    venues = venues or {}
    want, path = list(dict.fromkeys(symbols)), opens_path(session)
    have = pl.read_parquet(path) if path.exists() else pl.DataFrame(schema=OPENS_SCHEMA)
    todo = sorted(set(want) - set(have["ticker"]))
    if todo:
        got = _each(lambda s: _opening(s, session, venues.get(s) or _venue(s)), todo)
        over = datetime.now(NY) > datetime.combine(session, clock(16), tzinfo=NY) + timedelta(
            minutes=5
        )
        rows = [(s, o.price, o.shares, o.at) for s, o in got.items() if over or o.at]
        have = pl.concat([have, pl.DataFrame(rows, schema=OPENS_SCHEMA, orient="row")])
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        have.write_parquet(tmp)
        swap(tmp, path)
    return {s: Opening(p, v, at) for s, p, v, at in
            have.filter(pl.col("ticker").is_in(want)).iter_rows()}  # fmt: skip


def _research_opens(symbol: str, sessions: list[date]) -> dict[date, float]:
    out: dict[date, float] = {}
    for y, m in sorted({(d.year, d.month) for d in sessions}):
        f = TRADES / ("parts_holdout" if y >= 2022 else "parts") / str(y) / f"{y}-{m:02d}.parquet"
        if f.exists():
            x = pl.scan_parquet(f).filter((pl.col("ticker") == symbol)
                                          & pl.col("session_date").is_in(sessions)
                                          & (pl.col("open_auction_volume") > 0))  # fmt: skip
            out |= dict(x.select("session_date", "open_auction_volume").collect().iter_rows())
    return out


def open_volumes(symbol: str, sessions: Iterable[date]) -> dict[date, float]:
    """Opening-auction shares of ``symbol`` by session, for the median of 20 sessions: from
    research's table where it reaches, else from our cache or the tape (one small request each).
    Sessions without an auction are missing."""
    days = sorted(set(sessions))
    out = _research_opens(symbol, days)
    for d in days:
        if d not in out:
            o = opens([symbol], d).get(symbol)
            if o and math.isfinite(o.shares):
                out[d] = o.shares
    return out
