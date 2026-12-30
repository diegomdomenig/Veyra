"""Build the alphas' own tables before a run of the library.

    python -m veyra.research.own_tables            all that is missing, one table after another
    python -m veyra.research.own_tables --list     the steps, and which are done
    python -m veyra.research.own_tables --only rx_comp rx_supply

The groups dx, rx and ix and some r2 ideas keep tables of their own on the disk, keyed by their
inputs and their code. Most are built by the first alpha that asks for one: in a run of the library
that happens in several workers at once, with up to ten GB each. The text graphs of ``rx_comp`` and
``rx_supply`` are never built by an alpha: their alphas fail until somebody runs the builder.

Each step runs in a process of its own. Tables that exist for the present inputs and code are
kept, so a run that was stopped goes on where it was; a step that is done is not started again
until an input or the code changes (``own_tables.json`` in the research folder). A step starts when
the memory it needs is free and is stopped when less than ``FLOOR`` GB are left; it is then tried
again when there is room (``TRIES`` times).

``own_tables_cover.json`` names a few hundred alphas that together ask for every table the groups
keep under a panel; the step of a group calls them. An alpha that is missing there costs nothing but
time: its table is built during the run.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import logging
import os
import subprocess
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from veyra import config
from veyra.research import panel, sources

log = logging.getLogger(__name__)

COVER = Path(__file__).with_name("own_tables_cover.json")
FLOOR = 3.0  # GB of the machine's memory that stay free
TRIES = 4
MAX_GB = 5.0  # private memory above which a process that calls alphas is replaced
AGAIN = 75  # its exit code
YEARS = range(2004, panel.DEV_END.year + 1)


@dataclass(frozen=True)
class Step:
    name: str
    gb: float  # memory it takes at its peak
    minutes: float
    what: str
    run: Callable[[], None]
    needs: tuple[str, ...] = ()


# --------------------------------------------------------------------------- the builders


def _shared() -> None:
    from veyra.research import fund, library, snapshot

    p = panel.cached()
    fund.build(p)
    snapshot.arrays(p)
    library._setup()


def _caps() -> None:
    from veyra.links import ownership

    ownership.quarter_mcaps()


def _own() -> None:
    from veyra.research.alphas.rx import _own_build as B

    B.build_positions()


def _sim(kind: str | None = None) -> None:
    from veyra.research.alphas.rx import _sim_build as B

    if kind:
        B.text_edges(kind)
    elif not all((B.CACHE / f"{n}.parquet").exists() for n in ("docs", "tok_bus", "tok_risk",
                                                                "tok_rd")):  # fmt: skip
        B._tokens()


def _comp() -> None:
    from veyra.research.alphas.rx import _comp_build as B

    if not B.MENTIONS.exists():
        B.build_mentions()


def _supply() -> None:
    from veyra.research.alphas.rx import _supply_build as B

    B.scan_all(YEARS)
    if not (B.OUT / B.LAST).exists():
        B.build_snapshots()


def _filing_measures() -> None:
    from veyra.research.alphas.dx import _ev2_filing

    _ev2_filing.measures()


def _plan_dates() -> None:
    from veyra.research.alphas.dx import _ev2_insider

    _ev2_insider.plan_dates()


def _fs88() -> None:
    from veyra.research.alphas.r2 import fu_structure as F

    F._fs88_switch()
    F._fs88_switch_in()


def _news_tables() -> None:
    from veyra.research import library
    from veyra.research.alphas.r2 import analyst_actions, news

    analyst_actions._bz_tables()
    news._nw73_tab(library._setup()[1])


def cover() -> dict[str, list[str]]:
    """Group -> the alphas whose calls build its tables."""
    return json.loads(COVER.read_text(encoding="utf-8"))


def _calls(group: str) -> None:
    """Call the group's alphas one after another; what they compute is not kept."""
    from veyra.research import library
    from veyra.research.alphas import REGISTRY

    p, ctx, _ = library._setup()
    keep = ctx.cached_keys()
    state = State(f"calls {group}")
    for n in cover()[group]:
        if n not in REGISTRY or state.done(n):
            continue
        t = time.monotonic()
        try:
            REGISTRY[n].fn(p, ctx)
        except Exception as e:  # noqa: BLE001 - its tables are then built in the run, or fail there
            log.warning("%s failed: %s: %s", n, type(e).__name__, str(e)[:300])
        else:
            state.set(n)
            log.info("%s: %.0f s", n, time.monotonic() - t)
        ctx.evict(keep)
        if library.private_gb() > MAX_GB:
            sys.exit(AGAIN)


def _step(name, gb, minutes, what, run, *needs) -> Step:
    return Step(name, gb, minutes, what, run, needs)


# Measured one at a time on 2026-12-24: rx_own, rx_sim_*, rx_comp, filing_measures, plan_dates;
# rx_supply in a run beside other work. The others are estimates.
STEPS: tuple[Step, ...] = (
    _step("shared", 4, 2, "fundamentals and 15:30 snapshot on the panel, styles, costs", _shared),
    # first: it writes a table in clean/links, which the names of the rx tables follow
    _step("market_caps", 5, 3, "company market caps on the quarter ends", _caps),
    _step("rx_own", 4, 1, "13F positions of every quarter", _own, "market_caps"),
    _step("rx_sim_words", 7, 3, "words of the annual reports", _sim, "market_caps"),
    *(_step(f"rx_sim_{k}", 4, 4, f"similar companies by text ({k})", lambda k=k: _sim(k),
            "rx_sim_words") for k in ("bus", "busbin", "risk", "rd")),
    _step("rx_comp", 3, 15, "competitors named in annual reports", _comp, "market_caps"),
    _step("rx_supply", 3, 75, "customers, suppliers and partners named in filings", _supply,
          "market_caps"),
    _step("filing_measures", 4, 3, "measures of the company-facts files", _filing_measures),
    _step("plan_dates", 1, 1, "dates of the insiders' trading plans", _plan_dates),
    _step("fs88", 5, 12, "items that move to another tag", _fs88),
    _step("news", 5, 5, "analyst actions and repeated news in the headlines", _news_tables),
    *(_step(f"calls_{g}", 6, 10, f"tables of the group {g}", lambda g=g: _calls(g), "shared",
            "rx_own") for g in ("ix", "px", "fn", "ev", "ev2", "fl", "r2")),
)  # fmt: skip


# --------------------------------------------------------------------------- what is done


CAPS = "clean/links/mcap_quarter_end.parquet"  # written by a step: no input, wherever it is listed


def tables() -> str:
    """The input tables of the alphas and the panel's file, as they are now (read anew at every
    call). The library's run stamps its rows with it (``library.TABLES_ENV``)."""
    from veyra.research import shared_inputs as si
    from veyra.research.alphas import rx
    from veyra.research.alphas.rx import _own_build

    files = {*si._patterns(), *rx.TEXT, *_own_build.OWN_INPUTS, "raw/sec/text/lm/*"} - {CAPS}
    h = hashlib.blake2b(digest_size=12)
    h.update(sources._files.__wrapped__(tuple(sorted(files)), config.DATA_DIR, (CAPS,)).encode())
    h.update(panel.cache_path().name.encode())
    return h.hexdigest()


@cache
def signature() -> str:
    """Everything a table can depend on: ``tables``, and the code of all alphas and of what they
    import."""
    from veyra.research import shared_inputs as si

    code = si._code(frozenset(si._alpha_modules())).hash
    return hashlib.blake2b(f"{tables()}|{code}".encode(), digest_size=12).hexdigest()


def open_steps() -> list[str]:
    """The steps that are not done for the present tables and code."""
    state = State()
    return [s.name for s in STEPS if not state.done(s.name)]


class State:
    """What is done, for the present inputs and code: one small file per kind of thing."""

    def __init__(self, what: str = "steps"):
        self.path = panel.research_dir() / "own_tables" / f"{what.replace(' ', '_')}.json"

    def _read(self) -> dict:
        with contextlib.suppress(OSError, ValueError):
            got = json.loads(self.path.read_text(encoding="utf-8"))
            if got["for"] == signature():
                return got["done"]
        return {}

    def done(self, name: str) -> bool:
        return name in self._read()

    def set(self, name: str, value=True) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        done = {**self._read(), name: value}
        tmp.write_text(json.dumps({"for": signature(), "done": done}), encoding="utf-8")
        os.replace(tmp, self.path)


# --------------------------------------------------------------------------- one after another


def _free() -> float:
    from veyra.research import library

    return library.free_gb()


def _peak() -> float:
    if os.name != "nt":
        return 0.0
    from veyra.lab import memory

    return memory.peak_gb(os.getpid())


def _kill(p: subprocess.Popen) -> None:
    """The process and those it started."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
    p.kill()
    p.wait()


def _env() -> dict[str, str]:
    """For the children: this copy of the code, whatever is installed, and few threads."""
    path = [str(sources.PKG_DIR.parent), os.environ.get("PYTHONPATH", "")]
    few = {"OPENBLAS_NUM_THREADS": "2", "POLARS_MAX_THREADS": "4", "PYTHONUTF8": "1"}
    return {**few, **os.environ, "PYTHONPATH": os.pathsep.join(x for x in path if x)}


def _guarded(cmd: list[str], gb: float, floor: float = FLOOR, wait: float = 3600.0) -> int | None:
    """Run ``cmd`` when ``gb`` + ``floor`` GB are free: its exit code, None when it was stopped
    for lack of memory (or never found room within ``wait`` seconds)."""
    t = time.monotonic()
    while _free() < gb + floor:
        if time.monotonic() - t > wait:
            log.warning("no %.0f GB free for an hour", gb + floor)
            return None
        time.sleep(2)
    p = subprocess.Popen(cmd, env=_env())
    try:
        while p.poll() is None:
            if (free := _free()) < floor:
                _kill(p)
                log.warning("stopped: only %.1f GB free", free)
                return None
            time.sleep(0.2)
    finally:
        if p.poll() is None:
            _kill(p)
    return p.returncode


def _child(name: str) -> list[str]:
    return [sys.executable, "-m", "veyra.research.own_tables", "--child", name]


def build(only: list[str] | None = None, child=_child) -> list[str]:
    """Run the steps that are not done, in order. Returns those that failed; the others go on
    without them, except those that need them."""
    names = [s.name for s in STEPS]
    if unknown := set(only or ()) - set(names):
        raise ValueError(f"no step {', '.join(sorted(unknown))}; there are {', '.join(names)}")
    failed: list[str] = []
    state = State()
    for s in STEPS:
        if (only and s.name not in only) or state.done(s.name):
            continue
        if bad := [n for n in s.needs if n in failed]:
            log.warning("%s left out: %s failed", s.name, ", ".join(bad))
            failed.append(s.name)
            continue
        t, tries = time.monotonic(), 0
        log.info("%s: %s (about %.0f GB, %.0f minutes)", s.name, s.what, s.gb, s.minutes)
        while True:
            code = _guarded(child(s.name), s.gb)
            if code == AGAIN:  # it goes on in a new process
                continue
            tries += 1
            if code is not None or tries == TRIES:
                break
        if code == 0:
            state.set(s.name, round(time.monotonic() - t))
            log.info("%s: done in %.0f s", s.name, time.monotonic() - t)
        else:
            failed.append(s.name)
            why = "no memory" if code is None else f"exit code {code}"
            log.error("%s failed (%s)", s.name, why)
    return failed


def main(argv: list[str] | None = None) -> int:
    a = argparse.ArgumentParser(prog="python -m veyra.research.own_tables")
    a.add_argument("--list", action="store_true")
    a.add_argument("--only", nargs="+", metavar="STEP")
    a.add_argument("--child", metavar="STEP", help=argparse.SUPPRESS)
    a = a.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", stream=sys.stdout)
    if config.HOLDOUT_OPEN:
        raise PermissionError("the tables of the library are built with the holdout closed")
    if a.child:
        t = time.monotonic()
        try:
            next(s for s in STEPS if s.name == a.child).run()
        finally:
            log.info("%s: %.0f s in this process, at most %.1f GB", a.child,
                     time.monotonic() - t, _peak())  # fmt: skip
        return 0
    if a.list:
        state = State()
        for s in STEPS:
            done = "done" if state.done(s.name) else "missing"
            print(f"{s.name:18s}{done:9s}{s.gb:4.0f} GB {s.minutes:4.0f} min  {s.what}")
        return 0
    log.info("tables for %s with the code of %s", config.DATA_DIR, sources.PKG_DIR)
    failed = build(a.only)
    if failed:
        log.error("not built: %s", ", ".join(failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
