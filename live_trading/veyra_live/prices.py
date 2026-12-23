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
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from functools import cache, lru_cache
from pathlib import Path

import httpx
import polars as pl

from .settings import LIVE, MASSIVE_URL, NY, ROOT, secret

log = logging.getLogger(__name__)

OPENS = LIVE / "market" / "opens"  # one file per session, by ticker
TRADES = ROOT / "data" / "clean" / "intraday" / "trades"  # research's table, read only
WORKERS = 24
TIMEOUT = httpx.Timeout(5.0, connect=3.0)
TRIES = 3
LONGEST = 10.0  # seconds for one answer; TIMEOUT only limits the pause between two pieces of it
MAX_SINGLE = 60  # names missing in the snapshot that are asked for one by one
MAX_SPREAD = 0.02  # a wider quote has no usable mid
OPENING_PRINT, OFFICIAL_OPEN = {17, 25}, {16}  # trade condition codes
VENUES = {"XNYS": 10, "XNAS": 12, "ARCX": 11, "XASE": 1, "BATS": 19, "IEXG": 15}  # Massive's ids
TEXAS = 23  # Texas Stock Exchange: Massive leaves the exchange of its names empty (December 2026)
OPENS_SCHEMA = {"ticker": pl.String, "price": pl.Float64, "shares": pl.Float64,
                "at": pl.Datetime("us", "UTC")}  # fmt: skip


@dataclass(frozen=True)
class Price:
    price: float  # NaN: no trade
    at: datetime | None  # end of the minute bar, or time of the quote (UTC)


@dataclass(frozen=True)
class Quote:
    price: float  # mid; the last minute bar's close where the quote is missing or too wide
    at: datetime | None  # of ``price``
    bid: float
    ask: float
    source: str  # "quote" or "minute"


@dataclass(frozen=True)
class Opening:
    """One opening auction. ``shares`` NaN: none found on a finished session."""

    price: float
    shares: float
    at: datetime | None


@lru_cache(maxsize=1)
def _client() -> httpx.Client:
    key = secret("MASSIVE_API_KEY")
    return httpx.Client(base_url=MASSIVE_URL, timeout=TIMEOUT,
                        limits=httpx.Limits(max_connections=WORKERS),
                        headers={"Authorization": f"Bearer {key}"})  # fmt: skip


def get(path: str, params: dict | None = None, tries: int = TRIES, longest: float = LONGEST) -> dict:
    """One GET, tried ``tries`` times on network errors, 429 and 5xx. The key travels in a header,
    so it is in no address and no error text."""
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
                    return json.loads(body)
                why = f"HTTP {r.status_code}"
        except httpx.TransportError as e:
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


def _each(f: Callable, items: Iterable) -> dict:
    """``f`` of each item at once; failed ones are logged and left out."""

    def one(x):
        try:
            return x, f(x)
        except Exception as e:  # noqa: BLE001 - one bad name must not lose the others
            log.error("prices: %s failed: %s", x, type(e).__name__)
            return x, None

    with ThreadPoolExecutor(WORKERS) as pool:
        return {x: v for x, v in pool.map(one, dict.fromkeys(items)) if v is not None}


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


def premarket_last(symbols: Iterable[str], session: date) -> dict[str, Price]:
    """The last pre-market price as research has it: the close of the last minute bar that starts
    from 04:00 and before 09:25, as traded (not adjusted). Ask after 09:25:00. One request each, tried once:
    time is short, and the caller asks again for the names that are missing."""

    def one(s: str) -> Price:
        a, b = _ms(session, clock(4)), _ms(session, clock(9, 25)) - 1
        d = get(f"/v2/aggs/ticker/{s}/range/1/minute/{a}/{b}",
                {"adjusted": "false", "sort": "desc", "limit": 1}, tries=1)  # fmt: skip
        r = [x for x in d.get("results") or [] if a <= x["t"] <= b]
        if not r:
            return Price(math.nan, None)
        return Price(float(r[0]["c"]), _utc((r[0]["t"] + 60_000) * 1e6))

    return _each(one, symbols)


def _quote(x: dict) -> Quote | None:
    q, m = x.get("lastQuote") or {}, x.get("min") or {}
    bid, ask = float(q.get("p") or math.nan), float(q.get("P") or math.nan)
    mid = (bid + ask) / 2
    if 0 <= ask - bid <= MAX_SPREAD * mid:
        return Quote(mid, _utc(q["t"]), bid, ask, "quote")
    if m.get("c") and m.get("t"):
        return Quote(float(m["c"]), _utc((m["t"] + 60_000) * 1e6), bid, ask, "minute")
    return None


def latest(symbols: Iterable[str]) -> dict[str, Quote]:
    """Current prices in one request (the whole market's snapshot for more than 200 names). The
    snapshot's last trade is not used: it can be a late report, such as the official close repeated
    at 20:00. Check ``at``: a quiet name's quote may be old. Missing: unknown or without a price."""
    want = set(symbols)
    if not want:
        return {}
    d = get("/v2/snapshot/locale/us/markets/stocks/tickers",
            {"tickers": ",".join(sorted(want))} if len(want) <= 200 else None)  # fmt: skip
    out = {x["ticker"]: q for x in d.get("tickers") or [] if x["ticker"] in want and (q := _quote(x))}
    if 0 < len(lost := want - set(out)) <= MAX_SINGLE:
        out |= _each(_last_quote, lost)
    return out


def _last_quote(symbol: str) -> Quote | None:
    """The same from the quotes themselves, for a name the snapshot lacks (it is empty at night)."""
    r = get(f"/v3/quotes/{symbol}", {"limit": 1, "order": "desc"}).get("results")
    if not r:
        return None
    return _quote({"lastQuote": {"p": r[0].get("bid_price"), "P": r[0].get("ask_price"), "t": r[0]["sip_timestamp"]}})


def minute_volume(symbol: str, start: datetime, end: datetime) -> dict[datetime, float]:
    """Shares by minute (start of the minute, UTC) for minutes that start in [start, end). A
    minute without a trade is missing, and so is one Massive has not published yet."""
    a, b = int(start.timestamp() * 1000), int(end.timestamp() * 1000) - 1
    d = get(f"/v2/aggs/ticker/{symbol}/range/1/minute/{a}/{b}",
            {"adjusted": "false", "sort": "asc", "limit": 50_000})  # fmt: skip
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
