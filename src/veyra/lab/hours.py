"""When the lab rests: the PC belongs to live trading then.

On trading days from before the morning's programs until the evening after the close, and every day
around the two jobs of the evening. ``pause`` is a function of the clock alone, so the service,
which asks every moment, needs no memory of it. Times are New York time.
"""

from __future__ import annotations

from datetime import date, datetime, time

from veyra import config
from veyra.qa import nyse_calendar

MORNING = time(5, 15)
EVENING, EARLY_EVENING = time(16, 15), time(13, 15)  # the second after a close at 13:00
NIGHTLY = ((time(20, 30), time(20, 45)), (time(22, 15), time(22, 50)))


def _of(day: date) -> list[tuple[time, time, str]]:
    out = [(a, b, "the evening's jobs") for a, b in NIGHTLY]
    if nyse_calendar.is_session(day):
        end = EARLY_EVENING if nyse_calendar.is_early_close(day) else EVENING
        out.append((MORNING, end, "live trading"))
    return out


def pause(at: float | None = None) -> tuple[float, str] | None:
    """(when it ends, why) when the lab rests at the time ``at`` (seconds since 1970; default:
    now), else None."""
    now = datetime.now(config.NY) if at is None else datetime.fromtimestamp(at, config.NY)
    for a, b, why in _of(now.date()):
        if a <= now.time() < b:
            return datetime.combine(now.date(), b, config.NY).timestamp(), why
    return None


def clock(at: float) -> str:
    """A moment as people say it: "16:15 New York", with the day when it is not today."""
    t, today = datetime.fromtimestamp(at, config.NY), datetime.now(config.NY).date()
    day = "" if t.date() == today else f"{t:%a %d %b} "
    return f"{day}{t:%H:%M} New York"
