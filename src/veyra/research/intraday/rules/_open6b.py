"""Round 6, family "openings", second batch (F452): linked and unlinked giants, yesterday's residual move,
events with a direction. Everything is known at the minute named."""

import numpy as np
import polars as pl

from . import _events as E
from . import _head as H
from . import _levels as LV
from . import _links4 as K
from . import _more as M
from . import f67_earnings_peers as F67
from . import f99_buyback_bid as F99
from . import f210_guidance_rating_peers as F210
from . import ratio

OWN = ("story", "8-K", "release", "rating", "offering", "13D")


# ---------------------------------------------------------------------- neighbours of reporters (BG-03)


def silent(D, top: int = 200) -> np.ndarray:
    """(D, N) names in ranks 1 to ``top`` with nothing of their own since the last close to 09:25 and no results in
    this session's window or the last session's."""
    ok = D.top(top) & ~E.lately(E.mask(D, D.events("release")), 1)
    d, j = np.nonzero(ok)
    ok[d, j] = (D.news_count(d, j, None, -5) == 0) & ~E.own_news(D, d, j, -5, OWN)
    return ok


def neighbours(D, top: int = 200) -> pl.DataFrame:
    """At 09:25: ``d``, ``j``, ``side``, ``what``: silent giants beside an evening reporter (LL25's signal) or beside a
    name with another strong overnight event (LK62's); once a name, none where the two disagree."""
    parts = [
        F67.carry(D, t=-5, when="post", top=top).with_columns(what=pl.lit("reporter")),
        F210.strong(D, top=top).with_columns(what=pl.lit("event")),
    ]
    x = pl.concat([p.select("security_id", "session", "side", "what") for p in parts if p.height] or
                  [parts[0].select("security_id", "session", "side", "what")])  # fmt: skip
    x = x.group_by("session", "security_id").agg(
        pl.col("side").first(), n=pl.col("side").n_unique(), k=pl.len(), what=pl.col("what").first())  # fmt: skip
    x = x.filter(pl.col("n") == 1).with_columns(
        what=pl.when(pl.col("k") > 1).then(pl.lit("both")).otherwise(pl.col("what")))  # fmt: skip
    x = x.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    x = x.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session").sort("d", "j")
    d, j = E.cols(x, "d", "j")
    return x.filter(pl.Series(silent(D, top)[d, j], dtype=pl.Boolean)).select(
        "d", "j", "side", "what"
    )


def unlinked(D, x: pl.DataFrame, top: int = 200) -> pl.DataFrame:
    """The control of :func:`neighbours`: on the same mornings, every other silent giant of the same sector fund that no
    firm graph ties to a source of that night. Side: that of the sector's trades in ``x``, their net number shared
    out as weight."""
    r = E.gap_seen(D, "SPY")[0]
    zd = np.nan_to_num(ratio(r, D.pre["sigma"]))
    zn = np.nan_to_num(ratio(r, D.pre["sig_on"]))
    own = E.mask(D, D.events("story", "8-K", "release").filter(pl.col("t") <= -5))
    src = own & D.top(2000) & ((np.abs(zd) >= 2) | (np.abs(zn) >= 2))
    a, b = np.nonzero(src)
    tied = src.copy()
    for kind, k in (("tnic3", 50), *[(q, 15) for q in K.KINDS if q != "tnic3"]):
        q, o, _ = K.nb(D, a, b, kind, k)
        tied[a[q], o] = True
    free = silent(D, top) & ~tied
    d, j, s = E.cols(x, "d", "j", "side")
    free[d, j] = False
    g = pl.DataFrame({"d": d, "g": D.sector[d, j], "side": s}).filter(pl.col("g") >= 0)
    g = (
        g.group_by("d", "g")
        .agg(pl.col("side").cast(pl.Int64).sum())
        .filter(pl.col("side") != 0)
        .sort("d", "g")
    )
    rows = []
    for a, c, n in g.iter_rows():
        o = np.flatnonzero(free[a] & (D.sector[a] == c))
        if o.size:
            rows.append(pl.DataFrame({"d": np.full(o.size, a), "j": o, "side": np.full(o.size, np.sign(n)),
                                      "weight": np.full(o.size, abs(n) / o.size)}))  # fmt: skip
    if not rows:
        return pl.DataFrame(
            {"d": [], "j": [], "side": [], "weight": []},
            schema_overrides={"d": pl.Int64, "j": pl.Int64},
        )
    return pl.concat(rows)


# ---------------------------------------------------------------------- yesterday (OF-09, FH-08)


def day_before(D) -> np.ndarray:
    """(D, N) the last session's return less beta x the sector fund's, over the normal volatility of such a day."""
    if "_o6b_day" not in D.__dict__:
        r = LV.hist(D, "ret", 1)[:-1]
        D.__dict__["_o6b_day"] = ratio(D.resid(r), D.vol(None, 390, resid=True))
    return D.__dict__["_o6b_day"]


def no_news(D) -> np.ndarray:
    """(D, N) nothing of the name's own from the close before the last session to 09:25. The first session of the
    year has none, as the events before it are not on the grid."""
    e = D.events(*OWN)
    ok = ~E.mask(D, e.filter(pl.col("t") <= -5)) & ~E.lately(E.mask(D, e), 1)
    ok[0] = False
    return ok


def issuer(D) -> np.ndarray:
    """(D, N) as F99 groups them: ``active`` repurchases outside the blackout, ``blackout``, ``none`` in the last filed
    quarter, ``other``."""
    out = np.full((D.D, D.N), "other", dtype=object)
    for who, name in (("open", "active"), ("blackout", "blackout"), ("none", "none")):
        out[F99.group(D, 0.005, who)] = name
    return out


# ---------------------------------------------------------------------- events with a direction (FH-05)


def direction(D) -> np.ndarray:
    """(D, N) the side of what was known by 09:25: EPS against the estimate, the outlook against the estimate, rating
    changes, dividend raises and cuts; the sign of their sum (0: none, or in balance)."""
    s = np.zeros((D.D, D.N))
    for e in (D.events("release"), D.events("rating")):
        e = e.filter(pl.col("t") <= -5)
        np.add.at(s, E.cols(e, "d", "j"), e["side"].to_numpy().astype(float))
    d, j = np.nonzero(E.mask(D, D.events("release", "story").filter(pl.col("t") <= -5)))
    s[d, j] += np.nan_to_num(H.signs(D, d, j, -5)[:, 2])
    e = M.ev(D, "+div").filter(pl.col("t") <= -5).with_columns(
        u=pl.when(pl.col("tag").is_in(["raise", "init", "special"])).then(1.0)
        .when(pl.col("tag") == "cut").then(-1.0).otherwise(0.0))  # fmt: skip
    np.add.at(s, E.cols(e, "d", "j"), e["u"].to_numpy())
    return np.sign(s)
