"""The alpha library: importing this package registers every alpha in ``REGISTRY``.

Every module in this package (and in its sub-packages) is imported, so a new alpha module
needs no edit here. Module names starting with ``_`` are skipped. Modules in the ``rx``
(relationship), ``ix`` (intraday-derived) and ``dx`` (daily ideas) research sub-packages that fail to import are
skipped with a warning, so work in progress there cannot break the rest of the library.
"""

import importlib
import pkgutil
import warnings

from veyra.research.alphas.base import REDUNDANT_OF, REGISTRY, Alpha, Ctx, alpha, get

_TOLERANT = (__name__ + ".rx.", __name__ + ".ix.", __name__ + ".dx.")

for _m in pkgutil.walk_packages(__path__, prefix=__name__ + "."):
    if _m.name.rsplit(".", 1)[-1].startswith("_"):
        continue
    try:
        importlib.import_module(_m.name)
    except Exception as e:
        if not _m.name.startswith(_TOLERANT):
            raise
        warnings.warn(f"skipped alpha module {_m.name}: {type(e).__name__}: {e}", stacklevel=1)

__all__ = ["REDUNDANT_OF", "REGISTRY", "Alpha", "Ctx", "alpha", "get"]
