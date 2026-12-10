"""The alpha library: importing this package registers every alpha in ``REGISTRY``."""

from veyra.research.alphas import events, microstructure, momentum, reversal, statarb  # noqa: F401
from veyra.research.alphas.base import REDUNDANT_OF, REGISTRY, Alpha, Ctx, alpha, get

__all__ = ["REDUNDANT_OF", "REGISTRY", "Alpha", "Ctx", "alpha", "get"]
