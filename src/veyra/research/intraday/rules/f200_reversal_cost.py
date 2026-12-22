"""F200 (round 4; PF23): what the hedge costs. The score's book has as many buys as sells, so it can stand
without an ETF order."""

from . import Spec, Variant, partial
from .f200_reversal_score import agree, book
from .f200_reversal_state import when

C, NO = Spec(hedge=None), Spec(hedge=None, exit="open", days=1)
VARIANTS = [
    Variant("PF23", "no hedge, to the close", book, C),
    Variant("PF23", "no hedge, to the next open", book, NO),
    Variant("PF23", "no hedge, beyond 2.5 deviations, next open", partial(book, z=2.5), NO),
    Variant("LK65", "no hedge, all four agree, next open", partial(agree, need=4), NO),
    Variant("PF6", "no hedge, the market moved, to the close", partial(when, state="market"), C),
    Variant("PF6", "no hedge, the market moved, to the next open", partial(when, state="market"), NO),
]
