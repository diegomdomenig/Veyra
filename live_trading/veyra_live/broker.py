"""The broker interface and its Alpaca version. Nothing else in the system sends requests to the broker.
A move to another one replaces this file, and what the engine and the simulator know of Alpaca's hours and refusals.

An order carries our own id (``client_order_id``). Alpaca promises to accept an id once only while its order is
open, so an order is sent again only after it was looked for and not found.
"""

from __future__ import annotations

import logging
import math
import time
from collections import deque
from dataclasses import dataclass
from datetime import date, datetime
from typing import Protocol

import httpx

from . import model
from .settings import PAPER_URL, last_call, secret

log = logging.getLogger(__name__)

MARKET, OPEN, CLOSE = "market", "open", "close"  # in the market now (with a limit, as all), opening auction, closing auction
DEAD = {"canceled", "expired", "rejected", "done_for_day", "replaced"}  # "suspended" can come back


class BrokerError(RuntimeError):
    """The broker did not do what was asked."""


class Rejected(BrokerError):
    """The broker refused the order: nothing was traded."""


class Unsent(BrokerError):
    """The order did not reach the broker's book. Sending it again under the same id is safe."""


class Unknown(BrokerError):
    """No answer, and the order could not be looked up either. Look it up before anything else."""


@dataclass(frozen=True)
class Order:
    id: str
    symbol: str
    side: int  # +1 buy, -1 sell
    qty: int
    kind: str = MARKET
    price: float = 0.0  # what we think a share costs, for the limits
    reduce: bool = False  # only makes a position smaller: never more than is held is sent
    limit: float | None = None  # not at a worse price than this; without one it is refused (``unlimited``)

    @property
    def dollars(self) -> float:
        return self.qty * self.price


@dataclass(frozen=True)
class State:
    id: str
    symbol: str
    side: int
    qty: int
    kind: str
    status: str  # the broker's word
    filled: int = 0
    price: float | None = None  # average fill
    broker_id: str = ""
    submitted: str = ""
    filled_at: str | None = None
    limit: float | None = None

    @property
    def over(self) -> bool:
        """Nothing more will happen to it."""
        return self.status == "filled" or self.status in DEAD


@dataclass(frozen=True)
class Position:
    symbol: str
    qty: int  # negative: short
    price: float  # current


@dataclass(frozen=True)
class Account:
    equity: float
    last_equity: float  # at the previous close
    buying_power: float
    blocked: bool  # by the broker, or suspended by us


@dataclass(frozen=True)
class Asset:
    symbol: str
    tradable: bool
    shortable: bool  # now and without a locate


class Broker(Protocol):
    @property
    def used(self) -> int: ...
    def account(self) -> Account: ...
    def clock(self) -> datetime: ...
    def sessions(self, start: date, end: date) -> dict[date, datetime]: ...
    def assets(self) -> dict[str, Asset]: ...
    def positions(self) -> dict[str, Position]: ...
    def submit(self, order: Order) -> State: ...
    def find(self, order_id: str) -> State | None: ...
    def orders(self, after: datetime) -> list[State]: ...
    def cancel(self, state: State) -> None: ...
    def cancel_all(self) -> int: ...
    def close_all(self) -> int: ...
    def suspend(self, on: bool) -> None: ...


class Alpaca:
    """The paper account. ``transport`` is for tests."""

    def __init__(self, transport: httpx.BaseTransport | None = None, keys: tuple[str, str] | None = None):
        key, sec = keys or (secret("ALPACA_PAPER_KEY_ID"), secret("ALPACA_PAPER_SECRET_KEY"))
        if not key.startswith("PK"):  # live keys start with AK
            raise BrokerError("these are not paper keys")
        self._http = httpx.Client(
            base_url=PAPER_URL,
            headers={"APCA-API-KEY-ID": key, "APCA-API-SECRET-KEY": sec},
            timeout=httpx.Timeout(10.0, connect=5.0),
            transport=transport,
        )
        self._sent: deque[float] = deque(maxlen=1000)  # when each request of the last minutes went out
        self._full = -1e9  # when Alpaca last said that it was too many

    def close(self) -> None:
        self._http.close()

    def _call(self, method: str, path: str, **kw) -> httpx.Response:
        self._sent.append(time.monotonic())
        r = self._http.request(method, path, **kw)
        if r.status_code == 429:
            self._full = time.monotonic()
        return r

    @property
    def used(self) -> int:
        """Requests of the last minute, of all kinds. Alpaca allows 200, and refuses orders beyond."""
        t = time.monotonic()
        if t - self._full < 10:
            return 10**6
        return sum(t - x < 60 for x in list(self._sent))

    def _get(self, path: str, tries: int = 3, missing_ok: bool = False, **params):
        """A read may be repeated freely."""
        for i in range(tries):
            try:
                r = self._call("GET", path, params=params or None)
            except httpx.HTTPError as e:
                why = type(e).__name__
            else:
                if r.status_code == 404 and missing_ok:
                    return None
                why = f"HTTP {r.status_code} {r.text[:200]}"
                if r.status_code == 200:
                    try:
                        return r.json()
                    except ValueError:
                        why = "HTTP 200 with half an answer"
                elif r.status_code != 429 and r.status_code < 500:
                    break
            if i + 1 < tries:
                time.sleep(0.5 * 2**i)
        raise BrokerError(f"GET {path}: {why}")

    # ------------------------------------------------------------------- reading

    def account(self) -> Account:
        a = self._get("/v2/account")
        return Account(
            float(a["equity"]), float(a["last_equity"]), float(a["buying_power"]),
            a["status"] != "ACTIVE" or a["trading_blocked"] or a["account_blocked"]
            or a["trade_suspended_by_user"])  # fmt: skip

    def clock(self) -> datetime:
        return _time(self._get("/v2/clock")["timestamp"])

    def sessions(self, start: date, end: date) -> dict[date, datetime]:
        """Every session with its closing time (New York)."""
        from .settings import NY

        x = self._get("/v2/calendar", start=start.isoformat(), end=end.isoformat())
        return {
            date.fromisoformat(d["date"]): datetime.fromisoformat(f"{d['date']}T{d['close']}").replace(tzinfo=NY)
            for d in x
        }

    def assets(self) -> dict[str, Asset]:
        """Every stock and ETF, in one request: what may be bought, and shorted without a locate."""
        out = {}
        for a in self._get("/v2/assets", status="active", asset_class="us_equity"):
            easy = a.get("borrow_status") == "easy_to_borrow" or (
                "borrow_status" not in a and a.get("easy_to_borrow"))  # fmt: skip
            out[a["symbol"]] = Asset(a["symbol"], a["tradable"], bool(a["tradable"] and a["shortable"] and easy))
        return out

    def positions(self) -> dict[str, Position]:
        return {
            p["symbol"]: Position(p["symbol"], _int(p["qty"]), float(p["current_price"] or 0))
            for p in self._get("/v2/positions")
        }  # fmt: skip

    def find(self, order_id: str) -> State | None:
        o = self._get("/v2/orders:by_client_order_id", missing_ok=True, client_order_id=order_id)
        return o and _state(o)

    def orders(self, after: datetime) -> list[State]:
        """Every order submitted after a moment, oldest first."""
        out, seen = [], set()
        while True:
            x = self._get("/v2/orders", status="all", limit=500, direction="asc", after=after.isoformat())
            new = [o for o in x if o["id"] not in seen]
            seen |= {o["id"] for o in new}
            out += [_state(o) for o in new]
            if len(x) < 500 or not new:
                return out
            after = _time(x[-1]["submitted_at"])

    # ------------------------------------------------------------------- acting

    def submit(self, order: Order) -> State:
        """Send an order. Raises :class:`Rejected`, :class:`Unsent` or :class:`Unknown`."""
        if not order.limit and not unlimited(order):
            raise Rejected("an order without a limit: none is ever sent")
        price = {"type": "limit", "limit_price": tick(order.limit, order.side)} if order.limit else {"type": "market"}
        body = {
            "symbol": order.symbol, "qty": str(order.qty), "side": "buy" if order.side > 0 else "sell",
            **price, "time_in_force": {MARKET: "day", OPEN: "opg", CLOSE: "cls"}[order.kind],
            "client_order_id": order.id,
        }  # fmt: skip
        try:
            r = self._call("POST", "/v2/orders", json=body)
        except httpx.HTTPError as e:
            why = type(e).__name__
        else:
            if r.is_success:
                return _state(r.json())
            why = f"HTTP {r.status_code} {r.text[:300]}"
            if r.status_code == 429:
                raise Unsent(why)
            if r.status_code < 500:
                if "client_order_id" not in r.text:
                    raise Rejected(why)
                if old := self.find(order.id):
                    return old  # it had arrived before
                raise Unknown(f"the id is taken, but the order is not listed: {why}")
        log.warning("no clear answer for %s (%s): looking it up", order.id, why)
        try:
            for wait in (0.5, 1.5):
                time.sleep(wait)
                if old := self.find(order.id):
                    return old
        except BrokerError as e:
            raise Unknown(f"{why}; {e}") from e
        raise Unsent(why)

    def cancel(self, state: State) -> None:
        try:
            r = self._call("DELETE", f"/v2/orders/{state.broker_id}")
        except httpx.HTTPError as e:
            raise BrokerError(f"cancel {state.id}: {type(e).__name__}") from e
        if not r.is_success and r.status_code != 422:  # 422: it is over already
            raise BrokerError(f"cancel {state.id}: HTTP {r.status_code} {r.text[:200]}")

    def cancel_all(self) -> int:
        return self._delete_all("/v2/orders")

    def close_all(self) -> int:
        """Cancel every order and sell or buy back every position at the market."""
        return self._delete_all("/v2/positions", cancel_orders="true")

    def _delete_all(self, path: str, **params) -> int:
        try:
            r = self._call("DELETE", path, params=params or None)
        except httpx.HTTPError as e:
            raise BrokerError(f"DELETE {path}: {type(e).__name__}") from e
        if not r.is_success:
            raise BrokerError(f"DELETE {path}: HTTP {r.status_code} {r.text[:200]}")
        x = r.json() if r.content else []
        bad = [q for q in x if q.get("status", 200) >= 300]
        if bad:
            raise BrokerError(f"DELETE {path}: {len(bad)} of {len(x)} failed")
        return len(x)

    def suspend(self, on: bool) -> None:
        """Alpaca itself refuses new orders while suspended, whatever program sends them."""
        try:
            r = self._call("PATCH", "/v2/account/configurations", json={"suspend_trade": on})
        except httpx.HTTPError as e:
            raise BrokerError(f"suspend_trade={on}: {type(e).__name__}") from e
        if not r.is_success or r.json().get("suspend_trade") is not on:
            raise BrokerError(f"suspend_trade={on}: HTTP {r.status_code} {r.text[:200]}")


def unlimited(o: Order) -> bool:
    """May it go without a limit? Only what gets out, in the last two minutes of a day for which the owner said so."""
    return o.limit is None and o.kind == MARKET and o.reduce and last_call(model.now())


def tick(limit: float, side: int) -> str:
    """A limit price as exchanges take it: whole cents from a dollar on, never worse for us than ``limit``."""
    n = 2 if limit >= 1 else 4
    x = round(limit * 10**n, 6)
    return f"{(math.floor(x) if side > 0 else math.ceil(x)) / 10**n:.{n}f}"


def _time(s: str) -> datetime:
    """ISO time; Alpaca sends nanoseconds, Python reads microseconds."""
    return datetime.fromisoformat(s)


def _int(s: str | None) -> int:
    """Whole shares. We never trade fractions; one left by a split must not hide everything else."""
    if (q := float(s or 0)) != int(q):
        log.warning("a quantity of %s shares is counted as %d", s, int(q))
    return int(q)


def _state(o: dict) -> State:
    kind = {"opg": OPEN, "cls": CLOSE}.get(o["time_in_force"], MARKET)
    p = o.get("filled_avg_price")
    return State(o["client_order_id"], o["symbol"], 1 if o["side"] == "buy" else -1, _int(o["qty"]),
                 kind, o["status"], _int(o["filled_qty"]), float(p) if p else None, o["id"],
                 o.get("submitted_at") or "", o.get("filled_at"), float(o["limit_price"]) if o.get("limit_price") else None)  # fmt: skip
