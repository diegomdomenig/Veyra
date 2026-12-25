"""Relationship alphas (family B, docs/research_ideas.md section 3) built with
``veyra.research.relations``: one module per research area."""

import hashlib
from pathlib import Path

from veyra import config
from veyra.research import panel as P
from veyra.research import sources

# Tables every rx builder depends on: the builders work over the universe's ever-members
# (``links.common``), keyed by security id, and match names and CIKs through the identity
# tables, so an identity re-cut or a universe rebuild must give new folders.
IDENTITY = (
    "clean/ticker_map.parquet",
    "clean/security_master.parquet",
    "clean/sec/security_ciks.parquet",
)
# Inputs of the text builders (comp, sim, supply): the sections of the reports. They read no table
# of ``clean/links`` (recorded 2026-12-25), and must not follow the market caps that lie there
TEXT = ("clean/sec/text/*.parquet", "clean/sec/text/sections/*/*.parquet")


def stamp(module: str, inputs: tuple[str, ...] = ()) -> str:
    """Hash of the identity tables, the universe file, ``inputs`` (glob patterns under
    ``config.DATA_DIR``) and the code of ``module`` and what it imports (``sources.code``)."""
    universe = config.universe_path().relative_to(config.DATA_DIR).as_posix()
    h = hashlib.blake2b(digest_size=4)
    h.update(sources.files((universe, *IDENTITY, *inputs)).encode())
    h.update(sources.code((module,)).encode())
    return h.hexdigest()


def cache_dir(name: str, module: str, inputs: tuple[str, ...] = ()) -> Path:
    """Disk cache of an rx builder: ``<panel.research_dir()>/<name>_<panel end>_<stamp>``.

    The builders store tables over the universe's ever-members (``links.common``) up to the
    panel's end (``panel.DEV_END``), keyed by security id, so the universe size (the research
    directory), the window and :func:`stamp` (the identity tables, the universe, the
    builder's own inputs and its code) are all in the path: after an identity re-cut, a
    universe or table rebuild or a code change the builder writes a new folder and never
    reads the old one (left on disk: delete it by hand)."""
    return P.research_dir() / f"{name}_{P.DEV_END.isoformat()}_{stamp(module, inputs)}"
