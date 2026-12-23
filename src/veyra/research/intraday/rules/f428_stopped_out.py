"""F428 (round 6; OF-07): stopped out at the level.

**Story.** Heavy breaks of ten-session highs and lows end there (PF33, faded: 8.4 at 7.3); the same bar inside the range
doesn't come back. At a level everybody sees, households' stop orders fire together, at any price and once. When they
are filled nobody is left to push.

**Rule.** PF33's trigger: 10:00-15:00, ranks 1-600 at $20-300, a 5-minute bar over 3 units on 3 times its volume that
makes a new high or low of ten sessions and of today, no news, once a session. Added: retail marks usable, not locked
under Rule 201, at least 15 retail trades in that bar. Score = (retail trades with the break less against it) over the
root of their number, less the mean of the same score over the last 60 sessions' fast heavy bars *inside* the range of
the same size group (ranks 1-300, 301-600) and direction (practice critic: a name's own mean rests on too few bars). None in
the year's first 20 sessions. *Main:* score over HIGH: against the break 5 minutes later, out in the closing auction.
*Control 1:* the same breaks with a score under LOW. *Control 2:* bars inside the range with a score over HIGH: if they
fade as well it is noise buying, not stops. *Yardstick:* every such break, whatever the score.
HIGH and LOW were set at round numbers near the outer thirds of the score's distribution, before any price was looked at.

**Forecast** 10 at 7, 300-700 a year. **Dead** if with less against is under 4, or if control 2 pays as well. Rows: sell stops
(falls) against buy stops (rises).

**Verdict after 2012-2017 had been seen (five variants priced).** Dead: 9.6 (t 4.6) at 7.3 with retail behind the break, 10.4 (t 5.1)
with retail against it. Whose orders broke the level doesn't matter. The extreme itself does (bars inside the range -1.2 and -1.6),
which is PF33; with 15 retail trades in the bar, whatever their side, it makes 10.8 (t 7.9) at 7.2. That is a yardstick, not a finding: 2016
gave 1.2 and 2017 6.7. **Bar for 2018-2021, if they are looked at all the same:** main less retail against over 4, and the yardstick over 7.
"""

import numpy as np

from . import MAD, Spec, Variant, partial, ratio
from . import _levels as L
from . import _open6_retail as N  # noqa: F401 - adds the retail counts to D.flow
from . import _r4score as S
from .f35_residual_reversion import own

HIGH, LOW, GROUP = 1.0, -1.0, 300


def bars(D, z=3.0, vol=3.0, days=10, wait=5):
    """Every fast heavy bar of the cheap list: (d, j, t, side of the bar, new extreme or not, score of retail, base
    of that size group and direction from earlier sessions). Read once per year and shared by the variants."""
    if "_stopped" in D.__dict__:
        return D.__dict__["_stopped"]
    ok = S.cheap(D) & ~D.early[:, None] & D.retail_ok
    H, W = L.past(D, "high", days, "max"), L.past(D, "low", days, "min")
    rb, rs = D.flow["r6_rbn"], D.flow["r6_rsn"]
    out = []
    for b in L.walk(D, 6, 65):
        s = ratio(D.resid(D.ret(b.t - 5, b.t)), D.vol(b.t - 5, b.t, resid=True))
        with np.errstate(invalid="ignore"):
            hit = ok & (np.abs(s) > z * MAD) & (b.rv > vol)
            new = np.where(s > 0, b.h > np.fmax(H, b.hi0), b.l < np.fmin(W, b.lo0))
            inside = ~np.where(s > 0, b.h > H, b.l < W)
        d, j = np.nonzero(hit)
        x, y = (np.nan_to_num(np.asarray(a[d, b.k, j], np.float64)) for a in (rb, rs))
        q = x + y >= 15
        d, j, x, y = d[q], j[q], x[q], y[q]
        q = L.quiet(D, d, j, b.t + wait) & ~D.locked(b.t)[d, j]
        d, j, x, y = d[q], j[q], x[q], y[q]
        sg = np.sign(s[d, j])
        kind = np.where(new[d, j], 1, np.where(inside[d, j], 0, -1))
        out.append(
            np.stack([d, j, np.full(d.size, b.t), sg, kind, sg * (x - y) / np.sqrt(x + y)], axis=1)
        )
    x = np.concatenate(out)
    g = 2 * (D.pre["rank"][x[:, 0].astype(int), x[:, 1].astype(int)] >= GROUP) + (x[:, 3] > 0)
    base = np.full(len(x), np.nan)
    for k in range(4):
        i = (g == k) & (x[:, 4] == 0)
        n = np.bincount(x[i, 0].astype(int), minlength=D.D)
        c = np.bincount(x[i, 0].astype(int), x[i, 5], minlength=D.D)
        n, c = (np.concatenate([[0], np.cumsum(a)]) for a in (n, c))
        a, z0 = np.arange(D.D), np.maximum(np.arange(D.D) - 60, 0)
        m = np.where((a >= 20) & (n[a] - n[z0] >= 30), ratio(c[a] - c[z0], n[a] - n[z0]), np.nan)
        base[g == k] = m[x[g == k, 0].astype(int)]
    D.__dict__["_stopped"] = x, base
    return x, base


def stops(D, lo=HIGH, hi=np.inf, new=True, wait=5):
    """Against the session's first bar at a new ten-session extreme (``new``; else inside the range) whose
    retail score is in [lo, hi), ``wait`` minutes later."""
    x, base = bars(D, wait=wait)
    z = x[:, 5] - base
    with np.errstate(invalid="ignore"):
        q = (x[:, 4] == int(new)) & np.isfinite(z)
    x, z = x[q], z[q]
    d, j, t = (x[:, i].astype(np.int64) for i in (0, 1, 2))
    f = D.frame(d, j, t + wait, -x[:, 3], score=z).sort("session", "t", "security_id")
    f = f.unique(
        ["session", "security_id"], keep="first", maintain_order=True
    )  # first, whatever its score
    return f.filter((L.pl.col("score") >= lo) & (L.pl.col("score") < hi))


def V(**kw):
    return partial(own, fn=partial(stops, **kw))


C = Spec()
VARIANTS = [
    Variant("OF-07", "main: retail with the break, faded to the close", V(), C),
    Variant("OF-07", "control: retail against the break", V(lo=-np.inf, hi=LOW), C),
    Variant("OF-07", "control: retail with the bar, inside the range", V(new=False), C),
    Variant("OF-07", "yardstick: every break with 15 retail trades", V(lo=-np.inf), C),
    Variant(
        "OF-07",
        "control: retail against the bar, inside the range",
        V(lo=-np.inf, hi=LOW, new=False),
        C,
    ),
]
DIFFS = [
    (
        "OF-07 main: retail with the break, faded to the close",
        "OF-07 control: retail against the break",
    ),
    (
        "OF-07 main: retail with the break, faded to the close",
        "OF-07 control: retail with the bar, inside the range",
    ),
]
