"""F215: the last block of an owner that held over a tenth of the company, and the end of the 60 days after a
secondary."""

from . import Spec, Variant
from .f215_handed_out import L, P, gone, lock, moo, more, sector

last = P(gone, had=0.10, left=0.02)
AROUND = Spec(entry="moc", exit="close", days=8)
VARIANTS = [
    Variant("NE34", "main: from over 10% to under 2%, long 10 sessions", last, moo(10)),
    Variant("NE34", "5 sessions", last, moo(5)),
    Variant("NE34", "from over 15%", P(gone, had=0.15, left=0.02), moo(10)),
    Variant("NE34", "over 10% left, short 10 sessions (control)", P(more, part=0.10, go=-1), moo(10)),
    Variant("CF9", "main: 60 days after a secondary, short from 3 sessions before to 5 after", sector(lock), AROUND, L),
    Variant("CF9", "price above the deal's", P(lock, above=True), AROUND, L),
    Variant("CF9", "sellers have under 1% left (control)", P(lock, left=False), AROUND, L),
]  # fmt: skip
