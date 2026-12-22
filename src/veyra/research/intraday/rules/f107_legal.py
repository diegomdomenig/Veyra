"""F107: the legal channel is mostly law firms looking for clients; the few new investigations and
rulings among them are priced slowly. Classes come from title keywords."""

import polars as pl

from . import Spec, Variant
from ._more import DAY, NEXT, NOAI, A, to

TAG = pl.col("tag")
bad, good = pl.col("side") < 0, pl.col("side") > 0
real = TAG.is_in(["probe", "ruling"])
main = A("+legal", q=real, z=0.0)
VARIANTS = [
    Variant("EV53", "main: probes and rulings, reaction agrees, next close", main, NEXT, NOAI),
    Variant("EV53", "same close", main, DAY, NOAI),
    Variant("EV53", "3 sessions", main, to(3), NOAI),
    Variant("EV53", "bad news only", A("+legal", q=real & bad, z=0.0), NEXT, NOAI),
    Variant("EV53", "new investigations, 3 sessions", A("+legal", q=TAG == "probe", z=0.0), to(3), NOAI),
    Variant("EV53", "good news only", A("+legal", q=real & good, z=0.0), NEXT, NOAI),
    Variant("EV53", "whatever the reaction", A("+legal", q=real), NEXT, NOAI),
    Variant("EV53", "law-firm solicitations, short (control)", A("+legal", q=TAG == "solicit", go=-1), NEXT, NOAI),
    Variant("EV53", "overnight, open to close", A("+legal", q=real, z=0.0, when="night"), Spec(entry="moo"), NOAI),
]  # fmt: skip
