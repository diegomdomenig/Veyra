"""F158: S&P 500 additions and deletions, from the announcement to the days after the change.

Dates: ``known`` (the session after the evening announcement) and ``last_before`` (the session at
whose close index funds trade), both public by then. Deletions because of a takeover are left out,
by the stated reason. The hold from ``known`` to ``last_before`` varies (1 to 4 sessions mostly), so it
is a chain of one-session trades: the averages are per session held. The engine has no after-hours
fills: the after-hours thesis (FL41) is tested from the next open, split by the size of the jump seen
at 09:25."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, at, partial
from . import _calx as X
from . import _events as E

GONE = "(?i)acquir|merge|consortium|private equity|renamed|no longer listed|bankrupt|changed ticker|purchase"


@lru_cache(maxsize=1)
def changes() -> pl.DataFrame:
    """Announced changes: security, ``side`` (+1 added), ``k`` / ``b`` / ``x``: session numbers of
    ``known``, ``last_before`` and ``effective``."""
    e = pl.read_parquet(X.SEC / "events_sp500.parquet").filter(
        pl.col("announce_basis") == "citation", pl.col("security_id").is_not_null(),
        pl.col("effective").dt.year().is_between(2011, 2023))  # fmt: skip
    add = pl.col("action") == "add"
    e = e.filter(add | ~pl.col("reason").fill_null("acquired").str.contains(GONE))
    s = X.sessions()
    n = {c: pl.Series(np.searchsorted(s, e[v].to_numpy().astype(s.dtype)))
         for c, v in (("k", "known"), ("b", "last_before"), ("x", "effective"))}  # fmt: skip
    e = e.with_columns(side=pl.when(add).then(1).otherwise(-1), **n)
    e = e.select("security_id", "side", "k", "b", "x").filter(pl.col("k") <= pl.col("b"))
    return e.unique(["security_id", "b"], keep="first", maintain_order=True)


def _rows(D, only=0, lead=0):
    """Rows of ``known``, ``last_before`` and ``effective`` (may lie outside), column, side."""
    e, pos = changes(), X.ids(D)
    e = e.filter(pl.col("security_id").is_in(list(pos)), pl.col("b") - pl.col("k") >= lead)
    if only:
        e = e.filter(pl.col("side") == only)
    a = int(X.where(D)[0])
    j = np.array([pos[s] for s in e["security_id"]], np.int64)
    k, b, x, s = (e[c].to_numpy() for c in ("k", "b", "x", "side"))
    return k - a, b - a, x - a, j, s


def held(D, only=0, moc=False, stop=0):
    """Every session from ``known`` to the one before ``last_before`` (less ``stop``)."""
    k, b, _, j, s = _rows(D, only)
    x = np.zeros((D.D, D.N))
    for i in range(k.size):
        x[max(k[i], 0) : max(b[i] - stop, 0), j[i]] = s[i]
    return X.place(D, x, None if moc else -5)


def day(D, on="last", t=None, only=0, side=1, lead=0, run=None, quad=None, gap=None):
    """One session: ``known``, ``last`` (before the change) or ``effective``; additions long,
    deletions short, times ``side``. ``run``: moved this much their way since the announcement;
    ``gap``: (lo, hi) of the move seen at 09:25; ``quad``: on a quarterly expiry, or not."""
    k, b, x, j, s = _rows(D, only, lead)
    d = {"known": k, "last": b, "effective": x}[on]
    m = (d >= 0) & (d < D.D)
    k, d, j, s = k[m], d[m], j[m], s[m]
    ok, a = np.ones(d.size, bool), int(X.where(D)[0])
    if run is not None:
        r = [X.grown(D, i, a + q - 1, least=0.5)[c] for i, q, c in zip(d, k, j, strict=True)]
        ok &= np.nan_to_num(np.array(r)) * s >= run
    if gap is not None:
        with np.errstate(invalid="ignore", divide="ignore"):
            g = (E.premarket(D) / D.pre["pc"] - 1)[d, j] * s
            ok &= (g >= gap[0]) & (g < gap[1])
    if quad is not None:
        ok &= D.cal["quad"].to_numpy()[d] == quad
    t = X.cut(D)[d] if t is None else np.full(d.size, t)
    return D.frame(d[ok], j[ok], t[ok], side * s[ok])


OO = Spec(entry="moo", exit="open", days=1, early=True)
CC = Spec(entry="moc", exit="close", days=1, early=True)
OC = Spec(entry="moo", early=True)
R3 = Spec(entry="moc", exit="close", days=3, early=True)
back, known = partial(day, side=-1), partial(day, on="known")
BIG = (0.03, 9.0)
AH = "after-hours entry is not possible in the engine: from the next open"
CH = "per session held"
VARIANTS = [
    Variant("FL39", "main: first open to the last session's open", held, OO, CH),
    Variant("FL39", "additions", partial(held, only=1), OO, CH),
    Variant("FL39", "deletions", partial(held, only=-1), OO, CH),
    Variant("FL39", "from the first close, to the last close", partial(held, moc=True), CC, CH),
    Variant("FL39", "from the first close, out a session early", partial(held, moc=True, stop=1), CC, CH),
    Variant("FL39", "first open, 4 sessions, lead of 3 or more", partial(known, t=-5, lead=3),
            Spec(entry="moo", exit="close", days=3, early=True), "one trade per change"),
    Variant("FL40", "main: last session, 13:00 to close", partial(day, t=210), Spec()),
    Variant("FL40", "last session, additions", partial(day, t=210, only=1), Spec()),
    Variant("FL40", "last session, deletions", partial(day, t=210, only=-1), Spec()),
    Variant("FL40", "last session, open to close", partial(day, t=-5), OC),
    Variant("FL40", "last session, 15:00 to close", partial(day, t=330), Spec()),
    Variant("FL40", "effective session, 13:00 to close (check)", partial(day, on="effective", t=210), Spec()),
    Variant("FL40", "main: reversal from the last close, 3 sessions", back, R3),
    Variant("FL40", "reversal, additions", partial(back, only=1), R3),
    Variant("FL40", "reversal, deletions", partial(back, only=-1), R3),
    Variant("FL40", "reversal, next open", back, Spec(entry="moc", exit="open", days=1, early=True)),
    Variant("FL40", "reversal, 5 sessions", back, Spec(entry="moc", exit="close", days=5, early=True)),
    Variant("FL40", "reversal after a 3% run-up", partial(back, run=0.03), R3),
    Variant("FL40", "reversal, quarterly dates", partial(back, quad=True), R3),
    Variant("FL40", "reversal, other dates", partial(back, quad=False), R3),
    Variant("FL41", "main: additions, open to 10:00", partial(known, t=-5, only=1), at(30, entry="moo"), AH),
    Variant("FL41", "jump under 2%, open to close", partial(known, t=-5, only=1, gap=(-9, 0.02)), OC, AH),
    Variant("FL41", "jump over 6%, faded to 10:00", partial(known, t=-5, only=1, gap=(0.06, 9), side=-1), at(30, entry="moo"), AH),
    Variant("FL41", "deletions, open to 10:00", partial(known, t=-5, only=-1), at(30, entry="moo"), AH),
    Variant("EV107", "main: gap over 3% faded, open to 11:00", partial(known, t=-5, only=1, gap=BIG, side=-1),
            at(90, entry="moo"), "gap from the last pre-market price"),
    Variant("EV107", "any gap faded, open to 11:00", partial(known, t=-5, only=1, side=-1), at(90, entry="moo")),
    Variant("EV107", "drift: 11:00 to the close 2 sessions later", partial(known, t=90, only=1, lead=2),
            Spec(exit="close", days=2), "2 or more sessions of lead"),
    Variant("EV107", "deletions: gap over 3% faded, open to 11:00", partial(known, t=-5, only=-1, gap=BIG, side=-1), at(90, entry="moo")),
]  # fmt: skip
