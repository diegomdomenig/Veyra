"""F220: which broker speaks next, and which stays silent (LK22 to LK27).

The state of a broker's opinion on a name comes from its items of earlier sessions only (``_ratings.past``
filtered on the session). The broker feed is uneven: few target changes in 2014-2017."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r4_names

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from . import _links4 as L
from . import _ratings as A
from ._links4 import MOO, moc, moo

C = pl.col


def _put(D, d, j, t, s, **c):
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(d, j, t, np.sign(s), beta=b, **c)


def book(D):
    """Every item of a named broker in the two years before and in this one, by name and time: ``s`` (index
    in the daily history), the broker's latest level (``lv``) and the ratio of its latest target to the
    previous close then (``up``, with the session ``su`` it was set)."""
    if "_book220" not in D.__dict__:
        h = RD._history(D.year)["dates"]
        p = A.past(D, 2).filter(C("broker") != "")
        p = p.with_columns(s=pl.Series(np.searchsorted(h, p["session"].to_numpy().astype(h.dtype))))
        p = p.sort("j", "broker", "s", "t")
        up = C("pt_new") / C("ref")
        up = pl.when(up.is_between(0.2, 5)).then(up)
        p = p.with_columns(
            lv=C("lev").forward_fill().over("j", "broker"), up=up.forward_fill().over("j", "broker"),
            su=pl.when(up.is_not_null()).then(C("s")).forward_fill().over("j", "broker"))  # fmt: skip
        D.__dict__["_book220"] = p.select(
            "j", "broker", "s", "t", "side", "action", "lev", "pt_dir", "lv", "up", "su"
        )
        D.__dict__["_h220"] = np.searchsorted(h, D.dates)
    return D.__dict__["_book220"], D.__dict__["_h220"]


def upside(D, d, j, up, su):
    """The target over the last close before session ``d``, less 1, from its ratio when it was set."""
    H = RD._history(D.year)
    _, here = book(D)
    if "_grown220" not in D.__dict__:
        r = np.nan_to_num(np.log1p(np.maximum(H["ret"], -0.99)))
        D.__dict__["_grown220"] = np.concatenate([np.zeros((1, r.shape[1])), np.cumsum(r, axis=0)])
    c = D.__dict__["_grown220"]
    col = H["col"][np.asarray(j)]
    grown = c[here[np.asarray(d)], col] - c[np.asarray(su, dtype=np.int64), col]
    return np.asarray(up) / np.exp(grown) - 1


# ---- LK22


def queue(D, side=-1, top=2, bottom=False, near=0.10, far=0.30, leader=True):
    """After a downgrade out by 09:25: the other names of the two-digit industry on which that broker has had
    an item within a year, still at buy, without an item of its own or results now. Ranked by the upside to
    the broker's last target (lowest first; under ``near``) and the brokers shared with the downgraded name
    (most first): the first ``top`` sold. ``bottom``: the last ones (control). ``side`` 1: upgrades, names
    still at hold or sell with more than ``far`` of upside, bought. ``leader`` False: not after a downgrade of
    one of the three largest of a four-digit industry."""
    p, here = book(D)
    e = (
        D.events("rating")
        .filter((C("t") <= -5) & (C("side") == side) & (C("tag") != ""))
        .sort("d", "j", "tag")
    )
    by = {b: g for (b,), g in p.group_by("broker", maintain_order=True)}
    sic2, sic, cap = (
        D.pre["sic2"],
        D.pre["sic"],
        np.where(D.pre["member"], np.nan_to_num(D.pre["mcap"]), 0),
    )
    done = E.mask(D, D.events("rating").filter(C("t") <= -5))
    out = []
    for d, j, b in e.select("d", "j", "tag").iter_rows():
        if b not in by or not D.pre["member"][d, j]:
            continue
        if not leader and (cap[d][sic[d] == sic[d, j]] > cap[d, j]).sum() < 3:
            continue
        g = by[b]
        s = g["s"].to_numpy()
        g = g.filter(pl.Series((s < here[d]) & (s >= here[d] - 252))).unique(
            "j", keep="last", maintain_order=True
        )
        i = g["j"].to_numpy()
        lv = g["lv"].fill_null(9).to_numpy()
        k = (sic2[d, i] == sic2[d, j]) & (i != j) & D.top(2000)[d, i] & ~done[d, i]
        k &= (lv == 1) if side < 0 else np.isin(lv, (0, -1))
        k &= g["up"].is_not_null().to_numpy()
        if not k.any():
            continue
        i = i[k]
        i = i[~L.busy(D, np.full(i.size, d), i, -5)]
        if not i.size:
            continue
        g = pl.DataFrame({"j": i}).join(g, on="j", how="left", maintain_order="left")
        u = upside(D, np.full(i.size, d), i, g["up"].to_numpy(), g["su"].to_numpy())
        inc = L.desks(D, d)
        share = (
            inc[:, i].T
            @ inc[:, j]
            / np.sqrt(np.maximum(inc[:, i].sum(axis=0) * inc[:, j].sum(), 1))
        )
        r = (side * -u).argsort().argsort() / i.size if side > 0 else u.argsort().argsort() / i.size
        r = r - share.argsort().argsort() / i.size
        if bottom:
            if i.size < 2 * top:
                continue
            take = np.argsort(-r, kind="stable")[:top]
        else:
            ok = np.flatnonzero((u < near) if side < 0 else (u > far))
            take = ok[np.argsort(r[ok], kind="stable")][:top]
        out += [(d, int(i[a]), b) for a in take]
    if not out:
        return D.frame([], [], 0, [])
    d, j, b = zip(*out, strict=True)
    x = pl.DataFrame({"d": d, "j": j, "b": b}).unique(["d", "j"], keep="first", maintain_order=True)
    d, j = E.cols(x, "d", "j")
    return _put(D, d, j, -5, np.full(d.size, side), broker=x["b"])


# ---- LK23


def launches(D, least=5, few=None, by="opinion", leg=None):
    """A broker's first items on ``least`` or more names of a two-digit industry before 09:25: long the half of its
    buys with the most upside, short its holds and sells, each side with the same dollars. ``few``: shorts
    with at most that many brokers. ``by`` ``month``: as many longs and shorts, by the last 21 sessions' return
    (control). ``leg``: one side only."""
    x = A.items(D).filter(
        (C("action") == 2) & (C("broker") != "") & (C("t") <= -5) & C("lev").is_not_null()
    )
    x = x.with_columns(
        g=pl.Series(D.pre["sic2"][x["d"].to_numpy(), x["j"].to_numpy()]), up=C("pt_new") / C("ref")
    )
    x = x.unique(["d", "broker", "j"], keep="last", maintain_order=True)
    x = x.filter((C("g") > 0) & (pl.len().over("d", "broker", "g") >= least)).sort(
        "d", "broker", "g", "j"
    )
    out = []
    for (d, _, _), g in x.group_by("d", "broker", "g", maintain_order=True):
        j, lv, up = E.cols(g, "j", "lev", "up")
        ok = D.top(2000)[d, j]
        buy, bad = np.flatnonzero(ok & (lv == 1)), np.flatnonzero(ok & (lv < 1))
        if few is not None:
            n = L.desks(D, d).sum(axis=0)[j]
            bad = bad[n[bad] <= few]
        if not buy.size or not bad.size:
            continue
        buy = buy[np.argsort(-np.nan_to_num(up[buy].astype(float), nan=1.0), kind="stable")][
            : max((buy.size + 1) // 2, 1)
        ]
        if by == "month":
            m = np.nansum(D.history(np.full(j.size, d), j, 21), axis=1)
            o = np.flatnonzero(ok)
            o = o[np.argsort(-m[o], kind="stable")]
            if o.size < buy.size + bad.size:
                continue
            buy, bad = o[: buy.size], o[-bad.size :]
        w = min(buy.size, bad.size)
        out += [(d, int(j[a]), 1, w / buy.size) for a in buy] + [
            (d, int(j[a]), -1, w / bad.size) for a in bad
        ]
    if not out:
        return D.frame([], [], 0, [])
    x = pl.DataFrame(out, schema=["d", "j", "s", "w"], orient="row").unique(
        ["d", "j"], keep="first", maintain_order=True
    )
    if leg:
        x = x.filter(C("s") == leg)
    d, j, s, w = E.cols(x, "d", "j", "s", "w")
    return _put(D, d, j, -5, s, weight=w.astype(float))


# ---- LK24


def breaks(D, least=3, days=90, split=False, side=-1, lo=0):
    """The first downgrade to hold or sell, out by 09:25, of a name whose brokers with an item in the last year (at
    least ``least``) were all at buy, for ``days`` days. ``split``: at least one was not (control). ``side``
    1: the first move to buy where all were at hold or sell."""
    p, here = book(D)
    lv = [0, -1] if side < 0 else [1]
    e = A.items(D).filter(
        (C("side") == side) & (C("t") <= -5) & C("lev").is_in(lv) & (C("broker") != "")
    )
    e = E.once(e)
    d, j = E.cols(e, "d", "j")
    pj = p["j"].to_numpy()
    q = p.filter(C("lv").is_not_null())
    cut = np.searchsorted(q["j"].to_numpy(), np.arange(D.N + 1))
    s, br, v = q["s"].to_numpy(), q["broker"].to_numpy(), q["lv"].to_numpy()
    del pj
    ok = np.zeros(d.size, bool)
    span = days * 5 // 7
    for r, (a, b) in enumerate(zip(d, j, strict=True)):
        k = slice(cut[b], cut[b + 1])
        m = (s[k] < here[a]) & (s[k] >= here[a] - 252)
        last = dict(zip(br[k][m], v[k][m], strict=True))
        if len(last) < least:
            continue
        good = all((x == 1) if side < 0 else (x < 1) for x in last.values())
        recent = m & (s[k] >= here[a] - span)
        good &= bool(((v[k][recent] == 1) if side < 0 else (v[k][recent] < 1)).all())
        ok[r] = (not good) if split else good
    ok &= E.member(D, d, j, 2000, lo)
    return _put(D, d[ok], j[ok], -5, np.full(ok.sum(), side))


# ---- LK25


@lru_cache(maxsize=1)
def _color():
    x = pl.read_parquet(r4_names.COLOR).with_columns(C("ts").cast(pl.Datetime("us", "UTC")))
    return RD._on_session(x).select("security_id", "session", "t", "words")


def comments(D, when="day", agree=True, lo=0, top=2000, z=1.0):
    """Analyst comments without a rating or a target: the first five minutes' residual move (``night``: the
    pre-market move) of ``z`` normal ones or more, with the balance of good and bad words in the headline on the
    same side (``agree`` False: on the other), followed at the next multiple of 5 minutes."""
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    di = pl.DataFrame({"session": D.dates, "d": np.arange(D.D)})
    x = (
        _color()
        .join(pos, on="security_id")
        .join(di, on="session")
        .filter(C("words") != 0)
        .sort("d", "t", "j")
    )
    if when == "night":
        x = E.once(x.filter(C("t") <= -5))
        d, j = E.cols(x, "d", "j")
        m, t1 = E.gap_seen(D)[1][d, j], np.full(d.size, -5)
    else:
        x = E.once(E.session(x))
        d, j, t0, t1 = E.cols(x, "d", "j", "t0", "t1")
        m = E.move(D, d, j, t0, t1)[1]
    w = np.sign(x["words"].to_numpy())
    with np.errstate(invalid="ignore"):
        k = (np.abs(m) >= z) & ((m * w > 0) if agree else (m * w < 0)) & E.member(D, d, j, top, lo)
    return _put(D, d[k], j[k], t1[k], m[k])


# ---- LK26


def _brokers(D, d, j, back=252):
    """How many brokers had an item on each name in the ``back`` sessions before."""
    if "_n220" not in D.__dict__:
        p, here = book(D)
        x = np.zeros((D.D + 1, D.N))
        q = p.sort("j", "broker", "s").with_columns(nx=C("s").shift(-1).over("j", "broker"))
        s, nx, i = q["s"].to_numpy(), q["nx"].fill_null(10**6).to_numpy(), q["j"].to_numpy()
        a = np.searchsorted(here, s, side="right")  # counted from the next session
        z = np.searchsorted(here, np.minimum(s + back, nx), side="right")
        np.add.at(x, (a, i), 1)
        np.add.at(x, (np.maximum(z, a), i), -1)
        D.__dict__["_n220"] = np.cumsum(x, axis=0)[: D.D]
    return D.__dict__["_n220"][d, j]


def defended(D, z=3.0, how="yes", results=None, most=None):
    """A residual fall of ``z`` daily volatilities yesterday, or to 09:25 today: bought when a broker has repeated a
    buy since the last open before it and none has downgraded. ``two``: two brokers; ``kept``: no target
    cut among them; ``no``: at least three brokers cover it and none has said anything (control).
    ``results``: with (without) results in the two sessions."""
    y = np.full((D.D, D.N), np.nan)
    d, j = np.nonzero(D.top(2000))
    y[d, j] = D.history(d, j, 1, "z")[:, 0]
    with np.errstate(invalid="ignore", divide="ignore"):
        now = np.nan_to_num(E.gap_seen(D, "SPY")[0] / D.pre["sigma"])
        d, j = np.nonzero(D.top(2000) & ((np.nan_to_num(y) <= -z) | (now <= -z)))
    x = A.items(D).filter(C("broker") != "")
    a = x.filter(C("t") <= -5)
    b = x.filter(C("t") > -5).with_columns(d=C("d") + 1)
    x = pl.concat([a, b]).filter(C("d") < D.D)
    g = x.group_by("d", "j").agg(
        up=((C("lev") == 1) & (C("side") >= 0) & (C("action") != 2)).any(), down=(C("side") == -1).any(),
        n=C("broker").filter((C("lev") == 1) & (C("side") >= 0)).n_unique(), cut=(C("pt_dir") == -1).any())  # fmt: skip
    f = pl.DataFrame({"d": d, "j": j}).join(g, on=["d", "j"], how="left", maintain_order="left")
    up, down, cut = (f[c].fill_null(False).to_numpy() for c in ("up", "down", "cut"))
    n = f["n"].fill_null(0).to_numpy()
    if how == "no":
        k = f["up"].is_null().to_numpy() & (_brokers(D, d, j) >= 3)
    else:
        k = up & ~down & (n >= (2 if how == "two" else 1)) & (~cut if how == "kept" else True)
    if results is not None:
        k &= L.busy(D, d, j, -5, 1) == results
    return _put(D, d[k], j[k], -5, np.ones(k.sum()))


# ---- LK27


def silence(D, z=2.5, how="silent", least=4, most=99, story=None):
    """At 15:40 of the session after a residual close-to-close move of ``z`` daily volatilities without results: no
    item of any broker since that session's open on a name with ``least`` to ``most`` of them: against the
    move. ``answered``: two brokers or more acted its way: with it. ``story``: with (without) a story or
    8-K on the name in the two sessions."""
    d, j = np.nonzero(D.top(2000))
    y = D.history(d, j, 1, "z")[:, 0]
    with np.errstate(invalid="ignore"):
        k = (np.abs(y) >= z) & (d >= 1)
    d, j, y = d[k], j[k], y[k]
    k = ~L.busy(D, d, j, 370, 2) & (_brokers(D, d, j) >= least) & (_brokers(D, d, j) <= most)
    d, j, y = d[k], j[k], y[k]
    x = A.items(D)
    a = x.filter(C("t") <= 370)
    x = pl.concat([a, x.with_columns(d=C("d") + 1)])
    x = x.with_columns(
        v=pl.when(C("side") != 0).then(C("side")).otherwise(C("pt_dir")).cast(pl.Int32)
    )
    g = x.group_by("d", "j").agg(
        n=pl.len(),
        up=C("broker").filter(C("v") > 0).n_unique(),
        dn=C("broker").filter(C("v") < 0).n_unique(),
    )
    f = pl.DataFrame({"d": d, "j": j}).join(g, on=["d", "j"], how="left", maintain_order="left")
    n, up, dn = (f[c].fill_null(0).to_numpy() for c in ("n", "up", "dn"))
    if how == "silent":
        k, s = n == 0, -np.sign(y)
    else:
        k, s = (np.where(y > 0, up, dn) >= 2) & (np.where(y > 0, dn, up) == 0), np.sign(y)
    if story is not None:
        m = (D.news_count(d, j, None, 370) > 0) | (D.news_count(d - 1, j, None, 390) > 0)
        k &= m == story
    return _put(D, d[k], j[k], 370, s[k])


def P(fn, **kw):
    return sector(partial(fn, **kw))


NC = Spec(exit="close", days=1)
VARIANTS = [
    Variant("LK22", "main: top 2 of the queue after a downgrade, 5 sessions", P(queue), moo(5)),
    Variant("LK22", "open to close", P(queue), MOO),
    Variant("LK22", "10 sessions", P(queue), moo(10)),
    Variant("LK22", "after upgrades, 5 sessions", P(queue, side=1), moo(5)),
    Variant("LK22", "downgraded name not a leader, 5 sessions", P(queue, leader=False), moo(5)),
    Variant("LK22", "bottom 2 of the queue, 5 sessions (control)", P(queue, bottom=True), moo(5)),
    Variant("LK23", "main: best against worst of a batch, 3 sessions", P(launches), moo(3)),
    Variant("LK23", "open to close", P(launches), MOO),
    Variant("LK23", "10 sessions", P(launches), moo(10)),
    Variant("LK23", "shorts with 3 brokers or fewer, 3 sessions", P(launches, few=3), moo(3)),
    Variant("LK23", "short leg only, 3 sessions", P(launches, leg=-1), moo(3)),
    Variant("LK23", "sorted by last month's return, 3 sessions (control)", P(launches, by="month"), moo(3)),
    Variant("LK24", "main: first downgrade of an all-buy name, 5 sessions", P(breaks), moo(5)),
    Variant("LK24", "open to close", P(breaks), MOO),
    Variant("LK24", "ranks 1001-2000, 5 sessions", P(breaks, lo=1000), moo(5)),
    Variant("LK24", "first buy where all were at hold or sell, 5 sessions", P(breaks, side=1), moo(5)),
    Variant("LK24", "opinion already split, 5 sessions (control)", P(breaks, split=True), moo(5)),
    Variant("LK24", "opinion already split, open to close (control)", P(breaks, split=True), MOO),
    Variant("LK25", "main: comment in the session, close", P(comments), Spec()),
    Variant("LK25", "60 minutes", P(comments), hold(60)),
    Variant("LK25", "ranks 501-2000, close", P(comments, lo=500), Spec()),
    Variant("LK25", "next close", P(comments), NC),
    Variant("LK25", "before the open, open to close", P(comments, when="night"), MOO),
    Variant("LK25", "words and price disagree, close (control)", P(comments, agree=False), Spec()),
    Variant("LK25", "before the open, disagree (control)", P(comments, when="night", agree=False), MOO),
    Variant("LK26", "main: buy repeated after a fall, 3 sessions", P(defended), moo(3)),
    Variant("LK26", "open to close", P(defended), MOO),
    Variant("LK26", "two brokers, 3 sessions", P(defended, how="two"), moo(3)),
    Variant("LK26", "no target cut, 3 sessions", P(defended, how="kept"), moo(3)),
    Variant("LK26", "without results, 3 sessions", P(defended, results=False), moo(3)),
    Variant("LK26", "covered, nobody spoke, 3 sessions (control)", P(defended, how="no"), moo(3)),
    Variant("LK26", "nobody spoke, no results, 3 sessions (control)", P(defended, how="no", results=False), moo(3)),
    Variant("LK27", "main: 4 brokers, all silent, faded, 3 sessions", P(silence), moc(3)),
    Variant("LK27", "next close", P(silence), moc(1)),
    Variant("LK27", "silent and no story, 3 sessions", P(silence, story=False), moc(3)),
    Variant("LK27", "two answered its way, followed, 3 sessions", P(silence, how="answered"), moc(3)),
    Variant("LK27", "one broker or none, faded, 3 sessions (control)", P(silence, least=0, most=1), moc(3)),
]  # fmt: skip
