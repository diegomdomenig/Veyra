"""F311: the three round-4 trades that used "all flow less retail", again on the clean measure
(``_flow_clean``; fault 3c of ``docs/alpha_research/intraday5/ideas.md``). Nothing else is changed. The old
rows stand beside the new ones; the controls that need no such flow are the old ones."""

from . import Spec, Variant, partial, sector
from ._flow_clean import without_retail as clean
from .f35_residual_reversion import own
from .f201_night_parts import OC, hedged_buyer, unfinished
from .f204_fell_in_session import clock

T1 = Spec(exit="close", days=1)
VARIANTS = [
    Variant("PF12", "three days of one-sided flow without retail, clean", clean(unfinished), OC),
    Variant("PF12", "three days of one-sided flow without retail, old", unfinished, OC),
    Variant("PF12", "five days, clean", clean(partial(unfinished, days=5)), OC),
    Variant("PF12", "five days, old", partial(unfinished, days=5), OC),
    Variant("PF12", "control: three days of retail flow", partial(unfinished, retail=True), OC),
    Variant("PF16", "ETF sold, member bought, clean", sector(clean(hedged_buyer)), T1),
    Variant("PF16", "ETF sold, member bought, old", sector(hedged_buyer), T1),
    Variant("PF16", "control: ETF bought too, clean", sector(clean(partial(hedged_buyer, sold=False))), T1),
    Variant("CF25", "others sell 4x then calm, clean",
            partial(own, fn=clean(partial(clock, who="other", marks=("tbuy", "tsell")))), Spec()),
    Variant("CF25", "others sell 4x then calm, old", partial(own, fn=partial(clock, who="other")), Spec()),
    Variant("CF25", "retail sells 4x then calm", partial(own, fn=clock), Spec()),
]  # fmt: skip
DIFFS = [
    ("PF12 three days of one-sided flow without retail, clean", "PF12 control: three days of retail flow"),
    ("PF16 ETF sold, member bought, clean", "PF16 control: ETF bought too, clean"),
]  # fmt: skip
