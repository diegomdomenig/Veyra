"""F205 (round 4), the other side of PF9: an evening move with little retail in it goes on after the opening
auction. Taken from PF9's control on 2012-2021, so no part of 2012-2021 is a clean judge of its sign."""

from . import Spec, Variant, partial, sector
from .f205_retail_edges import evening

OUT = Spec(entry="moo", exit="minute", at=60)
S, follow = sector, partial(evening, side=1, limit=False)
VARIANTS = [
    Variant("PF9", "followed: bottom fifth of retail share, open to 10:30", S(partial(follow, part="low")), OUT),
    Variant("PF9", "followed: middle of retail share, open to 10:30", S(partial(follow, part="mid")), OUT),
    Variant("PF9", "followed: bottom fifth, no news", S(partial(follow, part="low", news=False)), OUT),
    Variant("PF9", "followed: bottom fifth, news", S(partial(follow, part="low", news=True)), OUT),
    Variant("PF9", "followed: bottom fifth, open to close", S(partial(follow, part="low")), Spec(entry="moo")),
]  # fmt: skip
