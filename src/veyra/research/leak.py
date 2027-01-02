"""Look-ahead and look-back tests for alphas, for use in tests (synthetic data only).

Four reusable assertions:

- ``assert_no_future_rows``: changing every input after row t leaves the score at rows <= t
  unchanged (the rule of every alpha: decided with data up to its row);
- ``assert_no_same_day_leak``: the 15:30 rule of round 2 (``veyra.research.snapshot``,
  decision 1). Changing row t's full-day data (``FULL_DAY``: close, high, low, VWAP, volume,
  trades, dollar volume, return, log price, open->close and VWAP returns; the ``suspect``
  flag; the market capitalisation at the close, ``fund["mcap"]``; and any post-cutoff input
  the caller seeds) leaves the score at rows <= t unchanged, for every row of a block of
  ``DEFAULT_BLOCK`` (42) consecutive rows (two whole 21-session refit periods) and for
  random rows of the second half;
- ``assert_no_same_day_leak_weights``: the same for the evaluator's weights built from the
  alpha (ranking, industry and style neutralisation, smoothing, volatility scaling), so the
  exposures the evaluator adds are held to the rule too;
- ``assert_lookback_cap``: the 4-year look-back cap of decision 12. Changing every input
  older than ``LOOKBACK_SESSIONS`` (1,008) sessions before a row leaves the score at that row
  unchanged (on ``synthetic(T=1300, low_turnover=True)`` or any panel longer than the cap).

**Alphas of the opening auction** (``Alpha.at == "open"``) decide at 09:25. For them the same-day
test moves all of row t that a session makes: the fields above, the open and ``r_on``, the fundamentals
as known at 15:30 and ``mcap``, and a few names have no bar at all; the fundamentals as known at 09:25
(``<item>__open``, what ``ctx.fund`` gives this kind) stay. The snapshot
of 09:25 (``last_0925``, ``r_0925`` ...), the splits and dividends of t and the members stay. The
context they get is that of their kind: the fields of 15:30 and 15:45 raise an error. An alpha of the
closing auction may use the snapshot of 09:25 of t as well.

For the closing auction, what stays fixed is what is observed by 15:30: the raw snapshot (``snapshot.RAW``: the last
price, high, low, VWAP and volume before the cutoff), the open and ``r_on`` of t, filings.
The close of t moves by a random factor per name and everything computed from it moves with
it consistently: the return and log price of t, the open->close return, the market
capitalisation at the close (so ``mcap_1530`` is unchanged), and the derived snapshot fields,
recomputed from the moved close (``q_1530 = last_1530 / close`` moves; ``r_1530``,
``logp_1530`` and ``r_id_1530``, which are 15:30 quantities, do not). An expression that
recovers the close from ``q_1530`` (``(1 + r_1530) / q_1530 - 1`` is the return of t) fails.
The fields of 15:45, when the lab's ideas decide, are there beside them and hold by the same rules:
this check has no clock, it parts what is known before the close from the close. That an alpha of
15:30 reads nothing later is for ``real_leak`` to find.
The ``suspect`` flag of t, derived from the full-day return, is recomputed from the moved
return and flipped on a random quarter of the names (no synthetic move reaches the 5x
threshold, so recomputing alone would never change it).

Inputs an alpha reads from disk through ``ctx.get(key, loader)`` (trade features, event
tables, ...) can be put under test by seeding them: ``post_cutoff={key: array}`` are perturbed
at row t like the full-day bar, ``seed={key: array}`` are given unchanged to both runs.

Leaks confined to some rows. Many alphas refit every 21 sessions (a regression, PCA or graph
rebuilt at its refit row and held until the next); a leak in the refit only shows on refit
rows. Random rows find it by luck (10 random rows of 200 miss a 1-in-21 row about 60% of the
time), so the same-day test always covers a whole block of consecutive rows: every row of two
refit periods, wherever the schedule is anchored. Since it checks every row <= t, it also
catches a refit that reads the next row (perturbing row r + 1 moves the score of r). The
future-rows test runs at several ``t0`` (``future_t0s``): on, just before and just after
boundaries of 21, 63 and 252 sessions, anchored at row 0 and at ``start_row``.

``synthetic`` builds a panel, a consistent snapshot and fundamentals to run them on; its
sessions are NYSE trading days, so alphas that count calendar time (annual, quarterly or
day-of-month windows) see real-world spacing. ``disk_inputs`` makes the arrays alphas read from
disk through ``ctx.get`` (the round-2 ETF series) for a synthetic panel, and ``check_alpha``
runs every check on one alpha and returns the problems found (for a pre-evaluation check).
"""

from __future__ import annotations

import math
import os
import sys
import warnings
from collections.abc import Callable, Mapping
from contextlib import contextmanager
from dataclasses import replace

import numpy as np

from veyra.research import fund as fundmod
from veyra.research import ops, snapshot
from veyra.research.alphas.base import SNAP_0925, SNAP_1545, Alpha, Ctx
from veyra.research.panel import LOOKBACK_SESSIONS, Panel

# full-session (post-cutoff) panel fields of session t
FULL_DAY = (
    "close", "high", "low", "vwap", "volume", "trades", "dv", "ret", "logp", "r_id", "r_vwap",
)  # fmt: skip
# fields of session t a 15:30 decision may use; ``q_1530`` is not one of them: it is the 15:30
# price over the close of t, so it encodes the close
SAME_DAY_OK = ("open", "r_on", *snapshot.RAW, "r_1530", "logp_1530", "r_id_1530",
               *(k for k in SNAP_1545 if k != "q_1545"))  # fmt: skip
# moved consistently with the close of t (``_move_close``), the others of FULL_DAY at random
WITH_CLOSE = ("close", "ret", "logp", "r_id")
MORNING = ("open", "r_on")  # moved with row t for an alpha that decides at 09:25
SPLIT_DAYS = 0.01  # share of name-sessions with a split in ``synthetic(odd_days=True)``
NO_BAR = 0.05  # share of names that have no bar on the moved row then
SUSPECT_LOG = math.log(5.0)  # ``ret_suspect``: moves beyond 5x either way (veyra.clean.prices)
SUSPECT_FLIP = 0.25  # share of names whose suspect flag of t is flipped
DEFAULT_ROWS = 10  # random perturbed rows per same-day test (besides the block)
DEFAULT_BLOCK = 42  # consecutive perturbed rows per same-day test: two 21-session periods
REFIT_PERIODS = (252, 63, 21)  # refit schedules the tests align their rows and t0 to
LOW_TURNOVER = 0.0005  # daily turnover of half the names in ``synthetic(low_turnover=True)``

AlphaFn = Callable[[Panel, Ctx], np.ndarray]


def synthetic(
    T: int = 400, N: int = 60, seed: int = 0, low_turnover: bool = False, odd_days: bool = False
) -> tuple[Panel, dict[str, np.ndarray], dict[str, np.ndarray]]:
    """(panel, snapshot, fundamentals) of random but internally consistent data: the 15:30
    price is between the open and the close path, every snapshot field is NaN where a stock
    has no 15:30 bar (about 2% of name-sessions). The snapshots of 09:25 (``morning``) and 15:45
    (``evening``) are in the same dictionary.

    The market cap is 50 x the dollar volume: every name trades about 2% of its shares a day.
    With ``low_turnover`` every other name trades ``LOW_TURNOVER`` (0.05%) a day instead
    (market cap 2,000 x the dollar volume), the rest stay at 2%: weights decayed by turnover
    (a holder's cost basis, ``1 - turnover`` compounded) then keep about 60% of their weight
    4 years back, where at 2% a day they keep 1e-9 and a window reaching past the look-back
    cap would go unseen. The look-back data of ``check_alpha`` and the registry tests use it.

    ``odd_days`` adds what an alpha may treat as a case of its own: splits (``SPLIT_DAYS`` of the
    name-sessions, prices as traded, so they jump), and names whose first or last bar lies among the
    rows of the same-day test. A score that reads the day's return on such days only, as in
    ``np.where(p.split != 1, p.ret, x)``, is else the same with and without the move."""
    rng = np.random.default_rng(seed)
    ret = rng.normal(0, 0.02, (T, N))
    r_on = rng.normal(0, 0.008, (T, N))
    r_id = (1 + ret) / (1 + r_on) - 1
    logp = np.cumsum(np.log1p(ret), 0)
    close = 50 * np.exp(logp)
    split = _splits(T, N, seed) if odd_days else np.ones((T, N))
    close = close / np.cumprod(split, axis=0)
    opn = close / (1 + r_id)
    hi = close * np.exp(np.abs(rng.normal(0, 0.01, (T, N))))
    lo = close * np.exp(-np.abs(rng.normal(0, 0.01, (T, N))))
    member = np.ones((T, N), bool)
    f32 = np.float32
    # dividends about quarterly, from their own stream (the other fields as before)
    div = np.where(np.random.default_rng(seed + 7919).random((T, N)) < 0.016, 0.2, 0.0)
    p = Panel(
        dates=sessions("2011-01-03", T), ids=[f"S{i}" for i in range(N)],
        ret=ret, logp=logp, dv=rng.lognormal(18, 0.5, (T, N)), suspect=np.zeros((T, N), bool),
        member=member, primary=member.copy(),
        sic2=np.tile((np.arange(N) % 5 + 20).astype(np.int16), (T, 1)), cik=[None] * N,
        formation=np.zeros(T, bool), open=opn.astype(f32), high=hi.astype(f32),
        low=lo.astype(f32), close=close.astype(f32),
        vwap=(close * np.exp(rng.normal(0, 0.003, (T, N)))).astype(f32),
        volume=rng.lognormal(13, 0.5, (T, N)).astype(f32),
        trades=rng.lognormal(8, 0.5, (T, N)).astype(f32), split=split.astype(f32),
        div=div.astype(f32),
        r_on=r_on, r_id=r_id, r_vwap=rng.normal(0, 0.02, (T, N)),
    )  # fmt: skip
    # 15:30: most of the open -> close move, plus noise
    last = opn * np.exp(0.8 * np.log(close / opn) + rng.normal(0, 0.004, (T, N)))
    vol = p.volume * rng.uniform(0.6, 0.9, (T, N))
    raw = {
        "last_1530": last,
        "high_1530": np.maximum(np.minimum(hi, np.maximum(last, opn) * 1.003), last),
        "low_1530": np.minimum(np.maximum(lo, np.minimum(last, opn) * 0.997), last),
        "vwap_1530": (opn + last) / 2,
        "volume_1530": vol,
        "trades_1530": p.trades * vol / p.volume,
        "n_minutes_1530": np.full((T, N), 360.0),
    }
    gone = rng.random((T, N)) < 0.02
    raw = {k: np.where(gone, np.nan, v).astype(f32) for k, v in raw.items()}
    snap = raw | snapshot.derive(p, raw) | evening(p, raw, seed) | morning(p, seed)
    q = np.arange(T) // 63  # fundamentals: a new value each quarter
    fd = {}
    for item in fundmod.ITEMS:
        v = rng.lognormal(20, 1.0, (q.max() + 1, N))
        fd[item] = v[q]
    mult = np.full(N, 50.0)
    if low_turnover:
        mult[1::2] = 1.0 / LOW_TURNOVER
    fd["mcap"] = p.dv * mult[None, :]
    # half the stocks report after 09:25: the open kind has their values a session later
    for item in fundmod.ITEMS[1:]:
        v = fd[item].copy()
        v[1:, ::2] = fd[item][:-1, ::2]
        fd[f"{item}__open"] = v
    if odd_days:
        p, snap = _some_days_only(p, snap, seed)
    return p, snap, fd


def _splits(T: int, N: int, seed: int) -> np.ndarray:
    """(T, N) split factors: 2 or 3 new shares for one, or one for ten."""
    rng = np.random.default_rng(seed + 211)
    return np.where(rng.random((T, N)) < SPLIT_DAYS, rng.choice([2.0, 3.0, 0.1], (T, N)), 1.0)


def _some_days_only(p: Panel, snap: dict, seed: int) -> tuple[Panel, dict]:
    """One name in twelve begins and one in twelve ends on a row of the same-day test's block."""
    rng = np.random.default_rng(seed + 212)
    names, k = rng.permutation(p.N), max(p.N // 12, 1)
    day = rng.choice(block_rows(p.T), p.N)
    first, last = np.zeros(p.N, int), np.full(p.N, p.T)
    first[names[:k]], last[names[k : 2 * k]] = day[names[:k]], day[names[k : 2 * k]]
    row = np.arange(p.T)[:, None]
    here = (row >= first) & (row <= last)

    def only(v, on=here):
        return np.where(on, v, np.nan).astype(v.dtype)

    flags = {k: getattr(p, k) & here for k in ("member", "primary")}
    since = {k: only(getattr(p, k), here & (row > first)) for k in ("ret", "r_on", "r_vwap")}
    rest = {k: only(getattr(p, k)) for k in (*FULL_DAY, "open") if k not in since}
    since = {k: np.where(first > 0, v, getattr(p, k)) for k, v in since.items()}  # (row 0 as it was)
    return replace(p, **flags, **since, **rest), {k: only(v) for k, v in snap.items()}


def morning(p: Panel, seed: int = 0) -> dict[str, np.ndarray]:
    """The snapshot of 09:25 for a synthetic panel: prices most of the way from the last close to the
    open, NaN for the 40% of name-sessions without a trade before the open and on the first row.
    Random numbers of its own, so that the rest of ``synthetic`` is what it was before."""
    rng = np.random.default_rng(seed + 9925)
    shape = p.ret.shape
    before = ops.delay(np.asarray(p.close, np.float64), 1) / np.asarray(p.split, np.float64)
    last = before * np.exp(0.7 * np.log(p.open / before) + rng.normal(0, 0.003, shape))
    last = np.where(rng.random(shape) < 0.4, np.nan, last)
    r = last / before - 1.0
    wide = np.exp(np.abs(rng.normal(0, 0.004, shape)))
    vol = p.volume * rng.uniform(0.001, 0.02, shape)
    out = {
        "last_0925": last, "high_0925": last * wide, "low_0925": last / wide,
        "vwap_0925": last * np.exp(rng.normal(0, 0.001, shape)), "volume_0925": vol,
        "trades_0925": np.ceil(vol / 200), "n_minutes_0925": rng.integers(1, 60, shape) * 1.0,
        "r_0925": r,
    }  # fmt: skip
    out = {k: np.where(np.isfinite(last), v, np.nan).astype(np.float32) for k, v in out.items()}
    return out | {"logp_0925": ops.delay(p.logp, 1) + np.log1p(r)}


def evening(p: Panel, raw: Mapping[str, np.ndarray], seed: int = 0) -> dict[str, np.ndarray]:
    """The snapshot of 15:45: half the way from the price of 15:30 (``raw``) to the close, plus noise.
    Random numbers of its own, too."""
    from veyra.research import closing

    rng = np.random.default_rng(seed + 1545)
    at = {k: np.asarray(v, np.float64) for k, v in raw.items()}
    last = np.sqrt(at["last_1530"] * p.close) * np.exp(rng.normal(0, 0.002, p.ret.shape))
    more = rng.uniform(1.02, 1.08, p.ret.shape)
    out = {
        "last_1545": last, "high_1545": np.maximum(at["high_1530"], last),
        "low_1545": np.minimum(at["low_1530"], last),
        "vwap_1545": 0.95 * at["vwap_1530"] + 0.05 * last,
        "volume_1545": at["volume_1530"] * more, "trades_1545": at["trades_1530"] * more,
        "n_minutes_1545": at["n_minutes_1530"] + 15,
    }  # fmt: skip
    out = {k: v.astype(np.float32) for k, v in out.items()}
    return out | closing.derive(p, out)


def sessions(start: str, T: int) -> np.ndarray:
    """``T`` consecutive NYSE trading days (weekdays without NYSE holidays) from ``start`` on,
    as datetime64[D]."""
    from veyra.qa.nyse_calendar import holidays

    y0 = int(start[:4])
    hol = [np.datetime64(d) for y in range(y0, y0 + T // 240 + 2) for d in holidays(y)]
    d = np.busday_offset(np.datetime64(start, "D"), np.arange(T), roll="forward",
                         holidays=hol)  # fmt: skip
    return d.astype("datetime64[D]")


def disk_inputs(p: Panel, seed: int = 5) -> tuple[dict[str, np.ndarray], dict[str, np.ndarray]]:
    """(post_cutoff, seed): synthetic stand-ins for the arrays alphas read from disk through
    ``ctx.get``, on ``p``'s rows, split as the checks need them: ``post_cutoff`` holds the
    full-day data of a row (moved with the close in the same-day test), ``seed`` what is
    known by 15:30. No alpha has such arrays today. Pass both as ``seed`` to the future-rows and
    look-back tests (which change every input)."""
    return {}, {}


def _boundaries(lo: int, hi: int, anchors=(0,)) -> list[int]:
    """Refit boundaries ``a + k * e`` (``e`` in ``REFIT_PERIODS``, ``a`` in ``anchors``) in
    [lo, hi]: the largest of each (period, anchor)."""
    out = set()
    for e in REFIT_PERIODS:
        for a in anchors:
            b = a + ((hi - a) // e) * e
            if b >= lo:
                out.add(int(b))
    return sorted(out)


def block_rows(T: int, start_row: int = 0, length: int = DEFAULT_BLOCK) -> list[int]:
    """``length`` consecutive rows of the second half of a ``T``-row panel (from
    ``start_row`` on), starting one row before a multiple of the longest period of
    ``REFIT_PERIODS`` that fits, so they hold rows on and around the boundaries of 252, 63
    and 21 sessions; all rows of the second half when it is shorter."""
    lo = max(start_row, T // 2)
    if length <= 0 or lo >= T:
        return []
    if T - lo <= length:
        return list(range(lo, T))
    start = T - length  # no boundary fits: the last rows
    for e in REFIT_PERIODS:
        b = ((T - length + 1) // e) * e
        if b - 1 >= lo:
            start = b - 1
            break
    return list(range(start, start + length))


def future_t0s(T: int, start_row: int = 0) -> list[int]:
    """The ``t0`` of ``assert_no_future_rows``: 90% through the panel, and one row before, on
    and after the last boundary below it of every refit period in ``REFIT_PERIODS``, counted
    from row 0 and from ``start_row`` (a refit at row r that reads row r + 1 shows only for
    t0 = r). All in the second half (from ``start_row``)."""
    hi = int(0.9 * T)
    lo = max(start_row, T // 2)
    out = {hi}
    for b in _boundaries(lo + 1, hi - 1, anchors=sorted({0, start_row})):
        out |= {b - 1, b, b + 1}
    return sorted(t for t in out if lo <= t < T - 1)


def _fn(alpha: Alpha | AlphaFn) -> AlphaFn:
    return alpha.fn if isinstance(alpha, Alpha) else alpha


def _kind(alpha: Alpha | AlphaFn, at: str | None = None) -> str:
    return at or (alpha.at if isinstance(alpha, Alpha) else "close")


def _ctx(p, snap, fund, start_row, seed: Mapping[str, np.ndarray] | None, at="close") -> Ctx:
    """A context that never reads data/: fundamentals and snapshot not given are empty (NaN)
    rather than loaded from the real data root."""
    if snap is None:
        snap = {k: np.full(p.ret.shape, np.nan, dtype=np.float32) for k in snapshot.RAW}
    c = Ctx(p, start_row, fund={} if fund is None else fund, snapshot=snap)
    for k, v in (seed or {}).items():
        c._cache[k] = v
    return c.view(at)


def _snap_for(p: Panel, snap: Mapping[str, np.ndarray]) -> dict[str, np.ndarray]:
    """The snapshot with its derived fields recomputed from ``p`` (when it has the raw last
    price and ``p`` an open): the given derived fields are not trusted to match the panel."""
    from veyra.research import closing

    snap = dict(snap)
    for last, source in (("last_1530", snapshot), ("last_1545", closing)):
        if last in snap and p.open is not None:
            snap |= source.derive(p, snap)
    return snap


def _move_close(p: Panel, fund, t: int, rng: np.random.Generator):
    """(panel, fund) with session t's full-day data changed: the close of each name moved by
    a random factor (float32-exact), the return, log price and open->close return of t and
    the market capitalisation at the close moved with it, the other ``FULL_DAY`` fields
    changed at random, and the ``suspect`` flag of t recomputed and partly flipped."""
    close = np.array(p.close, copy=True)
    c0 = close[t].astype(np.float64)
    f = np.exp(0.1 * rng.normal(0, 1, p.N))
    close[t] = (c0 * f).astype(close.dtype)
    with np.errstate(invalid="ignore", divide="ignore"):
        fe = np.where(np.isfinite(c0) & (c0 > 0), close[t].astype(np.float64) / c0, f)
    fields = {"close": close}
    for name in ("ret", "r_id"):
        x = getattr(p, name)
        if x is not None:
            y = np.array(x, copy=True)
            y[t] = ((1.0 + x[t].astype(np.float64)) * fe - 1.0).astype(y.dtype)
            fields[name] = y
    logp = np.array(p.logp, copy=True)
    logp[t] = logp[t] + np.log(fe)
    fields["logp"] = logp
    for name in FULL_DAY:
        if name not in WITH_CLOSE and getattr(p, name) is not None:
            fields[name] = _bump(getattr(p, name), t, rng)
    sus = np.array(p.suspect, copy=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        big = np.abs(np.log1p(fields["ret"][t].astype(np.float64))) > SUSPECT_LOG
    sus[t] = (sus[t] | big) ^ (rng.random(p.N) < SUSPECT_FLIP)
    fields["suspect"] = sus
    p2 = replace(p, **fields)
    f2 = fund
    if fund is not None and "mcap" in fund:
        mcap = np.array(fund["mcap"], dtype=np.float64, copy=True)
        mcap[t] = mcap[t] * fe
        f2 = dict(fund) | {"mcap": mcap}
    return p2, f2


def _move_day(p: Panel, fund, t: int, rng: np.random.Generator):
    """(panel, fund) with everything a session makes of row t changed, for an alpha that decides
    before it: ``_move_close``, the open and ``r_on``, every fundamental but those of 09:25
    (``<item>__open``), and a share ``NO_BAR`` of the names without a bar."""
    p2, f2 = _move_close(p, fund, t, rng)
    gone = rng.random(p.N) < NO_BAR
    fields = {k: _bump(getattr(p, k), t, rng) for k in MORNING if getattr(p, k) is not None}
    fields |= {k: getattr(p2, k) for k in FULL_DAY if getattr(p2, k) is not None}  # (copies)
    for v in fields.values():
        v[t, gone] = np.nan
    if fund is not None:
        f2 = {k: v if _by_0925(k) else _bump(np.asarray(v), t, rng) for k, v in f2.items()}
    return replace(p2, **fields), f2


def _score(fn: AlphaFn, p, snap, fund, start_row, seed, at: str = "close") -> np.ndarray:
    with np.errstate(all="ignore"):
        out = np.asarray(fn(p, _ctx(p, snap, fund, start_row, seed, at)), dtype=np.float64)
    if out.shape != p.ret.shape:
        raise AssertionError(f"score shape {out.shape}, panel {p.ret.shape}")
    return out


def _bump(x: np.ndarray, rows, rng: np.random.Generator) -> np.ndarray:
    """A copy of x with the given rows changed: multiplied by a random factor (prices,
    volumes) and shifted (returns can be 0). An array without negative values (prices,
    volumes, dividends) is shifted up only, so it stays non-negative."""
    y = np.array(x, dtype=x.dtype, copy=True)
    if y.dtype == bool:
        return y
    r = y[rows].astype(np.float64)
    noise = rng.normal(0, 1, r.shape)
    shift = 0.02 * rng.normal(0, 1, r.shape)
    with np.errstate(invalid="ignore"):
        if not (y < 0).any():
            shift = np.abs(shift)
    r = r * np.exp(0.1 * noise) + shift
    y[rows] = r.astype(y.dtype)
    return y


def _by_0925(name: str) -> bool:
    return name in SNAP_0925 or name.endswith("__open")


def _added(name: str) -> bool:
    """Arrays that ``synthetic`` has since 2027: what is known at 09:25, and the prices of 15:45."""
    return _by_0925(name) or name in SNAP_1545


def _bump_all(d, rows, rng: np.random.Generator, own: np.random.Generator):
    """``d`` with the given rows of every array changed. What was added later takes its numbers from
    ``own``, so that the others get the same ones with and without it."""
    if d is None:
        return None
    return {k: _bump(np.asarray(v), rows, own if _added(k) else rng)
            if np.asarray(v).ndim >= 1 else v for k, v in d.items()}  # fmt: skip


def _check(a: np.ndarray, b: np.ndarray, upto: int, what: str) -> None:
    np.testing.assert_allclose(
        b[: upto + 1], a[: upto + 1], rtol=1e-9, atol=1e-12, equal_nan=True,
        err_msg=f"score at rows <= {upto} changed when {what}",
    )  # fmt: skip


def _perturb_rows(
    score: AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray],
    fund: Mapping[str, np.ndarray] | None,
    rows: int | list[int],
    start_row: int,
    post_cutoff: Mapping[str, np.ndarray] | None,
    seed: Mapping[str, np.ndarray] | None,
    rng_seed: int,
    what: str,
    block: int = DEFAULT_BLOCK,
    at: str = "close",
) -> list[int]:
    rng = np.random.default_rng(rng_seed)
    fund = dict(fund) if fund is not None else None
    seed = dict(seed or {})
    base = _score(score, p, _snap_for(p, snap), fund, start_row, {**seed, **(post_cutoff or {})},
                  at)  # fmt: skip
    if isinstance(rows, int):
        lo = max(start_row, p.T // 2)
        fixed = block_rows(p.T, start_row, block)
        rest = np.setdiff1d(np.arange(lo, p.T), fixed)
        pick = rng.choice(rest, size=min(rows, rest.size), replace=False) if rest.size else []
        rows = sorted({*fixed, *(int(t) for t in pick)})
    rows = [int(t) for t in rows]
    if not any(_varies(base[t]) for t in rows):
        raise AssertionError(f"no finite {what} that varies across names on the tested rows: "
                             "the test checks nothing")  # fmt: skip
    for t in rows:
        p2, f2 = (_move_day if at == "open" else _move_close)(p, fund, t, rng)
        late = (post_cutoff or {}) | (seed if at == "open" else {})  # (``seed``: out by 15:30)
        extra = {k: _bump(v, t, rng) for k, v in late.items()}
        b = _score(score, p2, _snap_for(p2, snap), f2, start_row, {**seed, **extra}, at)
        _check(base, b, t, f"row {t}'s {'' if at == 'open' else 'full-day '}data changed ({what})")
    return rows


def assert_no_same_day_leak(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray],
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    rows: int | list[int] = DEFAULT_ROWS,
    block: int = DEFAULT_BLOCK,
    start_row: int = 0,
    post_cutoff: Mapping[str, np.ndarray] | None = None,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
) -> list[int]:
    """Assert the 15:30 rule: for each test row t, changing row t's full-day data (see the
    module docstring) and every ``post_cutoff`` array leaves the score at rows <= t
    unchanged. The test rows are ``block`` consecutive rows (``block_rows``: every row of
    two 21-session refit periods, by default) and ``rows`` random other rows from the second
    half of the panel, or the given list (then only those). The raw snapshot, the
    fundamentals other than ``mcap`` and the ``seed`` arrays are the same in both runs; the
    derived snapshot fields are recomputed from each run's panel. Returns the rows tested.

    For an alpha of the opening auction all of row t is changed but what 09:25 knows (see the module
    docstring), the ``seed`` arrays too.

    One run of the alpha per tested row. Fails also when the score is NaN on every tested
    row (the test would check nothing)."""
    return _perturb_rows(_fn(alpha), p, snap, fund, rows, start_row, post_cutoff, seed,
                         rng_seed, "score", block, _kind(alpha))  # fmt: skip


def assert_no_same_day_leak_weights(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray],
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    neutral: str | None = None,
    halflife: float = 0,
    scale: str | None = None,
    transform: str | None = None,
    rows: int | list[int] = DEFAULT_ROWS,
    block: int = DEFAULT_BLOCK,
    start_row: int = 0,
    post_cutoff: Mapping[str, np.ndarray] | None = None,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
) -> list[int]:
    """``assert_no_same_day_leak`` on the evaluator's weights of the alpha
    (``evaluate.prepare`` then ``evaluate.weights``) instead of its raw score: the
    neutralisation (industry, beta, volatility, size), the smoothing and ``scale="vol"`` must
    not bring the close of t into the weights of t either. ``neutral``, ``scale`` and
    ``transform`` default to the alpha's (``"industry+style"``, ``"rank"``, ``"rank"`` for a
    bare function)."""
    from veyra.research import evaluate

    fn = _fn(alpha)
    a = alpha if isinstance(alpha, Alpha) else None
    neutral = neutral or (a.neutral if a else "industry+style")
    scale = scale or (a.scale if a else "rank")
    transform = transform or (a.transform if a else "rank")
    gated = bool(a and a.gated)

    def w(p_: Panel, c: Ctx) -> np.ndarray:
        x = evaluate.prepare(fn(p_, c), c, neutral, transform, gated=gated)
        return evaluate.weights(x, c, neutral, halflife, scale, gated=gated)

    return _perturb_rows(w, p, snap, fund, rows, start_row, post_cutoff, seed, rng_seed,
                         "weights", block, _kind(alpha))  # fmt: skip


def assert_no_future_rows(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray] | None = None,
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    t0: int | list[int] | None = None,
    start_row: int = 0,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
) -> list[int]:
    """Assert the score at rows <= t0 is unchanged when every panel, snapshot, fundamental
    and ``seed`` array is changed after row t0, for each ``t0`` (default ``future_t0s``: 90%
    through the panel and the rows on and around the last 21-, 63- and 252-session
    boundaries before it). One run of the alpha per t0. Returns the t0 tested.

    Fails also when the score is NaN on the 20 rows up to every t0 (the test would check
    nothing)."""
    fn, at = _fn(alpha), _kind(alpha)
    rng, own = np.random.default_rng(rng_seed), np.random.default_rng(rng_seed + 925)
    t0s = future_t0s(p.T, start_row) if t0 is None else ([t0] if isinstance(t0, int) else t0)
    t0s = sorted(int(t) for t in t0s)
    base = _score(fn, p, snap, fund, start_row, seed, at)
    if not any(_varies(base[max(t - 20, 0) : t + 1]) for t in t0s):
        raise AssertionError("no finite score that varies across names before t0: the test "
                             "checks nothing")  # fmt: skip
    # one draw of every changed input from the first t0 on; each t0 takes its rows after t0
    lo = slice(t0s[0] + 1, None)
    fields = {
        k: (v, _bump(v, lo, rng))
        for k, v in vars(p).items()
        if isinstance(v, np.ndarray) and v.ndim == 2 and v.dtype != bool and k != "sic2"
    }

    def bumped(d):
        new = _bump_all(d, lo, rng, own)
        return None if d is None else {k: (np.asarray(v), new[k]) for k, v in d.items()}

    snap_b, fund_b, seed_b = bumped(snap), bumped(fund), bumped(seed)

    def cut(pairs, t):
        if pairs is None:
            return None
        out = {}
        for k, (a, b) in pairs.items():
            y = np.array(a, copy=True)
            if y.ndim >= 1 and y.shape[0] > t + 1:
                y[t + 1 :] = b[t + 1 :]
            out[k] = y
        return out

    for t in t0s:
        p2 = replace(p, **cut(fields, t))
        b = _score(fn, p2, cut(snap_b, t), cut(fund_b, t), start_row, cut(seed_b, t), at)
        _check(base, b, t, f"rows after {t} changed")
    return t0s


def assert_no_future_availability(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray] | None = None,
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    t0: int | list[int] | None = None,
    start_row: int = 0,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
) -> list[int]:
    """Assert the score at rows <= t0 does not know which names survive t0 (default: 90%
    through the panel). ``assert_no_future_rows`` changes values and leaves the missing ones
    missing, so a score that reads "has a bar tomorrow", tomorrow's membership or industry
    code, or whether a name lives to the end of the panel passes it. Here a quarter of the
    names stop after t0 (no bar, snapshot or fundamentals, no membership) and the others get
    another industry code and suspect flags. Returns the t0 tested.

    Not part of ``check_alpha`` (the gate of ``library.run``): run it by hand."""
    fn, at = _fn(alpha), _kind(alpha)
    rng = np.random.default_rng(rng_seed)
    t0s = [int(0.9 * p.T)] if t0 is None else ([t0] if isinstance(t0, int) else list(t0))
    base = _score(fn, p, snap, fund, start_row, seed, at)
    if not any(_varies(base[max(t - 20, 0) : t + 1]) for t in t0s):
        raise AssertionError("no finite score that varies across names before t0: the test "
                             "checks nothing")  # fmt: skip
    for t in t0s:
        gone = rng.random(p.N) < 0.25

        def stop(a, t=t, gone=gone):
            y = np.array(a, copy=True)
            if y.shape == p.ret.shape and y.dtype.kind in "fb":
                y[t + 1 :, gone] = np.nan if y.dtype.kind == "f" else False
            return y

        fields = {k: stop(v) for k, v in vars(p).items()
                  if isinstance(v, np.ndarray) and v.ndim == 2}  # fmt: skip
        fields["sic2"][t + 1 :] = fields["sic2"][t + 1 :, ::-1] + 1
        fields["suspect"][t + 1 :] ^= rng.random(p.ret.shape)[t + 1 :] < SUSPECT_FLIP
        snap2, fund2, seed2 = (None if d is None else {k: stop(np.asarray(v)) for k, v in d.items()}
                               for d in (snap, fund, seed))  # fmt: skip
        b = _score(fn, replace(p, **fields), snap2, fund2, start_row, seed2, at)
        _check(base, b, t, f"names stopped after {t}")
    return t0s


def assert_lookback_cap(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray] | None = None,
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    cuts: int | list[int] = 2,
    max_lookback: int = LOOKBACK_SESSIONS,
    start_row: int = 0,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
    rtol: float = 1e-7,
    atol: float | None = None,
) -> list[int]:
    """Assert the look-back cap of decision 12: no score reads data more than
    ``max_lookback`` sessions (default 1,008, 4 years) before its own row.

    For each cut row c (``cuts`` random rows, or the given list), every input on rows before c
    is changed: the panel's float fields (returns, log price, prices, volumes, ...), the
    snapshot, the fundamentals and the ``seed`` arrays (inputs an alpha reads through
    ``ctx.get``). The score on every row from ``c + max_lookback`` on, whose look-back of
    ``max_lookback`` sessions starts at or after c, must not change. Boolean and integer
    fields (membership, the ``suspect`` flag, the SIC codes) are left as they are, as in
    ``assert_no_future_rows``. Returns the cut rows.

    The comparison allows rounding: ``rtol`` 1e-7 and ``atol`` (default 1e-9 times the
    largest absolute score on the checked rows). Rolling sums taken as differences of
    cumulative sums (``ops.ts_sum``, ``ts_mean``, ``ts_std``, ...) carry rounding from every
    earlier row, at about 1e-12 of the score, and pass; so does an exponential average whose
    weight 4 years back is below about 1e-7 (half-life up to about 40 sessions). A longer
    half-life without a cut-off (``ops.ewm`` without ``max_gap``) fails, as does any
    expanding window. The error gives the size of the change. Fails also when the score is
    NaN on every checked row (the test would check nothing) or the panel is too short."""
    fn, at = _fn(alpha), _kind(alpha)
    rng, own = np.random.default_rng(rng_seed), np.random.default_rng(rng_seed + 925)
    T = p.T
    if isinstance(cuts, int):
        hi = T - max_lookback - 20  # leave at least 20 checked rows
        if hi <= 1:
            raise AssertionError(f"panel of {T} rows is too short for a {max_lookback}-row cap")
        cuts = sorted(rng.choice(np.arange(1, hi), size=min(cuts, hi - 1), replace=False))
    cuts = [int(c) for c in cuts]
    base = _score(fn, p, snap, fund, start_row, seed, at)
    checked = base[min(cuts) + max_lookback :]
    if not _varies(checked):
        raise AssertionError("no finite score that varies across names on the checked rows: "
                             "the test checks nothing")  # fmt: skip
    if atol is None:
        atol = 1e-9 * float(np.nanmax(np.abs(checked)))
    for c in cuts:
        before = slice(0, c)
        fields = {
            k: _bump(v, before, rng)
            for k, v in vars(p).items()
            if isinstance(v, np.ndarray) and v.ndim == 2 and v.dtype.kind == "f"
        }
        p2 = replace(p, **fields)

        snap2, fund2, seed2 = (_bump_all(d, before, rng, own) for d in (snap, fund, seed))
        b = _score(fn, p2, snap2, fund2, start_row, seed2, at)
        r = c + max_lookback
        np.testing.assert_allclose(
            b[r:], base[r:], rtol=rtol, atol=atol, equal_nan=True,
            err_msg=f"score at rows >= {r} changed when the inputs before row {c} changed "
            f"(more than {max_lookback} sessions back)",
        )  # fmt: skip
    return cuts


# --------------------------------------------------------------------------- one alpha, all checks

_GUARD = {"on": 0}


def _guard_hook(event: str, args: tuple) -> None:
    """Refuse writes into the data root while ``check_alpha`` runs (an alpha's disk cache
    keyed on the synthetic panel would leave junk there)."""
    if not _GUARD["on"] or event != "open" or len(args) < 3:
        return
    mode, flags = args[1], args[2]
    write = (any(ch in mode for ch in "wax+") if isinstance(mode, str)
             else isinstance(flags, int) and bool(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)))  # fmt: skip
    if not write or isinstance(args[0], int) or args[0] is None:
        return
    from veyra import config

    try:
        path = os.path.normcase(os.path.abspath(os.fsdecode(args[0])))
    except (TypeError, ValueError):
        return
    root = os.path.normcase(os.path.abspath(config.DATA_DIR))
    if path == root or path.startswith(root + os.sep):
        raise PermissionError(f"check_alpha: an alpha wrote into the data root: {args[0]}")


@contextmanager
def _no_data_writes():
    if not getattr(sys, "_veyra_leak_guard", False):
        sys.addaudithook(_guard_hook)
        sys._veyra_leak_guard = True
    _GUARD["on"] += 1
    try:
        yield
    finally:
        _GUARD["on"] -= 1


def _problem(check: str, e: BaseException) -> str:
    if isinstance(e, AssertionError):
        msg = [ln.strip() for ln in str(e).splitlines() if ln.strip()]
        head = "untestable on synthetic data: " if "checks nothing" in str(e) else ""
        return f"{check}: {head}{' | '.join(msg[:5])}"[:600]
    return f"{check}: error: {type(e).__name__}: {e}"[:600]


def _varies(x: np.ndarray) -> bool:
    """True when some row of ``x`` (or the single row ``x``) holds two different finite values.
    A score constant across names on every tested row (all 0, as an alpha built on an event
    table that has no rows for the synthetic ids gives) carries nothing a check could catch:
    the checks report it "untestable" instead of passing it (2026-12-18)."""
    x = np.asarray(x, dtype=np.float64)
    ok = np.isfinite(x)
    if not ok.any():
        return False
    lo = np.where(ok, x, np.inf).min(axis=-1)
    hi = np.where(ok, x, -np.inf).max(axis=-1)
    return bool(np.any(hi > lo))


def check_alpha(
    alpha: Alpha | AlphaFn,
    *,
    same_day: bool | None = None,
    future: bool = True,
    lookback: bool = True,
    T: int = 400,
    N: int = 60,
    T_long: int = 1300,
    N_long: int = 40,
    rows: int = DEFAULT_ROWS,
    block: int = DEFAULT_BLOCK,
    data_seed: int = 0,
    rng_seed: int = 0,
) -> list[str]:
    """Run the same-day, future-rows and look-back checks on one alpha on synthetic data and
    return the problems found, one string per failed check (``"<check>: <message>"``); an
    empty list means it passed all. A check that cannot run because the score is NaN on
    every tested row is reported as ``"<check>: untestable on synthetic data: ..."``; an
    exception from the alpha as ``"<check>: error: ..."``. Never raises for the alpha's
    sake, so a caller (``library.run`` before evaluating a new alpha) decides what to do.

    ``same_day`` (the 15:30 rule of decision 1) defaults to round-2 alphas only (``r2_``
    names, and bare functions): the earlier rounds (dx, rx, ix, the top-level modules) decide
    at the close by design. An alpha of the opening auction (``Alpha.at``) is held to 09:25.

    The same-day and future-rows checks run on ``synthetic(T, N, odd_days=True)``, the look-back check on
    ``synthetic(T_long, N_long, low_turnover=True)`` (longer than the 1,008-session cap, half
    the names trading 0.05% of their shares a day); the inputs of
    ``disk_inputs`` are seeded. Inputs an alpha reads from disk under other ``ctx.get`` keys
    are read from the real data root against the synthetic panel (usually leaving no finite
    score); writes into the data root are refused while it runs. Cost: about ``1 + block +
    rows`` runs of the alpha for the same-day check, ``1 + len(future_t0s(T))`` (about 11)
    for the future rows and 2 longer runs for the look-back."""
    if same_day is None:
        same_day = (not isinstance(alpha, Alpha) or alpha.at == "open"
                    or alpha.name.startswith("r2_"))  # fmt: skip
    out: list[str] = []
    with _no_data_writes(), np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if same_day or future:
            p, snap, fd = synthetic(T=T, N=N, seed=data_seed, odd_days=True)
            post, known = disk_inputs(p)
            if same_day:
                try:
                    assert_no_same_day_leak(alpha, p, snap, fd, rows=rows, block=block,
                                            post_cutoff=post, seed=known, rng_seed=rng_seed)  # fmt: skip
                except Exception as e:  # noqa: BLE001 - reported, not raised
                    out.append(_problem("same_day", e))
            if future:
                try:
                    assert_no_future_rows(alpha, p, snap, fd, seed=post | known,
                                          rng_seed=rng_seed)  # fmt: skip
                except Exception as e:  # noqa: BLE001
                    out.append(_problem("future_rows", e))
        if lookback:
            p, snap, fd = synthetic(T=T_long, N=N_long, seed=data_seed + 1, low_turnover=True)
            post, known = disk_inputs(p)
            try:
                assert_lookback_cap(alpha, p, snap, fd, cuts=1, seed=post | known,
                                    rng_seed=rng_seed)  # fmt: skip
            except Exception as e:  # noqa: BLE001
                out.append(_problem("lookback", e))
    return out
