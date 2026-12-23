"""F454 (round 6, second batch of "results"; LW-01, EA-02, WC-02): nights and offers around the company's own word.

**LW-01, the company's last word came today.** Story: what a company says (results, a call) is read, checked against the model and
argued about until the evening; committees and private holders act the next morning. So the day's move goes on over the night, if the word is
of today. Yesterday evening's word has had its night. Somebody else's word (a rating, a story) is news for one desk, and a move
nobody explains is a price that comes back. F436 found the trade as a cut (13.2 at 4.1; -5.9 for results of the evening before without a call): the
groups below were written down before any of them was priced, but the first and the evening group are mostly F436's trades.
Rule: members, sector-relative move from the last close to 15:40 over one daily deviation; joined in the closing auction, out in the next opening
auction, sector ETF. Groups at 15:40, each name in the first that fits ("today" starts at 23:30 of the evening before):
 1. ``results``: results first known today, or a results call that started today;
 2. ``evening``: results of the evening before, no call today;
 3. ``company``: another word of the company today: an 8-K, a story on outlook or offering, buyback, dividend, contract, departure,
    prospectus. Conferences and investor days have no kind of their own; they are the 8-Ks with item 7.01 (column ``k_fd``);
 4. ``stale``: such a word the evening before only;
 5. ``others``: a rating, a story of another kind, a 13D, or (column ``k_list``) only a mention in an article on many names;
 6. ``nobody``: no article, filing or rating since the last close.
Nearest: NE59 (day's residual over 1.5 with an event of its own: 3.6 at 3.4), EV61 (results days, gap confirmed: 5.1 at 4.0).
Forecast: results 12, company 6, others 2, nobody -1, evening -5, at 4. Kills it: results under cost or less than 5 over others;
the wider claim (the *company's* word) dies if ``company`` isn't above ``others``.

**EA-02, his money back.** A gap up after results carries the price into the zone where last quarter's losing holders bought; they sell to get even.
Rule: results before 09:25, sector-relative gap up over 1.5 normal nights; of the last 120 sessions' share volume, at closing prices restated by
total returns, at least 30% between 1% below and 4% above the opening price, and the average price paid above the last close. From
09:45 to 11:30 an offer at the opening price plus 0.3 of the normal move of those minutes; closing auction. Controls: the same zone with holders in
profit; gaps up without a zone. The critics expect the reverse (PF59 joins such gaps and earns), hence one row that buys every gap at 09:46, with
the zone as a column. Forecast 5 at 3.5. Kills it: under cost, or zone at a loss not above both controls.

**WC-02, the undiagnosed through the night.** A fall without a reason frightens private holders, who go on selling; short from the closing
auction. Rule: at 15:40 a sector-relative fall of 3 units since the open, less than 10% from the last close, no story, filing,
results or rating of its own, not under Rule 201, trusted retail marks, net private selling since the open over twice the 20-session median of its size.
Out at the next close (thesis), next open. Controls: no cause without such selling; own cause with it. Forecast 9 at 5.
Kills it: under cost, or no cause less own cause under 5 (truth critic). PF39's sign was seen on 2012-2021: only the difference is clean.

Seen in 2012-2017 (17 variants priced, no repair), gross and cost in bp. LW-01 to the next open: results or a call today 12.0 at 3.7
(t 15.4, 18,200 trades, 6 of 6 years, 11.3 without the six best days, ranks 1-1000 9.3); other company word 4.7 at 4.3; somebody else's 2.9 at
3.7; nobody 0.5; evening -4.3; other word of the evening before -1.9. Less others 9.1 (t 7.7), less evening 16.3 (t 13.2). The wider claim isn't
shown: other company word less others 1.8 (t 1.3), and it barely pays its cost. So it is results and calls, of today. The hour of the last word
makes no clear difference; bigger moves pay more (7.0 under 1.5 deviations, 16.6 over 5). Holding on to 10:00 (17.6 at 11.3) or the next close
(12.6 at 3.7) adds nothing after cost. 69% of the trades are NE59's too; the other 31% earn 8.3 (t 5.7).
EA-02 is dead: -10.6 at 9.6, controls -4.9 and -16.0. WC-02 is dead: 7.2 at 5.0 to the next open (10.5 to the close), -0.8 without the six
best days; the falls *with* a cause earn more (12.9), against the thesis.

Bar for 2018-2021, set after 2012-2017 had been seen. "Results or a call today" carries the decision: at least 7 gross, at least 5 more than
somebody else's word, ranks 1-1000 over their cost, and results of the evening before without a call not above zero."""

import warnings

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, sector
from . import _calls6 as K
from . import _events as E
from . import _levels as L
from . import _more as M

T, EVE = 370, -600  # 15:40, 23:30 of the evening before
GROUPS = ("results", "evening", "company", "stale", "others", "nobody")
NEVER = -99_999


def _latest(D, e, lo, hi):
    """(D, N) the last minute of the events ``e`` in [lo, hi], ``NEVER`` if none."""
    e = e.filter(pl.col("t").is_between(lo, hi))
    out = np.full((D.D, D.N), NEVER)
    np.maximum.at(out, (e["d"].to_numpy(), e["j"].to_numpy()), e["t"].to_numpy())
    return out


def words(D):
    """(D, N) the group of each name at 15:40 (index in ``GROUPS``), the minute of the company's last word, whether an
    8-K with item 7.01 is among today's, and whether "others" is a mention only."""
    if "_f454" in D.__dict__:
        return D.__dict__["_f454"]
    seen = K.first_seen(D, *np.indices((D.D, D.N)))
    q = pl.col("t") < pl.col("x")
    c = M.ev(
        D,
        "+call",
        q=q
        & pl.col("flag")
        & ~pl.col("tag").str.starts_with("/")
        & ~pl.col("tag").str.ends_with("guess"),
    )
    call = _latest(D, c.with_columns(t=pl.col("x").ceil().cast(pl.Int32)), EVE, 360)
    # a call counts from its start; its hour was printed before (t < x)
    ours = (
        ((pl.col("kind") == "story") & pl.col("tag").is_in(["guidance", "offerings"]))
        | pl.col("kind").is_in(["8-K", "offering", "+buyback", "+div", "+contract", "+mgmt"])
    )  # fmt: skip
    e = M.ev(D, "story", "8-K", "offering", "+buyback", "+div", "+contract", "+mgmt", q=ours)
    today, late = _latest(D, e, EVE, T), _latest(D, e, -9_999, EVE - 1)
    fd = _latest(D, e.filter(pl.col("tag").str.contains("7.01", literal=True)), EVE, T) > NEVER
    other = _latest(D, D.events("story", "rating", "13D"), -9_999, T) > NEVER
    d, j = np.nonzero(D.pre["member"])
    n = np.zeros((D.D, D.N), bool)
    n[d, j] = D.news_count(d, j, None, T) > 0
    fresh = (seen >= EVE) & (seen <= T)
    g = np.select(
        [fresh | (call > NEVER), seen < EVE, today > NEVER, late > NEVER, other | n], range(5), 5
    )
    last = np.where(
        g == 0, np.maximum(np.where(fresh, seen, NEVER), call), np.where(g == 2, today, NEVER)
    )
    D.__dict__["_f454"] = g, last, fd, n & ~other
    return D.__dict__["_f454"]


def night(D, group="results", z=1.0):
    r = D.resid(D.ret(None, T))
    with np.errstate(invalid="ignore", divide="ignore"):
        u = r / D.pre["sigma"]
        g, last, fd, only = words(D)
        ok = D.top(2000) & (np.abs(u) >= z) & (g == GROUPS.index(group)) & ~D.early[:, None]
    d, j = np.nonzero(ok)
    seen = K.first_seen(D, d, j)
    return D.frame(d, j, T, np.sign(u[d, j]), k_z=np.abs(u[d, j]), k_last=last[d, j], k_fd=fd[d, j],
                   k_list=only[d, j], k_eve=seen < EVE)  # fmt: skip


# ---------------------------------------------------------------------------- EA-02


def _paid(D, d, j, price, w=120):
    """Of the last ``w`` sessions' share volume at closing prices, restated by total returns: the share between
    1% below and 4% above ``price``, the share below it, and the average price."""
    ret, dv = L.hist(D, "ret", w), L.hist(D, "dv", w)
    row = d[:, None] + np.arange(w)  # rows d .. d + w - 1: the sessions before d
    r, v = ret[row, j[:, None]], dv[row, j[:, None]]
    f = np.cumprod(np.where(np.isfinite(r), 1 + r, 1.0)[:, ::-1], axis=1)[:, ::-1]
    f = np.concatenate(
        [f[:, 1:], np.ones((d.size, 1))], axis=1
    )  # growth from that close to the last one
    p = D.pre["pc"][d, j][:, None] / f
    n = np.where(np.isfinite(v) & np.isfinite(r), v, 0.0) / p
    with np.errstate(invalid="ignore", divide="ignore"):
        s = n.sum(axis=1)
        q = p / price[:, None]
        ok = np.isfinite(r).sum(axis=1) >= w // 2
        zone = np.where((q >= 0.99) & (q <= 1.04), n, 0).sum(axis=1) / s
        below = np.where(q < 1, n, 0).sum(axis=1) / s
        return np.where(ok, zone, np.nan), np.where(ok, below, np.nan), (n * p).sum(axis=1) / s


def even(D, who="loss", gap=1.5, join=False):
    """``who``: ``loss`` / ``profit`` holders in the zone, ``none`` (no zone); ``join``: buys every gap up at 09:45."""
    d, j = E.cols(E.releases(D), "d", "j")
    d, j = d.astype(np.int64), j.astype(np.int64)
    op = D.opening("open", 15)[d, j]
    with np.errstate(invalid="ignore", divide="ignore"):
        g = (D.resid(D.opening("r_on", 15)) / D.pre["sig_on"])[d, j]
        k = E.member(D, d, j) & (g >= gap) & np.isfinite(op)
    d, j, op, g = d[k], j[k], op[k], g[k]
    if not d.size:
        return D.frame([], [], 0, [], limit=[], expire=[])
    zone, below, paid = _paid(D, d, j, op)
    pc = D.pre["pc"][d, j]
    ten = M.runup(D, d, j, 10)
    more = {"k_zone": zone, "k_below": below, "k_loss": paid / pc - 1, "k_gap": g, "k_ten": ten}
    if join:
        k = np.isfinite(zone)
        return D.frame(d[k], j[k], 15, np.ones(k.sum()), **{a: x[k] for a, x in more.items()})
    unit = D.vol(15, 120, resid=True)[d, j]
    with np.errstate(invalid="ignore"):
        k = {
            "loss": (zone >= 0.3) & (paid > pc),
            "profit": (zone >= 0.3) & (paid <= pc),
            "none": zone < 0.3,
        }[who]
    k &= np.isfinite(unit)
    return D.frame(d[k], j[k], 15, -np.ones(k.sum()), limit=(op * (1 + 0.3 * unit))[k],
                   expire=np.full(k.sum(), 120), **{a: x[k] for a, x in more.items()})  # fmt: skip


# ---------------------------------------------------------------------------- WC-02


def _private(D, w=20):
    """(D, N) net private selling from the open to 15:40 over the median size of the last ``w`` sessions' net."""
    if "_f454_net" not in D.__dict__:
        k = T // 5
        a, b = (
            np.asarray(D.flow[f][:, :k]).sum(axis=1, dtype=np.float64) for f in ("rsell", "rbuy")
        )
        pa, pb = (RD._flow_tail(D.year, f, 0, k, w) for f in ("rsell", "rbuy"))
        x = np.abs(np.concatenate([pa - pb, a - b]))
        out = np.full(a.shape, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            for d in range(D.D):
                m = np.nanmedian(x[d : d + w], axis=0)
                m = np.where(np.isfinite(x[d : d + w]).sum(axis=0) >= w // 2, m, np.nan)
                out[d] = np.where(m > 0, (a - b)[d] / m, np.nan)
        D.__dict__["_f454_net"] = out
    return D.__dict__["_f454_net"]


def undiagnosed(D, cause=False, sells=True, z=3.0, times=2.0):
    r = D.resid(D.ret(0, T))
    with np.errstate(invalid="ignore", divide="ignore"):
        u = r / D.vol(0, T, resid=True)
        net = _private(D)
        ok = (D.top(2000) & (u <= -z) & (D.ret(None, T) > -0.10) & ~D.locked(T) & D.retail_ok
              & np.isfinite(net) & ((net > times) == sells) & ~D.early[:, None])  # fmt: skip
    d, j = np.nonzero(ok)
    k = E.own_news(D, d, j, T, K.KINDS) == cause
    d, j = d[k], j[k]
    return D.frame(d, j, T, -np.ones(d.size), k_u=-u[d, j], k_net=net[d, j])


def N(group):
    return sector(partial(night, group=group))


def O(**kw):  # noqa: E743
    return sector(partial(even, **kw))


def U(**kw):
    return sector(partial(undiagnosed, **kw))


OPEN, NEXT = Spec(entry="moc", exit="open", days=1), Spec(entry="moc", exit="close", days=1)
TEN = Spec(entry="moc", exit="minute", at=30, days=1)
REST = Spec(entry="limit")
PRICED = [
    Variant("LW-01", "main: results or a call today, close to open", N("results"), OPEN),
    Variant("LW-01", "results or a call today, out at 10:00", N("results"), TEN),
    Variant("LW-01", "results or a call today, out at the next close", N("results"), NEXT),
    Variant("LW-01", "results of the evening before, no call today", N("evening"), OPEN),
    Variant("LW-01", "another word of the company today", N("company"), OPEN),
    Variant("LW-01", "another word of the company, the evening before only", N("stale"), OPEN),
    Variant("LW-01", "control: somebody else's word only", N("others"), OPEN),
    Variant("LW-01", "control: no word at all", N("nobody"), OPEN),
    Variant("EA-02", "main: offer into the zone of holders at a loss, to the close", O(who="loss"), REST),
    Variant("EA-02", "main, out at the third close", O(who="loss"), Spec(entry="limit", days=2)),
    Variant("EA-02", "control: zone of holders in profit", O(who="profit"), REST),
    Variant("EA-02", "control: gap up without a zone", O(who="none"), REST),
    Variant("EA-02", "every such gap up bought at 09:45 instead", O(join=True), Spec()),
    Variant("WC-02", "main: no cause, the public sells, short to the next close", U(), NEXT),
    Variant("WC-02", "the same, to the next open", U(), OPEN),
    Variant("WC-02", "control: no cause, the public does not sell, to the next open", U(sells=False), OPEN),
    Variant("WC-02", "control: own cause, the public sells, to the next open", U(cause=True), OPEN),
]  # fmt: skip
JUDGED = (
    "LW-01 main",
    "LW-01 results of the evening before",
    "LW-01 control: somebody else",
)
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
_L, _W = "LW-01 main: results or a call today, close to open", "WC-02 the same, to the next open"
DIFFS = [
    (_L, "LW-01 control: somebody else's word only"),
    (_L, "LW-01 results of the evening before, no call today"),
    ("LW-01 another word of the company today", "LW-01 control: somebody else's word only"),
    ("LW-01 control: somebody else's word only", "LW-01 control: no word at all"),
    ("EA-02 main: offer into the zone of holders at a loss, to the close", "EA-02 control: zone of holders in profit"),
    ("EA-02 main: offer into the zone of holders at a loss, to the close", "EA-02 control: gap up without a zone"),
    (_W, "WC-02 control: own cause, the public sells, to the next open"),
]  # fmt: skip
