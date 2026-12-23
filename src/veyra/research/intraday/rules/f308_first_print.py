"""F308 (round 5, R-01): one score, four doors: a bad row at its first print, where nobody points at it.

**Story.** The auction after a release is priced by people who trade the headline. A cash flow far below
profit is in no headline. The row pays on the day it is first public, and not when it is seen again.

**Rule.** Ranks 1-2000. *Newly sick*: the score (``_first_print``: profit less operating cash flow, less the same
a year ago, over assets) in the top tenth of the year's filings, and not in the company's previous
quarter. By the door through which the row first became public, known by 09:25:

1. printed in the results release: short in the next opening auction, out at the close;
2. not in the release, but in the 10-Q of the same evening: the same;
3. not in the release, in the 10-Q or 10-K half a day or more later: short in the auction after the filing,
   out at the **next** close;
4. nothing issued before the 10-Q or 10-K: as door 3, three sessions.

Hedge: the sector ETF. Door 1 uses the score as printed (year to date), door 3 the single quarter, as the
pair ran them; each also with the other. The pair's stock-and-receivables score is left out: about a
tenth of its door 3.

**Known when.** Door 1 reads the text of the results 8-K, doors 2-4 the figures filed under the accession
number of that 10-Q or 10-K; both count from the filing's own acceptance plus one minute.

**Forecast** (thesis): door 1 half of 78, door 3 half of 44 in 2018-2021 and probably fading; cost 5. Written
before any return: door 3 pays at 2 to 14 days after the release and is gone after 14. **Bar:** door 1
39 bp and above ordinary releases; door 3 22 bp, above its cost, and by more over ordinary withheld rows than sick
rows already printed are over ordinary printed ones.

**Refuted if** ordinary rows already printed in the release behave at the 10-Q like the withheld sick ones, or if
the late group (over 14 days) pays most.
"""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant
from . import _first_print as F
from ._more import A

RD.MORE.append(F.add)  # after ``_more``, which adds the columns x and y

x, y, lag, tag = pl.col("x"), pl.col("y"), pl.col("value"), pl.col("tag")
NEW, PLAIN = (x >= 0.9) & (y < 0.9), x.is_between(0.2, 0.8)
SEEN, ABSENT, NONE = (tag.str.starts_with(k + "|") for k in ("seen", "absent", "none"))
ECHO, DEED = (tag.str.ends_with("|" + k) for k in ("echo", "deed"))
LATER = lag >= 0.5
DAY0, NEXT, THREE = (Spec(entry="moo", exit="close", days=n) for n in (0, 1, 3))


def calm(D, e):
    return np.abs(np.nan_to_num(e["z"].to_numpy())) <= 1


def V(name, kind, q, spec, **kw):
    return Variant("R-01", name, A("^" + kind, q=q, go=-1, when="night", **kw), spec)


VARIANTS = [
    V("control: door 3, ordinary, already printed", "fil_quarter", PLAIN & SEEN & LATER, NEXT),
    V("control: door 3, ordinary, withheld", "fil_quarter", PLAIN & ABSENT & LATER, NEXT),
    V("control: door 3, sick, already printed", "fil_quarter", NEW & SEEN & LATER, NEXT),
    V("door 3 main: sick, withheld", "fil_quarter", NEW & ABSENT & LATER, NEXT),
    V(
        "door 3, 2 to 14 days after the release",
        "fil_quarter",
        NEW & ABSENT & lag.is_between(2, 14),
        NEXT,
    ),
    V("door 3, over 14 days after the release", "fil_quarter", NEW & ABSENT & (lag > 14), NEXT),
    V("door 3, score as printed", "fil_printed", NEW & ABSENT & LATER, NEXT),
    V(
        "control: door 3, sick, already printed, score as printed",
        "fil_printed",
        NEW & SEEN & LATER,
        NEXT,
    ),
    V("door 3, deed", "fil_quarter", NEW & ABSENT & LATER & DEED, NEXT),
    V("door 3, echo", "fil_quarter", NEW & ABSENT & LATER & ECHO, NEXT),
    V("door 1 main: sick, printed in the release", "rel_printed", NEW, DAY0),
    V("control: door 1, ordinary", "rel_printed", PLAIN, DAY0),
    V("control: door 1, sick in both quarters", "rel_printed", (x >= 0.9) & (y >= 0.9), DAY0),
    V("door 1, gap within one night", "rel_printed", NEW, DAY0, extra=calm),
    V("control: door 1, ordinary, gap within one night", "rel_printed", PLAIN, DAY0, extra=calm),
    V("door 1, score of the single quarter", "rel_quarter", NEW, DAY0),
    V("door 1, deed", "rel_printed", NEW & DEED, DAY0),
    V("door 1, echo", "rel_printed", NEW & ECHO, DAY0),
    V("door 2: sick, in the 10-Q of the same evening", "fil_quarter", NEW & ABSENT & ~LATER, DAY0),
    V("control: door 2, ordinary", "fil_quarter", PLAIN & ABSENT & ~LATER, DAY0),
    V("door 4: sick, nothing issued before", "fil_quarter", NEW & NONE, THREE),
    V("control: door 4, ordinary", "fil_quarter", PLAIN & NONE, THREE),
]
_D = [
    ("control: door 3, ordinary, withheld", "control: door 3, ordinary, already printed"),
    ("door 3 main: sick, withheld", "control: door 3, sick, already printed"),
    ("door 3 main: sick, withheld", "control: door 3, ordinary, withheld"),
    ("control: door 3, sick, already printed", "control: door 3, ordinary, already printed"),
    ("door 3, 2 to 14 days after the release", "door 3, over 14 days after the release"),
    ("door 3, deed", "door 3, echo"),
    ("door 1 main: sick, printed in the release", "control: door 1, ordinary"),
    ("door 1 main: sick, printed in the release", "control: door 1, sick in both quarters"),
    ("door 1, gap within one night", "control: door 1, ordinary, gap within one night"),
    ("door 1, deed", "door 1, echo"),
    ("door 2: sick, in the 10-Q of the same evening", "control: door 2, ordinary"),
    ("door 4: sick, nothing issued before", "control: door 4, ordinary"),
]
DIFFS = [(f"R-01 {a}", f"R-01 {b}") for a, b in _D]
