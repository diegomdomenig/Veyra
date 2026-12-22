"""The rules on ``r3_events_more``: its events, and the one shape most of them have (an event, a first
reaction, a trade).

The extra events are put into ``Data.ev`` when a year is loaded (``r3_data.MORE``), so the look-ahead
test cuts and scrambles them like the others. Their kinds start with ``+``; no other rule sees
them."""

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3, r3_events_more
from veyra.research.intraday import r3_data as RD

from . import Spec, partial, sector
from . import _events as E

NOAI = "channels and title keywords instead of a language model"
FILED = "form types and item numbers instead of a language model"


def _add(D):
    if D.ev is None:
        return
    e = pl.scan_parquet(r3_events_more.OUT).filter(pl.col("session").dt.year() == D.year).collect()
    e = e.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    e = e.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    e = e.select(*[pl.col(c).cast(t) for c, t in D.ev.schema.items()], "x", "y")
    D.ev = pl.concat([D.ev, e], how="diagonal").sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)


def ev(D, *kinds, q=None):
    if "x" not in D.ev.columns:
        raise ValueError("this year was loaded before rules._more was imported")
    e = D.events(*kinds)
    return e if q is None else e.filter(q)


def items(*want, without=()):
    """8-Ks with one of the items ``want`` and none of ``without``."""
    q = pl.any_horizontal([pl.col("tag").str.contains(i, literal=True) for i in want])
    for i in without:
        q = q & ~pl.col("tag").str.contains(i, literal=True)
    return q


def look(D, e, when="any", wait=5, night=-5, last=330, to="sector"):
    """The first event of each name and session with ``at``, when to decide, and what the price did
    until then: ``r`` (residual move), ``z`` (over its normal size) and ``rv`` (volume over normal;
    NaN before the open). ``day``: ``wait`` minutes after it, on the next multiple of 5. ``night`` events
    are decided at that minute: -5 (from the last pre-market price) or a time after the open."""
    a = E.once(e.filter(pl.col("t") <= -5)).with_columns(at=pl.lit(night, pl.Int64))
    b = E.once(E.session(e, wait, hi=last)).with_columns(at=pl.col("t1").cast(pl.Int64))
    out = []
    if when != "day" and a.height:
        d, j = E.cols(a, "d", "j")
        if night < 0:
            r, z = (x[d, j] for x in E.gap_seen(D, to))
        else:
            x = D.resid(D.ret(None, night), to)
            r, z = x[d, j], (x / D.vol(None, night, resid=True))[d, j]
        out.append(a.with_columns(r=pl.Series(r), z=pl.Series(z), rv=pl.lit(np.nan)))
    if when != "night" and b.height:
        d, j, t0, t1 = E.cols(b, "d", "j", "t0", "t1")
        r, z, v = E.move(D, d, j, t0, t1, to)
        out.append(b.with_columns(r=pl.Series(r), z=pl.Series(z), rv=pl.Series(v)))
    if not out:
        return a.with_columns(r=pl.lit(0.0), z=pl.lit(0.0), rv=pl.lit(0.0)).head(0)
    x = pl.concat(out, how="diagonal_relaxed").sort("d", "at", "j")
    return x.unique(["d", "j"], keep="first", maintain_order=True)


def results(D, d, j, at, back=1):
    """Rows whose company reported in this session's window up to ``at``, or in the last ``back``
    sessions."""
    if "_results" not in D.__dict__:
        e = E.once(
            D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
        )
        t = np.full((D.D, D.N), 9999)
        t[e["d"].to_numpy(), e["j"].to_numpy()] = e["t"].to_numpy()
        D.__dict__["_results"] = t
    t = D.__dict__["_results"]
    return (t[d, j] <= at) | E.lately(t < 9999, back)[d, j]


def runup(D, d, j, w):
    """Sum of the residual returns of the ``w`` sessions before."""
    h = D.history(d, j, w)
    ok = np.isfinite(h).sum(axis=1) >= w // 2
    return np.where(ok, np.nansum(h, axis=1), np.nan)


def act(D, kind, q=None, go="event", when="any", wait=5, night=-5, last=330, z=None, r=None, calm=None,
        rv=None, clean=False, silent=False, blind=False, only=0, top=2000, lo=0, extra=None):  # fmt: skip
    """Events ``kind`` (filter ``q``) traded in the direction ``go``: the event's ``side``, a constant, or the
    first reaction (``move``, ``fade``). The reaction must be at least ``z`` normal sizes, or ``r``, in the
    event's direction (any, for ``move`` / ``fade``); ``blind``: unknown before the open counts as
    agreeing. ``calm``: below that many normal sizes either way. ``rv``: volume over normal, in the
    session. ``clean``: no results in this or the last session; ``silent``: no article on the name since
    the previous close; ``only``: one direction; ``extra(D, rows)``: another condition."""
    e = ev(D, *((kind,) if isinstance(kind, str) else kind), q=q)
    x = look(D, e, when, wait, night, last)
    if not x.height:
        return D.frame([], [], 0, [], z=[])
    d, j, at, s, zz, rr, vv = E.cols(x, "d", "j", "at", "side", "z", "r", "rv")
    if go in ("move", "fade"):
        with np.errstate(invalid="ignore"):
            s = np.nan_to_num(np.sign(zz)) * (1 if go == "move" else -1)
        want = np.sign(zz)
    else:
        s = s.astype(float) if go == "event" else np.full(d.size, float(go))
        want = s
    k = E.member(D, d, j, top, lo) & (s != 0)
    with np.errstate(invalid="ignore"):
        for least, v in ((z, zz), (r, rr)):
            if least is not None:
                k &= (want * v >= least) | (blind & np.isnan(v))
        if calm is not None:
            k &= np.abs(zz) < calm
        if rv is not None:
            k &= (vv >= rv) | (at < 5)
    if clean:
        k &= ~results(D, d, j, at)
    if silent:
        k &= D.news_count(d, j, None, at, kinds=("story",)) == 0
    if only:
        k &= s == only
    if extra is not None:
        k &= extra(D, x)
    return D.frame(d[k], j[k], at[k], s[k], z=zz[k])


def A(*a, **kw):
    """:func:`act` with sector-ETF hedges."""
    return sector(partial(act, kind=a[0], **kw))


def to(n, **kw):
    return Spec(exit="close", days=n, **kw)


MOO, DAY, NEXT = Spec(entry="moo"), Spec(), Spec(exit="close", days=1)


# --------------------------------------------------------------------------- slow tables


def asof(D, table, max_age=200):
    """(D, N) the last ``value`` of ``table`` (``security_id``, ``day``, ``value``) with ``day`` before each session,
    at most ``max_age`` days old."""
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    lo = D.dates[0] - np.timedelta64(max_age, "D")
    t = table.filter(pl.col("day").is_between(lo.astype(object), D.dates[-1].astype(object)))
    t = t.join(pos, on="security_id").sort("day", maintain_order=True)
    day = t["day"].to_numpy().astype("datetime64[D]")
    i = np.searchsorted(D.dates, day, side="right")
    k = i < D.D
    v, at = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), -(10**6))
    v[i[k], t["j"].to_numpy()[k]] = t["value"].cast(pl.Float64).fill_null(np.nan).to_numpy()[k]
    at[i[k], t["j"].to_numpy()[k]] = day[k].astype(int)
    for d in range(1, D.D):
        old = at[d] < -(10**5)
        v[d, old], at[d, old] = v[d - 1, old], at[d - 1, old]
    return np.where(D.dates.astype(int)[:, None] - at <= max_age, v, np.nan)


def fundamental(item, col="value", file="fundamentals"):
    """A filed item by security and the day it was public (sessions after it may use it)."""
    key = (item, col, file)
    if key not in _TABLES:
        sec = config.DATA_DIR / "clean" / "sec"
        x = pl.scan_parquet(sec / f"{file}.parquet").filter(
            (pl.col("item") == item) & (pl.col("avail") <= r3_events_more.HI))  # fmt: skip
        x = x.with_columns(end_day=pl.col("end").cast(pl.Int32)).select(
            "cik", "avail", "end", "end_day", "value"
        )
        c = pl.read_parquet(sec / "security_ciks.parquet").select(
            "security_id", "cik", "first", "last"
        )
        x = x.collect().join(c, on="cik").filter(pl.col("avail").is_between(
            pl.col("first") - pl.duration(days=400), pl.col("last") + pl.duration(days=100)))  # fmt: skip
        x = x.sort("avail", "end").unique(
            ["security_id", "avail"], keep="last", maintain_order=True
        )
        _TABLES[key] = x.select("security_id", day="avail", value=col)
    return _TABLES[key]


def short_interest():
    if "si" not in _TABLES:
        x = pl.scan_parquet(config.DATA_DIR / "clean" / "finra" / "short_interest.parquet").filter(
            (pl.col("known") <= r3_events_more.HI) & pl.col("security_id").is_not_null())  # fmt: skip
        # known: usable at 15:30 of that day; here only from the session after it
        _TABLES["si"] = x.select("security_id", day="known", value="short_interest").collect()
    return _TABLES["si"]


_TABLES: dict = {}


def shorted(D):
    """(D, N) short interest over shares outstanding (from 2018, NaN before)."""
    if "_si" not in D.__dict__:
        with np.errstate(invalid="ignore", divide="ignore"):
            D.__dict__["_si"] = asof(D, short_interest(), 45) * D.pre["pc"] / D.pre["mcap"]
    return D.__dict__["_si"]


# --------------------------------------------------------------------------- results, past and expected


def last_results(D, lag=1, t=370):
    """(D, N) the session number (``r3.calendar``) of the last release or item 2.02 filing among the
    sessions up to ``lag`` before this one (0: this one up to minute ``t``), -1 if none in a year."""
    key = f"_last_{lag}_{t}"
    if key in D.__dict__:
        return D.__dict__[key]
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    s0 = int(np.searchsorted(cal, D.dates[0]))
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    if "rel" not in _TABLES:
        _TABLES["rel"] = r3_events_more.release_list()
    old = (
        _TABLES["rel"]
        .filter(pl.col("session") < D.dates[0].astype(object))
        .join(pos, on="security_id")
    )
    out = np.full((D.D, D.N), -1)
    first = np.full(D.N, -1)
    np.maximum.at(
        first,
        old["j"].to_numpy(),
        np.searchsorted(cal, old["session"].to_numpy().astype("datetime64[D]")),
    )
    e = D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
    if lag == 0:
        e = e.filter(pl.col("t") <= t)
    d, j = E.cols(e, "d", "j")
    k = d + lag < D.D
    np.maximum.at(out, (d[k] + lag, j[k]), s0 + d[k])
    out[0] = np.maximum(out[0], first)
    D.__dict__[key] = np.maximum.accumulate(out, axis=0)
    return D.__dict__[key]


def number(D):
    """(D, 1) session numbers of ``r3.calendar``."""
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    return np.searchsorted(cal, D.dates)[:, None]


def due(D, k=0, by="rule", slot=None, t=370):
    """(D, N) names expected to report after the close ``k`` sessions from this one or before the next
    open: a year (364 days) after a past release (``rule``), or, for tonight's, in the morning's list of the
    day's results (``news``); without results in the last 15 sessions."""
    m = np.zeros((D.D, D.N), bool)
    if by in ("rule", "either"):
        q = pl.col("value") == k
        m |= E.mask(D, ev(D, "+due", q=q if slot is None else q & (pl.col("tag") == slot)))
    if by in ("news", "either"):
        m |= E.mask(D, ev(D, "+sched", q=pl.col("t") <= 60))
    return m & (last_results(D, 0, t) < number(D) - 15)


def peers(D, d, j, w=20, kind="tnic3", k=10, least=1):
    """What the peers of names (d, j) that reported in the last ``w`` sessions did on their first session
    after it (weighted mean of residual returns over sigma, cut at 5), and the name's own residual
    move over sigma on those sessions, summed."""
    H = RD._history(D.year)
    r, o, wt = D.linked(d, j, kind, k)
    sig, own = np.full(np.size(d), np.nan), np.full(np.size(d), np.nan)
    if not r.size:
        return sig, own
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    s = last_results(D, 1)[d[r], o]
    ok = (s >= 0) & (s > number(D)[d[r], 0] - 1 - w)
    r, o, wt, s = r[ok], o[ok], wt[ok], s[ok]
    row = np.searchsorted(H["dates"], cal[s])
    z = np.clip(H["z"][row, H["col"][o]], -5, 5)
    ok = np.isfinite(z)
    r, wt, z, row = r[ok], np.maximum(wt[ok], 1e-6), z[ok], row[ok]
    n, m = np.bincount(r, minlength=np.size(d)), np.size(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        sig = np.where(n >= least, np.bincount(r, wt * z, m) / np.bincount(r, wt, m), np.nan)
    u = np.unique(np.column_stack([r, row]), axis=0)  # each session once
    mine = np.nan_to_num(np.clip(H["z"][u[:, 1], H["col"][j[u[:, 0]]]], -5, 5))
    return sig, np.where(n >= least, np.bincount(u[:, 0], mine, m), np.nan)
