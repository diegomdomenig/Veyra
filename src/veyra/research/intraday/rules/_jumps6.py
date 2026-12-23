"""Round 6, F450: what SH-10 is made of, and three small trades of the shocks family.

Every reading is as of the decision: bucket k is known at 5(k + 1), daily columns up to the session before."""

import numpy as np

from . import _events as E
from . import _levels as L
from . import _locks6 as K
from . import ratio, sides
from .f224_borrow import failing
from .f304_noticed_yesterday import noticed
from .f407_jumps_sold import next_item

CAP = 5


def rose(D):
    """(D, N) yesterday's return from the opening print to the close."""
    return K.yesterday(ratio(D.after["close"], D.at_open["open"]) - 1)


def gap(D):
    """(D, N) the last price before 09:25 over the previous close, less 1."""
    return ratio(E.premarket(D), D.pre["pc"]) - 1


def base(D, top=1500, price=5):
    return D.top(top) & (D.pre["pc"] > price) & ~D.early[:, None] & K.lendable(D)


def largest(ok, x, n=CAP):
    """(D, N) the ``n`` names of a session with the largest ``x`` among ``ok``."""
    r = np.where(ok, -np.nan_to_num(x), np.inf)
    return ok & (np.argsort(np.argsort(r, axis=1, kind="stable"), axis=1) < n)


def s01(D):
    """(D, N) the names S-01 sells this morning."""
    x = noticed(D)
    out = np.zeros((D.D, D.N), bool)
    if x.height:
        pos = {s: i for i, s in enumerate(D.ids)}
        d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
        out[d, [pos[s] for s in x["security_id"].to_list()]] = True
    return out


def listed(D):
    """(D, N) SH-10 as repaired in F407: up 8% yesterday, 2% higher this morning, the five largest gaps."""
    with np.errstate(invalid="ignore"):
        ok = base(D) & (gap(D) >= 0.02) & (rose(D) >= 0.08)
    return largest(ok, gap(D))


def morning(D, without=False, honest=False):
    """SH-10's list. ``without`` S-01's names. ``honest``: ranks 1-1000 over $10, under the top tenth by fails to
    deliver over shares and by short interest (before 2018 the short share of off-exchange volume), then the cap."""
    if honest:
        with np.errstate(invalid="ignore"):
            ok = base(D, 1000, 10) & (gap(D) >= 0.02) & (rose(D) >= 0.08)
            ok &= L.pct_rank(np.where(D.top(2000), failing(D), np.nan)) < 0.9
            ok &= ~(L.crowding(D) >= 0.9)
        x = largest(ok, gap(D))
    else:
        x = listed(D)
    if without:
        x = x & ~s01(D)
    return sides(D, np.where(x, -1, 0), -5, gap=gap(D), up=rose(D))


def grid(D, least=0.04):
    """All names up 4% or more yesterday, whatever they do this morning, sold. A session counts in each cell (jump
    4-8, 8-15, over 15%; gap under 0, 0-2, 2-5, over 5%) as five names at most, by ``weight``."""
    g, up = gap(D), rose(D)
    with np.errstate(invalid="ignore"):
        ok = base(D) & (up >= least) & np.isfinite(g)
    a = np.digitize(np.nan_to_num(up), (0.08, 0.15))
    b = np.digitize(np.nan_to_num(g), (0.0, 0.02, 0.05))
    w = np.zeros(ok.shape)
    for c in range(12):
        q = ok & (a * 4 + b == c)
        n = q.sum(axis=1, keepdims=True)
        w = np.where(q, CAP / np.maximum(n, CAP), w)
    return sides(D, np.where(ok, -1, 0), -5, weight=w, gap=g, up=up, jump=a, step=b, s01=s01(D).astype(int),
                 listed=listed(D).astype(int))  # fmt: skip


def noticed_gap(D):
    """S-01's trades with this morning's gap and yesterday's rise beside them."""
    return sides(D, np.where(s01(D), -1, 0), -5, gap=gap(D), up=rose(D))


def mirror(D):
    """Bought: 2% lower this morning, the five deepest of a session after a fall of 8% yesterday (``fell`` 1), and
    the five deepest among the others (0, the control)."""
    g, up = gap(D), rose(D)
    with np.errstate(invalid="ignore"):
        ok = base(D) & (g <= -0.02)
        a, b = largest(ok & (up <= -0.08), -g), largest(ok & (up > -0.08), -g)
    return sides(D, np.where(a | b, 1, 0), -5, gap=g, up=up, fell=a.astype(int))


def evening(D, t=370):
    """The night before: names up 8% from the opening print to 15:40, the five largest, bought in the close."""
    up = D.ret(0, t)
    with np.errstate(invalid="ignore"):
        x = largest(base(D) & (up >= 0.08), up)
    return sides(D, np.where(x, 1, 0), t, up=up)


# --------------------------------------------------------------------------- SH-04, SH-06, LD-12


def round_trip(high, low, close, k, back=30, least=0.004, home=0.85):
    """Buckets (a, b) of SPY's high and low, if by bucket ``k`` it fell ``least`` within ``back`` buckets and has made
    good ``home`` of it; else None."""
    s = max(0, k - back + 1)
    h, lo = high[s : k + 1], low[s : k + 1]
    if not (np.isfinite(h).all() and np.isfinite(lo).all()):
        return None
    top = np.maximum.accumulate(h)
    b = int(np.argmax(1 - lo / top))
    a = int(np.argmax(h[: b + 1]))
    fall = top[b] - lo[b]
    ok = a < b < k - s and fall >= least * top[b] and close[k] >= lo[b] + home * fall
    return (s + a, s + b) if ok else None


def scar(D, sold=True):
    """SH-04: SPY fell 0.4% within 150 minutes and is back; names still 1.5 deviations behind, most of it lost while
    SPY fell, whose fund is back too. ``sold``: net selling over 5% of the falling leg's volume, weight up to one
    at 20%; else the control, as far behind without that selling. The five furthest a fund, once a session."""
    spy, p = D.etf["SPY"], D.px.astype(np.float64)
    hi, lo = (np.asarray(D.b.data[x][:, :, spy], np.float64) for x in ("high", "low"))
    out = []
    for d in np.flatnonzero(~D.early):
        for k in range(7, 66):
            leg = round_trip(hi[d], lo[d], p[d, :, spy], k)
            if leg:
                break
        else:
            continue
        a, b = leg
        t, f = 5 * (k + 1), np.maximum(D.sector[d], 0)
        now, down = p[d, k] / p[d, a] - 1, p[d, b] / p[d, a] - 1
        z = now / D.vol(5 * (a + 1), t, resid=True)[d]
        own = down - np.nan_to_num(D.pre["beta"][d], nan=1.0) * down[spy]
        x, v = (y[d] for y in D.ofi(5 * (a + 1), 5 * (b + 1)))
        tape = -ratio(x, v)
        with np.errstate(invalid="ignore"):
            q = (
                D.top(1000)[d]
                & (D.sector[d] >= 0)
                & ~D.locked(t)[d]
                & (z <= -1.5)
                & (own <= 0.7 * now)
            )
            q &= (down[f] < 0) & (now[f] >= down[f] / 3)
            q &= (tape > 0.05) if sold else (tape <= 0.05)
        j = np.flatnonzero(q)
        j = j[L.quiet(D, np.full(j.size, d), j, t)]
        j = j[np.argsort(z[j], kind="stable")]
        rank = np.array([(f[j[:i]] == f[j[i]]).sum() for i in range(j.size)], int)
        j = j[rank < CAP]
        w = np.clip((tape[j] - 0.05) / 0.15, 0.01, 1) if sold else np.ones(j.size)
        beta = np.nan_to_num(D.pre["beta"][d, j], nan=1.0)
        out.append(D.frame(np.full(j.size, d), j, t, np.ones(j.size), weight=w, tape=tape[j], behind=z[j], beta=beta))  # fmt: skip
    return L.concat(D, out)


def steepest(D, d, j, k):
    """Rows: which of the 11 pairs of neighbouring buckets in the 12 up to ``k`` moved the name most, net of its
    fund, in the direction of the sum."""
    i = np.arange(k - 12, k + 1)
    s = np.maximum(D.sector[d, j], 0)
    x, y = (D.px[d[:, None], i, c[:, None]].astype(np.float64) for c in (j, s))
    b = np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0)[:, None]
    r = np.nan_to_num(ratio(x[:, 1:], x[:, :-1]) - 1 - b * (ratio(y[:, 1:], y[:, :-1]) - 1))
    two = (r[:, 1:] + r[:, :-1]) * np.sign(r.sum(axis=1))[:, None]
    return two.argmax(axis=1)


def echo(D, balanced=True):
    """SH-06: S moves 2% net of its fund within the hour without news; P, tied to it (0.66 x the correlation of daily
    residuals over 0.35), has moved the same way by one deviation net of its fund, its steepest ten minutes after
    S's. P's net flow of the hour within 3% (``balanced``) or further the way it moved. P is faded. The first echo
    of a name and session, two a fund and session, both kinds together."""
    done, out = np.zeros((D.D, D.N), bool), []
    n = np.zeros((D.D, D.N), int)
    ok = ~D.early[:, None] & (D.sector >= 0) & (D.pre["pc"] > 5)
    for t in range(70, 301, 10):
        r, u = D.resid(D.ret(t - 60, t)), D.vol(t - 60, t, resid=True)
        free = ok & ~D.locked(t)
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero(free & D.top(1500) & (np.abs(r) >= 0.02))
        q = L.quiet(D, d, j, t)
        d, j = d[q], j[q]
        if not d.size:
            continue
        a, o, w = D.linked(d, j, "corr", 10)
        e = d[a]
        side = np.sign(r[e, j[a]])
        with np.errstate(invalid="ignore"):
            q = (0.66 * w > 0.35) & (free & D.top(1000) & ~done)[e, o] & (side * r[e, o] >= u[e, o])
        a, o, e, side, w = a[q], o[q], e[q], side[q], w[q]
        q = L.quiet(D, e, o, t)
        a, o, e, side, w = a[q], o[q], e[q], side[q], w[q]
        if not a.size:
            continue
        q = steepest(D, e, o, t // 5 - 1) > steepest(D, e, j[a], t // 5 - 1)
        o, e, side, w = o[q], e[q], side[q], w[q]
        i = np.lexsort((o, -w, e))
        o, e, side = o[i], e[i], side[i]
        i = np.sort(np.unique(e * D.N + o, return_index=True)[1])
        o, e, side = o[i], e[i], side[i]
        s = D.sector[e, o]
        k = np.array([n[e[i], s[i]] + ((e[:i] == e[i]) & (s[:i] == s[i])).sum() < 2 for i in range(e.size)], bool)  # fmt: skip
        o, e, side, s = o[k], e[k], side[k], s[k]
        done[e, o] = True
        np.add.at(n, (e, s), 1)
        x, v = D.ofi(t - 60, t)
        f = side * ratio(x, v)[e, o]
        with np.errstate(invalid="ignore"):
            k = (np.abs(f) <= 0.03) if balanced else (f > 0.03)
        out.append(D.frame(e[k], o[k], t, -side[k], moved=r[e, o][k], flow=f[k]))
    return L.concat(D, out)


def lone_riser(D):
    """LD-12: the first time from 10:00 to 15:00 that a name without news is up three daily deviations and 5% since
    the open, net of SPY, after opening within 3%; ``lone`` 1 if the median of its text peers (four at least) is up
    less than a quarter as much. Sold; out at the close, or at the next item on the name."""
    done, out = np.zeros((D.D, D.N), bool), []
    ok = base(D, 1500)
    for t in range(30, 331, 5):
        x = D.resid(D.ret(0, t), "SPY")
        with np.errstate(invalid="ignore"):
            q = ok & ~done & (np.abs(D.opening("r_on", t)) <= 0.03) & ~D.locked(t)
            q &= (x >= 0.05) & (x >= 3 * D.pre["sigma"])
        d, j = np.nonzero(q)
        done[d, j] = True
        q = L.quiet(D, d, j, t)
        d, j = d[q], j[q]
        if not d.size:
            continue
        a, o, _ = D.linked(d, j, "tnic3", 10)
        y = x[d[a], o]
        a, y = a[np.isfinite(y)], y[np.isfinite(y)]
        med = np.array(
            [np.median(y[a == i]) if (a == i).sum() >= 4 else np.nan for i in range(d.size)]
        )
        k = np.isfinite(med)
        d, j, med = d[k], j[k], med[k]
        out.append(D.frame(d, j, t, np.full(d.size, -1), lone=(med < x[d, j] / 4).astype(int),
                           exit_t=next_item(D, d, j, t).astype(float)))  # fmt: skip
    return L.concat(D, out)
