"""Cross-process limits for research runs on one machine.

An evaluation process peaks at about 4.5 GB of private memory on the top-2000 panel
(measured 2026-12-17 on two-way evaluations; about 9 GB before the speed work). The panel,
the derived arrays and the forward rank indexes are memory-mapped read-only on top of that,
shared by every process through the page cache. Several research sessions (people or
agents) running evaluations at once must not exhaust memory, so a process takes one of
``slots()`` slots before it loads the panel and keeps it until it exits. The default, 2,
fits the about 15 GB the machine has free with a 2 GB margin. A slot is an OS lock on a small file, so a crashed
process frees its slot automatically.

``registry_lock()`` serialises writes to the trial registry (read-modify-write of parquet
files), which several processes may finish at the same moment.

Set ``VEYRA_EVAL_SLOTS`` to change the number of slots (default 2).
"""

from __future__ import annotations

import contextlib
import logging
import os
import sys
import time
from pathlib import Path

from veyra import config

log = logging.getLogger(__name__)

LOCK_DIR = config.DATA_DIR / "research" / "locks"
DEFAULT_SLOTS = 2

_held = None  # the file object of this process's slot, kept open until exit

if sys.platform == "win32":
    import msvcrt

    def _try_lock(fh) -> bool:
        try:
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            return True
        except OSError:
            return False

    def _unlock(fh) -> None:
        fh.seek(0)
        msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)

else:
    import fcntl

    def _try_lock(fh) -> bool:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError:
            return False

    def _unlock(fh) -> None:
        fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def slots() -> int:
    return max(1, int(os.environ.get("VEYRA_EVAL_SLOTS", DEFAULT_SLOTS)))


def _open(path: Path):
    """The lock file, open. It stays empty: Windows locks a byte past the end too, and writing
    one failed when another process had just made the file and locked it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return open(path, "a+b")  # noqa: SIM115 - held open for the life of the lock


def acquire_slot(poll: float = 5.0) -> int:
    """Block until one of the evaluation slots is free and hold it until the process exits.
    Idempotent within a process. Returns the slot number."""
    global _held
    if _held is not None:
        return _held[1]
    n = slots()
    waited = False
    while True:
        for i in range(n):
            fh = _open(LOCK_DIR / f"eval_slot_{i}.lock")
            if _try_lock(fh):
                _held = (fh, i)
                if waited:
                    log.info("slots: got evaluation slot %d of %d", i, n)
                return i
            fh.close()
        if not waited:
            log.info("slots: all %d evaluation slots busy, waiting", n)
            waited = True
        time.sleep(poll)


@contextlib.contextmanager
def registry_lock(poll: float = 0.2, timeout: float = 600.0, name: str = "registry"):
    """Exclusive lock around a read-modify-write of the trial registry. ``name`` picks
    another lock file (``<name>.lock``) for an independent resource, such as the cf view
    log (``views``), which may be written while the registry lock is held. Not reentrant:
    a process holding a lock must not take the same one again."""
    fh = _open(LOCK_DIR / f"{name}.lock")
    t0 = time.monotonic()
    while not _try_lock(fh):
        if time.monotonic() - t0 > timeout:
            fh.close()
            raise TimeoutError("registry lock not released in time")
        time.sleep(poll)
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            _unlock(fh)
        fh.close()
