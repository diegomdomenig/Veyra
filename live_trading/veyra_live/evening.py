"""How the largest names traded after the last close, for LL21: one request a name, made hours before it is needed.

As in research: five-minute stretches from 16:00 to 20:00, and the last price of the last one with a trade.
"""

from __future__ import annotations

import json
import logging
import math
import threading
from collections.abc import Iterable, Mapping
from datetime import date
from datetime import time as clock

from . import prices
from .decide_peers import AFTER_HOURS, LARGE, Evening
from .model import Norm
from .settings import LIVE

log = logging.getLogger(__name__)

FOLDER = LIVE / "evening"
SPAN = clock(16), clock(20)
WITHIN = 20.0  # seconds for all names
AGAIN = 30.0  # seconds until those that failed are asked for again


def read(ticker: str, day: date) -> tuple[float, int]:
    """Last price after the close of ``day``, as traded, and the five-minute stretches with a trade."""
    a, b = (prices._ms(day, t) for t in SPAN)
    d = prices.get(f"/v2/aggs/ticker/{ticker}/range/5/minute/{a}/{b - 1}",
                   {"adjusted": "false", "sort": "asc", "limit": 1000}, 1)  # fmt: skip
    r = [x for x in d.get("results") or [] if a <= x["t"] < b]
    return (float(r[-1]["c"]) if r else math.nan), len(r)


class Evenings:
    """The evening of ``day`` for the ``LARGE`` most traded of ``names``, read in a thread and kept in a file."""

    def __init__(self, names: Iterable[Norm], day: date) -> None:
        self.day = day
        self._ask = {n.ticker: n for n in names if n.member and 0 <= n.rank < LARGE}
        self._path, self._over = FOLDER / f"{day}.json", threading.Event()
        try:
            self._got = {t: (float(p), int(n)) for t, (p, n) in json.loads(self._path.read_text(encoding="utf8")).items()}
        except (OSError, ValueError):
            self._got = {}
        threading.Thread(target=self._run, name="evenings", daemon=True).start()

    def _run(self) -> None:
        while lack := [t for t in self._ask if t not in self._got]:
            new = prices._each(lambda t: read(t, self.day), lack, WITHIN)
            self._got = self._got | new
            try:
                self._path.parent.mkdir(parents=True, exist_ok=True)
                self._path.write_text(json.dumps(self._got), encoding="utf8")
            except OSError as e:
                log.warning("evenings not kept: %s", type(e).__name__)
            if self._over.wait(AGAIN if len(new) < len(lack) else 0.01):
                return

    def of(self, close: Mapping[str, float]) -> dict[str, Evening]:
        """By symbol. ``close``: the official one of that day, as traded; a name without it is missing."""
        return {n.symbol: Evening(p, close[n.symbol], k) for t, n in self._ask.items()
                if n.symbol in close for p, k in [self._got.get(t, (None, 0))] if p is not None}  # fmt: skip

    def close(self) -> None:
        self._over.set()


def main() -> None:
    """Which of them moved after the last close. No decision."""
    from . import norms
    from .model import now
    from .settings import NY

    session = now().astimezone(NY).date()
    x = [n for n in norms.load(session).values() if n.member and 0 <= n.rank < LARGE]
    day = max(d for d in _sessions(session) if d < session)
    got = prices._each(lambda t: read(t, day), [n.ticker for n in x], WITHIN)
    far = {n.symbol: f"{p / n.ref - 1:+.1%}, {k} stretches" for n in x if n.ticker in got
           for p, k in [got[n.ticker]] if abs(p / n.ref - 1) >= AFTER_HOURS}  # fmt: skip
    print(f"{day}: {len(got)} of {len(x)} names; moved {AFTER_HOURS:.0%} or more: {far}")


def _sessions(today: date) -> list[date]:
    from datetime import timedelta

    from . import sessions

    return list(sessions.ours(today - timedelta(days=10), today))


if __name__ == "__main__":
    main()
