"""F306 (round 5, pair p6_flow; F-01 and F-02): the end of a run of one-sided retail trading, and fades of large
moves by how a stock's own crowd reacts to price.

F-01, the finished run. Retail's net share (buys less sells over both, sub-penny marks) was on one side of the
name's mean for eight sessions, by over a deviation on average (mean and deviation of the 240 sessions
before the run). At 15:40 today it is on the other side. Trade with the old side in the closing auction, SPY hedge,
out in the closing auction three sessions later. Forecast 6-9 gross, cost 4.0; thrown out under 4 on 2018-2021.
The sign is the opposite of what the pair had predicted. Refuted if runs that go on, or names with the same
price path and no run, earn the same, or if 6 and 10 days earn nothing.

F-02, temper. The slope of retail's net share on the day's return over 250 sessions; thirds within groups of
200 liquidity ranks, the top third chases. The first 5-minute close over 3 daily deviations from yesterday's close,
from 09:50 to 14:55, without news and not opened over 1.5 that way: against the move five minutes later, sector
hedge, out at the close. Forecast 12-15 gross, cost 8.2. Refuted if the third that leans against price earns as
much at the same size of move, or if price or volatility sorts as well.

Bars for 2018-2021, fixed on 2012-2017. F-01: 4 gross, over zero against both the runs that go on and the
names with the same path, and a six-day run over zero. F-02: 12 gross, and at least 5 over the leaning third at
equal size and volatility.

Sessions under Rule 201 are left out of every norm and run; names need ``Data.retail_ok``. "As the pair ran
it": neither."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _levels as L
from . import _moves5 as W
from . import _r4night as N
from .f35_residual_reversion import own

T = N.T  # 15:40
BASE = 240


# --------------------------------------------------------------------------- F-01


@W.kept
def net(D, w, clean=True):
    """(w + D, N) retail's net share of each whole session; NaN when locked."""
    b, s = W.day_flow(D, "rbuy", w), W.day_flow(D, "rsell", w)
    y = ratio(b - s, b + s)
    return np.where(W.was_locked(D, w), np.nan, y) if clean else y


@W.kept
def net_now(D, clean=True):
    """(D, N) the same from 09:30 to 15:40 today."""
    b, s = (
        np.asarray(D.flow[f][:, : T // 5]).sum(axis=1, dtype=np.float64) for f in ("rbuy", "rsell")
    )
    y = ratio(b - s, b + s)
    return np.where(D.locked(T), np.nan, y) if clean else y


@W.kept
def run(D, k=8, clean=True):
    """(D, N) the side (+1 bought, -1 sold, 0 none) of a run of the last ``k`` sessions, and today's net share to
    15:40 in deviations from the mean of the ``BASE`` sessions before the run."""
    y = net(D, BASE + k, clean)
    ok = np.isfinite(y)
    n, a, b = (_before(np.where(ok, q, 0), k, D.D) for q in (np.ones(y.shape), y, y * y))
    m = ratio(a, n)
    sd = np.sqrt(np.maximum(ratio(b, n) - m * m, 0))
    i = np.arange(BASE + k, BASE + k + D.D)
    z = np.stack([ratio(y[i - q] - m, sd) for q in range(1, k + 1)])
    with np.errstate(invalid="ignore"):
        one = (np.abs(np.sign(z).sum(axis=0)) == k) & (np.abs(z.mean(axis=0)) > 1) & (n >= 100)
        side = np.where(one, np.sign(z[0]), 0)
    return np.nan_to_num(side), ratio(net_now(D, clean) - m, sd)


def _before(x, k, D):
    """(D, N) sum of the ``BASE`` rows that end ``k`` + 1 before each of the last ``D``."""
    return W.window_sum(x, BASE, k)[-D:]


def eligible(D, clean=True):
    ok = D.top(2000) & ~D.early[:, None]
    return ok & D.retail_ok & ~D.locked(T) if clean else ok


@W.kept
def ended(D, k=8, kept=False, clean=True):
    """(D, N) the old side where today is on the other one (``kept``: again on it), else 0."""
    side, z = run(D, k, clean)
    with np.errstate(invalid="ignore"):
        hit = (side * z > 0) if kept else (side * z < 0)
    return np.where(hit & eligible(D, clean), side, 0.0)


def finished(D, k=8, kept=False, clean=True, path=None, next_day=False):
    """Trades with the old side. ``path``: the eight sessions' residual return was with (+1) or against (-1) it.
    ``next_day``: in the next opening auction."""
    x = ended(D, k, kept, clean)
    if path:
        with np.errstate(invalid="ignore"):
            x = np.where(np.sign(drift(D)) == path * x, x, 0)
    return _put(D, x, next_day)


def _put(D, x, next_day):
    if not next_day:
        return N.put(D, x, T)
    return N.put(D, np.vstack([np.zeros((1, D.N)), x[:-1]]) * D.pre["member"], -5)


@W.kept
def drift(D, k=8):
    """(D, N) return of the last ``k`` sessions less beta x SPY's, in deviations of that stretch."""
    r = np.nan_to_num(L.hist(D, "ret", k))
    e = W.window_sum(r, k)
    e = e - np.nan_to_num(D.pre["beta"], nan=1.0) * e[:, [D.etf["SPY"]]]
    return ratio(e, D.pre["sigma"] * np.sqrt(k))


@W.kept
def today(D):
    """(D, N) today's return to 15:40 less beta x SPY's, in daily deviations."""
    return ratio(D.resid(D.ret(None, T), "SPY"), D.pre["sigma"])


def twins(D, near=3, next_day=False):
    """Control: for each finished run the ``near`` names of its session and size group (200 ranks) without a run
    whose last eight sessions and today went most like its own; the same side."""
    x, (side, _) = ended(D), run(D)
    a, b = drift(D), today(D)
    free = eligible(D) & (side == 0) & np.isfinite(a) & np.isfinite(b)
    size = np.asarray(D.pre["rank"]) // 200
    out = np.zeros((D.D, D.N))
    for d, j in zip(*np.nonzero(x), strict=True):
        c = np.flatnonzero(free[d] & (size[d] == size[d, j]))
        if c.size < 20 or not np.isfinite(a[d, j] + b[d, j]):
            continue
        far = (a[d, c] - a[d, j]) ** 2 + (b[d, c] - b[d, j]) ** 2
        pick = c[np.argsort(far, kind="stable")[:near]]
        out[d, pick] = np.where(out[d, pick] == 0, x[d, j], out[d, pick])
    return _put(D, out, next_day)


def one_day(D, clean=True, next_day=False):
    """Control: only yesterday was beyond a deviation, the day before on the other side; back again today."""
    k = 8
    y = net(D, BASE + k, clean)
    ok = np.isfinite(y)
    n, a, b = (_before(np.where(ok, q, 0), k, D.D) for q in (np.ones(y.shape), y, y * y))
    m = ratio(a, np.where(n >= 100, n, np.nan))
    sd = np.sqrt(np.maximum(ratio(b, n) - m * m, 0))
    i = np.arange(BASE + k, BASE + k + D.D)
    z1, z2, now = (ratio(v - m, sd) for v in (y[i - 1], y[i - 2], net_now(D, clean)))
    with np.errstate(invalid="ignore"):
        x = np.where((np.abs(z1) > 1) & (z1 * z2 < 0) & (z1 * now < 0), np.sign(z1), 0)
    return _put(D, np.where(eligible(D, clean), x, 0), next_day)


# --------------------------------------------------------------------------- F-02


@W.kept
def thirds(D, by="temper", clean=True):
    """(D, N) 0 (leans), 1, 2 (chases): thirds of the trait within groups of 200 ranks of the first 1,000."""
    if by in ("temper", "even"):
        x = W.temper(D, clean=clean)
    else:
        x = {"price": D.pre["pc"], "volatility": D.pre["sigma"]}[by]
        x = np.where(D.retail_ok, x, np.nan) if clean else x
    size = np.where(D.top(1000), np.asarray(D.pre["rank"]) // 200, -1).astype(int)
    if by == "even":  # within thirds of volatility too
        v = W.group(W.rank_within(np.where(np.isfinite(x), D.pre["sigma"], np.nan), size), 3)
        size = np.where(v >= 0, size * 3 + v, -1)
    return W.group(W.rank_within(x, size), 3)


def moved(D, up=False, z=3.0, z0=1.5, top=1000):
    """The first 5-minute close from 09:50 to 14:55 over ``z`` daily deviations from yesterday's close (``up``, or
    down), without news, in a name over $10 that opened less than ``z0`` that way: faded five minutes later."""
    g, s = 1 if up else -1, D.pre["sigma"]
    ok = D.top(top) & (D.pre["pc"] > 10) & ~D.early[:, None]
    done, out = np.zeros((D.D, D.N), bool), []
    for k in range(3, 65):
        t = 5 * k + 10
        with np.errstate(invalid="ignore"):
            calm = g * (D.opening("open", t - 5) / D.pre["ref"] - 1) < z0 * s
            now = ok & calm & ~done & (g * (D.px[:, k] / D.pre["ref"] - 1) > z * s)
        done |= now
        d, j = np.nonzero(now)
        q = L.quiet(D, d, j, t)
        out.append(D.frame(d[q], j[q], t, np.full(q.sum(), -g)))
    return L.concat(D, out)


def index(D, x):
    """The session and name columns of a trades frame."""
    pos = {s: i for i, s in enumerate(D.ids)}
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    return d, np.array([pos[s] for s in x["security_id"].to_list()], int)


def fade(D, third, by="temper", clean=True, ways=(False, True), **kw):
    """The moves of one third, both ways."""
    x = L.concat(D, [moved(D, up=u, **kw) for u in ways])
    if not x.height:
        return x
    d, j = index(D, x)
    return x.filter(thirds(D, by, clean)[d, j] == third)


S3 = Spec(entry="moc", exit="close", days=3)
MOO = Spec(entry="moo")
RUN = "main: eight-day run broken, with the old side, 3 sessions"
ON = "control: the run goes on, with its side, 3 sessions"
TWINS = "control: same session, size and price path without a run, 3 sessions"
CHASE, LEAN = "main: the chasing third, both ways", "control: the leaning third, both ways"
EVEN = "at equal size and volatility"


def R1(name, fn, spec=S3, **kw):
    return Variant("F-01", name, partial(fn, **kw), spec)


def R2(name, **kw):
    return Variant("F-02", name, partial(own, fn=partial(fade, **kw)), Spec())


VARIANTS = [
    R1(RUN, finished),
    R1(ON, finished, kept=True),
    R1(TWINS, twins),
    R1("six-day run", finished, k=6),
    R1("ten-day run", finished, k=10),
    R1("the price had gone against the run", finished, path=-1),
    R1("the price had gone with the run", finished, path=1),
    R1("the first night", finished, N.NO),
    R1("the next day, open to close", finished, MOO, next_day=True),
    R1("control: one day broken, the first night", one_day, N.NO),
    R1("control: one day broken, the next day, open to close", one_day, MOO, next_day=True),
    R1("as the pair ran it", finished, clean=False),
    R2(CHASE, third=2),
    R2(LEAN, third=0),
    R2(f"chasing third {EVEN}", third=2, by="even"),
    R2(f"leaning third {EVEN}", third=0, by="even"),
    R2("control: the most volatile third", third=2, by="volatility"),
    R2("control: the least volatile third", third=0, by="volatility"),
    R2("chasing third, falls bought", third=2, ways=(False,)),
    R2("chasing third, rises sold", third=2, ways=(True,)),
    R2("chasing third, 2.5 deviations", third=2, z=2.5),
    R2("chasing third, 4 deviations", third=2, z=4.0),
    R2("chasing third as the pair ran it", third=2, clean=False),
    R2("leaning third as the pair ran it", third=0, clean=False),
]
DIFFS = [
    (f"F-01 {RUN}", f"F-01 {ON}"),
    (f"F-01 {RUN}", f"F-01 {TWINS}"),
    ("F-01 the price had gone against the run", "F-01 the price had gone with the run"),
    ("F-01 the first night", "F-01 control: one day broken, the first night"),
    (
        "F-01 the next day, open to close",
        "F-01 control: one day broken, the next day, open to close",
    ),
    (f"F-02 {CHASE}", f"F-02 {LEAN}"),
    (f"F-02 chasing third {EVEN}", f"F-02 leaning third {EVEN}"),
    ("F-02 control: the most volatile third", "F-02 control: the least volatile third"),
]
