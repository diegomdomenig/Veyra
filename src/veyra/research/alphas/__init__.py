"""The alpha library: importing this package registers every alpha in ``REGISTRY``.

Every module in this package (and in its sub-packages ``rx``, ``ix`` and ``dx``) is imported,
so a new alpha module needs no edit here. Module names starting with ``_`` are skipped. A
module that fails to import is an error: registered alphas must not disappear silently.
"""

import importlib
import pkgutil

from veyra.research.alphas.base import REDUNDANT_OF, REGISTRY, Alpha, Ctx, alpha, get

for _m in pkgutil.walk_packages(__path__, prefix=__name__ + "."):
    if not _m.name.rsplit(".", 1)[-1].startswith("_"):
        importlib.import_module(_m.name)

__all__ = ["REDUNDANT_OF", "REGISTRY", "Alpha", "Ctx", "alpha", "get"]
