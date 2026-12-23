"""F444 (round 6; MS-06): dear names belong to the auctions. A sort of older trades with both legs in auctions.

Story: the spread is a fence. Where a round trip costs 13 bp an error of 10 bp is nobody's business all day. An auction
charges the same whatever the fence, so between two auctions the names with *few* deviations per spread should pay most.

Rule: fence = median quoted spread of the name's last three monthly samples (12:00-14:30) over yesterday's daily deviation
(names without a sample left out). Its thirds are taken within nine cells: thirds of the deviation x thirds of the dollars of
the thinner usual auction, ranks 1-2000 (the truth critic's repair, instead of the size rank: thin auctions and dear
spreads go together). Parents unchanged: entry, exit, size, hedge.
  LK48 open to close (main parent), NE37 own events open to close, EV111 overnight insider purchases open to close,
  P5-01 the night list by limit-on-close to the open, TS88 and CF38's everyday arm (limit-on-close to the open), PF24
  (closing auction to the next close).
Added by me: the night list, the parent with the smallest error. Left out: the pilot names (376 of the 407 lie beyond rank 1000 and
the parents hold few of them) and the variants by tick and by price.
Control: the bottom third of the same parent.

Forecast: top less bottom 3-4 in the parents together (weights one over squared error; error about 1.3), LK48's top third 27 at 4.9.
Dead if the weighted difference is under 3, or LK48's own under 4, or the sign fails in more than two of the seven.
Costs: the engine's 1.2 a side, and once more at 3 a side (3.6 more a round trip): the sort picks the names for which a flat 1.2
is most wrong. Fills at a first trade instead of an opening auction (``open_ok`` false) are reported apart.
The sort is a weight for older trades, not a new trade. NE37's own weights were fitted on 2012-2017.

Written before any result of this module was seen (2026-12-23). Below: after the first pricing of 2012-2017.

First pricing: top less bottom third 3.9 (LK48, t 1.1), 5.5 (NE37), -7.6 (EV111), 4.7 (P5-01, t 3.9), 1.1 (TS88), 2.7 (CF38, t 2.9), -0.3
(PF24). Weighted 2.6, error 0.6; without P5-01, the parent I added, 2.0. Both of the lines above are missed (3 and LK48's 4): the general
law fails its own test, narrowly. What stands out is the night list. A check, no repair: is it the list that pays in dear names, or
the limit order in their auctions? The list at market, and the shuffled list by the same limit, both by thirds. If the shuffled
list shows the same difference, it is the order.
Answer: it is the list. At market 6.7 against 3.3 (t 4.2, above in each of the six years); shuffled by limit 2.2 against 1.5 (t 0.7). The list by
limit makes 10.1 at 3.3 in dear names (28,697 trades, alike in all three size tiers) and 5.4 in cheap ones; with 3 a side in auctions the
cost is 6.9.
Bar for 2018-2021, set after 2012-2017 had been seen, on the night list alone: by limit the dear third at least 7 and 3 above the
cheap third; at market 2 above; the shuffled list's own difference under half of the list's. The general law has no bar: it is reported as failed."""

import numpy as np

from . import Variant, partial
from . import _close6 as C

PARENTS = {
    "LK48": ("f209_peer_score", "LK48", "main"),
    "NE37": ("f212_event_open", "NE37", "opening auction, own events, same close"),
    "EV111": ("f138_insider_buys", "EV111", "open to close"),
    "P5-01": ("f303_night_list_twice", "P5-01", "main"),
    "TS88": ("f11_loc", "TS88", "main"),
    "CF38": ("f218_expected", "CF38", "expected under 1.1 (control), 1.5 gaps"),
    "at market": ("f303_night_list_twice", "P5-01", "at market"),
    "shuffled": ("f303_night_list_twice", "P5-01", "control: shuffled"),
    "PF24": ("f203_no_news_night", "PF24", "faded at 13:00"),
}


def dear(D, parent="LK48", third=1):
    """The parent's trades in names of this third of the fence."""
    key = f"_c6_parent_{parent}"
    if key not in D.__dict__:
        x = C.variant(*PARENTS[parent]).fn(D)
        D.__dict__[key] = x, C.index(D, x)
    x, (d, j) = D.__dict__[key]
    return x.filter(np.asarray(C.fence(D)[d, j] == third))


VARIANTS, DIFFS = [], []
for _k, _v in PARENTS.items():
    _s = C.variant(*_v).spec
    _a, _b = f"main: {_k}, dear third", f"control: {_k}, cheap third"
    VARIANTS += [Variant("MS-06", _a, partial(dear, parent=_k, third=1), _s),
                 Variant("MS-06", _b, partial(dear, parent=_k, third=-1), _s)]  # fmt: skip
    DIFFS.append((f"MS-06 {_a}", f"MS-06 {_b}"))
