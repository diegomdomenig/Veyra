"""The first minutes of a session, from Massive, for LL58 (09:35) and EV12 (09:45).

Every function takes and returns Massive tickers, by the definitions of the research data (``replay.py``
builds the same inputs from it). **A name that is missing in a result failed, was too slow or was asked
for too early: ask again.** NaN, 0 dollars and ``Opened()`` are answers.

Two sources: the *tape* has a trade a fraction of a second after it happened, a *minute bar* comes a
second or two after its minute ends, and one that is late looks like a minute without trades. So what
reaches up to the moment of the decision is read from the tape.

``python -m veyra_live.early --check`` measures all this on a market morning.
"""

from __future__ import annotations

import argparse
import logging
import math
import statistics
import time
from collections.abc import Callable, Iterable, Mapping
from concurrent.futures import ThreadPoolExecutor, wait
from dataclasses import dataclass
from datetime import date
from datetime import time as clock
from functools import lru_cache

from . import decide_news as DN
from . import prices as px
from .model import Norm, now
from .settings import NY

log = logging.getLogger(__name__)

WITHIN = 4.0, 0.01  # seconds for one call, and more per name; what has not answered by then is missing
ONE = 2.0  # seconds for one request; the caller asks again
SNAPSHOT_WITHIN, LISTING_WITHIN = 4.0, 6.0
SETTLE = 3.0  # seconds after a moment until the tape is complete: 2 of them for our clock
BARS_SETTLE = 30.0  # the same for minute bars, where nobody is in a hurry
NO_AUCTION = 5.0  # the listing exchange trades for so long without an opening print: there is none
PAGE, MAX_PAGE = 200, 50_000  # trades a request: the opening print is nearly always in the first 200
TEXAS = 23  # Texas Stock Exchange: Massive leaves the exchange of its names empty (December 2026)
RUN = 10**8  # ns; a cross reported in pieces (Arca until 2013) has them closer together than this
NEAR = 2.0  # daily volatilities; see ``openings_for_fade``
FRESH = 150.0  # seconds; a name whose snapshot is older is read from the tape

# trade conditions that count for a minute's high and low, and for its close (Massive's update rules; an
# unknown code counts for neither)
FOR_CLOSE = frozenset({1, 3, 4, 6, 8, 9, 11, 14, 17, 18, 19, 23, 24, 25, 27, 28, 30, 31, 34, 35, 36, 41, 55})
FOR_RANGE = FOR_CLOSE | {5, 10, 22, 32, 33}
FOR_FIRST = FOR_RANGE - {32, 33}  # research's first trade must not be reported out of sequence


@dataclass(frozen=True)
class SmallGap(DN.Opened):
    """Not read from the tape, because its gap is too small for LL58: no price of today is ``most``
    or more daily volatilities away from a quiet night. ``price`` is the day's first trade; not for other rules."""

    most: float = math.nan


# --------------------------------------------------------------------------- requests


_failed: set = set()  # what did not answer the last time


def _each(f: Callable, items: Iterable, within: float | None = None) -> dict:
    """``f`` of each item at once, for at most ``within`` seconds (default: ``WITHIN``); what failed or is
    not done is left out."""
    pool = ThreadPoolExecutor(px.WORKERS)
    items = sorted(dict.fromkeys(items), key=_failed.__contains__)  # those that hang must not go first again
    jobs = {pool.submit(f, x): x for x in items}
    done, late = wait(jobs, timeout=within or WITHIN[0] + WITHIN[1] * len(jobs))
    pool.shutdown(wait=False, cancel_futures=True)
    bad = [j for j in done if j.exception()]
    _failed.difference_update(jobs[j] for j in done)
    _failed.update(jobs[j] for j in [*bad, *late])
    if bad or late:
        why = sorted({type(j.exception()).__name__ for j in bad})
        log.error("early: of %d names %d failed %s, %d too slow", len(jobs), len(bad), why, len(late))
    return {jobs[j]: j.result() for j in done if not j.exception()}


def _ns(session: date, minute: float = 0) -> int:
    """09:30 + ``minute``, in ns."""
    return px._ms(session, clock(9, 30)) * 10**6 + int(minute * 60e9)


def _passed(session: date, minute: float, settle: float) -> bool:
    """Is what happened before 09:30 + ``minute`` complete by now?"""
    return now().timestamp() >= _ns(session, minute) / 1e9 + settle


def _tape(ticker: str, a: int, b: int, enough: Callable[[list], object], order: str = "asc") -> list[dict]:
    """Uncorrected trades in [a, b) ns in the order they were reported, or the reverse (``desc``): pages until
    ``enough`` of them."""
    out, limit, asc = [], PAGE, order == "asc"
    while True:
        d = px.get(f"/v3/trades/{ticker}", {"timestamp.gte": a, "timestamp.lt": b, "order": order,
                                            "limit": limit}, 1, ONE if limit == PAGE else WITHIN[0])  # fmt: skip
        r = d.get("results") or []
        out += [x for x in r if not x.get("correction")]
        out.sort(key=lambda x: (x["sip_timestamp"], x["sequence_number"]), reverse=not asc)
        if not r or (len(r) < limit and not d.get("next_url")) or enough(out):
            return out
        # the next page starts with the last time stamp again: trades that share it may have been cut off
        edge = r[-1]["sip_timestamp"]
        if limit == MAX_PAGE and edge == r[0]["sip_timestamp"]:
            raise ValueError("too many trades with one time stamp")
        out = [x for x in out if x["sip_timestamp"] != edge]
        a, b = (edge, b) if asc else (a, edge + 1)
        limit = min(limit * 10, MAX_PAGE)


def _codes(x: dict) -> set[int]:
    return set(x.get("conditions") or ())


def _bars(ticker: str, a: int, b: int) -> list[dict]:
    """Minute bars that start in [a, b) ns, by time."""
    a, b = a // 10**6, b // 10**6
    d = px.get(f"/v2/aggs/ticker/{ticker}/range/1/minute/{a}/{b - 1}",
               {"adjusted": "false", "sort": "asc", "limit": 50_000}, 1, ONE)  # fmt: skip
    return [x for x in d.get("results") or [] if a <= x["t"] < b]


# --------------------------------------------------------------------------- openings


@lru_cache(maxsize=4)
def listing(session: date) -> dict[str, int]:
    """The listing exchange of every stock, in Massive's ids: one list of about 14 requests, kept.
    Ask for it before the open."""
    rows = px.pages("/v3/reference/tickers",
                    {"market": "stocks", "active": "true", "date": str(session), "limit": 1000})  # fmt: skip
    return {x["ticker"]: px.VENUES.get(x.get("primary_exchange") or "", 0) for x in rows}


_known: dict[tuple[str, date], DN.Opened] = {}  # openings that will not change any more


def _prints(own: list[dict]) -> list[dict]:
    return [x for x in own if _codes(x) & px.OPENING_PRINT and x["size"] > 0]


def _opening(ticker: str, session: date, venue: int) -> DN.Opened:
    a = _ns(session)

    def enough(r: list[dict]) -> bool:
        p = _prints([x for x in r if x["exchange"] == venue])
        return bool(p) and r[-1]["sip_timestamp"] > p[-1]["sip_timestamp"] + RUN

    def minute(x: dict) -> int:  # research's time stamps are cut to milliseconds
        return max(math.ceil((x["sip_timestamp"] - a) // 10**6 / 60_000), 1)

    # some Nasdaq crosses carry a time a few ms before 09:30
    r = _tape(ticker, a - 10**9, _ns(session, 390), enough)
    own = [x for x in r if x["exchange"] == venue]
    if p := _prints(own):
        n = sum(x["size"] for x in p)
        o = DN.Opened(sum(x["price"] * x["size"] for x in p) / n, minute(p[0]), float(n), True)
        if now().timestamp() > p[-1]["sip_timestamp"] / 1e9 + SETTLE + RUN / 1e9:
            _known[ticker, session] = o
        return o
    first = next((x for x in own if x["sip_timestamp"] >= a and _codes(x) <= FOR_FIRST), None)
    if not first or now().timestamp() < first["sip_timestamp"] / 1e9 + NO_AUCTION:
        return DN.Opened()
    # no print. A record of an official open counts as an auction, but is known from the first trade
    if x := next((x for x in own if _codes(x) & px.OFFICIAL_OPEN), None):
        return DN.Opened(float(x["price"]), minute(first), float(x["size"]) or math.nan, True)
    return DN.Opened(float(first["price"]), minute(first), float(first["size"]), False)


def opened(tickers: Iterable[str], session: date,
           venues: Mapping[str, int] | None = None) -> dict[str, DN.Opened]:  # fmt: skip
    """How each name opened, as the tape has it now. The auction is that of the exchange that lists the
    name: the average price and the sum of its opening prints. When that exchange has traded for
    ``NO_AUCTION`` seconds without one: its official open, else its first trade (``auction`` False; a
    print can still come later). ``Opened()``: it has not traded there yet. ``venues``: the listing exchanges;
    by default from :func:`listing`, else a request a name. A name whose exchange nobody knows is taken for one
    of the Texas Stock Exchange, and is missing until an auction there shows that it is."""
    want = list(dict.fromkeys(tickers))
    out = {t: o for t in want if (o := _known.get((t, session)))}
    todo = [t for t in want if t not in out]
    if not todo:
        return out
    if venues is None:
        venues = _each(listing, [session], LISTING_WITHIN).get(session, {})

    def one(t: str) -> DN.Opened:
        v = venues.get(t) or px._venue(t)
        o = _opening(t, session, v or TEXAS)
        if not v and not o.auction:
            raise LookupError("no listing exchange")
        return o

    return out | _each(one, todo)


def _snapshot() -> dict[str, dict]:
    """The whole market's snapshot by ticker; {} if it fails or is slow."""
    f = lambda _: px.get("/v2/snapshot/locale/us/markets/stocks/tickers", tries=1)["tickers"]  # noqa: E731
    return {x["ticker"]: x for x in _each(f, [0], SNAPSHOT_WITHIN).get(0, ())}


def _most(n: Norm, x: dict, etf: Mapping[str, Norm], hedges: Mapping[str, DN.Opened]) -> float:
    """The largest |gap less beta x ETF| of LL58, in daily volatilities, that any price of today
    in the snapshot ``x`` would give. NaN: cannot be said."""
    day = x.get("day") or {}
    if not (day.get("l") and day.get("h")) or (x.get("updated") or 0) / 1e9 < now().timestamp() - FRESH:
        return math.nan
    if DN._lacks("opened", {**hedges, n.symbol: 0}, n, etf):
        return math.nan
    night = DN._night(hedges, DN.FADE_AT)

    def z(p: float) -> float:
        ret = lambda q: DN._over(p + n.dps, n.ref) - 1 if q is n else night(q)  # noqa: E731
        return abs(DN._over(DN._rest(n, ret, etf, True), n.sigma))

    a, b = z(day["l"]), z(day["h"])  # a gap grows with the price, so the ends are enough
    return max(a, b) if math.isfinite(a + b) else math.nan


def openings_for_fade(norms: Mapping[str, Norm], etf: Mapping[str, Norm], session: date) -> dict[str, DN.Opened]:
    """:func:`opened` for LL58: its 1,000 names and the ETFs, with few requests, from ``SETTLE`` seconds
    after 09:35 on. By Massive ticker (the rules look names up by ``Norm.symbol``).

    An opening print is inside the day's range, so the range bounds the gap. Only names that can have a
    gap of ``NEAR`` daily volatilities or more are read from the tape, the others are a :class:`SmallGap`,
    which the rule turns down. The rule needs 2.5; the rest is for an auction after the snapshot's last
    minute. On 2012-2021 (13,977 cases with gap and auction) this loses 2 with a snapshot that is up to date, 12
    with one that is a minute old and 20 at two minutes. Without a snapshot, and for names where it is
    empty or older than ``FRESH``, everything is read from the tape: slower, not worse."""
    if not _passed(session, DN.FADE_AT, SETTLE):
        return {}
    names = [n for n in norms.values() if n.member and 0 <= n.rank < DN.LARGE]
    with ThreadPoolExecutor(1) as side:
        snap = side.submit(_snapshot)
        hedges = opened([e.ticker for e in etf.values()], session)
        day = snap.result()
    by_symbol = {e.symbol: hedges[e.ticker] for e in etf.values() if e.ticker in hedges}
    most = {n.ticker: _most(n, day.get(n.ticker) or {}, etf, by_symbol) for n in names}
    small = {t: SmallGap(price=float(day[t]["day"].get("o") or math.nan), most=z)
             for t, z in most.items() if z < NEAR}  # fmt: skip
    return hedges | small | opened([t for t in most if t not in small], session)


# --------------------------------------------------------------------------- prices and dollars


def dollars(keys: Iterable[tuple[str, int]], session: date) -> dict[tuple[str, int], float]:
    """Dollars traded from each (ticker, minute) to 09:25, 0 if none; the minutes are after 09:30, so negative.
    A bar counts at its VWAP, or at the mean of high, low and close where the VWAP is outside
    its range. From 09:25:30 on."""
    keys = list(dict.fromkeys(keys))
    if not _passed(session, DN.LAST_OPEN, BARS_SETTLE):
        return {}
    start: dict[str, int] = {}
    for t, m in keys:
        start[t] = min(m, start.get(t, m))
    end = _ns(session, DN.LAST_OPEN)
    bars = _each(lambda t: [(x["t"] * 10**6, _dollars(x)) for x in _bars(t, _ns(session, start[t]), end)], start)
    return {(t, m): math.fsum(v for at, v in bars[t] if at >= _ns(session, m)) for t, m in keys if t in bars}


def _dollars(x: dict) -> float:
    v = x.get("vw") or 0.0
    if not x["l"] * (1 - 1e-6) <= v <= x["h"] * (1 + 1e-6):
        v = (x["h"] + x["l"] + x["c"]) / 3
    return v * x["v"]


def last_before(tickers: Iterable[str], session: date, minute: int) -> dict[str, float]:
    """The last regular trade before 09:30 + ``minute`` that counts for a bar's close, NaN if none; of
    several with one time stamp the first, as in the bars. From ``SETTLE`` seconds after that moment on."""
    if not _passed(session, minute, SETTLE):
        return {}

    def counting(r: list[dict]) -> list[dict]:
        return [x for x in r if _codes(x) <= FOR_CLOSE]

    def one(t: str) -> float:
        r = counting(_tape(t, _ns(session), _ns(session, minute), counting, "desc"))
        return float([x for x in r if x["sip_timestamp"] == r[0]["sip_timestamp"]][-1]["price"]) if r else math.nan

    return _each(one, tickers)


def low_before(tickers: Iterable[str], session: date, minute: int) -> dict[str, float]:
    """The lowest price of the regular minutes before 09:30 + ``minute``, NaN if none: from the minute
    bars, and from the tape after the last bar there is. From ``SETTLE`` seconds after that moment on."""
    if not _passed(session, minute, SETTLE):
        return {}

    def of(x: dict) -> int:
        return x["sip_timestamp"] // (60 * 10**9)

    def one(t: str) -> float:
        a, b = _ns(session), _ns(session, minute)
        bars = _bars(t, a, b)
        low = [float(x["l"]) for x in bars]
        a = bars[-1]["t"] * 10**6 + 60 * 10**9 if bars else a
        r = _tape(t, a, b, lambda r: False) if a < b else []
        has_bar = {of(x) for x in r if _codes(x) <= FOR_CLOSE}  # a minute without such a trade gets none
        low += [float(x["price"]) for x in r if _codes(x) <= FOR_RANGE and of(x) in has_bar]
        return min(low, default=math.nan)

    return _each(one, tickers)


# --------------------------------------------------------------------------- a check on a market morning


def _row(what: str, *cells: object) -> None:
    print(f"{what:44}" + "".join(f"{c:>12}" for c in cells))


def _timed(what: str, f: Callable[[], Iterable], want: Iterable) -> Iterable:
    t, want = time.monotonic(), set(want)
    x = f()
    _row(what, len(want), f"{time.monotonic() - t:.1f} s", len(want - set(x)))
    return x


def _bar_delays(tickers: list[str], session: date) -> list[float]:
    """Seconds after the end of the running minute until each name's bar of it is there (at most 25)."""
    a = int(now().timestamp()) // 60 * 60
    time.sleep(a + 60 - now().timestamp())
    seen: dict[str, float] = {}
    while len(seen) < len(tickers) and (late := now().timestamp() - a - 60) < 25:
        got = _each(lambda t: _bars(t, a * 10**9, (a + 60) * 10**9), set(tickers) - set(seen), 5.0)
        late = now().timestamp() - a - 60
        seen |= {t: late for t, b in got.items() if b}
        time.sleep(0.1)
    return list(seen.values())


def _print_delays(tickers: Iterable[str], session: date, seconds: float) -> tuple[int, list[float]]:
    """Of names that are not open yet: how many, and the seconds from each opening print until we see it."""
    venue, end = listing(session), time.monotonic() + seconds
    waiting, delays = {t for t in tickers if venue.get(t)}, []
    n = None
    while waiting and time.monotonic() < end:
        got = _each(lambda t: px._opening(t, session, venue[t]).at, waiting, 5.0)  # None: failed or not open
        opened_ = {t: at for t, at in got.items() if at}
        if n is None:  # those that were open before are no measurement
            n = len(waiting) - len(opened_)
        else:
            delays += [(now() - at).total_seconds() for at in opened_.values()]
        waiting -= set(opened_)
    return n or 0, delays


def _spread(x: list[float]) -> list[str]:
    return [f"{statistics.median(x):.1f} s", f"{max(x):.1f} s"] if x else ["-", "-"]


def check() -> None:
    """Times and gaps of every function, now. No order, no decision, no price is shown."""
    from . import norms as N
    from . import timing

    session = now().astimezone(NY).date()
    since = (now().timestamp() - _ns(session) / 1e9) / 60  # minutes after 09:30
    if not -2 <= since < 385:
        raise SystemExit("run it on a session, at 09:29, 09:35 and 09:45 New York time")
    norms, etf = N.load(session), N.etfs(session)
    by = {n.ticker: n for n in sorted(norms.values(), key=lambda n: n.rank) if n.member}
    ranked, large = list(by), [*(t for t, n in by.items() if n.rank < DN.LARGE), *etf]
    print(f"{now().astimezone(NY):%Y-%m-%d %H:%M:%S} New York, clock off by {timing.offset():+.2f} s")
    _row("", "names", "time", "missing")
    _timed("list of exchanges", lambda: {t for t, v in listing(session).items() if v}, ranked)
    if since < DN.FADE_AT:
        n, x = _print_delays(ranked[:60] + ranked[500:560], session, max(45, 60 * (0.75 - since)))
        _row("", "names", "median", "largest")
        _row("opening print, seen after", f"{len(x)} of {n}", *_spread(x))
        return
    m = DN.QUIET_AT if since >= DN.QUIET_AT else DN.FADE_AT
    while not _passed(session, m, SETTLE):
        time.sleep(0.1)
    fade = _timed("openings_for_fade", lambda: openings_for_fade(norms, etf, session), large)
    small = [t for t, o in fade.items() if isinstance(o, SmallGap)]
    _row("  of them not read from the tape", len(small))
    _known.clear()
    tape = _timed("opened, all of them from the tape", lambda: opened(large, session), large)
    shut = [t for t, o in tape.items() if o.t > since]
    _row("  of them not open yet", len(shut))
    hedges = {e.symbol: tape[e.ticker] for e in etf.values() if e.ticker in tape}

    def wrong(t: str) -> bool:
        """Turned down unread, though the tape has an auction with a gap over the rule's limit?"""
        o = tape.get(t, DN.Opened())
        x = {"day": {"l": o.price, "h": o.price}, "updated": now().timestamp() * 1e9}
        return o.auction and o.t <= DN.FADE_AT and _most(by[t], x, etf, hedges) > DN.DAYS

    _row("  not read, but a large gap: should be 0", sum(map(wrong, small)))
    day = _snapshot()
    age = [now().timestamp() - day[t]["updated"] / 1e9 for t in large if t in day]
    _row("snapshot: age, median and largest", len(age), *_spread(age))
    some, few = ranked[::7], ranked[::40]
    _timed(f"low_before({m})", lambda: low_before(few, session, m), few)
    if m == DN.QUIET_AT:
        _timed("opened", lambda: opened(some, session), some)
        _timed("last_before", lambda: last_before(some, session, m), some)
        keys = [(t, DN.PRE) for t in some]
        _timed("dollars", lambda: dollars(keys, session), keys)
    _row("", "names", "median", "largest")
    x = _bar_delays(ranked[:20], session)
    _row("minute bar, published after its minute", len(x), *_spread(x))
    newest = [now().timestamp() - px.get("/v3/trades/SPY", {"limit": 1, "order": "desc"}, 1)["results"][0]
              ["sip_timestamp"] / 1e9 for _ in range(20)]  # fmt: skip
    _row("tape: age of the newest trade of SPY", len(newest), *_spread(newest))
    n, x = _print_delays(shut, session, 60)
    _row("opening print, seen after (one minute)", f"{len(x)} of {n}", *_spread(x))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", required=True, help=check.__doc__)
    ap.parse_args()
    check()
