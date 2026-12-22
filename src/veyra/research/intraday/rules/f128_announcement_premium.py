"""F128: stocks earn a premium over the night of their scheduled results. The schedule is last year's date
plus 364 days, or the morning's list of that day's results (point in time, larger companies; those
still without results in the afternoon report after the close)."""

import numpy as np

from . import Spec, Variant, partial, sector, sides
from . import _more as M


def scheduled(D, by="either", slot=None, top=1000, lo=0, loud=None):
    """At 15:40: names expected to report before the next open: long. ``loud``: their move on the
    last results day, above (True) or below the median of the session's names."""
    ok = M.due(D, 0, by, slot) & D.top(top, lo)
    if loud is not None:
        d, j = np.nonzero(ok)
        s = M.last_results(D, 1)[d, j]
        now = np.searchsorted(M.r3.calendar()["date"].to_numpy().astype("datetime64[D]"), D.dates)
        H = M.RD._history(D.year)
        row = np.searchsorted(
            H["dates"], M.r3.calendar()["date"].to_numpy().astype("datetime64[D]")[np.maximum(s, 0)]
        )
        z = np.where((s >= 0) & (s < now[d]), np.abs(H["z"][row, H["col"][j]]), np.nan)
        x = np.full((D.D, D.N), np.nan)
        x[d, j] = z
        for a in np.unique(d):
            v = x[a, ok[a]]
            mid = np.nanmedian(v) if np.isfinite(v).any() else np.nan
            with np.errstate(invalid="ignore"):
                ok[a] &= (x[a] >= mid) if loud else (x[a] < mid)
    return sides(D, 1.0 * ok, 370)


CLOSE, OPEN = Spec(entry="moc", exit="close", days=1), Spec(entry="moc", exit="open", days=1)
VARIANTS = [
    Variant("EV76", "main: close to close", scheduled, CLOSE),
    Variant("EV76", "close to open", scheduled, OPEN),
    Variant("EV76", "last year's date only", partial(scheduled, by="rule"), CLOSE),
    Variant("EV76", "morning list only", partial(scheduled, by="news"), CLOSE),
    Variant("EV76", "sector hedge", sector(scheduled), CLOSE),
    Variant("EV76", "ranks 1001-2000", partial(scheduled, top=2000, lo=1000), CLOSE),
    Variant("EV76", "large move at the last results", partial(scheduled, loud=True), CLOSE, "move at the last results stands for the volume of past ones"),
    Variant("EV76", "small move at the last results", partial(scheduled, loud=False), CLOSE),
]  # fmt: skip
