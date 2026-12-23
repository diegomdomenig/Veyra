"""F402 (round 6; NW-03, FA-04, LD-05's stop): the large fall whose news is empty.

Story: falls of 8% that begin in the session come back when nothing explains them (PF45). Its filter calls
movers lists, price notes, targets and option alerts news, though nobody trades on them. A fall with only
such items is a forced sale like the others, and a repair of the label adds a quarter more trades.

Rule: PF45 unchanged (ranks 1-1000, over $10, opened above 96% of the previous close, first minute from 09:45
that trades at 92% of it, bought five minutes later, closing auction, sector ETF at beta), but "no news" means:
no 8-K, results, rating, offering or 13D, and no article whose title names a reason (``_falls6``).
Control: falls with such a reason. What decides is the label, not one cell: falls with only empty items less
falls with a reason, at -6, -8 and -10%.

FA-04's repairs, each alone and on the same falls: bought one minute after the touch instead of five; half a
ticket ($12,500; costs only). LD-05's stop: out as soon as a reason appears, else at 15:53; compared with the
same falls all out at 15:53.

Forecast, fixed before pricing: the added falls 32, falls with a reason 19, cost 13.5 (15-17 with the
measured spreads of fallers). Dead if empty less hard isn't over 10 in the mean of the three depths, or has
the wrong sign in two of them. The earlier entry is dead if it isn't better on the same falls; the stop if it
costs anything.

**Result on 2012-2017.** NW-03 failed: falls with only empty items 9.3, with a reason 21.6, without any item 39.1. The
difference has the wrong sign at all three depths (-9.6, -12.4, -23.0). The strict old filter stays. The stop changes
nothing (+2.0, t 1.1); half a ticket saves 1.1. One minute instead of five: +4.2 (t 1.8), with the strict filter +3.7
(t 1.4), 42.9 at 13.7.

One repair, ``marks``: from 37 cuts looked at in three depths we took three that point the same way in all: own volatility
under 5% a day, price still within half a point of its low, sector ETF down over 1%. Two or three marks 48.8 at
12.2, none or one 18.2 at 16.3 (difference t 1.5). Chosen on these numbers: only later years can say.

**Bar for 2018-2021, set after 2012-2017 had been seen:** ``final`` at least 30 gross, at least 17 (cost with 3 for the
spreads of fallers) without its six best days, and no worse than the base. ``marks`` at least 35 and 10 over its
control."""

import numpy as np

from veyra.research.intraday.costs import CostModel

from . import Spec, Variant, at, partial
from . import _events as E
from ._falls6 import LIQUID, QUIET, P, cut, pl

NOTHING, EMPTY, HARD = (pl.col("news") == k for k in (0, 1, 2))
SIX, TEN = {"lvl": 0.94, "above": 0.97}, {"lvl": 0.90, "above": 0.96}
CLEAN = LIQUID & ~HARD
# after 2012-2017 had been seen: own volatility under 5% a day, still within half a point of its low, sector down 1%
MARKS = (pl.col("sig") < 0.05).cast(pl.Int8) + (pl.col("now") - pl.col("deep") < 0.005).cast(
    pl.Int8
)
MARKS = MARKS + (pl.col("etf_r") < -0.01).cast(pl.Int8)
STRICT = LIQUID & QUIET
HALF = Spec(cost=CostModel(spread_model="quote2", notional=12_500.0))
M = {"minutes": True}


def stopped(D, stop=True, last=383):
    """The main rule's falls with ``exit_t``: one minute after the first reason that appears, else ``last``."""
    x = cut(D, q=CLEAN)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    at_ = {s: i for i, s in enumerate(D.ids)}
    j = np.array([at_[s] for s in x["security_id"].to_list()], np.int64)
    t = x["t"].to_numpy()
    out = np.full(t.size, last)
    kinds = ("8-K", "release", "rating", "offering", "13D")
    E.own_news(D, d, j, t, kinds)  # sorts the events once
    cell = (d.astype(np.int64) * D.N + j) * 10_000 + 8_000
    for keys in (D.news_keys["6hard"], D.__dict__[f"_own_{kinds}"]) if stop and t.size else ():
        i = np.searchsorted(keys, cell + t + 1)
        nxt = np.where(i < keys.size, keys[np.minimum(i, keys.size - 1)] - cell, last)
        out = np.where(nxt < last, np.minimum(out, np.maximum(nxt + 1, t + 5)), out)
    return x.with_columns(pl.Series("exit_t", out.astype(np.int32)))


PRICED = [
    Variant("NW-03", "base: -8%, no item of any kind (PF45)", P(q=LIQUID & QUIET), Spec(), **M),
    Variant("NW-03", "main: -8%, no reason in the news", P(q=CLEAN), Spec(), **M),
    Variant("NW-03", "added: -8%, only empty items", P(q=LIQUID & EMPTY), Spec(), **M),
    Variant("NW-03", "control: -8%, a reason", P(q=LIQUID & HARD), Spec(), **M),
    Variant("NW-03", "added: -6%, only empty items", P(q=LIQUID & EMPTY, **SIX), Spec(), **M),
    Variant("NW-03", "control: -6%, a reason", P(q=LIQUID & HARD, **SIX), Spec(), **M),
    Variant("NW-03", "added: -10%, only empty items", P(q=LIQUID & EMPTY, **TEN), Spec(), **M),
    Variant("NW-03", "control: -10%, a reason", P(q=LIQUID & HARD, **TEN), Spec(), **M),
    Variant("FA-04", "bought one minute after the touch", P(q=CLEAN, wait=1), Spec(), **M),
    Variant("FA-04", "final: no item of any kind, one minute after the touch", P(q=STRICT, wait=1), Spec(), **M),
    Variant("FA-04", "marks: no item, two or three marks", P(q=STRICT & (MARKS >= 2)), Spec(), **M),
    Variant("FA-04", "control: no item, none or one mark", P(q=STRICT & (MARKS < 2)), Spec(), **M),
    Variant("FA-04", "half a ticket", P(q=CLEAN), HALF, **M),
    Variant("LD-05", "out when a reason appears, else 15:53", stopped, at(383), **M),
    Variant("LD-05", "control: all out at 15:53", partial(stopped, stop=False), at(383), **M),
]  # fmt: skip
# only these go on to 2018-2021: the rest failed
JUDGED = ("NW-03 base", "FA-04 final", "FA-04 marks", "FA-04 control")
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS = (
    ("NW-03 added: -8%, only empty items", "NW-03 control: -8%, a reason"),
    ("NW-03 added: -6%, only empty items", "NW-03 control: -6%, a reason"),
    ("NW-03 added: -10%, only empty items", "NW-03 control: -10%, a reason"),
    ("NW-03 main: -8%, no reason in the news", "NW-03 base: -8%, no item of any kind (PF45)"),
    ("FA-04 bought one minute after the touch", "NW-03 main: -8%, no reason in the news"),
    (
        "FA-04 final: no item of any kind, one minute after the touch",
        "NW-03 base: -8%, no item of any kind (PF45)",
    ),
    ("FA-04 marks: no item, two or three marks", "FA-04 control: no item, none or one mark"),
    ("LD-05 out when a reason appears, else 15:53", "LD-05 control: all out at 15:53"),
)
