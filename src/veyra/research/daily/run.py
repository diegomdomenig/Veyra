"""The frozen daily book from the command line.

    python -m veyra.research.daily history --out FOLDER
        all books in both ways of trading on 2012-2023
    python -m veyra.research.daily today 2023-06-15 --book P5
        what the book holds and orders on that day, decided with what was known then
    python -m veyra.research.daily holdout --yes --approved "who, when"
        one look at 2024-2026

**After 2023** nothing runs by itself: ``context``, which every command begins with, refuses a panel that
goes on after 2023, and only ``holdout`` opens it, in a process and a data root of its own (as
``lab.holdout``), after it has written the look into ``docs/alpha_research/holdout_log.md``: a row before
anything is computed, and one with the results before anything is printed.

**Any last day.** ``today`` reads row t of everything; row t depends on nothing later (the tests cut the
data to show it), so a panel that goes on and one that ends on that day give the same. ``--own-panel``
builds the one that ends there. With ``--held FILE`` (csv: security_id, shares) the order starts from
what an account really holds, else from what the book would hold had it traded since 2012.
"""

from __future__ import annotations

import argparse
import gc
import json
import os
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import factors, panel, risk
from veyra.research.daily import book, scores, simulate
from veyra.research.daily import market as mk

LOG = config.PROJECT_ROOT / "docs" / "alpha_research" / "holdout_log.md"
ROOT = "ho_book"  # the data root with the years after 2023, under the data folder (``lab.holdout``)
ROOM = 6.0  # GB that must be free for it
MARGIN = 5  # sessions traded before the first counted one
FLAT = 0.01  # the fee a year of the ``auction`` way, as in the lab
BOOKS = ("P0", "P5", "P6")
HOLDOUT = {"2024-26": (2024, 2026)}

_open = False  # set by ``opened``, after the look was written down


# --------------------------------------------------------------------------- may this run?


def allowed(p) -> None:
    """Raises ``PermissionError`` for a panel that goes on after 2023, unless the look was logged."""
    last = np.asarray(p.dates[-1]).astype("datetime64[D]")
    if last > np.datetime64(config.SEALED_END) and not _open:
        raise PermissionError(
            f"the panel ends on {last}, after {config.SEALED_END}: that is a look at the holdout. "
            "Start it with 'python -m veyra.research.daily holdout --yes --approved TEXT'"
        )


def opened(log: Path, approved: str, what: str) -> None:
    """Writes the look into ``log``; only then may this process read past 2023."""
    global _open
    from veyra.lab.holdout import append

    if not config.HOLDOUT_OPEN:
        raise PermissionError("the holdout is closed: start this with the command 'holdout'")
    if not approved.strip():
        raise ValueError("--approved is empty: who allowed this look?")
    if not log.exists():
        raise FileNotFoundError(f"no log at {log}: nothing is computed without one")
    append(log, _row(what, approved))
    _open = True


def _row(text: str, approved: str) -> str:
    cells = (
        str(date.today()),
        text,
        "returns of the frozen daily book 2024-2026",
        "**yes**",
        approved,
    )
    return "| " + " | ".join(" ".join(c.replace("|", "/").split()) for c in cells) + " |"


# --------------------------------------------------------------------------- everything of one way


class Hollow(ValueError):
    """An input that stops or has a hole. Its text holds no result, so a look may show it."""


def there(what: str, known: np.ndarray, universe: np.ndarray, dates: np.ndarray) -> None:
    """Raises ``Hollow`` when ``known`` (T, N) has a year whose best day covers less than half of what the
    usual year's does: a table that ends early gives a book that is quietly another one."""
    share = (known & universe).sum(axis=1) / np.maximum(universe.sum(axis=1), 1)
    year = dates.astype("datetime64[Y]").astype(int) + 1970
    best = {int(y): share[year == y].max() for y in np.unique(year) if (year == y).sum() >= 60}
    if best and (
        few := [str(y) for y, b in best.items() if b < np.median(list(best.values())) / 2]
    ):
        raise Hollow(f"{what} is missing for most stocks in {', '.join(few)}")


def context(way: str, p=None):
    """The context of a way to trade, on the research panel or ``p``."""
    p = panel.cached() if p is None else p
    allowed(p)
    start = max(p.index(panel.IS_START) - scores.WARMUP, 0)
    return mk.CONTEXT[way](p, start_row=start, persist=True)


def first_row(p) -> int:
    return p.index(panel.IS_START) - MARGIN


def warm(ctx) -> None:
    """The market caps of a new panel take the most memory: they are made before all else."""
    factors.exposure(ctx, "size")
    ctx.evict(set())
    gc.collect()
    risk.exposure(ctx, "size", ctx.style_lag)
    ctx.evict(set())
    gc.collect()


def made(ctx, way: str, out: Path | None = None, version: int = scores.VERSION
         ) -> tuple[np.ndarray, book.Groups, mk.Market]:  # fmt: skip
    """(score, groups, market) on the rows of the book. ``out``: a folder that keeps the raw scores; they
    are taken from there when they were made before (the caller sees to it that they are of this panel)."""
    allowed(ctx.p)
    if out is None:
        with tempfile.TemporaryDirectory(prefix="daily_book_") as own:
            return made(ctx, way, Path(own), version)
    first, members = first_row(ctx.p), scores.VERSIONS[version]
    warm(ctx)
    files = {m.name: out / f"{way}_{m.name}.npy" for m in members}
    for m in members:  # (one by one and out of memory: the larger ones take 2 GB)
        if not files[m.name].exists():
            np.save(files[m.name], m.score(ctx))
            ctx.evict(set())
            gc.collect()
    dates, mix = ctx.p.dates[first:], book.Mix(groups := book.Groups.of(ctx, first), members)
    for name, f in files.items():
        raw = np.load(f)
        there(name, np.isfinite(raw[first:]), groups.universe, dates)
        mix.add(name, raw)
        del raw
    x = mix.mean()
    del mix
    got = mk.market(ctx, first, way)
    for k in ("price", "fill"):
        there(k, np.isfinite(getattr(got, k)), groups.universe, dates)
    late = dates >= mk.KNOWN_FROM
    there("what is hard to borrow", got.hard[late], groups.universe[late], dates[late])
    return x, groups, got


def a_book(name: str, way: str, x: np.ndarray, g: book.Groups, m: mk.Market, capital: float):
    """P0, P5 or P6. In the executable way P5 and P6 open no short that is hard to borrow. P0 only shows
    what the scores say, so it knows no such rule."""
    hard = m.hard if way == "executable" else None
    if name == "P0":
        return book.Full(x)
    if name == "P5":
        return book.Few(x, g, hard)
    return book.Band(x, g, m.r, m.dates, m.s2, m.spread, m.impact, capital, hard)


def traded(name: str, way: str, x, g, m, capital: float | None = None, **how) -> simulate.Result:
    """A book simulated as the page says: P0 in parts of shares, the others in whole ones; fees by name in
    the executable way, 1% a year in the auction way."""
    capital = capital or mk.CAPITAL[name]
    how = {"fee": None if way == "executable" else FLAT} | how
    if name == "P0":
        how = {"whole": False, "least": 0.0} | how
    return simulate.simulate(a_book(name, way, x, g, m, capital), m, capital, **how)


# --------------------------------------------------------------------------- text


def line(name: str, s: dict) -> str:
    """One book in two lines."""
    sh = "  ".join(f"{k} {a:.2f} > {b:.2f}" for k, (a, b) in s["sharpe"].items())
    years = " ".join(f"{y % 100}: {100 * b:.1f}" for y, (_, b) in s["years"].items())
    return (
        f"{name:<28} Sharpe {sh} | {100 * s['gross']:.1f} > {100 * s['net']:.1f}% a year, costs "
        f"{100 * s['cost']:.2f}, fees {100 * s['fee']:.2f}, volatility {100 * s['vol']:.1f}% | turnover "
        f"{100 * s['turnover']:.0f}%, {s['orders']:.0f} orders, {s['names']:.0f} names, held "
        f"{100 * s['held']:.0f}% | worst fall {100 * s['worst fall']:.1f}%\n"
        f"{'':<28} net % by year {years}"
    )


def history(ways, out: Path, version: int = scores.VERSION) -> dict:
    """All books in ``ways`` on 2012-2023, printed and written to ``out``."""
    got = {}
    for way in ways:
        ctx = context(way)
        x, g, m = made(ctx, way, out, version)
        for name in BOOKS:
            runs = {"": {}, ", costs twice": {"double": 2.0}}
            if name == "P0":
                runs[", $1 million"] = {"capital": 1e6}
            for tag, how in runs.items():
                r = traded(name, way, x, g, m, **how)
                s = got[f"{way} {name}{tag}"] = simulate.summary(r)
                print(line(f"{way} {name}{tag}", s), flush=True)
                if not tag:
                    cols = {k: getattr(r, k) for k in ("gross", "cost", "fee", "traded", "held")}
                    pl.DataFrame({"date": r.dates, **cols}).write_parquet(
                        out / f"{way}_{name}.parquet"
                    )
        del ctx, x, g, m
        gc.collect()
    (out / "history.json").write_text(json.dumps(got, indent=1), "utf-8")
    return got


# --------------------------------------------------------------------------- one day


def decision(name: str, way: str, day: date, x, g, m, held: pl.DataFrame | None = None,
             capital: float | None = None) -> tuple[simulate.Order, mk.Market]:  # fmt: skip
    """What the book wants and orders on ``day``, from the rows up to it; and the market up to it."""
    t = int(np.searchsorted(m.dates.astype("datetime64[D]"), np.datetime64(day)))
    if t >= len(m.dates) or m.dates[t].astype("datetime64[D]") != np.datetime64(day):
        raise ValueError(f"{day} is no session of the book ({m.dates[0]} to {m.dates[-1]})")
    x, m = x[: t + 1], mk.until(m, t)
    capital = capital or mk.CAPITAL[name]
    if held is None:
        return traded(name, way, x, g, m, capital).last, m
    of = dict(held.select("security_id", "shares").iter_rows())
    if lost := set(of) - set(m.ids):
        raise ValueError(f"held, but not in the panel: {', '.join(sorted(lost))}")
    shares = np.array([float(of.get(i, 0)) for i in m.ids])
    b = a_book(name, way, x, g, m, capital)
    if name == "P5":
        b.side = np.sign(shares).astype(np.int8)
    return simulate.order(b, m, t, shares, m.close[t - 1], capital, True, simulate.LEAST), m


def positions(o: simulate.Order, m: mk.Market) -> pl.DataFrame:
    """The names that are held or wanted: shares now and after the order, and the weights."""
    k = np.flatnonzero((o.shares != 0) | (o.change != 0))
    return pl.DataFrame(
        {
            "security_id": [m.ids[j] for j in k],
            "price": m.price[-1][k],
            "shares": o.shares[k],
            "order": o.change[k],
            "after": (o.shares + o.change)[k],
            "weight": o.weight[k],
            "wanted": o.wanted[k],
            "hard_to_borrow": m.hard[-1][k],
        }
    ).sort("wanted", descending=True)


# --------------------------------------------------------------------------- the look


def start(approved: str, root: Path, log: Path = LOG) -> int:
    """Run the look in a process with the holdout open; its exit code."""
    env = os.environ | {"VEYRA_HOLDOUT": "open", "VEYRA_DATA_DIR": str(root), "PYTHONUTF8": "1"}
    env |= dict.fromkeys(("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "POLARS_MAX_THREADS"), "6")
    cmd = [sys.executable, "-m", "veyra.research.daily", "look", "--approved", approved]
    return subprocess.run([*cmd, "--log", str(log)], env=env).returncode


def look(approved: str, log: Path) -> None:
    """P0, P5 and P6 on 2024-2026, and 2012-2023 again, which must give what the page says. What is
    printed goes into the log first."""
    from veyra.lab import memory, worker
    from veyra.lab.holdout import append

    if (free := memory.free_gb()) < ROOM:
        sys.exit(f"only {free:.1f} GB of memory are free, {ROOM:g} are needed: try later")
    title = (f"**The frozen slow daily book, version {scores.VERSION}, on the holdout** "
             f"(`python -m veyra.research.daily holdout`, code {_commit()})")  # fmt: skip
    opened(log, approved, f"{title}: begun, P0, P5 and P6 in the executable and the auction way. What "
           "came out stands in the next line; without one the run broke off.")  # fmt: skip
    memory.cap(worker.CAP)
    said, short = [], []
    try:
        for way in mk.WAYS:
            x, g, m = made(context(way), way)
            for name in BOOKS:
                r = traded(name, way, x, g, m)
                new, again = (simulate.summary(r, q) for q in (HOLDOUT, simulate.PERIODS))
                (a, b), (c, d) = new["sharpe"]["2024-26"], again["sharpe"]["all"]
                short.append(f"{way} {name} {a:.2f} > {b:.2f} (2012-2023 again {c:.2f} > {d:.2f})")
                said += [line(f"{way} {name}", new), line("    2012-2023 again", again)]
    except BaseException as e:
        why = type(e).__name__ + (f" ({e})" if isinstance(e, Hollow) else "")
        append(log, _row(f"{title}: broke off with {why}, nothing was shown.", approved))
        raise SystemExit(f"broke off: {why}") from None
    append(log, _row(f"{title}, last session {m.dates[-1]}. Sharpe before > after costs: "
                     f"{'; '.join(short)}.", approved))  # fmt: skip
    print("\n".join(said))
    years = sum(str(d)[:4] >= "2024" for d in m.dates) / simulate.ANN
    print(f"one standard error of a Sharpe over these {years:.1f} years: {years**-0.5:.2f}")


def _commit() -> str:
    cmd = ["git", "-C", str(config.PROJECT_ROOT), "rev-parse", "--short", "HEAD"]
    got = subprocess.run(cmd, capture_output=True, text=True)
    return got.stdout.strip() or "unknown"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="veyra.research.daily", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="action", required=True)
    c = sub.add_parser("history", help="2012-2023")
    c.add_argument("--out", type=Path, required=True, help="folder for scores and daily P&L")
    c.add_argument("--way", choices=mk.WAYS, action="append")
    c.add_argument("--version", type=int, choices=tuple(scores.VERSIONS), default=scores.VERSION)
    c = sub.add_parser("today", help="positions and orders of one day")
    c.add_argument("day", type=date.fromisoformat)
    c.add_argument("--book", choices=("P5", "P6"), default="P5")
    c.add_argument("--way", choices=mk.WAYS, default="executable")
    c.add_argument("--capital", type=float)
    c.add_argument("--held", type=Path, help="csv with security_id and shares of an account")
    c.add_argument("--own-panel", action="store_true", help="build a panel that ends on the day")
    c.add_argument("--out", type=Path, help="folder with the scores of this panel, or for them")
    c = sub.add_parser("holdout", help="one look at 2024-2026, which is logged")
    c.add_argument("--yes", action="store_true", help="the holdout is to be opened for this")
    c.add_argument("--approved", default="", help="by whom, and when or in which words")
    c = sub.add_parser("look")  # (the process that ``holdout`` starts)
    c.add_argument("--approved", required=True)
    c.add_argument("--log", type=Path, default=LOG)
    args = ap.parse_args(argv)
    if args.action == "history":
        args.out.mkdir(parents=True, exist_ok=True)
        history(args.way or mk.WAYS, args.out, args.version)
    elif args.action == "today":
        ctx = context(args.way, panel.cached(end=args.day) if args.own_panel else None)
        held = pl.read_csv(args.held) if args.held else None
        x, g, m = made(ctx, args.way, args.out)
        o, m = decision(args.book, args.way, args.day, x, g, m, held, args.capital)
        with pl.Config(tbl_rows=-1, tbl_cols=-1):
            print(positions(o, m))
    elif args.action == "holdout":
        if not (args.yes and args.approved.strip()):
            sys.exit("this opens the sealed years 2024-2026 for the frozen daily book. Each look makes the "
                     f"next one worth less, and is written in {LOG.name}. Add --yes and --approved TEXT "
                     "(by whom, when) to go on.")  # fmt: skip
        if code := start(args.approved, config.DATA_DIR / ROOT):
            sys.exit(code)
    else:
        look(args.approved, args.log)
