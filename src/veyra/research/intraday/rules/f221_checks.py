"""F221b: controls written after the first results of CF41 and CF43 (2012-2021); nothing else is new."""

from . import Variant, partial
from .f221_etfs import B4, DAY, classes, expiry_pair

REST = ("IWM", "LQD", "HYG", "GLD", "IYR")
VARIANTS = [
    Variant("CF41", "tenth session, winners sold, 4 sessions (control)", partial(classes, mid=True, side=-1), B4),
    Variant("CF41", "before month end, without SPY and TLT, 4 sessions", partial(classes, left=4, side=-1, names=REST), B4),
    Variant("CF43", "SPY alone, the week after (control)", partial(expiry_pair, pair=False, weeks=1), DAY),
]  # fmt: skip
