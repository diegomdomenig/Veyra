"""F407 (round 6, family "locks": SH-03, SH-10): jumps without news, sold by a waiting offer or the next morning.

SH-03, story. A stock rises 8% in the session without a word. Fifteen minutes later buyers have stopped and
nobody sells; the price sinks because nothing holds it up. In a tape without a side a resting offer is lifted by
ordinary people, so half a spread can be saved.
Rule. Ranks 1-1000 over $10, opened under +4%, first touch of +8% on the last close between 09:45 and 14:30, no news
of the day by then or by the decision 15 minutes later, dollar volume since the open under 3 times normal, the
last 15 minutes' range at least 0.8% (else a bid holds it: a deal). Sold at the market, closed in the closing
auction, or as soon as an item on the name is out. Hedge: XBI for drug makers, XOP for oil producers and drillers,
else the sector ETF, at the name's beta to it. The offer: the same names, a sell limit at the last price (whole
cents up), live 15 minutes, then at the market.
Editor's choice: main is the critics' market order (the parent gives nothing for the order type: LL51 loses 2.1
gross to save 2.5); the offer is judged paired, on all trades, unfilled ones included.
Controls. Volume over 3 times normal must earn clearly less (somebody knows). Yardstick: PF45's mirror, sold five
minutes after the touch whatever the volume (19.8 at 13.9 in round 4).
Forecast: 14 at 13; about 250 trades a year. Dead under 10, or no better than the yardstick after cost; the offer
lives if it adds 2 net over all trades.

SH-10, story. Yesterday's jump was on every list of winners last night; this morning it opens higher again without a
new word: the evening reader pays. Rule. Ranks 1-1500 over $5, up 8% from open to close yesterday, last pre-market
price at 09:25 2% or more over the close, no item of its own since then (a mention in a list is none): sold in the
opening auction, out in the closing one; at noon as variant.
Controls. The same gap without yesterday's jump (EV21's kind); the same with an item of its own (must be worse).
Forecast 20 at 5, 80 a year. Dead if not 8 above the gap without a jump: then it is EV21.

Repair of SH-10, one round, after 2012-2017 had been seen. Main made 129.4 at 6.3 (459 trades, t 3.1; 52.6 without the
six best days), the same gap without a jump 3.1, but three mornings after a bounce of all oil stocks (17 October
and 18 December 2014, 22 January 2016: 76 trades) brought over half of it, and names with an item of their own
fell just as far (126.6), so the reason is the jump, not the missing news. Hence: whatever the news, at most the
five largest gaps of a session, hedged with the name's own industry fund (XBI, XOP).

Bar for 2018-2021, set after 2012-2017 had been seen. SH-10 repaired (93.8 at 5.6, t 3.6, 513 trades, 69.8 without the
six best days; its control -3.5): at least 40 gross, at least 30 above its control, above zero without its six best
days. Shares must be found for a stock that rose 8% the day before: read it with the borrow, 2018-2021 has short
interest. SH-03 has no bar: 13.3 at 15.1, less than its yardstick (17.2 at 15.0), and the offer (11.4 at 10.4) loses 1.9
gross to save 4.7, which still leaves 1.

Borrow. Before 2018 our rate is flat and the threshold list the only sign of a dear loan: names on it are left out,
the rest is assumed lendable. A quarter are drug developers, so the gross is a ceiling."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides
from . import _events as E
from . import _levels as L
from . import _locks6 as K
from .f35_residual_reversion import own

DRUGS, OIL = (2833, 2834, 2835, 2836, 8731), (1311, 1381, 1382, 1389)
OVER = 390


def own_fund(D, x):
    """The trades ``x`` hedged with XBI, XOP or the sector ETF at the name's beta to it."""
    if not x.height:
        return x
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    sic = np.nan_to_num(np.asarray(D.pre["sic"], np.float64)[d, j]).astype(int)
    name = np.array(D.sector_names(d, j), dtype=object)
    beta = np.where(np.isfinite(D.pre["beta_sec"][d, j]), D.pre["beta_sec"][d, j], 1.0)
    # both ETFs are there from 2011 on; the betas to them come from daily returns, market included
    name = np.where(np.isin(sic, DRUGS), "XBI", np.where(np.isin(sic, OIL), "XOP", name))
    for e in ("XBI", "XOP"):
        q = name == e
        if q.any():
            c = np.full(q.sum(), D.etf[e])
            y, z = (D.history(d[q], i, 60, "ret") for i in (j[q], c))
            ok = np.isfinite(y) & np.isfinite(z)
            b = ratio(np.where(ok, y * z, 0).sum(axis=1), np.where(ok, z * z, 0).sum(axis=1))
            beta[q] = np.where(ok.sum(axis=1) >= 30, np.clip(b, 0, 3), 1.0)
    return x.with_columns(L.pl.Series("hedge", list(name)), L.pl.Series("beta", beta))


def next_item(D, d, j, t):
    """Rows: the minute the next item on the name is known after ``t`` (390: none in the session)."""
    out = np.full(np.size(d), OVER)
    for q in D.news_keys.values():
        cell = (np.asarray(d, np.int64) * D.N + j) * 10_000 + 8_000
        i = np.searchsorted(q, cell + t + 1)
        k = np.where(i < q.size, q[np.minimum(i, q.size - 1)], cell + OVER) - cell
        out = np.minimum(out, np.where((k > t) & (k < OVER), k, OVER))
    return out


def jumps(D, wait=15, volume=None, offer=False, pinned=0.008, last=300):
    """``volume``: "calm" (under 3 times normal since the open) or "heavy". ``offer``: wait 15 minutes at the last
    price first."""
    pc, o = D.pre["ref"], D.at_open["open"]
    with np.errstate(invalid="ignore"):
        near = np.fmax.reduce(np.asarray(D.b.high), axis=1) >= 1.08 * pc
        ok = D.top(1000) & (D.pre["pc"] > 10) & ~D.early[:, None] & (o < 1.04 * pc) & near
        ok &= ~(D.pre["ssr_prev"] > 0) & K.lendable(D)
    d, j = np.nonzero(ok)
    hi, lo, px = (K.rows(D, x, d, j) for x in ("high", "low", "px"))
    with np.errstate(invalid="ignore"):
        hit = hi >= 1.08 * pc[d, j][:, None]
    k = hit.argmax(axis=1)
    q = hit.any(axis=1) & (k >= 15) & (k <= last) & (D.at_open["open_t"][d, j] <= k)
    d, j, k, hi, lo, px = (x[q] for x in (d, j, k, hi, lo, px))
    t = k + 1 + wait
    r, n = np.arange(d.size), t // 5
    i = np.arange(390)
    w = (i >= (t - 15)[:, None]) & (i < t[:, None])
    top, low = np.fmax.reduce(np.where(w, hi, np.nan), axis=1), np.fmin.reduce(np.where(w, lo, np.nan), axis=1)  # fmt: skip
    v, p, m = (np.asarray(x[d, :, j], np.float64) for x in (D.b.volume, D.b.vwap, D.dv20))
    b = np.arange(78) < n[:, None]
    rv = ratio(np.nansum(np.where(b, v * p, 0), axis=1), np.nansum(np.where(b, m, 0), axis=1))
    # Rule 201 can shut a riser too: a low of -10% before the decision
    shut = K.locked_by(lo, pc[d, j], np.zeros(d.size, bool))[r, np.minimum(t, 389)]
    with np.errstate(invalid="ignore"):
        q = L.quiet(D, d, j, t) & (top / low - 1 >= pinned) & ~shut
        if volume:
            q &= (rv < 3) == (volume == "calm")
    d, j, t, hi, px, rv = (x[q] for x in (d, j, t, hi, px, rv))
    r = np.arange(d.size)
    c = {"rv": rv, "exit_t": next_item(D, d, j, t).astype(float)}
    if not offer:
        return D.frame(d, j, t, np.full(d.size, -1), **c)
    p = K.carried(px)
    lim = K.cents(p[r, t - 1], True)
    a = D.frame(d, j, t, np.full(d.size, -1), limit=lim, expire=(t + 15).astype(float), leg=np.ones(d.size, int), **c)  # fmt: skip
    live = (np.arange(390) > t[:, None]) & (np.arange(390) <= (t + 15)[:, None])
    with np.errstate(invalid="ignore"):
        filled = (live & (hi > lim[:, None] * (1 + 1e-6))).any(axis=1)
    u = t + 16
    s = ~filled & L.quiet(D, d, j, u) & (u < 380)  # an item in between: no trade
    p2 = p[r, u.clip(max=390) - 1]
    s &= np.isfinite(p2)
    b = D.frame(d[s], j[s], u[s], np.full(s.sum(), -1), limit=0.9 * p2[s], expire=(u + 5)[s].astype(float),
                leg=np.full(s.sum(), 2), **{k: x[s] for k, x in c.items()})  # fmt: skip
    return L.concat(D, [a, b])


def mornings(D, jump=True, item=False, gap=0.02, cap=None):
    """SH-10 at 09:25: yesterday's jumpers that will open ``gap`` higher (``jump=False``: names that did not jump)."""
    up = K.yesterday(ratio(D.after["close"], D.at_open["open"]) - 1)
    g = ratio(E.premarket(D), D.pre["pc"]) - 1
    with np.errstate(invalid="ignore"):
        ok = D.top(1500) & (D.pre["pc"] > 5) & ~D.early[:, None] & K.lendable(D) & (g >= gap)
        ok &= up >= 0.08 if jump else up < 0.08
    d, j = np.nonzero(ok)
    has = E.own_news(D, d, j, -5)
    ok[d, j] = (has == item) if item is not None else True
    if cap:
        r = np.where(ok, -g, np.inf)
        ok &= np.argsort(np.argsort(r, axis=1, kind="stable"), axis=1) < cap
    return sides(D, np.where(ok, -1, 0), -5, gap=g, up=up)


def _mornings(D, **kw):
    return own_fund(D, mornings(D, **kw))


OUT = Spec(exit="minute", at=OVER)
MOO, NOON = Spec(entry="moo"), Spec(entry="moo", exit="minute", at=150)


def J(name, spec=OUT, **kw):
    return Variant("SH-03", name, partial(_sold, **kw), spec, minutes=True)


def _sold(D, **kw):
    return own_fund(D, jumps(D, **kw))


def S(name, fn=None, spec=MOO, **kw):
    return Variant(
        "SH-10", name, partial(fn, **kw) if fn else partial(own, fn=partial(mornings, **kw)), spec
    )


MAIN, HEAVY = (
    "main: calm volume, sold 15 minutes after the touch",
    "control: volume over 3 times normal",
)
OFFER = "main's names, an offer at the last price for 15 minutes, then the market"
PARENT = "yardstick: sold 5 minutes after the touch, any volume"
AGAIN, PLAIN = (
    "main: up 8% yesterday, 2% higher this morning, no item",
    "control: the same gap without a jump",
)
FIXED = "repaired: any news, the five largest gaps of a session, own industry fund"
FIXED_CTL = "control of the repaired: the five largest gaps without a jump"
VARIANTS = [
    J(MAIN, volume="calm"),
    J(HEAVY, volume="heavy"),
    J(PARENT, wait=5, pinned=0.0),
    J(OFFER, Spec(entry="limit", exit="minute", at=OVER), volume="calm", offer=True),
    S(AGAIN),
    S(PLAIN, jump=False),
    S("control: with an item of its own", item=True),
    S("main, out at noon", spec=NOON),
    S(FIXED, _mornings, item=None, cap=5),
    S(FIXED_CTL, _mornings, item=None, cap=5, jump=False),
]
DIFFS = [
    (f"SH-03 {MAIN}", f"SH-03 {HEAVY}"),
    (f"SH-03 {OFFER}", f"SH-03 {MAIN}"),
    (f"SH-10 {AGAIN}", f"SH-10 {PLAIN}"),
    (f"SH-10 {AGAIN}", "SH-10 control: with an item of its own"),
    (f"SH-10 {FIXED}", f"SH-10 {FIXED_CTL}"),
]
