"""F217c (round 4: CF13, CF14, PF20): who must act when a takeover closes.

CF13: the acquirer's new shares go to the target's holders; managers who held none of the acquirer are
expected to sell. The match of target and acquirer needs their merger filings (``merger_terms``, which
nearly stops in 2020), so few deals remain. CF14 / PF20: cash for the target is put into what its holders
own already, or into its peers. Whether a deal pays cash is read from the target's own price: its last 20
daily returns before the last session hardly move. ``r4_holder_cash`` holds the demand; the trade starts
at the first opening auction after the target's last session."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r4_holder_cash as H

from . import Spec, Variant, partial, ratio, sector
from . import _calx as X
from .f165_new_shares import completed

CASH, STOCK = (0.0, 0.004), (0.008, 1.0)


@lru_cache(maxsize=1)
def _flows() -> pl.DataFrame:
    return pl.read_parquet(H.OUT / "deal_cash.parquet")


def reinvest(D, kind=CASH, least=1e9, n=20, after=1, side=1, t=-5, peers=False, top=2000):
    """The ``n`` members with the largest expected purchase over daily dollar volume, ``after`` sessions after
    the target's last one. ``peers``: the target's closest text peers instead, whatever the holders own."""
    f = _flows().filter(pl.col("value") >= least, pl.col("calm").is_between(*kind))
    a = int(X.where(D)[0])
    f = f.with_columns(d=pl.col("s") + after - a).filter(pl.col("d").is_between(0, D.D - 1))
    x = np.zeros((D.D, D.N))
    pos = X.ids(D)
    for (d, tg), g in f.group_by(["d", "target"], maintain_order=True):
        if peers:
            if tg not in pos:
                continue
            q = max(d - after - 1, 0)  # its peers while it traded
            _, o, _ = D.linked([q], [pos[tg]], "tnic3", 10)
            x[d, o[D.top(top)[d, o]]] = side
            continue
        j = np.array([pos.get(s, -1) for s in g["security_id"]], np.int64)
        v = g["cash"].to_numpy()[j >= 0]
        j = j[j >= 0]
        r = np.where(D.top(top)[d, j], ratio(v, D.pre["adv"][d, j]), np.nan)
        k = np.argsort(-np.nan_to_num(r, nan=-1.0))[:n]
        x[d, j[k][np.nan_to_num(r[k]) > 0]] = side
    return X.place(D, x, t)


@lru_cache(maxsize=1)
def _pairs() -> pl.DataFrame:
    """acquirer, target, ``s`` (the target's last session): merger agreements filed within three days of
    each other with the same kind of payment, stock at least in part."""
    m = pl.read_parquet(X.SEC / "merger_terms.parquet").filter(
        pl.col("security_id").is_not_null(), pl.col("consideration").is_in(["stock", "mixed"]))
    m = m.select("security_id", "filer_role", "consideration", signed=pl.col("accepted").dt.date())
    t = m.filter(pl.col("filer_role") == "target").join(
        H.ended().select("security_id", "s", "mcap"), on="security_id")
    a = m.filter(pl.col("filer_role").is_in(["acquirer", "merger_of_equals"]))
    x = a.select(aq="security_id", d1="signed", c1="consideration").join(
        t.select(tg="security_id", d2="signed", c2="consideration", s="s", mcap="mcap"), how="cross")
    x = x.filter((pl.col("d1") - pl.col("d2")).dt.total_days().abs() <= 3, pl.col("c1") == pl.col("c2"),
                 pl.col("aq") != pl.col("tg"))
    x = x.with_columns(n=pl.len().over("tg"))
    return x.filter(pl.col("n") == 1).unique(["aq", "tg"]).sort("s")  # one candidate only


def flow_back(D, strange=None, side=-1, t=None, after=0):
    """Acquirers from the close of the completion filing's session. ``strange``: matched deals in which the
    share of the target held by managers without the acquirer is over (True) or under half."""
    if strange is None:
        return completed(D, t=370, side=side)
    cal, a = X.sessions(), int(X.where(D)[0])
    p = _pairs().filter(pl.col("s").is_between(a - 3, a + D.D + 3))
    f = completed(D, t=370, side=side)
    d = np.searchsorted(D.dates, f["session"].to_numpy().astype(D.dates.dtype)) + a
    ids, keep = f["security_id"].to_list(), []
    for i, q in zip(ids, d.tolist(), strict=True):
        m = p.filter(pl.col("aq") == i, pl.col("s").is_between(q - 3, q))
        v = H.strangers(m["tg"][0], i, cal[q].astype(object)) if m.height else np.nan
        keep.append(bool(np.isfinite(v)) and (v > 0.5) == strange)
    return f.filter(pl.Series(keep, dtype=pl.Boolean))


P = sector
R3 = Spec(entry="moc", exit="close", days=3)
S3 = Spec(entry="moo", exit="close", days=2)
VARIANTS = [
    Variant("CF13", "main: stock deals, target held by managers without the acquirer, short 3 sessions", P(partial(flow_back, strange=True)), R3),
    Variant("CF13", "target held by the acquirer's own holders (control)", P(partial(flow_back, strange=False)), R3),
    Variant("CF13", "every stock deal, short 1 session", P(flow_back), Spec(entry="moc", exit="close", days=1)),
    Variant("CF13", "every stock deal, short 10 sessions", P(flow_back), Spec(entry="moc", exit="close", days=10)),
    Variant("PF20", "main: cash deals over $1bn, holders' 20 other names, 3 sessions", P(reinvest), S3),
    Variant("PF20", "the first session, open to close", P(reinvest), Spec(entry="moo")),
    Variant("PF20", "deals over $5bn", P(partial(reinvest, least=5e9)), S3),
    Variant("PF20", "from the third session after (cash has arrived)", P(partial(reinvest, after=3)), S3),
    Variant("PF20", "stock deals (control)", P(partial(reinvest, kind=STOCK)), S3),
    Variant("CF14", "main: the target's text peers, cash deals over $1bn", P(partial(reinvest, peers=True)), S3),
    Variant("CF14", "text peers, stock deals (control)", P(partial(reinvest, peers=True, kind=STOCK)), S3),
]  # fmt: skip
