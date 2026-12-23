"""What the event trades need from before the session, as ``build_facts.py`` left it: for the program that trades.

========  ===============================  =========================================================================
part      file in ``data/live``            without it
========  ===============================  =========================================================================
pins      ``pinned/<session>.parquet``     no UD-03
brokers   ``facts/brokers/<session>``      no EV129
paid      ``facts/paid/<session>``         EV34 knows a change only where the headline has both amounts
papers    ``facts/papers/<session>.json``  no LW-01 and no FI-13: they need the releases and reports of the weeks before
========  ===============================  =========================================================================

Every file belongs to one session. A part that is missing is None, never empty, and has a remark for the owner.
"""

from __future__ import annotations

import json
import logging
from collections.abc import Collection, Mapping
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import polars as pl

from . import facts_pinned
from .facts_pinned import Pin
from .settings import LIVE

log = logging.getLogger(__name__)

FOLDER = LIVE / "facts"
BROKERS = {"security_id": pl.String, "broker": pl.String}
PAID = {"security_id": pl.String, "ex": pl.Date, "usd": pl.Float64}


@dataclass(frozen=True)
class Tables:
    pins: dict[str, Pin] | None = None
    brokers: Mapping[str, Collection[str]] | None = None  # with a headline on the name in the 252 sessions before
    paid: list[tuple[str, date, float]] | None = None  # for ``facts.paid_by``
    papers: bool = False  # the releases and reports of the weeks before have been read
    remarks: tuple[str, ...] = ()


def path(part: str, session: date) -> Path:
    return FOLDER / part / f"{session}.{'json' if part == 'papers' else 'parquet'}"


def _brokers(session: date) -> dict[str, set[str]]:
    x = pl.read_parquet(path("brokers", session)).group_by("security_id").agg("broker")
    return {i: set(b) for i, b in x.iter_rows()}


def _paid(session: date) -> list[tuple[str, date, float]]:
    return pl.read_parquet(path("paid", session)).select(list(PAID)).rows()


def _papers(session: date) -> bool:
    x = json.loads(path("papers", session).read_text(encoding="utf-8"))
    if x["lacks"]:
        raise ValueError(x["lacks"])
    return True


def load(session: date) -> Tables:
    """Never raises: what cannot be read costs only its own trade."""
    parts = {
        "pins": (facts_pinned.load, "no UD-03: the table of pinned stocks"),
        "brokers": (_brokers, "no EV129: the table of brokers"),
        "paid": (_paid, "EV34 goes by the amounts in the headline alone: the table of last dividends"),
        "papers": (_papers, "no LW-01 and no FI-13: the releases and reports of the last weeks"),
    }
    got, remarks = {}, []
    for part, (read, off) in parts.items():
        try:
            got[part] = read(session)
        except Exception as e:  # noqa: BLE001 - the other trades go on
            log.warning("%s of %s: %s: %s", part, session, type(e).__name__, e)
            why = "not built" if isinstance(e, FileNotFoundError) else f"{type(e).__name__}: {e}"
            remarks.append(f"{off} for {session}: {why}")
    return Tables(**got, remarks=tuple(remarks))
