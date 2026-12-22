"""F210, second file: the same trades on names of the sector that are not linked, and what the results of LK20,
LK61 and LK62 rest on. Written after their first table, so these are diagnostics, not new trades."""

from . import Variant, at
from ._links4 import MOO, P, moc, moo
from .f210_guidance_rating_peers import BOTH, SMALL, guidance, rating, reporters, strong

TEN = at(60, entry="moo")
VARIANTS = [
    Variant("LK20", "names of the sector drawn at random (control)", P(guidance, swap="random"), MOO),
    Variant("LK20", "next in size in the sector, not linked (control)", P(guidance, swap="size"), MOO),
    Variant("LK20", "source without an item 2.02", P(guidance, filed=False), MOO),
    Variant("LK20", "source with an item 2.02", P(guidance, filed=True), MOO),
    Variant("LK20", "only peers with a pre-market price", P(guidance, seen=True), MOO),
    Variant("LK20", "to 10:30", P(guidance), TEN),
    Variant("LK61", "names of the sector drawn at random (control)", P(rating, kind=BOTH, swap="random"), MOO),
    Variant("LK61", "next in size in the sector, not linked (control)", P(rating, kind=BOTH, swap="size"), MOO),
    Variant("LK61", "downgrades, text peers, same close", P(rating, kind="tnic3"), MOO),
    Variant("LK61", "downgrades, only peers with a pre-market price", P(rating, kind=BOTH, seen=True), MOO),
    Variant("LK61", "downgrades, ranks 1001-2000, same close", P(rating, kind=BOTH, lo=1000), MOO),
    Variant("LK62", "ranks 1001-2000, names of the sector drawn at random (control)", P(strong, swap="random", **SMALL), MOO),
    Variant("LK62", "ranks 1001-2000, next in size, not linked (control)", P(strong, swap="size", **SMALL), MOO),
    Variant("LK62", "ranks 1001-2000, without guidance", P(strong, guide=False, **SMALL), MOO),
    Variant("LK62", "ranks 1001-2000, only peers with a pre-market price", P(strong, seen=True, **SMALL), MOO),
    Variant("LK62", "ranks 1001-2000, to 10:30", P(strong, **SMALL), TEN),
    Variant("LK63", "names of the sector drawn at random (control)", P(reporters, swap="random"), moc(2)),
    Variant("LK63", "next in size in the sector, not linked (control)", P(reporters, swap="size"), moc(2)),
    Variant("LK61", "random names, 2nd close (control)", P(rating, kind=BOTH, swap="random"), moo(1)),
]  # fmt: skip
