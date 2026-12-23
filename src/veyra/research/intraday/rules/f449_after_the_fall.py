"""F449 (round 6, falls, second batch): an answer during the fall, the day after it, and what kind of day pays.

All rules: ranks and prices as stated, sector ETF at beta, $25,000. Fixed before pricing; costs of market
entries are 3-5 bp higher for stocks that have just fallen.

**A. The answer on the wire (FA-14 with NW-07).** Fear has an address. When somebody who would know puts money down
(an insider's purchase of $50,000 or more, a new buyback, a 13D) or the company denies, clarifies or repeats its outlook
(fixed title words, no reader) while the stock falls, the frightened seller has lost his reason. Ranks 1-2000, over $5,
events known 09:45-15:00, first of the name and session; the residual move since the open three minutes before
it under -1 daily deviation. Bought one minute after it is known, closing auction.
Controls: (1) talk: a broker's upgrade or defence in the same kind of fall; (2) the same answers in flat stocks
(within 1 deviation); (3) up to five other names of the same minute whose fall is nearest in deviations, with no answer.
Forecast 25 at 12, 40 a year. Dead if not above (2) and (3), or under its cost.

**B. Day two under the lock (SH-09, OF-02).** SH-09: yesterday opened 8% or more down on news and closed under its
open. Today shorts may not hit the bid and the frightened owners are through by ten. Ranks 1-1000, over $5, no new -10%
yet, still under yesterday's close at 10:00: bought, closing auction. Second cell: above yesterday's close.
The lock itself: openings of -5 to -8%, closed under the open, locked against never under -9.5%. Forecast 13 at 10.
Dead under 14; the lock if not 8 above the free ones.
OF-02: names locked since yesterday that opened above -5% then (they fell in the session). At 10:30 net sweeps since the
open over signed volume above +3%: owners are not selling: bought, closing auction. Control: under 0. A fall in the
tick rule's sign is a fall in price, so it is judged within bands of the move since the open. Forecast 8 at 8. Dead if the
matched difference is under 12.

**C. The patient without a diagnosis (WC-01).** Yesterday the stock fell 2.5 deviations against its sector within the
session (opened above -1), ranks 1-2000, not locked, at most two such names in a sector; seen at 09:25 it opens within one
deviation. Without any item since the close before yesterday: the holder who can't explain it sells today: sold short in the
opening auction, covered in the closing one. With a reason, still under yesterday's close at 10:00: bought, closing
auction. Each arm gets the other's entry as control. Forecast 6 at 5 and 14 at 10. Dead under cost.

**D. Bought by an insider, three sessions (FA-12).** Falls of 4% in the session (opened above -2%), ranks 1-1000, over
$10, no item, an officer or director reported a purchase of $25,000 or more in the 20 days before: five minutes after the
touch, out at the third close from there. Controls: the last purchase 60-120 days old; none in 120 days; the drift: names
with a purchase in 20 days that are not down 2%, bought at 11:30. Forecast 40 at 14. Dead if not 15 above the drift.

**E. Which days make PF45's money?** Three sessions (20 and 14 January 2016, 6 October 2015) hold 39% of it: many fallers,
most of one industry, before noon, VIX at 19.5-26 the evening before; the index was down on one of them only. Three
conditions known at the entry: five or more fallers earlier in the session; VIX of 20 or more at the last close;
SPY down 1% or more. Control: the other falls of the base. As these days suggested the conditions, they are judged
**without those three days**. Dead if the difference is then under 10, or turns in the falls of 6 and 10%.

**Result on 2012-2017** (gross / t / cost; ex-6: without the six best days).
A: 20.4 / 0.8 / 10.0, ex-6 -16.9, 252 trades. Over flat stocks +4.6 (t 0.2), over the nearest falls +11.7 (t 0.4): not dead
by the letter, but nothing shown, and at 43 a year later years can't show it either. Not proposed.
B: failed. SH-09 -6.6; locked less never locked -4.1. OF-02 -25.0 against -4.3 for sellers; within bands of the move the
sign changes. Day two under the lock has no trade.
C: the short at the open 19.6 / 1.4 / 4.8, over its control 27.9 (t 1.7), but ex-6 1.4 and a median of 0.5: undecided.
The purchase at 10:00 failed: 10.9 at 10.3, less than without a reason (17.3).
D: failed: -33.4 over three sessions, under all three controls.
E: without the three days PF45 earns 24.6 (t 3.1, cost 13.5 and 3 more for the spreads of fallers). Differences without them, at -8 / -6 /
-10%: five or more fallers before +15.6 / +7.9 / +30.4 (t 1.2, 1.2, 1.7); VIX +7.8 / -9.1 / +62.1: failed; SPY down 1%
+14.6 / +1.0 / +43.9 (t 0.9, 0.1, 1.9): passes by the letter, weaker than the count and largely the same days. With the three
days the count gives 62.9 against 25.3 (t 1.8).

**Bar for 2018-2021, set after 2012-2017 had been seen:** the count: at least 35 gross, 10 over its control, 16 without
its six best days, and still over its control without March 2020. WC-01's short: at least 10 gross, over its control,
and above its cost without its six best days."""

import sys
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, ratio
from . import _events as E
from . import _falls6 as F
from . import _flow_more as FM
from . import _levels as L
from . import _more as M
from .f35_residual_reversion import own

TABLE = F.OUT / "after_answers.parquet"
COMPANY = (
    r"(?i)\bden(y|ies|ied)\b|refut|no truth|untrue|not true|rebut|clarif|responds? to|response to|reaffirm"
    r"|reiterates? (its )?(guidance|outlook|fy|q\d)|not in (talks|discussions)|no plans? to|unaware of"
)
BROKER = (
    r"(?i)defend|overdone|over-?react|unwarranted|unjustified|buying opportunity"
    r"|buy(ing)? (the |on )?(weakness|dip|pullback)|exaggerat|oversold"
)
KINDS = ("8-K", "release", "rating", "offering", "13D")


def build() -> None:
    """Stories on at most three names whose title holds one of the words: class and minute, no text."""
    n = pl.scan_parquet(RD.NEWS).filter(
        pl.col("session").is_between(pl.date(2012, 1, 1), F.LAST) & (pl.col("kind") == "story")
        & (pl.col("t") < 390) & (pl.col("n_tickers").fill_null(1) <= 3))  # fmt: skip
    a = pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
    a = a.filter(pl.col("published").dt.year().is_between(2011, 2021))
    c = pl.col("title")
    a = a.select(
        ref=pl.col("id").cast(pl.String),
        cls=pl.when(c.str.contains(BROKER)).then(pl.lit("broker"))
        .when(c.str.contains(COMPANY)).then(pl.lit("company")),
    ).drop_nulls()  # fmt: skip
    n.join(a, on="ref").select("security_id", "session", "t", "cls").collect(
        engine="streaming").sort("session", "security_id", "t").write_parquet(TABLE)  # fmt: skip


def _add(D) -> None:
    if not D.news_keys or not TABLE.exists():
        return
    x = pl.scan_parquet(TABLE).filter(pl.col("session").dt.year() == D.year).collect()
    x = x.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    x = x.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    for c in ("company", "broker"):
        y = x.filter(pl.col("cls") == c)
        cell = y["d"].to_numpy().astype(np.int64) * D.N + y["j"].to_numpy()
        D.news_keys[f"9{c}"] = np.sort(cell * RD.T_MUL + RD.T_OFF + y["t"].to_numpy())


RD.MORE.append(_add)


# --------------------------------------------------------------------------- A: the answer


def _said(D, c):
    q = D.news_keys[f"9{c}"]
    cell = q // RD.T_MUL
    return pl.DataFrame({"d": cell // D.N, "j": cell % D.N, "t": q % RD.T_MUL - RD.T_OFF, "why": [c] * q.size},
                        schema_overrides={"why": pl.String})  # fmt: skip


def _money(D):
    k = pl.col("kind")
    e = M.ev(D, "insider", "13D", "+buyback").filter(
        ((k == "insider") & (pl.col("value") >= 5e4)) | (k == "13D")
        | ((k == "+buyback") & (pl.col("tag") == "new")))  # fmt: skip
    return e.select(pl.col("d", "j", "t").cast(pl.Int64), why=k)


def _last(x, m):
    """Last finite value of each row of ``x`` (n, 390) before minute ``m`` (n,)."""
    ok = np.isfinite(x) & (np.arange(390) < m[:, None])
    i = np.where(ok.any(axis=1), 389 - ok[:, ::-1].argmax(axis=1), -1)
    return np.where(i >= 0, x[np.arange(len(x)), np.maximum(i, 0)], np.nan)


def _z(D, d, j, m):
    """Move since the open less beta x SPY's, in daily deviations, by minute ``m``."""

    def r(c):
        p = _last(np.asarray(D.m.px[d, c], np.float64), m)
        o = np.where(D.at_open["open_t"][d, c] <= m, D.at_open["open"][d, c], np.nan)
        return ratio(p, o) - 1

    spy = np.full(d.size, D.etf["SPY"])
    return ratio(r(j) - np.nan_to_num(D.pre["beta"][d, j], nan=1.0) * r(spy), D.pre["sigma"][d, j])


def answer(D, who=("money", "company"), fell=True, twin=False):
    parts = [_money(D)] if "money" in who else []
    parts += [_said(D, c) for c in ("company", "broker") if c in who]
    if "broker" in who:
        up = D.events("rating").filter(pl.col("side") > 0)
        parts.append(up.select(pl.col("d", "j", "t").cast(pl.Int64), why=pl.lit("upgrade")))
    e = pl.concat(parts, how="vertical_relaxed").filter(pl.col("t").is_between(15, 330))
    e = e.sort("d", "t", "j", "why").unique(["d", "j"], keep="first", maintain_order=True)
    d, j, t = E.cols(e, "d", "j", "t")
    q = D.top(2000)[d, j] & (D.pre["ref"][d, j] > 5) & ~D.early[d]
    e, d, j, t = e.filter(pl.Series(q)), d[q], j[q], t[q]
    z = _z(D, d, j, t - 3)
    with np.errstate(invalid="ignore"):
        q = (z < -1) if fell else (np.abs(z) <= 1)
    e, d, j, t, z = e.filter(pl.Series(q)), d[q], j[q], t[q], z[q]
    if not twin:
        return D.frame(d, j, t + 1, np.ones(d.size), z=z, why=e["why"])
    # the names of the same minute whose fall is nearest, without an answer of any kind by then
    ok = D.top(2000) & (D.pre["ref"] > 5)
    out = []
    for a, b, m, v in zip(d, j, t, z, strict=True):
        o = np.flatnonzero(ok[a])
        o = o[o != b]
        x = _z(D, np.full(o.size, a), o, np.full(o.size, m - 3))
        with np.errstate(invalid="ignore"):
            near = np.flatnonzero((x < -1) & (np.abs(x - v) < 0.5))
        near = near[np.argsort(np.abs(x[near] - v), kind="stable")]
        c = o[near]
        c = c[D.news_count(np.full(c.size, a), c, None, m, kinds=("9company", "9broker")) == 0][:5]
        out.append(D.frame(np.full(c.size, a), c, m + 1, np.ones(c.size)))
    x = pl.concat(out) if out else D.frame(d, j, t, np.ones(0))
    return x.unique(["session", "security_id", "t"], keep="first", maintain_order=True)


# --------------------------------------------------------------------------- B, C: the next day


def _news_since(D, d, j, t, strict=True):
    """An item (``strict``: any; else one with a reason) from the close before yesterday to minute ``t`` of today.
    Row 0 of the year has no yesterday here and is left out by the callers."""
    kinds = ("story", "8-K") if strict else ("6hard",)
    n = D.news_count(d - 1, j, None, 390, kinds) + D.news_count(d, j, None, t, kinds) > 0
    if not strict:
        n |= E.own_news(D, d - 1, j, np.full(d.size, 390), KINDS)
        n |= E.own_news(D, d, j, np.full(d.size, t), KINDS)
    return n


def _yesterday(D):
    o, ref, low, last = (L.hist(D, k, 1)[:-1] for k in ("open", "ref", "low", "last"))
    return ratio(o, ref) - 1, ratio(low, ref) - 1, ratio(last, o) - 1


def _live(D, top, price):
    ok = D.top(top) & (D.pre["ref"] > price) & ~D.early[:, None]
    ok[0] = False
    return ok


def gapped(D, lo=-1.0, hi=-0.08, below=True, lock=None):
    """SH-09, at 10:00. ``below`` / not: under yesterday's close; ``lock``: locked, or never under -9.5% yesterday."""
    gap, low, day = _yesterday(D)
    p = ratio(D.price(30), D.pre["ref"]) - 1
    fresh = np.fmin.reduce(np.asarray(D.b.low[:, :6], np.float64), axis=1) <= 0.9 * D.pre["ref"]
    with np.errstate(invalid="ignore"):
        ok = _live(D, 1000, 5) & (gap > lo) & (gap <= hi) & (day < 0) & ~fresh & np.isfinite(p)
        if below is not None:
            ok &= (p < 0) == below
        if lock is not None:
            ok &= D.pre["ssr_prev"].astype(bool) if lock else (low > -0.095)
    d, j = np.nonzero(ok)
    q = D.news_count(d - 1, j, None, 1) > 0  # known before yesterday's open
    d, j = d[q], j[q]
    return D.frame(d, j, 30, np.ones(d.size), gap_y=gap[d, j], low_y=low[d, j], now=p[d, j])


def owners(D, least=0.03, most=9.0):
    """OF-02, at 10:30: net sweeps since the open over signed volume between ``least`` and ``most``."""
    gap, _, _ = _yesterday(D)
    b, s, u, v = (FM.window(D, k, 0, 60) for k in ("iso_b", "iso_s", "buy", "sell"))
    f = ratio(b - s, u + v)
    r = ratio(D.price(60), D.opening("open", 60)) - 1
    with np.errstate(invalid="ignore"):
        ok = (
            _live(D, 1000, 5)
            & D.pre["ssr_prev"].astype(bool)
            & (gap > -0.05)
            & (f > least)
            & (f <= most)
        )
    d, j = np.nonzero(ok & np.isfinite(r))
    return D.frame(d, j, 60, np.ones(d.size), sweep=f[d, j], r60=r[d, j])


def patient(D, cause=False, at_ten=False):
    """WC-01: sold in the opening auction, or (``at_ten``) bought at 10:00 if still under yesterday's close."""
    o, last, ref, sig, bs = (
        L.hist(D, k, 1)[:-1] for k in ("open", "last", "ref", "sigma", "beta_sec")
    )
    day, night = ratio(last, o) - 1, ratio(o, ref) - 1
    s = D.sector
    fund = np.take_along_axis(day, np.maximum(s, 0), axis=1)
    z = ratio(day - np.nan_to_num(bs, nan=1.0) * fund, sig)
    seen = ratio(E.gap_seen(D)[0], D.pre["sigma"])
    with np.errstate(invalid="ignore"):
        ok = (
            _live(D, 2000, 5)
            & (s >= 0)
            & (z < -2.5)
            & (night > -sig)
            & ~D.pre["ssr_prev"].astype(bool)
        )
        n = np.zeros((D.D, D.N), np.int64)
        for e in np.unique(s[s >= 0]):
            g = s == e
            n += np.where(g, (ok & g).sum(axis=1, keepdims=True), 0)
        ok &= (n <= 2) & (np.abs(seen) < 1)
        if at_ten:
            ok &= D.price(30) < D.pre["ref"]
    d, j = np.nonzero(ok)
    q = _news_since(D, d, j, -5, False) if cause else ~_news_since(D, d, j, -5)
    d, j = d[q], j[q]
    return D.frame(d, j, 30 if at_ten else -5, np.full(d.size, 1 if at_ten else -1), z=z[d, j])


# --------------------------------------------------------------------------- D: the insider


@lru_cache(maxsize=2)
def _older(year: int) -> pl.DataFrame:
    """Purchases of the half year before, which ``D.ev`` doesn't hold."""
    return pl.scan_parquet(RD.EVENTS).filter(
        (pl.col("kind") == "insider") & (pl.col("session") >= pl.date(year - 1, 7, 1))
        & (pl.col("session") < pl.date(year, 1, 1))).select("security_id", "session", "value").collect()  # fmt: skip


def _age(D):
    """(D, N) calendar days since the last reported purchase of $25,000 or more, counting only those of
    **earlier** sessions (999: none in half a year)."""
    at = {s: i for i, s in enumerate(D.ids)}
    e = D.events("insider").filter(pl.col("value") >= 25_000)
    day = np.zeros((D.D + 1, D.N), "datetime64[D]")  # 1970: none
    o = _older(D.year).filter(pl.col("value") >= 25_000).sort("session")
    for i, s in o.select("security_id", "session").iter_rows():
        if i in at:
            day[0, at[i]] = s
    d, j = E.cols(e, "d", "j")
    day[d + 1, j] = D.dates[d]
    day = np.maximum.accumulate(day, axis=0)[:-1]
    return np.minimum((D.dates[:, None] - day).astype(np.int64), 999)


def insider(D, lo=0, hi=20):
    d, j, _, t = F._touch(D, 0.96, 0.98, 15, 330, 5, 10.0, None)
    age = _age(D)[d, j]
    q = (D.pre["rank"][d, j] < 1000) & (age > lo) & (age <= hi)
    d, j, t, age = d[q], j[q], t[q], age[q]
    q = D.news_count(d, j, None, t) == 0
    return D.frame(d[q], j[q], t[q], np.ones(q.sum()), age=age[q])


def drift(D):
    r = D.ret(None, 120)
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (D.pre["ref"] > 10) & ~D.early[:, None] & (_age(D) <= 20) & (r > -0.02)
    d, j = np.nonzero(ok)
    q = D.news_count(d, j, None, 120) == 0
    return D.frame(d[q], j[q], 120, np.ones(q.sum()))


# --------------------------------------------------------------------------- E: the day


def crowd(D, what="crowd", on=True, **kw):
    """PF45's falls on which the condition holds (or not): ``crowd``, ``vix`` or ``spy``."""
    x = F.touches(D, **kw).filter(F.LIQUID & F.QUIET)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    n = F._before(d, x["k"].to_numpy(), np.zeros(d.size, np.int64))
    x = x.with_columns(pl.Series("so_far", n), pl.Series("vix", D.vix[d]))
    q = {
        "crowd": pl.col("so_far") >= 5,
        "vix": pl.col("vix") >= 20,
        "spy": pl.col("spy_r") <= -0.01,
    }[what]
    return x.filter(q if on else ~q)


def H(fn, **kw):
    return partial(own, fn=partial(fn, **kw))


C, MOO, D3, MIN = Spec(), Spec(entry="moo"), Spec(days=3), {"minutes": True}
BOTH = ("money", "company")
PRICED = [
    Variant("FA-14", "main: an answer during the fall", H(answer, who=BOTH), C, **MIN),
    Variant("FA-14", "money only", H(answer, who=("money",)), C, **MIN),
    Variant("FA-14", "the company's word only", H(answer, who=("company",)), C, **MIN),
    Variant("FA-14", "control: a broker's word", H(answer, who=("broker",)), C, **MIN),
    Variant("FA-14", "control: an answer in a flat stock", H(answer, who=BOTH, fell=False), C, **MIN),
    Variant("FA-14", "control: the nearest falls without one", H(answer, who=BOTH, twin=True), C, **MIN),
    Variant("SH-09", "main: day two, under yesterday's close at 10:00", H(gapped), C),
    Variant("SH-09", "control: above yesterday's close", H(gapped, below=False), C),
    Variant("SH-09", "opened -5 to -8%, locked", H(gapped, lo=-0.08, hi=-0.05, below=None, lock=True), C),
    Variant("SH-09", "control: opened -5 to -8%, never locked", H(gapped, lo=-0.08, hi=-0.05, below=None, lock=False), C),
    Variant("OF-02", "main: locked, first-hour sweeps over 3%", H(owners), C),
    Variant("OF-02", "control: locked, first-hour sweeps under 0", H(owners, least=-9.0, most=0.0), C),
    Variant("WC-01", "main: no reason yesterday, sold at the open", H(patient), MOO, **MIN),
    Variant("WC-01", "control: a reason, sold at the open", H(patient, cause=True), MOO, **MIN),
    Variant("WC-01", "main: a reason yesterday, bought at 10:00", H(patient, cause=True, at_ten=True), C, **MIN),
    Variant("WC-01", "control: no reason, bought at 10:00", H(patient, at_ten=True), C, **MIN),
    Variant("FA-12", "main: insider bought in 20 days, 3 sessions", H(insider), D3, **MIN),
    Variant("FA-12", "control: bought 60-120 days ago, 3 sessions", H(insider, lo=60, hi=120), D3, **MIN),
    Variant("FA-12", "control: none in 120 days, 3 sessions", H(insider, lo=120, hi=999), D3, **MIN),
    Variant("FA-12", "control: drift without a fall, 3 sessions", H(drift), D3, **MIN),
    Variant("PF45", "day: five or more fallers before", H(crowd, what="crowd"), C, **MIN),
    Variant("PF45", "control: under five", H(crowd, what="crowd", on=False), C, **MIN),
    Variant("PF45", "day: VIX 20 or more", H(crowd, what="vix"), C, **MIN),
    Variant("PF45", "control: VIX under 20", H(crowd, what="vix", on=False), C, **MIN),
    Variant("PF45", "day: SPY down 1% or more", H(crowd, what="spy"), C, **MIN),
    Variant("PF45", "control: SPY not down 1%", H(crowd, what="spy", on=False), C, **MIN),
]  # fmt: skip
# only these go on to 2018-2021: the rest failed or can't be decided
JUDGED = (
    "WC-01 main: no reason",
    "WC-01 control: a reason",
    "PF45 day: five",
    "PF45 control: under five",
)
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS = (
    ("FA-14 main: an answer during the fall", "FA-14 control: an answer in a flat stock"),
    ("FA-14 main: an answer during the fall", "FA-14 control: the nearest falls without one"),
    ("SH-09 main: day two, under yesterday's close at 10:00", "SH-09 control: above yesterday's close"),
    ("SH-09 opened -5 to -8%, locked", "SH-09 control: opened -5 to -8%, never locked"),
    ("OF-02 main: locked, first-hour sweeps over 3%", "OF-02 control: locked, first-hour sweeps under 0"),
    ("WC-01 main: no reason yesterday, sold at the open", "WC-01 control: a reason, sold at the open"),
    ("WC-01 main: a reason yesterday, bought at 10:00", "WC-01 control: no reason, bought at 10:00"),
    ("FA-12 main: insider bought in 20 days, 3 sessions", "FA-12 control: bought 60-120 days ago, 3 sessions"),
    ("FA-12 main: insider bought in 20 days, 3 sessions", "FA-12 control: drift without a fall, 3 sessions"),
    ("PF45 day: five or more fallers before", "PF45 control: under five"),
    ("PF45 day: VIX 20 or more", "PF45 control: VIX under 20"),
    ("PF45 day: SPY down 1% or more", "PF45 control: SPY not down 1%"),
)  # fmt: skip

if __name__ == "__main__":
    sys.exit(build())
