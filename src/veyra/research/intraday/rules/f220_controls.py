"""F220, second file: controls of LK23 over the horizon at which it showed something (open to close). Written
after the first table, so these are diagnostics, not new trades."""

from . import Variant
from ._links4 import MOO, P
from .f220_brokers_next import launches

VARIANTS = [
    Variant("LK23", "sorted by last month's return, open to close (control)", P(launches, by="month"), MOO),
    Variant("LK23", "short leg only, open to close", P(launches, leg=-1), MOO),
    Variant("LK23", "long leg only, open to close", P(launches, leg=1), MOO),
]  # fmt: skip
