"""What we want against what we have, for one stock at one moment: pure functions.

Alpaca holds one position a stock, refuses an order while one the other way is open, and refuses to go through zero in one
order. The trades know nothing of that: each lot wants to buy or to leave. Here the wants of one stock become at most one
order at the market, and orders with a limit beside it. What two lots want of each other changes hands inside our book.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field

from .journal import share_out


@dataclass(frozen=True)
class Want:
    lot: str
    qty: int  # shares, signed: above zero bought
    out: bool = False  # the lot leaves: comes before what enters
    limit: float | None = None
    worth: float = 0.0


@dataclass(frozen=True)
class Leg:
    qty: int  # signed
    parts: dict[str, int]
    limit: float | None = None
    out: bool = False  # a lot leaves with it
    worth: float = 0.0


@dataclass
class Plan:
    legs: list[Leg] = field(default_factory=list)
    buys: dict[str, int] = field(default_factory=dict)  # that change hands inside, against ``sells``
    sells: dict[str, int] = field(default_factory=dict)
    waits: list[Want] = field(default_factory=list)  # not possible now, perhaps a little later
    dropped: list[tuple[Want, str]] = field(default_factory=list)  # never


def _share(total: int, wants: list[Want]) -> dict[str, int]:
    """``total`` shares over wants of one direction: those that leave come first."""
    out: dict[str, int] = {}
    for group in ([w for w in wants if w.out], [w for w in wants if not w.out]):
        n = [abs(w.qty) for w in group]
        k = min(total, sum(n))
        out |= {w.lot: q for w, q in zip(group, share_out(k, n), strict=True) if q}
        total -= k
    return out


def plan(wants: Iterable[Want], held: int, way: Iterable[int] = ()) -> Plan:
    """``held``: what we hold of the stock by our own book, signed; ``way``: what is open of our orders in it, signed."""
    p, way = Plan(), [q for q in way if q]
    wants = [w for w in wants if w.qty]
    firm, limits = [w for w in wants if w.limit is None], [w for w in wants if w.limit is not None]
    buy, sell = [w for w in firm if w.qty > 0], [w for w in firm if w.qty < 0]
    b, s = sum(w.qty for w in buy), -sum(w.qty for w in sell)
    if inside := min(b, s):
        p.buys, p.sells = _share(inside, buy), _share(inside, sell)
    net = b - s
    side = 1 if net > 0 else -1
    if net:
        gone = p.buys if net > 0 else p.sells
        rest = [Want(w.lot, side * (abs(w.qty) - gone.get(w.lot, 0)), w.out, None, w.worth) for w in (buy if net > 0 else sell)
                if abs(w.qty) > gone.get(w.lot, 0)]  # fmt: skip
        if any(q * net < 0 for q in way):
            p.waits += rest
            net = 0
        else:
            at = held + sum(way)
            n = abs(at) if at * net < 0 and abs(net) > abs(at) else abs(net)  # as far as zero, and the rest after that
            if held * net < 0 and abs(sum(way)) + n > abs(held):  # ordered already, not filled: zero is not reached yet
                n = max(abs(held) - abs(sum(way)), 0)
            parts = _share(n, rest)
            if n:
                p.legs.append(Leg(side * n, parts, None, any(w.out for w in rest if w.lot in parts),
                                  sum(w.worth for w in rest if w.lot in parts)))  # fmt: skip
            p.waits += [Want(w.lot, side * (abs(w.qty) - parts.get(w.lot, 0)), w.out, None, w.worth) for w in rest
                        if abs(w.qty) > parts.get(w.lot, 0)]  # fmt: skip
    # orders with a limit cannot be set off against anything: whether they fill is not known
    taken = side if net or p.waits else 0
    for w in sorted(limits, key=lambda w: -w.worth):
        d = 1 if w.qty > 0 else -1
        if (taken and d != taken) or any(q * d < 0 for q in way):
            p.dropped.append((w, "an order the other way in the same auction"))
        elif held * d < 0:
            p.dropped.append((w, "the other side is held by another trade"))
        else:
            taken = d
            p.legs.append(Leg(w.qty, {w.lot: abs(w.qty)}, w.limit, False, w.worth))
    return p
