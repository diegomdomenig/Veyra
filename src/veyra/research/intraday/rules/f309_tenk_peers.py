"""F309: two peer trades of f67 with their TNIC-3 links and with our own 10-K links.

The trades are f67's own functions, unchanged: LL25 "evening reports, larger reporter" (peers of a
company that reported after the close, in the opening auction, held to the close) and LL21 "opening
auction, blind" (peers of a large name that moved over 4% after hours). Only the source of the peers
differs: ``tnic3``, ``tenk`` (``veyra.links.tenk``, edges_tenk.parquet), or the reporter's ten
closest in one list that are not among its ten closest in the other. Question: do our lists, which can
be kept up to date live, carry the trades as well as TNIC does? No forecast was made; a list that
serves should earn the same within the error, on about as many trades.

Fixed for 2018-2021, after 2012-2017 had been seen (LL25 24.0 against TNIC's 23.5, LL21 20.1 against 20.4): with our
lists each trade earns at least 10 bp gross and at most 5 bp less than with TNIC's.

Look-ahead: the links are read outside ``D``; ``Data.linked`` asks the graph for the session before,
and a list is ``known`` the session after the last filing it uses.
"""

import numpy as np

from . import Spec, Variant, partial, sector
from .f67_earnings_peers import carry, evening

TOP = 10


class Peers:
    """One year of data whose links come from ``src``, whatever kind a rule asks for."""

    def __init__(self, D, src):
        self._D, self._src = D, src

    def __getattr__(self, name):
        return getattr(self._D, name)

    def linked(self, d, j, kind, k=TOP):
        src, _, other = self._src.partition(" not ")
        r, o, w = self._D.linked(d, j, src, k)
        if other:
            a, b, _ = self._D.linked(d, j, other, k)
            keep = ~np.isin(r * self._D.N + o, a * self._D.N + b)
            r, o, w = r[keep], o[keep], w[keep]
        return r, o, w


def reports(D, src):
    return carry(Peers(D, src), t=-5, when="post", share=None, bigger=True)


def after_hours(D, src):
    return evening(Peers(D, src), t=-5)


MOO = Spec(entry="moo")
SOURCES = {
    "TNIC links": "tnic3",
    "our 10-K links": "tenk",
    "pairs only TNIC has": "tnic3 not tenk",
    "pairs only ours has": "tenk not tnic3",
}
TRADES = {
    "LL25": ("evening reports, larger reporter", reports),
    "LL21": ("opening auction, blind", after_hours),
}
VARIANTS = [
    Variant(k, f"{name}: {s}", sector(partial(fn, src=src)), MOO)
    for k, (name, fn) in TRADES.items()
    for s, src in SOURCES.items()
]
DIFFS = [
    (f"{k} {name}: {a}", f"{k} {name}: {b}")
    for k, (name, _) in TRADES.items()
    for a, b in (("our 10-K links", "TNIC links"), ("pairs only ours has", "pairs only TNIC has"))
]
