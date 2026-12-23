"""Which companies are linked, for ``decide_peers.py``: what ``build_links.py`` made for one session, read and checked.

A file ``data/live/links/<session>.parquet`` has a row for each pair of a source, whose news moves others, and a peer:
``beta``, the slope of the peer's daily residual returns on the source's over 60 sessions; ``text``, whether the peer is
one of the ten nearest by the text of the annual reports; ``kinds``, the lists of ``KINDS`` that have the peer among the
source's fifteen nearest. Beside them stands, for every list, when it was known and the last session on which
research would still use it.

**A list past its last session does not count**, however the file came to have it: without the text list LL25 and
LL21 have no peers, and L-04 needs two lists that are left. ``Links.alerts`` says so, and ``WARN`` days ahead.
"""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import NamedTuple

import polars as pl

from .settings import LIVE

LINKS = LIVE / "links"
KINDS = ("text", "cover", "news", "owners", "corr", "supplier", "customer", "tech")
NAMES = {
    "text": "similar annual reports", "cover": "same brokers", "news": "named together in the news",
    "owners": "same funds", "corr": "most correlated", "supplier": "suppliers", "customer": "customers",
    "tech": "similar patents",
}  # fmt: skip
LEAST = 2  # lists that must have a pair for L-04
WARN = 10  # days before a list expires
OLD = 5  # days: an older file is no substitute for the session's own


class NoLinks(RuntimeError):
    """There is no file of links that may be used: LL25, LL21 and L-04 are off."""


class Link(NamedTuple):
    peer: str  # security id
    beta: float  # NaN: too few sessions
    kinds: tuple[str, ...]


@dataclass(frozen=True)
class Links:
    session: date
    text: Mapping[str, tuple[Link, ...]] = field(default_factory=dict)  # the ten nearest by text, by source
    both: Mapping[str, tuple[Link, ...]] = field(default_factory=dict)  # those in at least ``LEAST`` lists
    alerts: tuple[str, ...] = ()


def path(session: date, folder: Path | None = None) -> Path:
    return (folder or LINKS) / f"{session}.parquet"


def grouped(rows: pl.DataFrame, kinds: tuple[str, ...] = KINDS) -> tuple[dict, dict]:
    """``Links.text`` and ``Links.both`` from the rows of a file, counting only the lists ``kinds``."""
    text, both, count = defaultdict(list), defaultdict(list), "text" in kinds
    for src, dst, beta, near, has in rows.select("src", "dst", "beta", "text", "kinds").iter_rows():
        x = Link(dst, beta, tuple(k for k in has if k in kinds))
        if near and count:
            text[src].append(x)
        if len(x.kinds) >= LEAST:
            both[src].append(x)
    return {k: tuple(v) for k, v in text.items()}, {k: tuple(v) for k, v in both.items()}


def load(session: date, folder: Path | None = None) -> Links:
    """The links of ``session``. If they were not made, those of a session at most ``OLD`` days before, with
    an alert: betas over 60 sessions hardly change in one."""
    folder, alerts = folder or LINKS, []
    for d in range(OLD + 1):
        day = session - timedelta(days=d)
        try:
            meta = pl.read_parquet_metadata(path(day, folder))
            rows = pl.read_parquet(path(day, folder))
            lists = {k: date.fromisoformat(v["last"]) for k, v in json.loads(meta["lists"]).items()}
            if meta["session"] != str(day):
                raise ValueError(f"it holds the links of {meta['session']}")
        except FileNotFoundError:
            continue
        except (OSError, KeyError, ValueError, pl.exceptions.PolarsError) as e:
            alerts.append(f"the links of {day} cannot be read: {e}")
            continue
        break
    else:
        raise NoLinks("; ".join([f"no links for {session}: run python -m veyra_live.build_links", *alerts]))
    if day != session:
        alerts.append(f"the links of {session} were not made, those of {day} are used")
    for k in KINDS:
        if k not in lists or lists[k] < session:
            alerts.append(f"the list '{NAMES[k]}' ({k}) is not there or has expired and does not count"
                          + (": no LL25, no LL21, no LD-12" if k == "text" else ""))  # fmt: skip
        elif (lists[k] - session).days <= WARN:
            alerts.append(f"the list '{NAMES[k]}' ({k}) expires after {lists[k]}")
    good = tuple(k for k in KINDS if k in lists and lists[k] >= session)
    if len(good) < LEAST:
        alerts.append(f"fewer than {LEAST} lists are left: no L-04")
    alerts += json.loads(meta.get("failed", "[]"))  # what the build could not do
    return Links(session, *grouped(rows, good), tuple(alerts))
