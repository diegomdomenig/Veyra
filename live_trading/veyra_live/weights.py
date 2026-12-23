"""How much of its normal size each trade gets, solved anew by research for every quarter:
``python -m veyra_live weights`` copies the file. An old file is an alert, not a reason to stop trading.

Research writes a quarter's row only once it has a session of that quarter. Before the first one the new weights stand in
``next``, solved from all data there is: they are the quarter's own if the data reach to the last session before it."""

from __future__ import annotations

import json
import math
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from . import sessions
from .settings import LIVE, ROOT

SOURCE = ROOT / "data" / "ho_book" / "research" / "intraday" / "strategy" / "weights.json"
PATH = LIVE / "weights.json"
MOST = 5.0  # a larger weight is a mistake in the file
TRADES = ("LL25", "LL21", "L-04", "EV111", "EV110", "EV110 3d", "EV39", "EV34", "EV129", "UD-03", "LW-01", "FI-13", "LD-12",
          "ST-02", "SH-02")  # fmt: skip
KEEP = "plan", "quarters", "weights", "next"


def _quarter(day: date) -> date:
    return date(day.year, (day.month - 1) // 3 * 3 + 1, 1)


def _read(path: Path) -> dict:
    """The file, or ValueError with what is wrong with it."""
    d = json.loads(path.read_text(encoding="utf8"))
    quarters = [date.fromisoformat(q) for q in d["quarters"]]
    if not quarters or quarters != sorted(set(quarters)):
        raise ValueError("its quarters are not in order")
    for trade, w in d["weights"].items():
        if len(w) != len(quarters):
            raise ValueError(f"{trade} has {len(w)} weights for {len(quarters)} quarters")
    ahead = d.get("next") or {"data_to": f"{quarters[-1]}", "weights": {}}
    date.fromisoformat(ahead["data_to"])
    for trade, w in [*d["weights"].items(), *((t, [x]) for t, x in ahead["weights"].items())]:
        if not all(isinstance(x, int | float) and math.isfinite(x) and 0 <= x <= MOST for x in w):
            raise ValueError(f"{trade} has a weight that is none")
    if not d["weights"]:
        raise ValueError("it holds no weights")
    return d | {"next": ahead}


def _ahead(d: dict) -> date | None:
    """The quarter that ``next`` is for: the one that begins with the session after its data. None if they end within a quarter."""
    to = date.fromisoformat(d["next"]["data_to"])
    after = _quarter(sessions.following(to))
    return after if d["next"]["weights"] and after > _quarter(to) else None


def load(session: date, names: Sequence[str] = TRADES, path: Path | None = None) -> tuple[dict[str, float], list[str]]:
    """The weight of every trade in the file, and of all ``names``, on ``session``; and what to alert about."""
    try:
        d = _read(path or PATH)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return dict.fromkeys(names, 1.0), [f"no weights ({type(e).__name__}: {e}): every trade counts 1.0"]
    quarters = [date.fromisoformat(q) for q in d["quarters"]]
    past = [i for i, q in enumerate(quarters) if q <= session]
    if not past:
        return dict.fromkeys(names, 1.0), [f"the weights begin with {quarters[0]}: every trade counts 1.0"]
    i, why = past[-1], []
    if quarters[i] != _quarter(session):
        why.append(f"the weights are those of the quarter from {quarters[i]}: research has to solve the new one with all data of the quarter "
                   f"before (it has them to {d['next']['data_to']}), then `python -m veyra_live weights`")  # fmt: skip
    out = {t: float(w[i]) for t, w in d["weights"].items()}
    if quarters[i] != _quarter(session) and _ahead(d) == _quarter(session):
        out, why = {t: float(x) for t, x in d["next"]["weights"].items()}, []
    if lost := sorted(set(names) - set(out)):
        why.append(f"no weight for {', '.join(lost)}: 1.0")
    return dict.fromkeys(lost, 1.0) | out, why


def copy(source: Path | None = None, path: Path | None = None) -> str:
    """Take over research's file, once it is found right. Returns what changed."""
    source, path = source or SOURCE, path or PATH
    d = _read(source)
    try:
        old = {t: w[-1] for t, w in _read(path)["weights"].items()}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        old = {}
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps({k: d[k] for k in KEEP if k in d}, indent=1), encoding="utf8")
    tmp.replace(path)
    new = {t: w[-1] for t, w in d["weights"].items()}
    lines = [f"  {t:9s} {old.get(t, '-')!s:>6} -> {w}" for t, w in new.items() if old.get(t) != w]
    lines += [f"  {t:9s} is gone" for t in old if t not in new]
    changed = len(lines)
    if q := _ahead(d):
        lines += [f"from {q}:", *(f"  {t:9s} {new.get(t, '-')!s:>6} -> {w}" for t, w in d["next"]["weights"].items())]
    return "\n".join([f"weights from {d['quarters'][-1]}, {len(new)} trades; {changed} changed", *lines])
