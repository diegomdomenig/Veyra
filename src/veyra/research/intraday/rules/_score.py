"""Every typed event as a label with a weight, for F212.

The weights (``r4/event_weights.parquet``, built by ``python -m veyra.research.intraday.r4_weights``) are the shrunken
mean residual return of 2012-2017 of each label over the four sessions after the closing auction that follows
it, so results on 2012-2017 are fitted and only 2018-2021 judges them. Nothing here reads past the events of
``Data.ev``."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r4_calls

from . import _calls, _head, _holders, demean  # noqa: F401 - they add their events on import
from . import _events as E
from . import _more as M

WEIGHTS = r4_calls.ROOT / "event_weights.parquet"
ITEMS = ("1.01", "1.02", "1.03", "2.01", "2.03", "2.04", "2.05", "2.06", "3.01", "3.02", "3.03", "4.01", "4.02", "5.01",
         "5.02", "5.03", "5.07", "7.01", "8.01")  # fmt: skip
DECAY = 0.5 ** (1 / 3)
# kinds behind trades of round 3 that were checked on later years (the ideas name them)
SPENT = ("rating", "buy", "insider", "geps", "grev", "res", "sale")


def _s(c="side"):
    return pl.when(pl.col(c) > 0).then(pl.lit("+")).when(pl.col(c) < 0).then(pl.lit("-")).otherwise(pl.lit("0"))


def labels(D):
    """``d``, ``j``, ``t``, ``label``, ``src``: the first event of a label on a name in a session's window."""
    if "_labels" in D.__dict__:
        return D.__dict__["_labels"]
    e = M.ev(D, *D.ev["kind"].unique().to_list())
    k, tag, f = pl.col("kind"), pl.col("tag"), pl.col("flag")

    def one(kind, src, *parts, q=None):
        x = e.filter((k == kind) & (pl.lit(True) if q is None else q))
        name = pl.concat_str([p if isinstance(p, pl.Expr) else pl.lit(p) for p in parts])
        return x.select("d", "j", "t", label=name, src=pl.lit(src))

    out = [one("release", "results", "res", _s(), q=pl.col("side") != 0)]
    for w in _head.KINDS:
        out.append(one("+n_" + w, "results", w, _s(), q=tag.is_in(["est", "inline"]) & pl.col("value").is_finite()))
    out += [
        one("+nocall", "results", "nocall"),
        one("+norelease", "filing", "norelease", _s()),
        one("rating", "broker", "rating", _s()),
        one("+nt", "filing", "late", pl.when(f).then(pl.lit(" first")).otherwise(pl.lit(""))),
        one("+amend", "filing", "amend", pl.when(f).then(pl.lit(" part3")).otherwise(pl.lit(""))),
        one("+selftender", "filing", "selftender"),
        one("+shelf", "filing", "shelf"),
        one("offering", "filing", "offering ", tag),
        one("+425", "filing", "425"),
        one("+periodic", "filing", "text change", q=pl.col("value") >= 0.9),
        one("+buy", "owner", "buy"),
        one("+sale", "owner", "sale ", tag),
        one("13D", "owner", "13D"),
        one("+inkind", "owner", "inkind ", tag),
        one("+hsale", "owner", "holder sale"),
        one("+hexit", "owner", "holder exit"),
        one("+stake", "news", "stake", _s()),
        one("+opt", "news", "opt", _s()),
        one("+rumor", "news", "rumor ", tag),
        one("+short", "news", "short report"),
        one("+mgmt", "news", "mgmt ", tag, pl.when(f).then(pl.lit(" abrupt")).otherwise(pl.lit(""))),
        one("+fda", "news", "fda ", tag, _s()),
        one("+buyback", "news", "buyback ", tag),
        one("+div", "news", "div ", tag),
        one("+split", "news", "split", _s()),
        one("+contract", "news", "contract ", pl.when(pl.col("x") >= 0.05).then(pl.lit("big")).otherwise(pl.lit("small"))),
        one("+legal", "news", "legal ", tag),
        one("+deal", "news", "deal ", tag),
        one("+idea", "news", "idea"),
    ]  # fmt: skip
    for i in ITEMS:
        out.append(one("+8k", "filing", "8k ", i, q=tag.str.contains(i, literal=True)
                       & ~tag.str.contains("2.02", literal=True)))  # fmt: skip
    x = pl.concat(out).sort("d", "t", "j", "label").unique(["d", "j", "label"], keep="first", maintain_order=True)
    D.__dict__["_labels"] = x.sort("d", "t", "j", "label")
    return D.__dict__["_labels"]


@lru_cache(maxsize=1)
def weights() -> pl.DataFrame:
    return pl.read_parquet(WEIGHTS).select("label", "w", "t_stat")


def live(D, cut, only=None, skip=(), late=0):
    """Labels with a weight, on the session whose decision at minute ``cut`` can first use them. ``late``: moved 30
    to 90 sessions later (by name), for the control."""
    x = labels(D).join(weights().filter(pl.col("w") != 0), on="label")
    if only is not None:
        x = x.filter(pl.col("label").is_in(list(only)))
    if skip:
        x = x.filter(~pl.any_horizontal([pl.col("label").str.starts_with(s) for s in skip]))
    x = x.with_columns(at=pl.col("d") + (pl.col("t") > cut).cast(pl.Int64))
    if late:
        x = x.with_columns(at=pl.col("at") + 30 + (pl.col("j") * 7919) % 60)
    return x.filter(pl.col("at") < D.D)


def score(D, cut, equal=False, **kw):
    """(D, N) sum of the weights of live events, halved every three sessions, less the sector's mean; and how many
    events are at least a fifth alive."""
    x = live(D, cut, **kw)
    a, j, w = E.cols(x, "at", "j", "w")
    s, n = np.zeros((D.D, D.N)), np.zeros((D.D, D.N))
    np.add.at(s, (a, j), np.sign(w) if equal else w)
    np.add.at(n, (a, j), 1)
    for d in range(1, D.D):
        s[d] += DECAY * s[d - 1]
    c = np.concatenate([np.zeros((1, D.N)), np.cumsum(n, axis=0)])
    i = np.arange(D.D)
    n = c[i + 1] - c[np.maximum(i - 6, 0)]
    top = D.top(2000)
    return demean(np.where(top, s, np.nan), D.sector), n


def raw(D, cut, **kw):
    """(D, N) the name's own decayed sum, before the sector's mean is taken off."""
    x = live(D, cut, **kw)
    a, j, w = E.cols(x, "at", "j", "w")
    s = np.zeros((D.D, D.N))
    np.add.at(s, (a, j), w)
    for d in range(1, D.D):
        s[d] += DECAY * s[d - 1]
    return s


def by_source(D, cut):
    """(5, D, N) the sign of the last event of each source, halved every three sessions; events that day."""
    x = live(D, cut).sort("at", "t", "j", "label")
    names = ("results", "broker", "filing", "owner", "news")
    s, n = np.zeros((5, D.D, D.N)), np.zeros((5, D.D, D.N))
    for i, k in enumerate(names):
        a, j, w = E.cols(x.filter(pl.col("src") == k), "at", "j", "w")
        np.add.at(s[i], (a, j), np.sign(w))
        s[i] = np.sign(s[i])
        np.add.at(n[i], (a, j), 1)
        for d in range(1, D.D):
            s[i, d] = np.where(s[i, d] != 0, s[i, d], DECAY * s[i, d - 1])
    return s, n
