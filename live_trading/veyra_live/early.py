"""How a name opened, from the trades of its listing exchange.

For ``scan.py``: LD-12 (up 5% since the open) and SH-02 (opened no lower than 4% down) count from the opening *auction*, and
the ``open`` of the market's snapshot is the first trade of any exchange: on 2026-12-23 it was another price for 9 of
40 names, by up to 0.4%. So the snapshot finds the few names that come near, and this reads their auction.

Every function takes and returns Massive tickers. **A name that is missing in a result failed or was too slow: ask
again.** ``Opened()`` is an answer.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import date
from datetime import time as clock

from . import prices as px
from .model import now

WITHIN = 4.0  # seconds for one call; what has not answered by then is missing
SETTLE = 3.0  # seconds after a moment until the tape is complete: 2 of them for our clock
NO_AUCTION = 5.0  # the listing exchange trades for so long without an opening print: there is none
PAGE, MAX_PAGE = 200, 50_000  # trades a request: the opening print is nearly always in the first 200
RUN = 10**8  # ns; a cross reported in pieces (Arca until 2013) has them closer together than this
# trade conditions of what research takes for a first trade: those that count for a minute's high and low, but not
# those that are reported out of sequence
FOR_FIRST = px.FOR_CLOSE | {5, 10, 22}


@dataclass(frozen=True)
class Opened:
    """How a name opened. The default says: asked, and not open yet."""

    price: float = math.nan  # of the opening auction; without one, the session's first trade
    t: int = 10_000  # minutes after 09:30 from which it is known: of the print, rounded up, at least 1
    shares: float = math.nan  # in the auction
    auction: bool = False  # ``price`` is the auction's


def _ns(session: date, minute: float = 0) -> int:
    """09:30 + ``minute``, in ns."""
    return px._ms(session, clock(9, 30)) * 10**6 + int(minute * 60e9)


def _tape(ticker: str, a: int, b: int, enough: Callable[[list], object]) -> list[dict]:
    """Uncorrected trades in [a, b) ns in the order they were reported: pages until ``enough`` of them."""
    out, limit = [], PAGE
    while True:
        d = px.get(f"/v3/trades/{ticker}", {"timestamp.gte": a, "timestamp.lt": b, "order": "asc",
                                            "limit": limit}, 1, px.ONE if limit == PAGE else WITHIN)  # fmt: skip
        r = d.get("results") or []
        out += [x for x in r if not x.get("correction")]
        out.sort(key=lambda x: (x["sip_timestamp"], x["sequence_number"]))
        if not r or (len(r) < limit and not d.get("next_url")) or enough(out):
            return out
        # the next page starts with the last time stamp again: trades that share it may have been cut off
        a = r[-1]["sip_timestamp"]
        if limit == MAX_PAGE and a == r[0]["sip_timestamp"]:
            raise ValueError("too many trades with one time stamp")
        out = [x for x in out if x["sip_timestamp"] != a]
        limit = min(limit * 10, MAX_PAGE)


def _codes(x: dict) -> set[int]:
    return set(x.get("conditions") or ())


_known: dict[tuple[str, date], Opened] = {}  # openings that will not change any more


def _prints(own: list[dict]) -> list[dict]:
    return [x for x in own if _codes(x) & px.OPENING_PRINT and x["size"] > 0]


def _opening(ticker: str, session: date, venue: int) -> Opened:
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
        o = Opened(sum(x["price"] * x["size"] for x in p) / n, minute(p[0]), float(n), True)
        if now().timestamp() > p[-1]["sip_timestamp"] / 1e9 + SETTLE + RUN / 1e9:
            _known[ticker, session] = o
        return o
    first = next((x for x in own if x["sip_timestamp"] >= a and _codes(x) <= FOR_FIRST), None)
    if not first or now().timestamp() < first["sip_timestamp"] / 1e9 + NO_AUCTION:
        return Opened()
    # no print. A record of an official open counts as an auction, but is known from the first trade
    if x := next((x for x in own if _codes(x) & px.OFFICIAL_OPEN), None):
        return Opened(float(x["price"]), minute(first), float(x["size"]) or math.nan, True)
    return Opened(float(first["price"]), minute(first), float(first["size"]), False)


def opened(tickers: Iterable[str], session: date) -> dict[str, Opened]:
    """How each name opened, as the tape has it now. The auction is that of the exchange that lists the
    name: the average price and the sum of its opening prints. When that exchange has traded for
    ``NO_AUCTION`` seconds without one: its official open, else its first trade (``auction`` False; a
    print can still come later). ``Opened()``: it has not traded there yet. The first question about a name takes
    one more request, for its exchange."""
    want = list(dict.fromkeys(tickers))
    out = {t: o for t in want if (o := _known.get((t, session)))}

    def one(t: str) -> Opened:
        if not (v := px._venue(t)):
            raise LookupError("no listing exchange")
        return _opening(t, session, v)

    return out | px._each(one, [t for t in want if t not in out], WITHIN)
