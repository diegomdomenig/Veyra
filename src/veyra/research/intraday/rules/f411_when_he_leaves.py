"""F411 (round 6; AF-01 and OF-04): fade the push only once the one who pushed has stopped.

**Story.** A large order pushes the price while it runs; when its shares are through nobody presses any more and
the price comes back. Reversal books fade at a fixed clock, when half of the pushers are still there. AF-01 sees
the end by the volume: heavy until an hour ago, quiet since. OF-04 sees it by the sweeps, the orders of
somebody who pays for speed: many until 12:00 in the direction of the move, none since.

**AF-01, rule.** Ranks 1-700, every half hour t from 11:30 to 15:00. *Wet*: volume from the open to t-60 over 1.5
times normal. *Dry*: volume of the last 60 minutes under normal and not above the median of the five closest peers
(return correlation) in that hour. *Alone*: those peers' median volume until t-60 under 1.2. *Pushed, not jumped*: residual since
the open over 1 unit and no 5-minute bucket (the first from the opening price) with more than half of it. No news. First
time per name and day. Against the residual a minute after t, out in the closing auction (both critics want the auction,
not 15:55), sector ETF at beta.
**Controls.** (a) The same volume path, but one bucket holds over half of the move: a digested story, no client. (b) Still wet:
the last hour over 1.5 times normal too, the rest equal.
**Forecast.** 5.5 at 5, 1,850 trades a year. **Dead** if gross is under 4, or the lead over (a) or over (b) is under 1.5, with
the controls weighted to the main rule's bands of |unit| and half hours.

**OF-04, rule.** 12:30, ranks 1-600 at $20 or more, no news, not under Rule 201, residual since the open beyond 1.8 units.
*Pushed*: net sweeps to 12:00 in the direction of the move over 4% of the volume. *Gone*: net sweeps from 12:00 to 12:30 at
or under +2% in that direction. Against the move, out in the closing auction, sector ETF at beta.
**Controls.** *Still there*: over +2% in the last half hour. *Never there*: stretched as far, net sweeps to 12:00 within 2%.
**Variant.** *Turned*: under -2% in the last half hour (the thesis's main; the truth critic's wider "gone" is ours because it leaves
more trades and asks the same question). The resting take-profit is left out: a second experiment.
**Forecast.** 6 at 4.7, 1,000 a year. **Dead** if gone less still is under 3 or gone less never there under 2. Beware: still-names
have moved on in the last half hour, and fresh moves come back; ``last`` holds that half hour's residual move for the comparison.

**Result 2012-2017** (8 variants). AF-01 2.0 (t 2.1) at 7.5, still heavy 3.2, one bucket -1.5: dead by all three lines. OF-04 gone 2.4 (t 1.3)
at 6.9, still there 4.9, never there 3.0; matched on |unit| and ``last`` 1.7 behind still there: dead, and the sign leans the other
way. No bar for 2018-2021."""

import numpy as np

from . import Variant, ratio
from . import _fades6 as F
from . import _flow_more as M
from . import _levels as L
from . import _r4night as N

TIMES = range(120, 331, 30)


def _biggest(D, t):
    """(D, N) twice: the largest residual rise and fall of one 5-minute bucket from the open to ``t``."""
    key = "_f6_buckets"
    if key not in D.__dict__:
        up, dn, out = np.zeros((D.D, D.N)), np.zeros((D.D, D.N)), {}
        for k in range(max(TIMES) // 5):
            first = D.opening("open", 5 * k + 5)
            p = D.price(5 * k) if k else first
            r = ratio(D.price(5 * k + 5), np.where(np.isfinite(p), p, first)) - 1
            e = np.nan_to_num(D.resid(r))
            up, dn = np.maximum(up, e), np.maximum(dn, -e)
            if 5 * k + 5 in TIMES:
                out[5 * k + 5] = up, dn
        D.__dict__[key] = out
    return D.__dict__[key][t]


def _peers(D, d, j, v, k=5, least=3):
    """Median of ``v`` over the ``k`` closest names of each row (NaN with fewer than ``least``)."""
    a, o, _ = D.linked(d, j, "corr", k)
    i = np.argsort(a, kind="stable")
    a, o = a[i], o[i]
    pos = np.arange(a.size) - np.searchsorted(a, a)
    x = np.full((np.size(d), k), np.nan)
    x[a, pos] = v[np.asarray(d)[a], o]
    n = np.isfinite(x).sum(axis=1)
    y = np.sort(x, axis=1)  # NaN last
    r, h = np.arange(len(y)), np.maximum(n - 1, 0)
    return np.where(n >= least, (y[r, h // 2] + y[r, (h + 1) // 2]) / 2, np.nan)


def leaves(D, which="main"):
    done, out = np.zeros((D.D, D.N), bool), []
    for t in TIMES:
        before, last = D.rvol(0, t - 60), D.rvol(t - 60, t)
        r, u = D.resid(D.ret(0, t)), F.unit(D, t)
        up, dn = _biggest(D, t)
        one = ratio(np.where(r > 0, up, dn), np.abs(r))
        with np.errstate(invalid="ignore"):
            ok = D.top(700) & ~D.early[:, None] & (before > 1.5) & (np.abs(u) > 1) & ~done
            ok &= (last > 1.5) if which == "wet" else (last < 1.0)
            ok &= (one > 0.5) if which == "jump" else (one <= 0.5)
        d, j = np.nonzero(ok)
        k = L.quiet(D, d, j, t)
        d, j = d[k], j[k]
        with np.errstate(invalid="ignore"):
            k = _peers(D, d, j, before) < 1.2
            if which != "wet":
                k &= last[d, j] <= _peers(D, d, j, last)
        d, j = d[k], j[k]
        done[d, j] = True
        c = {"unit": u, "before": before, "last": last, "one": one}
        c = {n: np.round(v[d, j], 3) for n, v in c.items()}
        out.append(D.frame(d, j, t, -np.sign(r[d, j]), **c))
    return L.concat(D, out)


def sweeps(D, which="gone", t=180, half=30):
    s = [ratio(M.window(D, "iso_b", a, z) - M.window(D, "iso_s", a, z), M.bars(D, "volume", a, z))
         for a, z in ((0, t - half), (t - half, t))]  # fmt: skip
    u = F.unit(D, t)
    sg = np.sign(u)
    with np.errstate(invalid="ignore"):
        ok = D.top(600) & (D.pre["pc"] >= 20) & (np.abs(u) > 1.8) & ~D.early[:, None]
        ok &= ~D.locked(t) & ~N.news(D, t)
        a, b = sg * s[0], sg * s[1]
        ok &= (np.abs(a) <= 0.02) if which == "never" else (a > 0.04)
        if which != "never":
            ok &= {"gone": b <= 0.02, "still": b > 0.02, "turned": b < -0.02}[which]
    fresh = sg * ratio(D.resid(D.ret(t - half, t)), D.vol(t - half, t, resid=True))
    d, j = np.nonzero(ok)
    c = {"unit": u, "paid": a, "late": b, "last": fresh}
    return D.frame(d, j, t, -sg[d, j], **{n: np.round(v[d, j], 3) for n, v in c.items()})


VARIANTS = [
    Variant("AF-01", "main: heavy, then quiet, pushed, to the close", F.day(leaves, which="main"), F.DAY),
    Variant("AF-01", "control: one bucket made the move", F.day(leaves, which="jump"), F.DAY),
    Variant("AF-01", "control: still heavy", F.day(leaves, which="wet"), F.DAY),
    Variant("AF-01", "main, held to the next open", F.day(leaves, which="main"), F.NIGHT),
    Variant("OF-04", "main: pushed by sweeps, gone, to the close", F.day(sweeps, which="gone"), F.DAY),
    Variant("OF-04", "control: pushed, still there", F.day(sweeps, which="still"), F.DAY),
    Variant("OF-04", "control: stretched, no push", F.day(sweeps, which="never"), F.DAY),
    Variant("OF-04", "pushed and turned", F.day(sweeps, which="turned"), F.DAY),
]  # fmt: skip
DIFFS = [
    ("AF-01 main: heavy, then quiet, pushed, to the close", "AF-01 control: one bucket made the move"),
    ("AF-01 main: heavy, then quiet, pushed, to the close", "AF-01 control: still heavy"),
    ("OF-04 main: pushed by sweeps, gone, to the close", "OF-04 control: pushed, still there"),
    ("OF-04 main: pushed by sweeps, gone, to the close", "OF-04 control: stretched, no push"),
]  # fmt: skip
