"""Who trades each stock, and which nobody lends, as ``build_flow.py`` left it: for the program that trades.

=======  ================================  ===========================================================================
part     file in ``data/live/flow``        without it
=======  ================================  ===========================================================================
share    ``share/<session>.parquet``       no ST-02: the part of private investors in the volume of the last 20 sessions
listed   ``listed/<session>.json``         no LD-12, no ST-02: the names on Reg SHO's threshold list
=======  ================================  ===========================================================================

As in ``facts_tables.py`` every file belongs to one session, and a part that is missing is None, never empty, with a remark for
the owner. In ``share`` a name is missing whose volume cannot be told apart; the rule then does not trade it.
"""

from __future__ import annotations

import json
import logging
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import polars as pl

from .settings import LIVE

log = logging.getLogger(__name__)

FOLDER = LIVE / "flow"


@dataclass(frozen=True)
class Flow:
    share: Mapping[str, float] | None = None  # by security id
    listed: frozenset[str] | None = None  # security ids
    remarks: tuple[str, ...] = ()


def path(part: str, session: date) -> Path:
    return FOLDER / part / f"{session}.{'json' if part == 'listed' else 'parquet'}"


def _share(session: date) -> dict[str, float]:
    if (of := pl.read_parquet_metadata(file := path("share", session)).get("session")) != str(session):
        raise ValueError(f"it is the table of {of}")
    return dict(pl.read_parquet(file).select("security_id", "share").iter_rows())


def _listed(session: date) -> frozenset[str]:
    x = json.loads(path("listed", session).read_text(encoding="utf-8"))
    if x["session"] != str(session):
        raise ValueError(f"it is the list of {x['session']}")
    return frozenset(x["listed"])


def load(session: date) -> Flow:
    """Never raises: what cannot be read costs only its own trades."""
    parts = {"share": (_share, "no ST-02: the table of private investors"), "listed": (_listed, "no LD-12, no ST-02: the threshold list")}
    got, remarks = {}, []
    for part, (read, off) in parts.items():
        try:
            got[part] = read(session)
        except Exception as e:  # noqa: BLE001 - the other trades go on
            log.warning("%s of %s: %s: %s", part, session, type(e).__name__, e)
            why = "not built" if isinstance(e, FileNotFoundError) else f"{type(e).__name__}: {e}"
            remarks.append(f"{off} for {session}: {why}")
    return Flow(**got, remarks=tuple(remarks))
