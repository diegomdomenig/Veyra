"""F420 (RG-04, WC-05): which couples meet again? LL57's couples, sorted by who knows them and by their past.

Events: LL57's text arm unchanged (10:00-15:15, first gap of 2 daily deviations since the previous close that stands 1.5
deviations from the mean, no news on either, both legs, netted, same close), but with text peers from our own 10-K lists.

**RG-04, couples nobody writes about.** Story: a gap between two rivals that the press always names together is on every
pairs screen; one that only the annual reports show is on few, so whoever serves the impatient seller there is paid
more. Unnamed: neither is among the other's ten closest in the news graph (12 months of joint mentions, as known the
session before). Control: the named couples. Against it: an unnamed twin may simply be a worse twin, and in lead-lag
trades more graphs agreeing paid more. Forecast 14 / 5.8. Kill: unnamed under 10 gross, or under named + 5 (the error of
the difference is near 5: only 2012-2021 together can settle it). Exit in the auction, as both critics ask.

**WC-05, the paternity test.** Story: two stocks shocked in the same quarter of an hour again and again are blood; when
true relatives part without a reason they meet again, look-alikes needn't. Blood = joint residual 5-minute shocks (3
deviations of that half hour, same side) of the last 250 sessions, each weighing one over the number of names shocked with
them, over the number expected from the two names' own rates. Thirds within fifths of daily correlation, among
all pairs formed. Main: the top third; control: the bottom third. Forecast 15 / 5.5; kill: top less bottom under 4 bp. News
is not taken out of the shocks (last year's news minutes are not in ``Data``); weighing by the crowd does most of it.

Matching on the smaller leg's rank and on the depth of the gap in bp is done afterwards on couples, not in the rule.

**After 2012-2017 had been seen** (8 variants priced): both ideas failed. RG-04: unnamed 11.3, named 11.3, and couple by couple,
matched on rank and depth, 10.3 against 9.7; no difference after three sessions either. WC-05: the sign is the wrong way round, top third
7.6, bottom third 11.8 (t of the difference -1.7): blood is no reason to come back. RG-06, read as a label on the same
couples, has no slope over four bins of the index's move (10.1, 7.9, 13.8, 9.1). No bar is set, except for the yardstick that can be
traded live, if this module is judged at all: text couples from our own 10-K lists (11.3 at 5.5) at least 8 bp gross.
"""

from . import Spec, Variant, partial
from . import _twins6 as T

TEXT = ("text",)


def met(D, src="tenk", who=None, third=None):
    """Both legs of the couples that are named / unnamed (``who``) or in this ``third`` of blood."""
    e = T.quiet(T.couples(D, TEXT, src, T.DAY))
    if e.height and who:
        n = T.named(D, e)
        e = e.filter(n if who == "named" else ~n)
    if e.height and third is not None:
        e = e.filter(T.thirds(D, e, TEXT, src) == third)
    return T.both_legs(D, e)


PAIR = Spec(delay=1, hedge=None)
VARIANTS = [
    Variant("LL57", "yardstick: text couples, our 10-K lists", met, PAIR),
    Variant("LL57", "yardstick: text couples, TNIC lists", partial(met, src="tnic3"), PAIR),
    Variant("RG-04", "main: unnamed couples", partial(met, who="unnamed"), PAIR),
    Variant("RG-04", "control: named couples", partial(met, who="named"), PAIR),
    Variant("RG-04", "unnamed couples, three sessions", partial(met, who="unnamed"), Spec(delay=1, days=3, hedge=None)),
    Variant("RG-04", "control: named couples, three sessions", partial(met, who="named"),
            Spec(delay=1, days=3, hedge=None)),
    Variant("WC-05", "main: top third of joint shocks", partial(met, third=2), PAIR),
    Variant("WC-05", "control: bottom third of joint shocks", partial(met, third=0), PAIR),
]  # fmt: skip
DIFFS = [
    ("LL57 yardstick: text couples, our 10-K lists", "LL57 yardstick: text couples, TNIC lists"),
    ("RG-04 main: unnamed couples", "RG-04 control: named couples"),
    ("RG-04 unnamed couples, three sessions", "RG-04 control: named couples, three sessions"),
    ("WC-05 main: top third of joint shocks", "WC-05 control: bottom third of joint shocks"),
]
