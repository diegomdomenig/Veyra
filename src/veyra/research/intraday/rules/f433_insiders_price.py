"""F433 (round 6; PX-03): a limit at the price an insider paid.

Story: a Form 4 tells what the best-informed buyer paid. Who sells to us at that price days later hasn't looked, or must
sell; and others who have read the form stand there too. As written the thesis is PX-01 with noise (74% of names trade
below the price within five sessions), so the second critic's test is taken: the price itself is the claim.

Rule: purchases of ``_filings6`` (in the session or overnight), the average price paid, adjusted for splits. In the
session of the form and the four after it, from 10:00 (or the form) to 15:15, if the last price then stands above it: a buy
limit exactly at that price, rounded down to the cent. The latest form counts; one fill a form; **a minute must trade a
full cent through the limit**. Out in the same day's closing auction, sector hedge; three sessions as the second line.

Controls: phantom limits one daily deviation above and one below the insider's price, same forms, same rule.
Forecast: 6 to the close and 12 over three sessions at a cost of 2-4, 400 a year. Killed unless the true price beats both
phantoms by 5 to the close or by 10 over three sessions.

2012-2017: dead. To the close -0.5 (t -0.2) at 4.0, above 5.8, below -0.1. Over three sessions 23.6 (t 2.3) at 4.6, above
10.4, below 4.0: by the letter it passes this line, but the differences have t 0.9 and 1.5, ranks 1-500 earn nothing, and
the same forms simply bought in an auction earn more over three sessions (EV111 50.9, FI-02 39.6). So the limit
adds nothing. Six variants priced, no repair, no bar."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _filings6 as F  # noqa: F401 - adds rest6 to ``Data``

START, STOP = 30, 345


def rest(D, shift=0.0):
    lv, frm = D.pre["rest6"], D.pre["rest6_t"]
    with np.errstate(invalid="ignore"):
        lim = np.floor(lv * (1 + shift * D.pre["sigma"]) * 100 + 1e-6) / 100
        on = D.top(2000) & np.isfinite(lim) & (frm <= STOP - 30) & (lim > 1) & ~D.early[:, None]
    d, j = np.nonzero(on)
    t = np.maximum(START, -(-frm[d, j] // 5) * 5)
    now = np.full(d.size, np.nan)
    for q in np.unique(t):
        k = t == q
        now[k] = D.price(int(q))[d[k], j[k]]
    with np.errstate(invalid="ignore"):
        k = now > lim[d, j]
    d, j, t = d[k], j[k], t[k]
    x, n = lim[d, j], D.pre["rest6_n"][d, j]
    if D.testing or not d.size:  # every order; fills are the future
        return D.frame(d, j, t, np.ones(d.size), limit=x, expire=np.full(d.size, STOP), form=n)
    low = np.asarray(D.m.low[d, j], np.float64)
    i = np.arange(390)
    with np.errstate(invalid="ignore"):
        thru = (low <= x[:, None] - 0.01 + 1e-4) & (i > t[:, None]) & (i <= STOP)
    got = np.flatnonzero(thru.any(axis=1))
    got = got[np.argsort(d[got], kind="stable")]
    got = got[np.sort(np.unique(n[got], return_index=True)[1])]  # the first fill of a form
    return D.frame(d[got], j[got], t[got], np.ones(got.size), limit=x[got],
                   expire=thru[got].argmax(axis=1), form=n[got])  # fmt: skip


def P(**kw):
    return sector(partial(rest, **kw))


L, L3 = Spec(entry="limit"), Spec(entry="limit", days=3)
VARIANTS = [
    Variant("PX-03", "main: at his price, to the close", P(), L),
    Variant("PX-03", "control: one deviation above", P(shift=1.0), L),
    Variant("PX-03", "control: one deviation below", P(shift=-1.0), L),
    Variant("PX-03", "at his price, three sessions", P(), L3),
    Variant("PX-03", "control: above, three sessions", P(shift=1.0), L3),
    Variant("PX-03", "control: below, three sessions", P(shift=-1.0), L3),
]
DIFFS = [
    ("PX-03 main: at his price, to the close", "PX-03 control: one deviation above"),
    ("PX-03 main: at his price, to the close", "PX-03 control: one deviation below"),
    ("PX-03 at his price, three sessions", "PX-03 control: above, three sessions"),
    ("PX-03 at his price, three sessions", "PX-03 control: below, three sessions"),
]
