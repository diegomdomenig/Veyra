"""F149: crude moves (USO), energy equities follow in order of size."""

from . import Variant, hold, partial
from .f148_bond_shock import shock

OIL = {"src": "USO", "w": 10, "z": 3.5, "calm": 99}
small = partial(shock, **OIL, pool="stock", top=(300, 2000), sic=(13, 29), hedge="XLE")
VARIANTS = [
    Variant("LL90", "main: energy stocks ranks 300-2000, 30 minutes", small, hold(30)),
    Variant("LL90", "15 minutes", small, hold(15)),
    Variant("LL90", "60 minutes", small, hold(60)),
    Variant("LL90", "ranks 1-300", partial(shock, **OIL, pool="stock", top=(0, 300), sic=(13, 29), hedge="XLE"), hold(30)),
    Variant("LL90", "XOP and OIH against XLE", partial(shock, **OIL, names=("XOP", "OIH"), hedge="XLE"), hold(30)),
]  # fmt: skip
