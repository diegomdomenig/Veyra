"""F159: index trades we have no list of, found in the tape.

FL95: a closing auction many times its normal size, on a session when few names have one. FL96: heavy
trading with a jump between 17:10 and 18:00 without results or a filing. The thesis' language model
is replaced by keywords in the evening's titles (an index name and joining or leaving it), and its
after-hours entry, which the engine can't fill, by the next open."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, partial, ratio, sector
from . import _calx as X
from . import _events as E
from ._macro import last_ext
from .f158_sp500_changes import _rows


def spikes(D, k=8.0, side=-1, late=False, relative=False, listed=False, plain=False):
    """At the open after an unexplained closing auction of ``k`` times its 60-session median and 30%
    of the day's volume: against (``side`` -1) the sector-relative return of that session and the 3
    before (``late``: of its last half hour). Fewer than 5% of names may have one, unless
    ``relative``: to the session's median spike. ``listed``: known S&P 500 changes instead. ``plain``: a fortieth
    of the names whose auction was of normal size (0.5 to 2 times)."""
    v = D.after["close_vol"]
    m = ratio(v, D.trailing("close_vol", 60, "median", 30))
    if relative:
        m = ratio(m, np.nanmedian(np.where(D.top(2000), m, np.nan), axis=1, keepdims=True))
    share = ratio(v, np.nansum(np.asarray(D.b.volume), axis=1) + np.nan_to_num(v))
    x = (m >= k) & (share >= 0.3) & D.top(2000)
    if plain:
        some = (np.arange(D.N) + X.where(D)[:, None]) % 40 == 0
        x = (m > 0.5) & (m < 2) & some & D.top(2000)
    if not (relative or plain):
        x &= (x.sum(axis=1) < 0.05 * D.top(2000).sum(axis=1))[:, None]
        x &= ~D.cal["russell"].to_numpy()[:, None]
    known = np.zeros(x.shape, bool)
    _, b, e, j, _ = _rows(D)
    for q in (b, e):
        ok = (q >= 0) & (q < D.D)
        known[q[ok], j[ok]] = True
    x &= known if listed else ~known
    r = E.mask(D, D.events("release"))
    x &= ~(r | E.lately(r, 2))
    d, j = np.nonzero(x[:-1])
    d = d + 1
    calm = ~E.mask(D, E.releases(D))[d, j]
    d, j = d[calm], j[calm]
    if late:
        g = ratio(D.after["close"], D.price(360)) - 1
        s = D.sector[d - 1, j]
        g = g[d - 1, j] - g[d - 1, np.where(s >= 0, s, D.etf["SPY"])]
    else:
        g = X.rel(D, d, j, 4)
    ok = np.isfinite(g) & (g != 0)
    return D.frame(d[ok], j[ok], -5, side * np.sign(g[ok]), pre=g[ok])


INDEX = r"(?i)S&P\s*(500|100|Mid\s?Cap|Small\s?Cap|400|600)|Russell|Nasdaq[- ]100|MSCI"
JOINS = r"(?i)\b(join|joining|added?|replac\w*|inclu\w*|remov\w*|delet\w*|index changes?)\b"


@lru_cache(maxsize=1)
def _titles() -> frozenset:
    """Ids of articles that name an index and a change to it."""
    n = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
        .filter(pl.col("published").dt.year().is_between(2010, 2023),
                pl.col("title").str.contains(INDEX) & pl.col("title").str.contains(JOINS))
        .select(pl.col("id").cast(pl.String)).collect()
    )  # fmt: skip
    return frozenset(n["id"].to_list())


def evening(D, how="quiet", least=0.02, k=20.0, only=0, side=1):
    """At the open after an evening jump: the move from the close to 18:00 is over ``least``, with
    ``k`` times the window's median volume of 60 sessions and over $200,000 between 17:10 and 18:00.
    ``how``: ``bars`` any; ``quiet`` no results, filing, rating or other story since the close;
    ``named`` an article names an index change (any volume)."""
    last = last_ext(D, 66, 90)
    r = ratio(last, D.after["close"]) - 1
    v = np.nan_to_num(np.asarray(D.m.ext_volume[:, :, 80:90], np.float64)).sum(axis=2)
    with np.errstate(invalid="ignore"):
        x = (np.abs(r) >= least) & D.top(2000) & ((v * last > 2e5) | (how == "named"))
    if only:
        x &= np.sign(r) == only
    st = D.events("story", "list")
    named = E.mask(D, st.filter(pl.col("ref").is_in(list(_titles())) & (pl.col("t") <= -5)))
    d, j = np.nonzero(x[:-1])
    if how == "named":
        ok = named[d + 1, j]
    else:
        med = np.array([np.median(v[max(a - 60, 0) : a, b]) if a >= 20 else np.inf
                        for a, b in zip(d, j, strict=True)])  # fmt: skip
        ok = v[d, j] >= k * med
    if how == "quiet":
        own = E.mask(D, st.filter(~pl.col("ref").is_in(list(_titles())) & (pl.col("t") <= -5),
                                  pl.col("kind") == "story"))  # fmt: skip
        ok &= ~own[d + 1, j]
        ok &= ~E.own_news(D, d + 1, j, -5, ("8-K", "release", "rating", "offering", "13D"))
    d, j = d[ok], j[ok]
    return D.frame(d + 1, j, -5, side * np.sign(r[d, j]), jump=r[d, j])


def moo(n, **kw):
    return Spec(entry="moo", exit="close", days=n - 1, early=True, **kw)


S3, W3 = moo(3), moo(3, hedge="IWM")
P = sector
KW = "keywords in titles instead of a language model"
VARIANTS = [
    Variant("FL95", "main: 8 times normal, faded, 3 sessions", P(spikes), S3),
    Variant("FL95", "5 times normal", P(partial(spikes, k=5.0)), S3),
    Variant("FL95", "12 times normal", P(partial(spikes, k=12.0)), S3),
    Variant("FL95", "against the last half hour", P(partial(spikes, late=True)), S3),
    Variant("FL95", "1 session", P(spikes), moo(1)),
    Variant("FL95", "5 sessions", P(spikes), moo(5)),
    Variant("FL95", "against the session's median, all days", P(partial(spikes, relative=True)), S3),
    Variant("FL95", "known S&P 500 changes (test set)", P(partial(spikes, listed=True)), S3),
    Variant("FL95", "normal auctions, same rule (control)", P(partial(spikes, plain=True)), S3, "a fortieth of the names"),
    Variant("FL96", "main: no other news, 3 sessions", evening, W3, "next open instead of after hours"),
    Variant("FL96", "bars only", partial(evening, how="bars"), W3),
    Variant("FL96", "index change named, 3 sessions", partial(evening, how="named"), W3, KW),
    Variant("FL96", "index change named, additions", partial(evening, how="named", only=1), W3, KW),
    Variant("FL96", "index change named, deletions", partial(evening, how="named", only=-1), W3, KW),
    Variant("FL96", "index change named, open to close", partial(evening, how="named"), moo(1, hedge="IWM"), KW),
    Variant("FL96", "index change named, 5 sessions", partial(evening, how="named"), moo(5, hedge="IWM"), KW),
    Variant("FL96", "no other news, 1 session", evening, moo(1, hedge="IWM")),
    Variant("FL96", "no other news, 5 sessions", evening, moo(5, hedge="IWM")),
]  # fmt: skip
