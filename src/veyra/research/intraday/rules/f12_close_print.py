"""F12: a closing price far from the last minutes' trades reverts the next day. The entry just
after the close is not tested (no after-hours fills in the engine): only the next open."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, at, partial, ratio


def after_print(D, z=3.0, base="vwap", heavy=True, event=None):
    """At 09:25 the day after: against the gap between the closing auction and the 15:55-16:00
    VWAP (or the 15:50 price), in units of its own 60-session deviation."""
    ref = np.asarray(D.b.vwap[:, 77], np.float64) if base == "vwap" else D.price(380)
    e = ratio(D.after["close"], ref) - 1
    e[D.early] = np.nan
    s = ratio(e, np.sqrt(_roll(e * e, 60, 20)))
    ok = D.top(1000) & (np.abs(s) > z)
    if heavy:
        ok &= ratio(D.after["close_vol"], D.pre["close_vol20"]) > 1
    if event is not None:
        c = D.cal
        ok &= ((c["opex"] | c["month_end"] | c["russell"] | c["msci"]).to_numpy() == event)[:, None]
    d, j = np.nonzero(ok[:-1])  # traded on the next session
    return D.frame(d + 1, j, -5, -np.sign(e[d, j]), z=s[d, j])


O = Spec(entry="moo", exit="minute", at=60)  # noqa: E741
VARIANTS = [
    Variant("TS89", "main: next open to 10:30", after_print, O),
    Variant("TS89", "next open to close", after_print, Spec(entry="moo")),
    Variant("TS89", "from 09:35 to 10:30", lambda D: after_print(D).with_columns(t=5), at(60)),
    Variant("TS89", "2 sigma", partial(after_print, z=2.0), O),
    Variant("TS89", "any auction volume", partial(after_print, heavy=False), O),
    Variant("TS89", "event days", partial(after_print, event=True), O),
    Variant("TS89", "from the 15:50 price", partial(after_print, base="1550"), O),
]
