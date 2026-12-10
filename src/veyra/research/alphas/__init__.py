"""The alpha library: importing this package registers every alpha in ``REGISTRY``."""

from veyra.research.alphas import (  # noqa: F401
    events,
    fundamental,
    microstructure,
    momentum,
    reversal,
    statarb,
)
from veyra.research.alphas.base import REDUNDANT_OF, REGISTRY, Alpha, Ctx, alpha, get

__all__ = ["REDUNDANT_OF", "REGISTRY", "Alpha", "Ctx", "alpha", "get"]
