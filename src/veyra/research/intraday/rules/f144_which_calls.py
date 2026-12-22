"""F144: which analyst calls matter: those of brokers whose calls have stuck, several brokers at once,
first coverage of a neglected name, and rare sell ratings.

The rating level comes from the headline's pattern (buy, hold, sell). Broker keys are their first eight
letters. A broker's record covers the names on the year's grid."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _cross as X
from . import _events as E
from . import _ratings as A


def record(D, how="stick", w=756, least=30):
    """broker -> column, and (D, brokers): the average signed residual return of its rating changes over the last ``w``
    sessions, on sessions 1 to 3 after them (``stick``) or on the day (``impact``), all over before the session."""
    H = X.RD._history(D.year)
    h = H["dates"]
    e = A.past(D).filter((pl.col("side") != 0) & (pl.col("broker") != ""))
    e = e.unique(["session", "j", "broker", "side"], keep="first", maintain_order=True)
    s = np.searchsorted(h, e["session"].to_numpy().astype(h.dtype))
    k = s < h.size
    s, j, g, b = (
        s[k],
        e["j"].to_numpy()[k],
        e["side"].to_numpy()[k].astype(float),
        e["broker"].to_numpy()[k],
    )
    r = np.clip(H["resid"].astype(np.float64), -0.3, 0.3)
    days = (1, 2, 3) if how == "stick" else (0,)
    y = sum(np.where(s + i < h.size, r[np.minimum(s + i, h.size - 1), j], np.nan) for i in days) * g
    names, c = np.unique(b.astype(str), return_inverse=True)
    v, n = np.zeros((h.size + 1, names.size)), np.zeros((h.size + 1, names.size))
    ok = np.isfinite(y)
    end = np.minimum(s + max(days) + 1, h.size)  # known from the session after its last day
    np.add.at(v, (end[ok], c[ok]), y[ok])
    np.add.at(n, (end[ok], c[ok]), 1)
    v, n = np.cumsum(v, axis=0), np.cumsum(n, axis=0)
    i = np.searchsorted(h, D.dates)
    lo = np.maximum(i - w, 0)
    m, q = v[i] - v[lo], n[i] - n[lo]
    with np.errstate(invalid="ignore", divide="ignore"):
        return {x: a for a, x in enumerate(names)}, np.where(q >= least, m / q, np.nan)


def broker(D, third=1, how="stick", when="open", fade=False, top=1000):
    """Rating changes by brokers in the best (``third`` 1), middle (0) or worst (-1) third by their record, the item's way:
    published before 09:25, at the open; ``when`` ``day``: during the session, five minutes later. ``fade``: against
    it, at that day's close."""
    col, rec = record(D, how)
    e = A.items(D).filter((pl.col("side") != 0) & pl.col("broker").is_in(list(col)))
    if when == "open" or fade:
        e = e.filter(pl.col("t") <= (360 if fade else -5))
    else:
        e = e.filter(pl.col("t").is_between(1, 330))
    d, j, t, s = E.cols(e, "d", "j", "t", "side")
    b = np.array([col[x] for x in e["broker"].to_list()], np.int64)
    ok = np.isfinite(rec)
    n = ok.sum(axis=1, keepdims=True)
    rank = np.argsort(np.argsort(np.where(ok, rec, np.inf), axis=1), axis=1) / np.maximum(n, 1)
    g = np.where(ok & (n >= 9), np.minimum((3 * rank).astype(int), 2) - 1, -9)
    k = (g[d, b] == third) & E.member(D, d, j, top)
    at = (
        np.full(d.size, 370)
        if fade
        else np.full(d.size, -5)
        if when == "open"
        else -(-(t + 5) // 5) * 5
    )
    return D.frame(d[k], j[k], at[k], s[k] * (-1 if fade else 1)).unique(
        ["session", "security_id"], keep="first", maintain_order=True)  # fmt: skip


def together(D, n=3, change=False, when="open", top=1000):
    """The ``n``-th different broker with an item the same way (rating change, else target change) since the previous
    close, with no results in the last 2 sessions: that way. ``change``: with a rating change among them."""
    e = A.items(D).filter(pl.col("broker") != "").with_columns(
        g=pl.when(pl.col("side") != 0).then(pl.col("side")).otherwise(pl.col("pt_dir")))  # fmt: skip
    e = e.filter(pl.col("g") != 0).unique(["d", "j", "broker"], keep="first", maintain_order=True)
    e = e.with_columns(i=pl.int_range(pl.len()).over("d", "j", "g") + 1,
                       c=(pl.col("side") != 0).cum_sum().over("d", "j", "g"))  # fmt: skip
    e = e.filter((pl.col("i") == n) & ((pl.col("c") > 0) if change else True))
    lo, hi = (-10_000, -5) if when == "open" else (1, 330)
    e = E.once(e.filter(pl.col("t").is_between(lo, hi)))
    d, j, t, s = E.cols(e, "d", "j", "t", "g")
    k = ~A.after_results(D)[d, j] & E.member(D, d, j, top)
    at = np.full(d.size, -5) if when == "open" else -(-(t + 5) // 5) * 5
    return D.frame(d[k], j[k], at[k], s[k])


def begins(D, most=3, batch=(1, 3), lev=None, when="open", lo=300, top=2000):
    """Coverage begins on a name with at most ``most`` brokers in the last year, by a broker with ``batch`` such items that
    morning: long, or by the rating's level (``lev`` 1: buys only; -1: sells and holds, short)."""
    p = A.past(D, 2).filter(pl.col("broker") != "").select("session", "j", "broker")
    h = X.RD._history(D.year)["dates"]
    s = np.searchsorted(h, p["session"].to_numpy().astype(h.dtype))
    e = A.items(D).filter((pl.col("action") == 2) & (pl.col("broker") != ""))
    e = e.filter(pl.col("t") <= -5 if when == "open" else pl.col("t").is_between(1, 330))
    e = e.with_columns(n=pl.len().over("d", "broker"))
    e = E.once(e.filter(pl.col("n").is_between(*batch)))
    d, j, t = E.cols(e, "d", "j", "t")
    pj, pb = p["j"].to_numpy(), p["broker"].to_numpy()
    by = {}
    for i in range(pj.size):
        by.setdefault(pj[i], []).append((s[i], pb[i]))
    here = np.searchsorted(h, D.dates)
    n = np.array(
        [
            len({b for a, b in by.get(y, ()) if here[x] - 252 <= a < here[x]})
            for x, y in zip(d, j, strict=True)
        ],
        int,
    )
    k = (n <= most) & E.member(D, d, j, top, lo)
    g = np.ones(d.size, np.int8)
    if lev is not None:
        v = e["lev"].fill_null(9).to_numpy()
        k &= (v == 1) if lev == 1 else (v == -1) | (v == 0)
        g = g * lev
    at = np.full(d.size, -5) if when == "open" else -(-(t + 5) // 5) * 5
    return D.frame(d[k], j[k], at[k], g[k])


def sells(D, kind="sell", rare=None, when="open", top=1000):
    """``sell``: a downgrade to sell or first coverage at sell, short; ``ordinary``: downgrades to hold, short (control);
    ``lifted``: an upgrade by a broker whose last rating was a sell, long. ``rare``: brokers with under this share of
    sells among their rated items of the last year."""
    e = A.items(D)
    e = e.filter(pl.col("t") <= -5 if when == "open" else pl.col("t").is_between(1, 330))
    down, first = pl.col("side") == -1, pl.col("action") == 2
    if kind == "sell":
        e = e.filter((down | first) & (pl.col("lev") == -1))
    elif kind == "ordinary":
        e = e.filter(down & (pl.col("lev") == 0))
    else:
        e = e.filter((pl.col("side") == 1) & (pl.col("lev0") == -1))
    if rare is not None:
        p = A.past(D, 2).filter((pl.col("broker") != "") & pl.col("lev").is_not_null())
        q = (
            p.group_by("broker", "session")
            .agg(pl.len().alias("n"), (pl.col("lev") == -1).sum().alias("s"))
            .sort("session")
        )
        q = q.rolling("session", period="365d", group_by="broker", closed="left").agg(
            pl.col("n").sum(), pl.col("s").sum()
        )
        q = q.unique(["broker", "session"])
        e = e.join(q, on=["broker", "session"], how="left", maintain_order="left").filter(
            (pl.col("n") >= 20) & (pl.col("s") < rare * pl.col("n")))  # fmt: skip
    e = E.once(e)
    d, j, t = E.cols(e, "d", "j", "t")
    k = E.member(D, d, j, top)
    at = np.full(d.size, -5) if when == "open" else -(-(t + 5) // 5) * 5
    return D.frame(d[k], j[k], at[k], np.full(k.sum(), 1 if kind == "lifted" else -1))


def P(fn, **kw):
    return sector(partial(fn, **kw))


def moo(n):
    return Spec(entry="moo", exit="close", days=n)


def C(n):
    return Spec(exit="close", days=n)


VARIANTS = [
    Variant("EV126", "main: brokers whose calls stick, open, 3 sessions", P(broker), moo(3)),
    Variant("EV126", "same day", P(broker), moo(0)),
    Variant("EV126", "worst third, 3 sessions (control)", P(broker, third=-1), moo(3)),
    Variant("EV126", "worst third, same day (control)", P(broker, third=-1), moo(0)),
    Variant("EV126", "ranked on the day's impact, 3 sessions", P(broker, how="impact"), moo(3)),
    Variant("EV126", "ranked on the day's impact, same day", P(broker, how="impact"), moo(0)),
    Variant(
        "EV126", "during the session, 5 minutes later, 3 sessions", P(broker, when="day"), C(3)
    ),
    Variant(
        "EV126",
        "worst third, faded at the close, 3 sessions",
        P(broker, third=-1, fade=True),
        Spec(entry="moc", exit="close", days=3),
    ),
    Variant("EV125", "main: 3 brokers before the open, next close", P(together), moo(1)),
    Variant("EV125", "same day", P(together), moo(0)),
    Variant("EV125", "3 sessions", P(together), moo(3)),
    Variant("EV125", "with a rating change, next close", P(together, change=True), moo(1)),
    Variant("EV125", "2 brokers, next close", P(together, n=2), moo(1)),
    Variant("EV125", "third broker during the session, next close", P(together, when="day"), C(1)),
    Variant("EV129", "main: 3 brokers or fewer, open, 3 sessions", P(begins), moo(3)),
    Variant("EV129", "same day", P(begins), moo(0)),
    Variant("EV129", "5 sessions", P(begins), moo(5)),
    Variant("EV129", "at buy, 3 sessions", P(begins, lev=1), moo(3)),
    Variant("EV129", "at hold or sell, short, 3 sessions", P(begins, lev=-1), moo(3)),
    Variant(
        "EV129", "batches of 5 or more, 3 sessions (control)", P(begins, batch=(5, 999)), moo(3)
    ),
    Variant(
        "EV129",
        "names with over 3 brokers, 3 sessions (control)",
        P(begins, most=999),
        moo(3),
        "includes the thinly covered names",
    ),
    Variant("EV133", "main: to sell, open, 5 sessions", P(sells), moo(5)),
    Variant("EV133", "same day", P(sells), moo(0)),
    Variant("EV133", "10 sessions", P(sells), moo(10)),
    Variant("EV133", "brokers with under 5% sells, 5 sessions", P(sells, rare=0.05), moo(5)),
    Variant("EV133", "downgrades to hold, 5 sessions (control)", P(sells, kind="ordinary"), moo(5)),
    Variant("EV133", "downgrades to hold, same day (control)", P(sells, kind="ordinary"), moo(0)),
    Variant("EV133", "upgraded from sell, long, 5 sessions", P(sells, kind="lifted"), moo(5)),
]
