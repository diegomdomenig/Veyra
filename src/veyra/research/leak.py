"""Look-ahead and look-back tests for alphas, for use in tests (synthetic data only).

Four reusable assertions:

- ``assert_no_future_rows``: changing every input after row t leaves the score at rows <= t
  unchanged (the rule of every alpha: decided with data up to its row);
- ``assert_no_same_day_leak``: the 15:30 rule of round 2 (``veyra.research.snapshot``,
  decision 1). Changing row t's full-day data (``FULL_DAY``: close, high, low, VWAP, volume,
  trades, dollar volume, return, log price, open->close and VWAP returns; the ``suspect``
  flag; the market capitalisation at the close, ``fund["mcap"]``; and any post-cutoff input
  the caller seeds) at random rows leaves the score at rows <= t unchanged;
- ``assert_no_same_day_leak_weights``: the same for the evaluator's weights built from the
  alpha (ranking, industry and style neutralisation, smoothing, volatility scaling), so the
  exposures the evaluator adds are held to the rule too;
- ``assert_lookback_cap``: the 4-year look-back cap of decision 12. Changing every input
  older than ``LOOKBACK_SESSIONS`` (1,008) sessions before a row leaves the score at that row
  unchanged (on ``synthetic(T=1300)`` or any panel longer than the cap).

What stays fixed is what is observed by 15:30: the raw snapshot (``snapshot.RAW``: the last
price, high, low, VWAP and volume before the cutoff), the open and ``r_on`` of t, filings.
The close of t moves by a random factor per name and everything computed from it moves with
it consistently: the return and log price of t, the open->close return, the market
capitalisation at the close (so ``mcap_1530`` is unchanged), and the derived snapshot fields,
recomputed from the moved close (``q_1530 = last_1530 / close`` moves; ``r_1530``,
``logp_1530`` and ``r_id_1530``, which are 15:30 quantities, do not). An expression that
recovers the close from ``q_1530`` (``(1 + r_1530) / q_1530 - 1`` is the return of t) fails.
The ``suspect`` flag of t, derived from the full-day return, is recomputed from the moved
return and flipped on a random quarter of the names (no synthetic move reaches the 5x
threshold, so recomputing alone would never change it).

Inputs an alpha reads from disk through ``ctx.get(key, loader)`` (trade features, event
tables, ...) can be put under test by seeding them: ``post_cutoff={key: array}`` are perturbed
at row t like the full-day bar, ``seed={key: array}`` are given unchanged to both runs.

``synthetic`` builds a panel, a consistent snapshot and fundamentals to run them on.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping
from dataclasses import replace

import numpy as np

from veyra.research import fund as fundmod
from veyra.research import snapshot
from veyra.research.alphas.base import Alpha, Ctx
from veyra.research.panel import LOOKBACK_SESSIONS, Panel

# full-session (post-cutoff) panel fields of session t
FULL_DAY = (
    "close", "high", "low", "vwap", "volume", "trades", "dv", "ret", "logp", "r_id", "r_vwap",
)  # fmt: skip
# fields of session t a 15:30 decision may use; ``q_1530`` is not one of them: it is the 15:30
# price over the close of t, so it encodes the close
SAME_DAY_OK = ("open", "r_on", *snapshot.RAW, "r_1530", "logp_1530", "r_id_1530")
# moved consistently with the close of t (``_move_close``), the others of FULL_DAY at random
WITH_CLOSE = ("close", "ret", "logp", "r_id")
SUSPECT_LOG = math.log(5.0)  # ``ret_suspect``: moves beyond 5x either way (veyra.clean.prices)
SUSPECT_FLIP = 0.25  # share of names whose suspect flag of t is flipped
DEFAULT_ROWS = 10  # perturbed rows per test

AlphaFn = Callable[[Panel, Ctx], np.ndarray]


def synthetic(
    T: int = 400, N: int = 60, seed: int = 0
) -> tuple[Panel, dict[str, np.ndarray], dict[str, np.ndarray]]:
    """(panel, snapshot, fundamentals) of random but internally consistent data: the 15:30
    price is between the open and the close path, every snapshot field is NaN where a stock
    has no 15:30 bar (about 2% of name-sessions)."""
    rng = np.random.default_rng(seed)
    ret = rng.normal(0, 0.02, (T, N))
    r_on = rng.normal(0, 0.008, (T, N))
    r_id = (1 + ret) / (1 + r_on) - 1
    logp = np.cumsum(np.log1p(ret), 0)
    close = 50 * np.exp(logp)
    opn = close / (1 + r_id)
    hi = close * np.exp(np.abs(rng.normal(0, 0.01, (T, N))))
    lo = close * np.exp(-np.abs(rng.normal(0, 0.01, (T, N))))
    member = np.ones((T, N), bool)
    f32 = np.float32
    d0 = np.datetime64("2011-01-03")
    p = Panel(
        dates=d0 + np.arange(T).astype("timedelta64[D]"), ids=[f"S{i}" for i in range(N)],
        ret=ret, logp=logp, dv=rng.lognormal(18, 0.5, (T, N)), suspect=np.zeros((T, N), bool),
        member=member, primary=member.copy(),
        sic2=np.tile((np.arange(N) % 5 + 20).astype(np.int16), (T, 1)), cik=[None] * N,
        formation=np.zeros(T, bool), open=opn.astype(f32), high=hi.astype(f32),
        low=lo.astype(f32), close=close.astype(f32),
        vwap=(close * np.exp(rng.normal(0, 0.003, (T, N)))).astype(f32),
        volume=rng.lognormal(13, 0.5, (T, N)).astype(f32),
        trades=rng.lognormal(8, 0.5, (T, N)).astype(f32), split=np.ones((T, N), f32),
        div=np.zeros((T, N), f32), r_on=r_on, r_id=r_id, r_vwap=rng.normal(0, 0.02, (T, N)),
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
    snap = raw | snapshot.derive(p, raw)
    q = np.arange(T) // 63  # fundamentals: a new value each quarter
    fd = {}
    for item in fundmod.ITEMS:
        v = rng.lognormal(20, 1.0, (q.max() + 1, N))
        fd[item] = v[q]
    fd["mcap"] = p.dv * 50.0
    return p, snap, fd


def _fn(alpha: Alpha | AlphaFn) -> AlphaFn:
    return alpha.fn if isinstance(alpha, Alpha) else alpha


def _ctx(p, snap, fund, start_row, seed: Mapping[str, np.ndarray] | None) -> Ctx:
    """A context that never reads data/: fundamentals and snapshot not given are empty (NaN)
    rather than loaded from the real data root."""
    if snap is None:
        snap = {k: np.full(p.ret.shape, np.nan, dtype=np.float32) for k in snapshot.RAW}
    c = Ctx(p, start_row, fund={} if fund is None else fund, snapshot=snap)
    for k, v in (seed or {}).items():
        c._cache[k] = v
    return c


def _snap_for(p: Panel, snap: Mapping[str, np.ndarray]) -> dict[str, np.ndarray]:
    """The snapshot with its derived fields recomputed from ``p`` (when it has the raw last
    price and ``p`` an open): the given derived fields are not trusted to match the panel."""
    snap = dict(snap)
    if "last_1530" not in snap or p.open is None:
        return snap
    raw = {k: v for k, v in snap.items() if k not in snapshot.DERIVED}
    return raw | snapshot.derive(p, raw)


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


def _score(fn: AlphaFn, p, snap, fund, start_row, seed) -> np.ndarray:
    with np.errstate(all="ignore"):
        out = np.asarray(fn(p, _ctx(p, snap, fund, start_row, seed)), dtype=np.float64)
    if out.shape != p.ret.shape:
        raise AssertionError(f"score shape {out.shape}, panel {p.ret.shape}")
    return out


def _bump(x: np.ndarray, rows, rng: np.random.Generator) -> np.ndarray:
    """A copy of x with the given rows changed: multiplied by a random factor (prices,
    volumes) and shifted (returns can be 0)."""
    y = np.array(x, dtype=x.dtype, copy=True)
    if y.dtype == bool:
        return y
    r = y[rows].astype(np.float64)
    noise = rng.normal(0, 1, r.shape)
    r = r * np.exp(0.1 * noise) + 0.02 * rng.normal(0, 1, r.shape)
    y[rows] = r.astype(y.dtype)
    return y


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
) -> list[int]:
    rng = np.random.default_rng(rng_seed)
    fund = dict(fund) if fund is not None else None
    seed = dict(seed or {})
    base = _score(score, p, _snap_for(p, snap), fund, start_row, {**seed, **(post_cutoff or {})})
    if isinstance(rows, int):
        lo = max(start_row, p.T // 2)
        rows = sorted(rng.choice(np.arange(lo, p.T), size=min(rows, p.T - lo), replace=False))
    rows = [int(t) for t in rows]
    if not any(np.isfinite(base[t]).any() for t in rows):
        raise AssertionError(f"no finite {what} on the tested rows: the test checks nothing")
    for t in rows:
        p2, f2 = _move_close(p, fund, t, rng)
        extra = {k: _bump(v, t, rng) for k, v in (post_cutoff or {}).items()}
        b = _score(score, p2, _snap_for(p2, snap), f2, start_row, {**seed, **extra})
        _check(base, b, t, f"row {t}'s full-day data changed ({what})")
    return rows


def assert_no_same_day_leak(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray],
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    rows: int | list[int] = DEFAULT_ROWS,
    start_row: int = 0,
    post_cutoff: Mapping[str, np.ndarray] | None = None,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
) -> list[int]:
    """Assert the 15:30 rule: for each test row t (``rows`` random rows from the second half
    of the panel, or the given list), changing row t's full-day data (see the module
    docstring) and every ``post_cutoff`` array leaves the score at rows <= t unchanged. The
    raw snapshot, the fundamentals other than ``mcap`` and the ``seed`` arrays are the same in
    both runs; the derived snapshot fields are recomputed from each run's panel. Returns the
    rows tested.

    Fails also when the score is NaN on every tested row (the test would check nothing)."""
    return _perturb_rows(_fn(alpha), p, snap, fund, rows, start_row, post_cutoff, seed,
                         rng_seed, "score")  # fmt: skip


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

    def w(p_: Panel, c: Ctx) -> np.ndarray:
        x = evaluate.prepare(fn(p_, c), c, neutral, transform)
        return evaluate.weights(x, c, neutral, halflife, scale)

    return _perturb_rows(w, p, snap, fund, rows, start_row, post_cutoff, seed, rng_seed,
                         "weights")  # fmt: skip


def assert_no_future_rows(
    alpha: Alpha | AlphaFn,
    p: Panel,
    snap: Mapping[str, np.ndarray] | None = None,
    fund: Mapping[str, np.ndarray] | None = None,
    *,
    t0: int | None = None,
    start_row: int = 0,
    seed: Mapping[str, np.ndarray] | None = None,
    rng_seed: int = 0,
) -> None:
    """Assert the score at rows <= t0 (default: 90% through the panel) is unchanged when
    every panel, snapshot, fundamental and ``seed`` array is changed after row t0."""
    fn = _fn(alpha)
    rng = np.random.default_rng(rng_seed)
    t0 = int(0.9 * p.T) if t0 is None else t0
    after = slice(t0 + 1, None)
    base = _score(fn, p, snap, fund, start_row, seed)
    if not np.isfinite(base[max(t0 - 20, 0) : t0 + 1]).any():
        raise AssertionError("no finite score before t0: the test checks nothing")
    fields = {
        k: _bump(v, after, rng)
        for k, v in vars(p).items()
        if isinstance(v, np.ndarray) and v.ndim == 2 and v.dtype != bool and k != "sic2"
    }
    p2 = replace(p, **fields)

    def bump_all(d):
        return None if d is None else {k: _bump(np.asarray(v), after, rng) for k, v in d.items()}

    b = _score(fn, p2, bump_all(snap), bump_all(fund), start_row, bump_all(seed))
    _check(base, b, t0, f"rows after {t0} changed")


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
    fn = _fn(alpha)
    rng = np.random.default_rng(rng_seed)
    T = p.T
    if isinstance(cuts, int):
        hi = T - max_lookback - 20  # leave at least 20 checked rows
        if hi <= 1:
            raise AssertionError(f"panel of {T} rows is too short for a {max_lookback}-row cap")
        cuts = sorted(rng.choice(np.arange(1, hi), size=min(cuts, hi - 1), replace=False))
    cuts = [int(c) for c in cuts]
    base = _score(fn, p, snap, fund, start_row, seed)
    checked = base[min(cuts) + max_lookback :]
    if not np.isfinite(checked).any():
        raise AssertionError("no finite score on the checked rows: the test checks nothing")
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

        def bump_all(d, before=before):
            if d is None:
                return None
            return {k: _bump(np.asarray(v), before, rng) if np.asarray(v).ndim >= 1 else v
                    for k, v in d.items()}  # fmt: skip

        b = _score(fn, p2, bump_all(snap), bump_all(fund), start_row, bump_all(seed))
        r = c + max_lookback
        np.testing.assert_allclose(
            b[r:], base[r:], rtol=rtol, atol=atol, equal_nan=True,
            err_msg=f"score at rows >= {r} changed when the inputs before row {c} changed "
            f"(more than {max_lookback} sessions back)",
        )  # fmt: skip
    return cuts
