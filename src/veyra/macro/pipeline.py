"""The whole macro layer in dependency order: FRED/ALFRED vintages, the release calendar
(needs the FRED release ids), Cboe, surveys, then the checks report.

``update(refresh=False)`` downloads only what is missing (a first run is ~15 minutes, bound by
FRED's 120 requests/minute) and rebuilds every table; ``refresh=True`` re-downloads
everything to pick up new vintages.
"""

from __future__ import annotations

import logging

from veyra.macro import calendar, cboe, fred, report, surveys

log = logging.getLogger(__name__)


def update(refresh: bool = False, ids: list[str] | None = None) -> None:
    stats = fred.download_all(ids, refresh=refresh)
    log.info("FRED downloads: %s", stats)
    fred.build(ids)
    calendar.build(refresh=refresh)
    cboe.download(refresh=refresh)
    cboe.build()
    surveys.download(refresh=refresh)
    surveys.build()
    log.info("report: %s", report.write())
