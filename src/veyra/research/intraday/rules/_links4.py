"""What F209-F211 share: more firm graphs, and events carried to the linked names.

``nb`` adds graphs to ``Data.linked``: ``tech``, patent neighbours (``r4_links2``), and ``cover``, two names written on by the same brokers in the 24
months before the month (``r4_links``; known on the first day of the month, taken from the first session of
the month on). The tables are read from
outside ``Data``: every one is looked up by a ``known`` date on or before the session."""

from datetime import date
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r4_links, r4_links2

from . import Spec, partial, sector
from . import _events as E

T = 370  # 15:40
MOO, MOC1 = Spec(entry="moo"), Spec(entry="moc", exit="close", days=1)
KINDS = ("tnic3", "cover", "news_bz", "own13f", "corr", "supplier", "customer")


def moo(n):
    return Spec(entry="moo", exit="close", days=n)


def moc(n):
    return Spec(entry="moc", exit="close", days=n)


@lru_cache(maxsize=8)
def _table(year, path, k):
    """Per known date: (pointer by source column, neighbour columns, weights)."""
    ids = MP.load_year(year, ()).ids
    pos = pl.DataFrame({"id": np.asarray(ids).astype(str), "c": np.arange(len(ids))})
    e = pl.scan_parquet(path).filter(pl.col("known").dt.year() == year).collect()
    e = e.join(pos.rename({"id": "src_id", "c": "a"}), on="src_id").join(
        pos.rename({"id": "dst_id", "c": "b"}), on="dst_id"
    )
    starts, segs = [], []
    for (day,), g in e.sort("known").group_by("known", maintain_order=True):
        g = g.sort("a", "weight", "b", descending=[False, True, False])
        g = g.group_by("a", maintain_order=True).head(k)
        ptr = np.searchsorted(g["a"].to_numpy(), np.arange(len(ids) + 1))
        starts.append(np.datetime64(day, "D"))
        segs.append((ptr, g["b"].to_numpy().astype(np.int64), g["weight"].to_numpy()))
    return np.array(starts), segs


def lookup(D, d, j, table):
    """As ``Data.linked`` for a table of :func:`_table`."""
    starts, segs = table
    d, j = np.asarray(d, np.int64), np.asarray(j, np.int64)
    z = np.zeros(0, np.int64)
    if not d.size or not len(starts):
        return z, z, np.zeros(0)
    g = np.searchsorted(starts, D.dates[d].astype("datetime64[D]"), side="right") - 1
    out = []
    for q in np.unique(g[g >= 0]):
        ptr, dst, w = segs[q]
        i = np.flatnonzero(g == q)
        n = ptr[j[i] + 1] - ptr[j[i]]
        at = np.repeat(ptr[j[i]], n) + np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n)
        out.append((np.repeat(i, n), dst[at], w[at]))
    if not out:
        return z, z, np.zeros(0)
    r, o, w = (np.concatenate(x) for x in zip(*out, strict=True))
    ok = D.pre["member"][d[r], o]
    return r[ok], o[ok], w[ok].astype(float)


def nb(D, d, j, kind, k=10):
    if kind in ("cover", "tech"):
        path = r4_links.COVER if kind == "cover" else r4_links2.TECH
        return lookup(D, d, j, _table(D.year, str(path), k))
    return D.linked(d, j, kind, k)


def union(D, d, j, kinds=KINDS, k=10, least=1):
    """Links of any of ``kinds`` (each to its ``k`` nearest), with the number of graphs that have it as
    the weight, at least ``least``."""
    parts = []
    for q in kinds:
        r, o, _ = nb(D, d, j, q, k)
        parts.append(pl.DataFrame({"r": r, "o": o}).unique())
    x = pl.concat(parts).group_by("r", "o").agg(n=pl.len()).filter(pl.col("n") >= least)
    x = x.sort("r", "o")
    return x["r"].to_numpy(), x["o"].to_numpy(), x["n"].to_numpy().astype(float)


def links(D, d, j, kind, k=10, least=1, drop=None):
    """``kind``: a graph, or a tuple of graphs (their union, in at least ``least`` of them); ``drop``:
    leave out the pairs that the graph ``drop`` has too (among its 50 nearest)."""
    r, o, w = union(D, d, j, kind, k, least) if isinstance(kind, tuple) else nb(D, d, j, kind, k)
    if drop:
        a, b, _ = nb(D, d, j, drop, 50)
        ok = ~np.isin(r * D.N + o, a * D.N + b)
        r, o, w = r[ok], o[ok], w[ok]
    return r, o, w


def own(D, d, j, t0, t1):
    """Residual move against SPY of rows (d, j) up to ``t1``. -5: the gap to expect at 09:25; a name
    without a pre-market price has none yet (0)."""
    d, j = np.asarray(d), np.asarray(j)
    if np.size(t1) and np.max(t1) < 0:
        return np.nan_to_num(E.gap_seen(D, "SPY")[0][d, j])
    return E.move(D, d, j, t0, t1, to="SPY", unit="day")[0]


def busy(D, d, j, t, back=1, kinds=("release",)):
    """Rows whose name has one of these events since the last close (up to ``t``) or in the ``back``
    sessions before."""
    return E.own_news(D, d, j, t, kinds) | E.lately(E.mask(D, D.events(*kinds)), back)[d, j]


def implied(D, s, kind="tnic3", k=10, least=1, drop=None, w=60, pick=None, swap=None):
    """Pairs of the sources ``s`` (a frame with d, j, t0, t1, r: the source's residual move from t0 to
    t1) and their linked names: source row, d, name, t0, t1, beta x move. Pairs that have moved against
    each other over the last ``w`` sessions are left out. ``pick(D, rows, r, o, w)``: a filter. ``swap``: every
    linked name is replaced by another of its sector (``random``, or ``size``: the next in size that is not
    linked to the source), the control."""
    d, j, t0, t1, m = E.cols(s, "d", "j", "t0", "t1", "r")
    r, o, x = links(D, d, j, kind, k, least, drop)
    if pick is not None and r.size:
        q = pick(D, s, r, o, x)
        r, o, x = r[q], o[q], x[q]
    if swap and r.size:
        from . import _night4

        o = _night4.redraw(D, pl.DataFrame({"d": d[r], "src": j[r], "j": o}), swap == "size")
        r, o, x = r[o >= 0], o[o >= 0], x[o >= 0]
    if not r.size:
        return None
    b = D.pair_beta(d[r], o, j[r], w)
    y = b * m[r]
    ok = np.isfinite(y) & (b > 0) & (o != j[r])
    r, o, x, y = r[ok], o[ok], x[ok], y[ok]
    return pl.DataFrame(
        {"row": r, "d": d[r], "src": j[r], "j": o, "t0": t0[r], "t1": t1[r], "y": y, "w": x}
    )


def carry(D, s, share=1 / 3, moved=False, floor=0.25, top=2000, lo=0, fresh=1, only=0, extra=None, least_src=1,
          agree=0.0, enter=None, seen=False, **kw):  # fmt: skip
    """The linked names of the events ``s``, bought or sold with the average of beta x the sources'
    moves (at least ``floor`` of the name's daily volatility). ``share``: the name itself has made less than
    this part of it (None: whatever it did; ``moved``: more, the control). Names with results in this or
    the last ``fresh`` sessions are left out. ``extra(D, d, j, t)``: another condition; ``enter``: the
    minute of decision where it is later than ``t1``; ``seen``: only names with a pre-market price."""
    p = implied(D, s, **kw) if s.height else None
    if p is None or not p.height:
        return D.frame([], [], 0, [], want=[])
    p = p.with_columns(u=pl.col("y").sign())
    g = p.group_by("d", "j", "t1").agg(
        pl.col("t0").min(), pl.col("y").mean(), n=pl.len(), a=pl.col("u").mean().abs()).sort("d", "t1", "j")  # fmt: skip
    g = g.filter((pl.col("n") >= least_src) & (pl.col("a") >= agree))
    d, j, t0, t1, y = E.cols(g, "d", "j", "t0", "t1", "y")
    if not d.size:
        return D.frame([], [], 0, [], want=[])
    ok = E.member(D, d, j, top, lo) & ~busy(D, d, j, t1, fresh)
    with np.errstate(invalid="ignore"):
        ok &= np.abs(y) >= floor * D.pre["sigma"][d, j]
        if share is not None or moved:
            v = own(D, d, j, t0, t1) * np.sign(y)
            c = (1 / 3 if share is None else share) * np.abs(y)
            ok &= (v >= c) if moved else (v < c)
    if seen:
        ok &= np.isfinite(E.premarket(D)[d, j])
    if only:
        ok &= np.sign(y) == only
    if extra is not None:
        ok &= extra(D, d, j, t1)
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    x = D.frame(d[ok], j[ok], t1[ok] if enter is None else enter, np.sign(y[ok]), want=1e4 * y[ok], beta=b[ok],
                n_src=g["n"].to_numpy()[ok])  # fmt: skip
    return x.unique(["session", "security_id"], keep="first", maintain_order=True)


def night(D, e, z=2.0, unit="on", top=2000):
    """Sources from events ``e`` known by 09:25 (first per name): those whose pre-market residual move is
    at least ``z`` normal nights (``unit`` ``on``) or daily volatilities (``day``)."""
    x = E.once(e.filter(pl.col("t") <= -5))
    d, j = E.cols(x, "d", "j")
    r = E.gap_seen(D, "SPY")[0][d, j]
    u = D.pre["sig_on" if unit == "on" else "sigma"][d, j]
    with np.errstate(invalid="ignore"):
        ok = (np.abs(r / u) >= z) & E.member(D, d, j, top)
    return x.with_columns(t0=pl.lit(-1), t1=pl.lit(-5), r=pl.Series(r), z=pl.Series(r / u)).filter(
        pl.Series(ok)
    )


def inday(D, e, z=2.0, wait=5, late=True, hi=330, top=2000):
    """Sources from the session's events: a move beyond ``z`` normal ones in the first minutes. ``late``:
    decided at 15:40 with the move from before the event until then, which must still have the same sign."""
    x = E.once(E.session(e, wait, hi=hi))
    d, j, t0, t1 = E.cols(x, "d", "j", "t0", "t1")
    r, zz, _ = E.move(D, d, j, t0, t1, to="SPY")
    with np.errstate(invalid="ignore"):
        ok = (np.abs(zz) >= z) & E.member(D, d, j, top)
    if late:
        q = own(D, d, j, t0, np.full(d.size, T)) if d.size else r
        ok &= q * r > 0
        r, t1 = q, np.full(d.size, T)
    return x.with_columns(t1=pl.Series(t1, dtype=pl.Int64), r=pl.Series(r), z=pl.Series(zz)).filter(
        pl.Series(ok)
    )


def P(fn, **kw):
    return sector(partial(fn, **kw))


@lru_cache(maxsize=2)
def _desks(year):
    """Per month of ``year``: (brokers, names) which broker wrote on which name in the 24 months before."""
    ids = np.asarray(MP.load_year(year, ()).ids).astype(str)
    pos = pl.DataFrame({"security_id": ids, "c": np.arange(ids.size)})
    a = pl.scan_parquet(r4_links.ITEMS).filter(
        (pl.col("broker") != "") & pl.col("ny").dt.year().is_between(year - 2, year)
    )
    a = (
        a.select("security_id", "broker", day=pl.col("ny").dt.date())
        .collect()
        .join(pos, on="security_id")
    )
    out = []
    for m in range(1, 13):
        lo, hi = date(year - 2, m, 1), date(year, m, 1)
        x = a.filter(pl.col("day").is_between(lo, hi, closed="left"))
        b = x["broker"].unique().sort()
        M = np.zeros((len(b), ids.size), np.float32)
        M[b.search_sorted(x["broker"]), x["c"]] = 1
        out.append(M)
    return out


def desks(D, day):
    """(brokers, names) coverage known on session ``day`` (an index): the 24 months before its month."""
    return _desks(D.year)[D.dates[day].astype("datetime64[M]").astype(object).month - 1]


# SIC (first, last) -> BEA summary industry
BEA = [
    (100, 799, "111CA"), (800, 999, "113FF"), (1000, 1099, "212"), (1200, 1299, "212"), (1300, 1379, "211"),
    (1380, 1389, "213"), (1390, 1399, "211"), (1400, 1499, "212"), (1500, 1799, "23"), (2000, 2199, "311FT"),
    (2200, 2299, "313TT"), (2300, 2399, "315AL"), (2400, 2499, "321"), (2500, 2599, "337"), (2600, 2699, "322"),
    (2700, 2749, "511"), (2750, 2799, "323"), (2800, 2899, "325"), (2900, 2999, "324"), (3000, 3099, "326"),
    (3100, 3199, "315AL"), (3200, 3299, "327"), (3300, 3399, "331"), (3400, 3499, "332"), (3500, 3569, "333"),
    (3570, 3579, "334"), (3580, 3599, "333"), (3600, 3649, "335"), (3650, 3679, "334"), (3680, 3689, "334"),
    (3690, 3699, "335"), (3700, 3719, "3361MV"), (3720, 3799, "3364OT"), (3800, 3839, "334"), (3840, 3899, "339"),
    (3900, 3999, "339"), (4000, 4099, "482"), (4100, 4199, "485"), (4200, 4219, "484"), (4220, 4229, "493"),
    (4400, 4499, "483"), (4500, 4599, "481"), (4600, 4699, "486"), (4700, 4799, "487OS"), (4800, 4899, "513"),
    (4900, 4949, "22"), (4950, 4959, "562"), (4960, 4999, "22"), (5000, 5199, "42"), (5200, 5299, "4A0"),
    (5300, 5399, "452"), (5400, 5499, "445"), (5500, 5599, "441"), (5600, 5799, "4A0"), (5800, 5899, "722"),
    (5900, 5999, "4A0"), (6000, 6199, "521CI"), (6200, 6299, "523"), (6300, 6499, "524"), (6500, 6599, "ORE"),
    (6700, 6799, "523"), (7000, 7099, "721"), (7200, 7299, "81"), (7300, 7349, "561"), (7350, 7359, "532RL"),
    (7360, 7369, "561"), (7370, 7371, "5415"), (7372, 7372, "511"), (7373, 7373, "5415"), (7374, 7375, "514"),
    (7376, 7379, "5415"), (7380, 7399, "561"), (7500, 7699, "81"), (7800, 7899, "512"), (7900, 7999, "713"),
    (8000, 8059, "623"), (8060, 8069, "622"), (8070, 8099, "621"), (8100, 8199, "5411"), (8200, 8299, "61"),
    (8300, 8399, "624"), (8700, 8799, "5412OP"),
]  # fmt: skip
CODES = sorted({c for *_, c in BEA})


def industry(D):
    """(D, N) index in ``CODES`` of the name's BEA summary industry, -1 where none."""
    s = np.nan_to_num(D.pre["sic"], nan=0).astype(int)
    out = np.full(s.shape, -1)
    for a, z, c in BEA:
        out[(s >= a) & (s <= z)] = CODES.index(c)
    return out


@lru_cache(maxsize=2)
def _io(year):
    x = pl.read_parquet(config.DATA_DIR / "clean" / "alt" / "bea" / "io_links.parquet").filter(
        (pl.col("level") == "summary") & (pl.col("known_est") <= date(year, 1, 1)))  # fmt: skip
    x = x.filter(
        (pl.col("year") == pl.col("year").max())
        & pl.col("supplier").is_in(CODES)
        & pl.col("customer").is_in(CODES)
    )
    W = np.zeros((len(CODES), len(CODES)))
    i = {c: n for n, c in enumerate(CODES)}
    for a, b, v in x.select("supplier", "customer", "customer_share").iter_rows():
        W[i[a], i[b]] = v or 0
    return W


def io_shares(D):
    """[supplier, customer] the share of an industry's output sold to another, from the last BEA table
    published before the year."""
    return _io(D.year)
