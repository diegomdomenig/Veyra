"""Company figures as a decision knows them: any item of the 10-K and 10-Q tables, now and some
quarters ago.

``ctx.fund`` gives the latest value of 27 items. Growth, acceleration and steadiness need the values of
earlier quarters as well, and there are 80 more items: 68 in ``clean/sec/fundamentals_ext.parquet``
(buybacks, deferred revenue, stock compensation, interest, goodwill ...) and single quarters in
``fundamentals.parquet``. Here both tables are read one way::

    now = figures.figure(ctx, "deferred_rev_cur")
    year = figures.figure(ctx, "deferred_rev_cur", ago=4)   # the same quarter a year earlier

**When a value counts** is the rule of ``fund_ontime``: from the first decision after EDGAR accepted the
report, for the kind of ``ctx`` (15:45 or 09:25); what an earnings release dates, from the release.
``figure(ctx, item)`` is equal to ``ctx.fund(item)`` for the items both have.

**Quarters ago** counts back from the latest period known at the decision, by its end date: the
period that ended ``ago`` x 91.3 days earlier, give or take ``NEAR`` days. So a change over ``ago=4``
compares two values which were both known, and both as first reported. It is NaN when that period is
not in the table or came in later than the latest one and is not there yet.

Kept on disk is one small table per item and kind: each stock's observations with the session from which
they count (``observations``). The (T, N) arrays are laid from it when they are asked for, in about a
tenth of a second, so any number of items and quarters costs no space.
"""

from __future__ import annotations

import hashlib
import logging
import os
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import fund as F
from veyra.research import fund_ontime, ops, sources, timing
from veyra.research.fast_ops import _run  # (it also names numba's folder)
from veyra.research.panel import research_dir
from veyra.sec.fundamentals import STALE_DAYS

from numba import njit, prange  # noqa: E402  isort: skip

log = logging.getLogger(__name__)

EXT = "clean/sec/fundamentals_ext.parquet"
QUARTER = 365.25 / 4
NEAR = 25  # days: fiscal quarters end on a weekday of their own, and some have 12 or 16 weeks
KEEP = 1  # folders of older tables or code that stay (another process may read them)

VALUE, STD, STD_CHANGE, AGE, END = range(5)


# --------------------------------------------------------------------------- the observations


def _names() -> dict[str, str]:
    """{item: its table}, by the rules that make the tables."""
    from veyra.sec import fundamentals as U
    from veyra.sec import fundamentals_ext as X

    out = {}
    for items, table in ((X.ITEMS, EXT), (U.ITEMS, timing.FUND)):
        for name, (kind, _) in items.items():
            out |= dict.fromkeys([f"{name}_q", f"{name}_ttm"] if kind == "flow" else [name], table)
    return out | dict.fromkeys(("gross_profit_q", "gross_profit_ttm", "earnings_ann", *U.ANNOUNCED_ITEMS), timing.FUND)


def items() -> list[str]:
    """Every item ``figure`` knows."""
    return sorted(_names())


def _table(item: str) -> str:
    if item not in _names():
        also = ": take ctx.mcap_now" if item == "mcap" else ""
        raise KeyError(f"no report has an item {item!r}{also}; known: {', '.join(items())}")
    return _names()[item]


def _rows(p, table: str, names: list[str], at: str) -> dict[str, np.ndarray]:
    lf = pl.scan_parquet(config.DATA_DIR / table).filter(pl.col("item").is_in(names))
    who, (x,) = fund_ontime._bounded(fund_ontime.companies(p.ids), fund_ontime._dated(lf, at))
    of = pl.DataFrame([(b[0], j) for j, bs in enumerate(who) for b in bs], orient="row",
                      schema={"cik": pl.String, "col": pl.Int64})  # fmt: skip
    # (a period that ends after it was known has a mistyped date: as ``fundamentals.asof``)
    x = x.filter(pl.col("end") <= pl.col("avail")).join(of, on="cik").sort(
        "col", "avail", "end", "cik", maintain_order=True)  # fmt: skip
    row = np.searchsorted(p.dates.astype("datetime64[D]"), x["avail"].to_numpy().astype("datetime64[D]"))
    end = x["end"].cast(pl.Int32).to_numpy()
    out = np.column_stack([x["col"].to_numpy(), row, end, x["value"].to_numpy()]).astype(np.float64)
    item, there = x["item"].to_numpy(), row < p.T
    return {name: out[there & (item == name)] for name in names}


_FOLDERS = {}  # {(panel's id, kind): (panel, folder)}, emptied when a look-ahead check changes worlds


def folder(p, kind: str = "figures", code: tuple[str, ...] = (__name__, "veyra.research.fund_ontime")) -> Path:
    """Where arrays of ``kind`` made from this panel, the filings and ``code`` are kept."""
    hit = _FOLDERS.get((id(p), kind))
    if hit is None or hit[0] is not p:
        made_from = f"{fund_ontime._stamp()}\n{F._stamp([config.DATA_DIR / EXT])}\n{sources.own_code(code)}"
        h = hashlib.blake2b(made_from.encode(), digest_size=6).hexdigest()
        hit = _FOLDERS[id(p), kind] = (p, research_dir() / kind / f"{F._dir(p).name}_{h}")
    return hit[1]


def observations(p, item: str, at: str) -> np.ndarray:
    """(n, 4) rows of (stock's column, first session whose decision may use it, last day of the
    period in days since 1970, value), sorted by these."""
    if not on_disk(p):
        return _rows(p, _table(item), [item], at)[item]
    d = folder(p)
    path = d / f"{item}_{at}.npy"
    if not path.exists():
        save(path, _rows(p, _table(item), [item], at)[item])
        prune(d)
    return np.load(path)


def build(p) -> None:
    """Make the observations of every item that are missing (about a minute for all), so that no idea
    has to wait for them. An item made here or by itself is the same."""
    d, todo = folder(p), {}
    for name in items():
        for at in ("close", "open"):
            if not (d / f"{name}_{at}.npy").exists():
                todo.setdefault((_table(name), at), []).append(name)
    for (table, at), names in todo.items():
        for k in range(0, len(names), 6):
            log.info("figures: %s, %s ...", at, names[k])
            for name, x in _rows(p, table, names[k : k + 6], at).items():
                save(d / f"{name}_{at}.npy", x)
    if todo:
        prune(d)


def on_disk(p) -> bool:
    """Whether the panel is a file, and not made up: what is made from it is worth keeping."""
    return isinstance(p.ret.base, np.memmap)


def save(path: Path, x: np.ndarray) -> None:
    """``x`` as the file ``path``, whole or not at all."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.stem}.{os.getpid()}.tmp.npy")
    np.save(tmp, x)
    try:
        os.replace(tmp, path)
    except OSError:  # another process was first, and may be reading it
        tmp.unlink(missing_ok=True)


def prune(current: Path, keep: int = KEEP) -> None:
    """Delete the older folders beside ``current`` but the ``keep`` newest."""
    import shutil

    others = [d for d in current.parent.iterdir() if d.is_dir() and d != current]
    for d in sorted(others, key=lambda d: d.stat().st_mtime, reverse=True)[keep:]:
        shutil.rmtree(d, ignore_errors=True)


# --------------------------------------------------------------------------- laying them


@njit(parallel=True, cache=True, error_model="numpy")
def _lay(first, row, end, value, days, kind, ago, n, stale, out):
    """``out`` (N, T) from the observations of each stock, ``first[j]`` to ``first[j + 1]``."""
    T = out.shape[1]
    for j in prange(out.shape[0]):
        out[j] = np.nan
        lo, hi = first[j], first[j + 1]
        ends, vals = np.empty(hi - lo), np.empty(hi - lo)
        q = np.empty(n + 4)
        k, last, since = 0, -1e9, -1
        i = lo
        while i < hi:
            r = row[i]
            while i < hi and row[i] == r:  # all that count from this session
                known = False
                for a in range(k):
                    known |= ends[a] == end[i]
                if not known:  # (a period keeps its first value)
                    ends[k], vals[k] = end[i], value[i]
                    k += 1
                    if end[i] > last:
                        last, since = end[i], r
                i += 1
            stop = row[i] if i < hi else T
            if kind in (AGE, END):
                v = last
            else:
                for a in range(n + 4 if kind == STD_CHANGE else n):
                    near, q[a] = NEAR + 0.5, np.nan
                    for b in range(k):
                        off = abs(ends[b] - (last - QUARTER * (ago + a)))
                        if off < near:
                            near, q[a] = off, vals[b]
                if kind == STD_CHANGE:
                    for a in range(n):
                        q[a] -= q[a + 4]
                v = q[0]
                if kind != VALUE:
                    c, m, s = 0, 0.0, 0.0
                    for a in range(n):
                        if q[a] == q[a]:
                            c += 1
                            m += q[a]
                    m /= max(c, 1)
                    for a in range(n):
                        if q[a] == q[a]:
                            s += (q[a] - m) ** 2
                    v = np.sqrt(s / (c - 1)) if c > max(n // 2, 1) else np.nan
            for t in range(r, stop):
                if days[t] - last > stale:  # nothing new for so long: not known any more
                    break
                out[j, t] = t - since if kind == AGE else v


def _laid(ctx, item: str, kind: int, ago: int = 0, n: int = 1) -> np.ndarray:
    p = ctx.p
    if ctx._fund is not None:  # arrays given by hand (tests, made-up data): a quarter is 63 sessions
        if kind in (AGE, END):
            return np.zeros(p.ret.shape, np.float32)
        if item not in ctx._fund and ctx._fund:  # one of those given stands in for it
            given = sorted(k for k in ctx._fund if "__" not in k and k != "mcap")
            item = given[sum(map(ord, item)) % len(given)] if given else item
        q = [ops.delay(ctx._fund_of(item, True), 63 * (ago + a)) for a in range(n + 4)]
        if kind == STD_CHANGE:
            q = [a - b for a, b in zip(q, q[4:], strict=False)]
        return (q[0] if kind == VALUE else np.std(q[:n], axis=0, ddof=1)).astype(np.float32)
    x = observations(p, item, ctx.at)
    out = np.empty((p.N, p.T), dtype=np.float32)
    first = np.searchsorted(x[:, 0], np.arange(p.N + 1))
    days = p.dates.astype("datetime64[D]").astype(np.int64)
    _run(_lay, first, x[:, 1].astype(np.int64), x[:, 2].copy(), x[:, 3].copy(), days, kind, ago, n,
         STALE_DAYS, out)  # fmt: skip
    return out.T


def figure(ctx, item: str, ago: int = 0) -> np.ndarray:
    """(T, N) ``item`` of the latest period known at each decision, or of the period ``ago`` quarters
    before that one (as known then, NaN without it). Trailing-twelve-month items end in ``_ttm``,
    single quarters in ``_q``, the others are balances at the period's end."""
    return _laid(ctx, item, VALUE, ago)


def spread(ctx, item: str, n: int = 8, change: bool = False) -> np.ndarray:
    """(T, N) standard deviation of ``item`` over the last ``n`` quarters known (more than half of
    them must be there); with ``change`` of its change from the same quarter a year before."""
    return _laid(ctx, item, STD_CHANGE if change else STD, 0, n)


def age(ctx, item: str) -> np.ndarray:
    """(T, N) sessions since the latest period of ``item`` became known: 0 on the first decision that
    knows it. Nothing that came before the panel's first session has a date: it counts from there."""
    return _laid(ctx, item, AGE)


def period(ctx, item: str) -> np.ndarray:
    """(T, N) last day of the latest known period of ``item``, in days since 1970-01-01."""
    return _laid(ctx, item, END)
