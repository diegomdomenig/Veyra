"""Round 6, F460: what its three questions about one o'clock share (DO-04, DO-05, DO-10).

``score`` is PF23's (``_r4score``), here in deviations over the session's ranks 1-1000. Everything ends at 13:00. Read outside
``Data``: the list of past results (``r3_events_more.release_list``) and the daily residuals of ``Data.history``, both only for sessions
before the trade's."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD

from . import _events as E
from . import _more as M
from . import _r4night as N
from . import _r4score as S
from . import ratio
from .f200_reversal_state import chosen
from .f201_night_parts import unfinished
from .f209_peer_score import ranks as whole
from .f209_peer_score import score as linked

T, NOON = 210, 150
KINDS = ("story", "8-K", "release", "rating", "offering", "13D")


def stretch(D):
    """(D, N) PF23's score at 13:00 over its spread in the session's ranks 1-1000."""
    s = np.where(D.top(1000), S.score(D, T), np.nan)
    return ratio(s, np.nanstd(s, axis=1, keepdims=True))


def usual(D, d, j, k=8, least=3):
    """Mean size of the residual move, in daily deviations, on the sessions of the last ``k`` results before session ``d``."""
    M.last_results(D, 0, T)  # fills the table of past results
    H, pos = (
        RD._history(D.year),
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}),
    )
    e = M._TABLES["rel"].filter(pl.col("session") <= D.dates[-1].astype(object)).join(pos, on="security_id").sort("j", "session")  # fmt: skip
    c, day = e["j"].to_numpy(), e["session"].to_numpy().astype("datetime64[D]")
    at = np.minimum(np.searchsorted(H["dates"], day), H["dates"].size - 1)
    z = np.where(H["dates"][at] == day, np.abs(H["z"][at, H["col"][c]]), np.nan)
    lo, out = np.searchsorted(c, np.arange(D.N)), np.full(np.size(d), np.nan)
    hi = np.searchsorted(c, np.arange(D.N), side="right")
    for i, (a, b) in enumerate(zip(d, j, strict=True)):
        n = lo[b] + np.searchsorted(day[lo[b] : hi[b]], D.dates[a].astype("datetime64[D]"))
        x = z[max(n - k, lo[b]) : n]
        x = x[np.isfinite(x)]
        out[i] = np.minimum(x, 10).mean() if x.size >= least else np.nan
    return out


def due(D, who="list"):
    """(D, N) names that will report after the bell (``list``: named in a story of the day's results published by 12:00;
    ``rule``: a year after a past evening release; ``any``: either) or before the next open (``morning``, by the rule only),
    without results in the 15 sessions before or today up to 13:00."""
    m = np.zeros((D.D, D.N), bool)
    if who in ("list", "any"):
        m |= E.mask(D, M.ev(D, "+sched", q=pl.col("t") <= NOON))
    if who != "list":
        slot = "pre" if who == "morning" else "post"
        m |= E.mask(D, M.ev(D, "+due", q=(pl.col("value") == 0) & (pl.col("tag") == slot)))
    return m & (M.last_results(D, 0, T) < M.number(D) - 15)


def before_the_bell(D, who="list", top=600, lo=0, z=1.0, early=0):
    """DO-04: against a stretch of ``z`` deviations at 13:00 in names that are ``due``. ``early``: the same names so many
    sessions before (control: that they will be due then is not known on the day; it only picks the comparison)."""
    m = due(D, who)
    if early:
        m = np.concatenate([m[early:], np.zeros((early, D.N), bool)])
    s = stretch(D)
    with np.errstate(invalid="ignore"):
        ok = m & D.top(top, lo) & (np.abs(s) >= z) & ~D.early[:, None]
        u = ratio(D.resid(D.ret(0, T)), D.vol(0, T, resid=True))
    d, j = np.nonzero(ok)
    k = ~E.own_news(D, d, j, T, KINDS)
    d, j = d[k], j[k]
    a = np.abs(s[d, j])
    return D.frame(d, j, T, -np.sign(s[d, j]), weight=np.minimum(a, 2.5), k_s=a, k_u=u[d, j] * np.sign(s[d, j]),
                   k_usual=usual(D, d, j))  # fmt: skip


def _array(D, x):
    out = np.zeros((D.D, D.N), np.int8)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    out[d, np.array([pos[s] for s in x["security_id"].to_list()], np.int64)] = x["side"].to_numpy()
    return out


def held(D):
    """The positions of NE60, LK48 and PF12 taken in the opening auction. PF12 as it was priced, with the known
    fault of its flow without retail (``_r4book.flow3``): the clean fields of ``_flow_clean`` aren't built."""
    if "_n6_held" not in D.__dict__:
        x = {"ne": linked(D), "lk": whole(D), "pf": unfinished(D)}
        D.__dict__["_n6_held"] = {k: _array(D, v) for k, v in x.items()}
    return D.__dict__["_n6_held"]


def leave(D, who="stretched"):
    """DO-05: a position of ours without an item, left at 13:00 instead of in the closing auction, written as the trade
    against it from 13:00 to the auction: its gain is what leaving adds. ``stretched``: in PF23's tail on our side;
    ``calm``: score within half a deviation; ``free``: PF23's tail in names no list holds."""
    x, base, s = held(D), chosen(D, T), stretch(D)
    up, dn = (np.any([v == g for v in x.values()], axis=0) for g in (1, -1))
    pos = np.where(up & ~dn, 1, np.where(dn & ~up, -1, 0))
    if who == "stretched":
        y = np.where((pos != 0) & (base == -pos), -pos, 0)
    elif who == "calm":
        with np.errstate(invalid="ignore"):
            ok = S.cheap(D) & ~N.news(D, T) & ~D.early[:, None] & (np.abs(s) < 0.5)
        y = np.where(ok, -pos, 0)
    else:
        y = np.where(up | dn, 0, base)
    d, j = np.nonzero(y)
    return D.frame(
        d, j, T, y[d, j], k_s=np.abs(s[d, j]), **{f"k_{k}": v[d, j] != 0 for k, v in x.items()}
    )


def parts(D, cut=180):
    """DO-10: PF23's trades; the residual since the open split at 12:30, each part in its own window's deviations and
    signed so that positive means "part of the stretch". ``k_vwap``: the score's VWAP part, the same way."""
    x = chosen(D, T)
    old = ratio(D.resid(D.ret(0, cut)), D.vol(0, cut, resid=True))
    new = ratio(D.resid(D.ret(cut, T)), D.vol(cut, T, resid=True))
    d, j = np.nonzero(np.nan_to_num(x))
    g = np.sign(x[d, j])
    c = {"k_old": old, "k_new": new, "k_vwap": S.part(D, "vwap", T), "k_all": stretch(D)}
    return D.frame(d, j, T, g, **{k: -g * v[d, j] for k, v in c.items()})
