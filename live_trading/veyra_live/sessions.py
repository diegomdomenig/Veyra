"""Our own calendar of the NYSE, beside the broker's: an empty or wrong answer there must not end a day in
which something has to be sold. ``Hours`` asks again during the session, for a close moved forward."""

from __future__ import annotations

import logging
import threading
import time
from collections.abc import Callable
from datetime import date, datetime, timedelta
from datetime import time as clock

from .settings import NY

log = logging.getLogger(__name__)

# The holidays and 13:00 closes the NYSE has announced, or has by its rules. To be extended before the end of 2028.
YEARS = 2026, 2028
CLOSED = {date(y, m, d) for y, days in {
    2026: ((1, 1), (1, 19), (2, 16), (4, 3), (5, 25), (6, 19), (7, 3), (9, 7), (11, 26), (12, 25)),
    2027: ((1, 1), (1, 18), (2, 15), (3, 26), (5, 31), (6, 18), (7, 5), (9, 6), (11, 25), (12, 24)),
    2028: ((1, 17), (2, 21), (4, 14), (5, 29), (6, 19), (7, 4), (9, 4), (11, 23), (12, 25)),
}.items() for m, d in days}  # fmt: skip
EARLY = {date(2026, 11, 27), date(2026, 12, 24), date(2027, 11, 26), date(2028, 7, 3), date(2028, 11, 24)}
MISSING = 2  # days that may be missing in an answer of the broker which is otherwise right: unplanned closures
AGAIN = 15 * 60  # seconds between two looks at today's hours

TWICE, SHUT, NOT_READY = 3, 5, 6  # exit codes of our programs: running already, no session, the data are not complete


def known(day: date) -> bool:
    return YEARS[0] <= day.year <= YEARS[1]


def close(day: date) -> datetime | None:
    """When the exchange closes that day by our table; None: no session. Only for days that are ``known``."""
    if day.weekday() > 4 or day in CLOSED:
        return None
    return datetime.combine(day, clock(13 if day in EARLY else 16), tzinfo=NY)


def ours(first: date, last: date) -> dict[date, datetime]:
    days = (first + timedelta(days=i) for i in range((last - first).days + 1))
    return {d: c for d in days if (c := close(d))}


def following(day: date) -> date:
    """The next session after ``day``."""
    while True:
        day += timedelta(days=1)
        if close(day):
            return day


def settle(today: date, theirs: dict[date, datetime], first: date, last: date) -> tuple[dict[date, datetime], list[str]]:
    """The calendar to run by, and what the broker's and ours do not agree on. The broker knows closures nobody
    planned, so its word counts for other days, unless too much is missing to believe it. Today counts as a
    session if either says so: a run on a closed day trades nothing, a day left out sells nothing. Of two
    closing times the earlier one counts."""
    if not (known(first) and known(last)):
        why = [] if today in theirs or not known(today) else [f"the broker says that {today} is no session"]
        if last.year > YEARS[1]:
            why.append(f"our own calendar ends with {YEARS[1]}: it must be extended")
        return theirs, why
    mine, why = ours(first, last), []
    lost = sorted(set(mine) - set(theirs))
    if len(lost) > MISSING:
        why.append(f"the broker's calendar lacks {len(lost)} of {len(mine)} sessions: ours is used")
        out = mine | theirs
    else:
        out = dict(theirs)
        if lost:
            why.append(f"no sessions by the broker, but by our calendar: {', '.join(map(str, lost))}")
    if more := sorted(set(theirs) - set(mine)):
        why.append(f"sessions by the broker, but not by our calendar: {', '.join(map(str, more))}")
    if today in mine and today not in theirs:
        why.append(f"{today} is a session by our calendar: running")
        out[today] = mine[today]
    for d in sorted(set(mine) & set(theirs)):
        if mine[d] != theirs[d]:
            out[d] = min(mine[d], theirs[d])
            why.append(f"{d} closes at {theirs[d]:%H:%M} by the broker and at {mine[d]:%H:%M} by our calendar: "
                       "the earlier one is used")  # fmt: skip
    return dict(sorted(out.items())), why


class Hours:
    """Asks the broker for today's close every quarter of an hour, in a thread: a slow answer must not hold up a round.
    ``close`` changes only after two equal answers, for selling everything three hours early costs money too."""

    def __init__(self, ask: Callable[[date, date], dict[date, datetime]], close: datetime, every: float = AGAIN,
                 confirm: float = 30) -> None:  # fmt: skip
        self.close, self.problem = close, ""
        self._ask, self._day, self._every, self._confirm = ask, close.date(), every, confirm
        self._stop = threading.Event()
        threading.Thread(target=self._run, name="hours", daemon=True).start()

    def _run(self) -> None:
        while not self._stop.wait(self._every):
            self.look()

    def look(self) -> None:
        got = self._answer()
        if got and got < self.close:
            time.sleep(self._confirm)
            if self._answer() == got:
                self.close = got

    def _answer(self) -> datetime | None:
        try:
            got = self._ask(self._day, self._day).get(self._day)
        except Exception as e:  # noqa: BLE001 - the next look comes
            log.warning("today's hours not checked: %s", type(e).__name__)
            return None
        self.problem = "" if got else "the broker's calendar does not list today any more"
        return got

    def stop(self) -> None:
        self._stop.set()
