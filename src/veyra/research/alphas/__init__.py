"""The alpha library: importing this package registers every alpha in ``REGISTRY``.

Every module in this package and its sub-packages is imported, so a new alpha module needs no
edit here. None is there now: the daily alphas of before 2026-12-31 went out that day (git keeps
them), and ``rx``, ``ix`` and ``dx`` hold loaders that the intraday research reads. Module names starting with ``_`` are skipped. A
module that fails to import is an error: registered alphas must not disappear silently.
"""

import importlib
import pkgutil

from veyra.research.alphas.base import REDUNDANT_OF, REGISTRY, Alpha, Ctx, alpha, get

for _m in pkgutil.walk_packages(__path__, prefix=__name__ + "."):
    if not _m.name.rsplit(".", 1)[-1].startswith("_"):
        importlib.import_module(_m.name)

__all__ = ["REDUNDANT_OF", "REGISTRY", "Alpha", "Ctx", "alpha", "get"]
