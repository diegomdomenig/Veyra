"""What the parts of the system hand to each other. No input or output happens here."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
from functools import lru_cache

from .settings import NY

LAST_OPEN = -5  # 09:25: the last decision for the opening auction


@dataclass(frozen=True)
class InsiderBuy:
    """Open-market purchases of one Form 4: one per (accession number, issuer), with the first
    owner listed. Only original forms without a 10b5-1 plan. Left out: 10% holders who
    are neither officer nor director; a filer without any role counts as a director, as in research."""

    accn: str
    issuer_cik: str  # 10 digits
    owner_cik: str
    accepted: datetime  # EDGAR acceptance, UTC
    value: float  # dollars, all purchase lines
    role: str  # cxo / officer / director
    trans_date: date | None = None
    seen: datetime | None = None  # when our reader had it, UTC (None in a replay)


@dataclass(frozen=True)
class NewsEvent:
    """One news item or filing on one name, with the meaning of ``r3_events`` (columns of the same
    names). No text is kept."""

    kind: str  # story / list / release / 8-K / rating; "article": any article at all (``r3_data.NEWS``)
    security_id: str
    at: datetime  # public from then on, UTC
    side: int = 0
    value: float = math.nan
    flag: bool = False
    tag: str = ""
    ref: str = ""  # article id or accession number
    seen: datetime | None = None  # when our reader had it, UTC (None in a replay)


@dataclass(frozen=True)
class Norm:
    """One name on one session: what is known before 09:30, by the definitions of ``r3_ref``."""

    security_id: str
    symbol: str  # Alpaca's
    ticker: str  # Massive's
    cik: str  # 10 digits, "" if unknown
    member: bool
    rank: int
    ref: float  # previous close in this session's shares
    dps: float  # dividend it goes ex this session, in the same shares
    sector: str | None  # sector ETF
    beta: float  # to SPY, NaN if unknown
    beta_sec: float
    sigma: float
    sig_on: float
    adv: float
    ssr_prev: bool
    open_vol20: float = math.nan  # median opening-auction shares of 20 sessions
    close_vol20: float = math.nan  # the same of the closing auction
    mcap: float = math.nan  # market value of the company, dollars
    cap_rank: int = 10**6  # by it among the members, 0 the largest; 10**6 if unknown
    sic: str = ""  # industry code, 4 digits
    fund: str = ""  # ETF of its own industry: XBI, XOP, else the sector's (``f407.own_fund``)
    beta_fund: float = math.nan  # to it

    @property
    def pc(self) -> float:
        """The price a quiet night would give."""
        return self.ref - self.dps


@dataclass(frozen=True)
class Exit:
    """``share`` of the position leaves ``days`` sessions after entry: in the closing auction, at the market
    from minute ``at`` after 09:30, or, with ``at`` = ``LAST_OPEN``, in the opening auction."""

    label: str  # the trade's name in the book: EV110, "EV110 3d", ...
    share: float
    days: int
    at: int | None = None


@dataclass(frozen=True)
class Decision:
    trade: str
    security_id: str
    symbol: str
    session: date
    side: int  # +1 / -1
    t: int  # minutes after 09:30 at which it is taken
    entry: str  # "open": opening auction; "market"; "close": closing auction
    hedge: str  # the ETF; "": none
    exits: tuple[Exit, ...]
    inputs: dict = field(default_factory=dict, compare=False)  # what it was based on
    limit: float | None = None  # of an auction order; what does not fill at it is not wanted at any other price
    ratio: float = 1.0  # dollars of the hedge for a dollar of the stock; below zero: on the same side

    @property
    def id(self) -> str:
        """The same for the same decision, whenever it is computed: one name trades once per trade
        and session."""
        return f"{self.session:%Y%m%d}-{self.trade}-{self.symbol}"


@lru_cache(maxsize=65_536)  # asked for every event in every round
def minute_known(when: datetime, session: date) -> int:
    """Minutes after 09:30 of ``session`` from which something public at ``when`` may be used:
    one minute later, rounded up (``r3_data._on_session``). Wall-clock minutes."""
    wall = (when + timedelta(minutes=1)).astimezone(NY).replace(tzinfo=None)
    zero = datetime(session.year, session.month, session.day, 9, 30)
    return math.ceil((wall - zero).total_seconds() / 60)


def whole_until(when: datetime, session: date) -> int:
    """The last minute of which everything is known to somebody who has read all that was public at ``when``."""
    return minute_known(when - timedelta(minutes=1) + timedelta(microseconds=1), session)


def session_of(when: datetime, sessions: list[date]) -> date | None:
    """The session whose window (previous 16:00, 16:00] holds the moment ``when`` is known
    (early closes too). ``sessions`` must be sorted."""
    known = (when + timedelta(minutes=1)).astimezone(NY)
    for s in sessions:
        if known <= datetime(s.year, s.month, s.day, 16, tzinfo=NY):
            return s
    return None


def now() -> datetime:
    return datetime.now(UTC)
