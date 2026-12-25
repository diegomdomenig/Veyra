"""A copy of research's code and small tables for the daily build: ``python -m veyra_live freeze-research``.

The build of the norms runs ``src/veyra``, in which others work all day, and reads tables they rebuild. This command
puts both into ``data/live/research/<stamp>/``, builds three sessions of 2023 with them and with the version in use,
and switches only if the results are the same (or ``--accept``).

The code comes from the last commit (``git archive``), not from the working tree: a commit is whole and can be named
later, while the tree may hold a file somebody is halfway through. A commit that lags behind the tables on the disk shows
in the comparison, for the version in use reads those too.

The daily bars and the auctions, 2 GB, stay shared: they only grow, and the norms check them each morning.

**The other builds** (``supervise.EXTRAS``: links, events, private investors) read far more tables, and ran with research as it
was that day. Before research exchanges tables, ``python -m veyra_live.freeze keep LIST`` (a CSV file with a column ``path``,
below ``data/``) makes ``data/live/research/extras/``: the code of the last commit, or of ``--commit``, and a data folder that looks
like ``data/`` but keeps today's version of the listed files and of all beside them. Those are second names of the same
files (hard links), so they cost no space and outlive an exchange by renaming; the folders without a listed
file are junctions to the real ones. **Never delete it with a tool that follows junctions.** Once a file ``READY`` is in
it, those builds use it."""

from __future__ import annotations

import csv
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from datetime import date, datetime
from pathlib import Path

from .model import now
from .settings import LIVE, NY, ROOT

HERE = Path(__file__).resolve().parents[1]
CHECKED = date(2023, 2, 1), date(2023, 6, 15), date(2023, 11, 10)
APART = "live", "fix47", "ho_root"  # of ``data/``: not research's tables; ``live`` holds the view itself, so it would be endless
NEAR = 1e-6  # relative difference of two numbers that counts as none
FX = "DEXCAUS", "DEXJPUS", "DEXNOUS", "DEXSDUS", "DEXSZUS", "DEXUSAL", "DEXUSEU", "DEXUSUK"
TABLES = (  # 74 MB, 28 of them the universe
    "clean/ticker_map.parquet", "clean/security_master.parquet", "clean/derived_adjustments.parquet",
    "clean/sec/security_ciks.parquet", "clean/sec/fundamentals.parquet", "clean/sec/fsds/class_shares.parquet",
    "clean/sec/fsds/class_map.parquet", "universe/top2000.parquet",
    *(f"raw/macro/fred/{s}/observations.json.gz" for s in FX),
)  # fmt: skip
USED = ("clean.identity", "clean.names", "clean.prices", "ingest.bulk", "ingest.grouped_daily", "intraday.trades",
        "qa.nyse_calendar", "research.intraday.r3_ref", "research.panel", "sec.fundamentals", "sec.fsds", "sec.insider",
        "universe")  # fmt: skip


def _home() -> Path:
    return LIVE / "research"


def current() -> Path | None:
    """The folder of the version in use, None if research was never frozen."""
    try:
        name = (_home() / "current").read_text(encoding="utf8").strip()
    except OSError:
        return None
    return _home() / name if name else None


def env(version: Path | None) -> dict[str, str]:
    """The environment in which Python finds that version of research (None: the one others work on)."""
    e = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "VEYRA_DATA_DIR", "VEYRA_HOLDOUT", "VEYRA_UNIVERSE_SIZE")}
    e["VEYRA_ROOT"] = str(ROOT)
    if version:
        e |= {"PYTHONPATH": str(version / "src"), "VEYRA_DATA_DIR": str(version / "data")}
    return e


def extras_env() -> dict[str, str]:
    """The environment of the builds after the norms: what ``keep`` has kept, or research as it is now."""
    v = _home() / "extras"
    if not (v / "READY").exists():
        return env(None)
    return env(v)


def _view(real: Path, to: Path, listed: set[str], base: Path) -> None:
    """``to`` looks like ``real``; see the module's text."""
    from _winapi import CreateJunction

    to.mkdir(parents=True)
    for x in sorted(real.iterdir()):
        rel = x.relative_to(base).as_posix()
        if rel.split("/")[0] in APART or rel.startswith("backup"):
            continue
        if x.is_file():
            if x.suffix == ".parquet":  # research writes these anew and renames them, never into the old one
                os.link(x, to / x.name)
            else:
                shutil.copy2(x, to / x.name)
        elif os.path.isjunction(x) or not any(p.startswith(f"{rel}/") for p in listed):
            CreateJunction(str(x.resolve()), str(to / x.name))
        else:
            _view(x, to / x.name, listed, base)


def keep(listed: set[str], commit: str = "HEAD") -> Path:
    """Make ``extras``, without ``READY``. ``listed``: files below ``data/`` that research is about to exchange."""
    v, data = _home() / "extras", ROOT / "data"
    if v.exists():
        raise SystemExit(f"{v} is there already: look at it, and rename it first")
    if lost := [p for p in listed if not (data / p).exists()]:
        print(f"{len(lost)} of the list are new files, which are not kept: {sorted(lost)[:5]}")
    tmp = _home() / "extras.tmp"
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True).stdout  # noqa: E731
    commit = git("rev-parse", commit).decode().strip()
    tmp.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(git("archive", commit, "src/veyra"))) as t:
        t.extractall(tmp, filter="data")
    _view(data, tmp / "data", listed, data)
    about = {"commit": commit, "kept_at": now().isoformat(timespec="seconds"), "files": len(listed)}
    (tmp / "about.json").write_text(json.dumps(about, indent=1), encoding="utf8")
    tmp.rename(v)
    return v


def _python(version: Path | None, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "veyra_live.freeze", *args], cwd=cwd or HERE, env=env(version),
                          capture_output=True, text=True, encoding="utf8", errors="replace", timeout=900)  # fmt: skip


def broken(version: Path | None, cwd: Path | None = None) -> str:
    """Why that version cannot be used, "" if it loads and has its tables."""
    if version and not version.is_dir():
        return "its folder is missing"
    try:
        p = _python(version, "loads", str(version or ""), cwd=cwd)
    except (OSError, subprocess.SubprocessError) as e:
        return type(e).__name__
    return "" if not p.returncode else (p.stderr.strip().splitlines() or ["?"])[-1][:200]


def usable(cwd: Path | None = None) -> tuple[Path | None, str]:
    """The version to build with, and what the owner must know about it."""
    v = current()
    if v is None:
        return None, "research is not frozen: the norms are built with the code others work on (freeze-research)"
    if why := broken(v, cwd):
        return None, f"the frozen research {v.name} does not load ({why}): the norms are built with the code others work on"
    return v, ""


def _copy(version: Path) -> dict:
    """Fill ``version`` with the last commit's code and the tables of now."""
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True).stdout  # noqa: E731
    commit = git("rev-parse", "HEAD").decode().strip()
    with tarfile.open(fileobj=io.BytesIO(git("archive", commit, "src/veyra"))) as t:
        t.extractall(version, filter="data")
    sizes = {}
    for name in TABLES:
        to = version / "data" / name
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / "data" / name, to)
        sizes[name] = [to.stat().st_size, f"{datetime.fromtimestamp(to.stat().st_mtime, NY):%Y-%m-%d %H:%M}"]
    about = {"commit": commit, "frozen_at": now().isoformat(timespec="seconds"), "tables": sizes}
    (version / "about.json").write_text(json.dumps(about, indent=1), encoding="utf8")
    return about


def differences(a, b) -> list[str]:
    """Where two tables of norms are not the same, a line per column."""
    import polars as pl

    out = []
    if lost := set(a["security_id"]) ^ set(b["security_id"]):
        out.append(f"{len(lost)} names are in one only: {sorted(lost)[:5]}")
    if set(a.columns) != set(b.columns):
        out.append(f"columns in one only: {sorted(set(a.columns) ^ set(b.columns))}")
    j = a.join(b, on="security_id", suffix="_new")
    for c in (c for c in a.columns if c in b.columns and c != "security_id"):
        x, y = pl.col(c), pl.col(f"{c}_new")
        same = x.eq_missing(y)
        if a.schema[c].is_float():
            same = same | ((x - y).abs() <= NEAR * pl.max_horizontal(x.abs(), y.abs())).fill_null(False)
        if (d := j.filter(~same)).height:
            out.append(f"{c}: {d.height} differ, " + ", ".join(
                f"{t} {p} -> {q}" for t, p, q in d.select("ticker", c, f"{c}_new").head(5).iter_rows()))  # fmt: skip
    return out


def run(accept: bool = False) -> int:
    """Freeze, compare, switch. Returns the exit code."""
    import polars as pl

    old, new = current(), _home() / f"{now().astimezone(NY):%Y%m%d-%H%M%S}"
    if old and (why := broken(old)):
        print(f"the version in use, {old.name}, does not load ({why}): comparing with the code others work on")
        old = None
    about = _copy(new)
    print(f"{new.name}: commit {about['commit'][:8]}, tables {sum(s for s, _ in about['tables'].values()) / 1e6:.0f} MB")
    if why := broken(new):
        print(f"NOT SWITCHED: it does not load: {why}")
        return 1
    bad = 0
    with tempfile.TemporaryDirectory(prefix="freeze") as tmp:
        for day in CHECKED:
            x = []
            for tag, v in (("old", old), ("new", new)):
                path = Path(tmp) / f"{day}-{tag}.parquet"
                p = _python(v, "table", str(day), str(path))
                if p.returncode:
                    print(f"NOT SWITCHED: {day} cannot be built with the {tag} version:\n{p.stderr[-1500:]}")
                    return 1
                x.append(pl.read_parquet(path))
            diff = differences(*x)
            bad += len(diff)
            print(f"{day}: {x[1]['member'].sum()} members, " + ("no difference" if not diff else "DIFFERENT"))
            print("".join(f"  {line}\n" for line in diff), end="")
    if bad and not accept:
        print("NOT SWITCHED. If these differences are wanted: freeze-research --accept")
        return 1
    tmp = _home() / "current.tmp"
    tmp.write_text(new.name, encoding="utf8")
    tmp.replace(_home() / "current")
    print(f"in use from the next build on: {new.name} (before: {old.name if old else 'the code others work on'})")
    return 0


def _loads(version: str) -> None:
    """In the version's environment: everything the build imports comes from there, and its tables exist."""
    import importlib

    import veyra
    from veyra import config

    for m in USED:
        importlib.import_module(f"veyra.{m}")
    if version and Path(version).resolve() not in Path(veyra.__file__).resolve().parents:
        raise SystemExit(f"the code comes from {veyra.__file__}")
    if lost := [t for t in TABLES if not (config.DATA_DIR / t).exists()]:
        raise SystemExit(f"tables are missing: {lost}")


def _table(day: str, path: str) -> None:
    """The norms of a session of 2023 from files alone, for the comparison. Writes nothing else."""
    from . import norms

    if not date(2012, 1, 1) <= date.fromisoformat(day) < date(2024, 1, 1):
        raise SystemExit("only sessions before 2024")
    norms.MARKET = norms.NORMS = Path(path).with_suffix("")
    x, _ = norms.make(date.fromisoformat(day), live=False)
    x.write_parquet(path)


def _keep(file: str, commit: str = "HEAD") -> None:
    with open(file, encoding="utf8", newline="") as f:
        print(keep({x["path"] for x in csv.DictReader(f)}, commit))


if __name__ == "__main__":
    {"loads": _loads, "table": _table, "keep": _keep}[sys.argv[1]](*sys.argv[2:])
