"""Copies of the journal, which is the only record of what we hold for whom and until when; and room on the disk.

``mend`` runs before the journal is opened, ``save`` before a session's first round and after its last."""

from __future__ import annotations

import logging
import re
import shutil
import sqlite3
import time
from contextlib import closing
from datetime import datetime, timedelta
from pathlib import Path

from .model import now
from .settings import LIVE, NY

log = logging.getLogger(__name__)

KEEP = 30  # days of which the last copy stays
NEWEST = 5  # copies that stay besides: a program that ends and starts all day must not push the good days out
LOW = 2 * 10**9  # bytes free on the disk: less is an alert
OLD = timedelta(days=30)  # after that a copy of the program goes
LAST = 5  # but never the newest ones
NAME = re.compile(r"\d{8}-\d{6}")


def problem(path: Path, tries: int = 3) -> str:
    """What is wrong with a journal, "" if nothing. A file that is not there has no fault, and one that only cannot
    be opened just now (a virus scanner, another program) is not damaged."""
    if not path.exists():
        return ""
    try:
        with closing(sqlite3.connect(path, timeout=10)) as db:
            said = db.execute("pragma integrity_check").fetchone()[0]
            if said != "ok":
                return str(said).splitlines()[0][:200]
            db.execute("select 1 from orders limit 1").fetchone()
            db.execute("select 1 from lots limit 1").fetchone()
    except sqlite3.OperationalError as e:
        if re.search("locked|busy|unable to open", str(e)):
            return ""
        if tries > 1 and "no such table" not in str(e):
            time.sleep(1)
            return problem(path, tries - 1)
        return "it is empty" if not path.stat().st_size else str(e)
    except sqlite3.Error as e:
        return str(e) or type(e).__name__
    return ""


def _folder() -> Path:
    return LIVE / "backup"


def copies(path: Path) -> list[Path]:
    """The copies of this journal, newest first."""
    return sorted(_folder().glob(f"{path.parent.name}-*.sqlite"), reverse=True)


def save(path: Path) -> Path | None:
    """A copy that is known to be good, while others may be writing. None: there is no journal yet."""
    if not path.exists():
        return None
    _folder().mkdir(parents=True, exist_ok=True)
    new = _folder() / f"{path.parent.name}-{now().astimezone(NY):%Y%m%d-%H%M%S}.sqlite"
    tmp = new.with_suffix(".tmp")
    try:
        with closing(sqlite3.connect(path, timeout=10)) as a, closing(sqlite3.connect(tmp)) as b:
            a.backup(b)
            b.execute("pragma journal_mode=delete")  # one file, not three
        if why := problem(tmp):
            raise sqlite3.DatabaseError(f"the copy is not good: {why}")
        tmp.replace(new)
    finally:
        tmp.unlink(missing_ok=True)
    _thin(copies(path))
    return new


def _thin(all_: list[Path]) -> None:
    last: dict[str, Path] = {}
    for x in all_:  # newest first
        last.setdefault(x.stem.split("-")[1], x)
    keep = {*all_[:NEWEST], *list(last.values())[:KEEP]}
    for x in all_:
        if x not in keep:
            x.unlink(missing_ok=True)


def mend(path: Path) -> str:
    """Before the start: a damaged journal is put aside and the newest good copy takes its place. Returns what the
    owner must know, "" if all is well."""
    if not (why := problem(path)):
        if not path.exists() and (c := copies(path)):
            return f"there is no journal, though there was one ({c[0].name}): starting with an empty one"
        return ""
    aside = path.parent / "damaged" / f"{now().astimezone(NY):%Y%m%d-%H%M%S}"
    aside.mkdir(parents=True, exist_ok=True)
    for x in (path, *(path.with_name(path.name + e) for e in ("-wal", "-shm"))):
        if x.exists():
            shutil.move(x, aside / x.name)
    for c in copies(path):
        if not problem(c):
            shutil.copy2(c, path)
            return (f"the journal was damaged ({why}): the copy {c.name} is used. What was ordered after it is "
                    "unknown to us, so positions may differ")  # fmt: skip
    return f"the journal was damaged ({why}) and there is no good copy: starting with an empty one"


def room() -> str:
    """Is the disk filling up? "" if not."""
    free = shutil.disk_usage(LIVE if LIVE.exists() else LIVE.anchor).free
    return f"the disk has only {free / 1e9:.1f} GB left" if free < LOW else ""


def tidy(using: Path | None = None) -> list[str]:
    """Delete our own old copies of the program: folders of ``data/live/code`` named by the time they were made."""
    code, gone = LIVE / "code", []
    ours = [x for x in code.iterdir() if x.is_dir() and not x.is_junction() and NAME.fullmatch(x.name)] if code.exists() else []
    before = now().astimezone(NY).replace(tzinfo=None) - OLD
    for x in sorted(ours, reverse=True)[LAST:]:
        if x != using and datetime.strptime(x.name, "%Y%m%d-%H%M%S") < before:
            shutil.rmtree(x, ignore_errors=True)
            gone.append(x.name)
    return gone
