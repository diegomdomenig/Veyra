"""Relationship alphas (family B, docs/research_ideas.md section 3) built with
``veyra.research.relations``: one module per research area."""

from pathlib import Path

from veyra.research import panel as P


def cache_dir(name: str) -> Path:
    """Disk cache of an rx builder: ``<panel.research_dir()>/<name>_<panel end>``.

    The builders store tables over the universe's ever-members (``links.common``) up to the
    panel's end (``panel.DEV_END``), so both are in the path: a cache built for another
    universe size or window is never read."""
    return P.research_dir() / f"{name}_{P.DEV_END.isoformat()}"
