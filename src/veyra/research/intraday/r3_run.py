"""Run round-3 rule modules (``rules``): look-ahead test, trades, results, ledger.

``uv run python -m veyra.research.intraday.r3_run f02_gap f15_day_residual`` runs their
variants on 2012-2021. ``--check`` runs only the look-ahead tests.
"""

from __future__ import annotations

import argparse
import gc
import importlib
import logging
import time

import polars as pl

from veyra.research import ph
from veyra.research.intraday import r3
from veyra.research.intraday import r3_data as RD

log = logging.getLogger(__name__)


def _key(fn) -> str:
    f = getattr(fn, "func", fn)
    kw = {k: str(v) for k, v in sorted(getattr(fn, "keywords", {}).items())}
    return f"{f.__module__}.{f.__qualname__}{kw}"


def check(module: str, year: int = 2016) -> dict[str, int]:
    """The look-ahead test of every distinct rule of a module: rule -> trades covered. A rule too
    rare to have decided a trade in the 40 sessions tested is tried on longer stretches."""
    mod = importlib.import_module(f"veyra.research.intraday.rules.{module}")
    whole, out = RD.load(year), {}
    for minutes in (False, True):
        left = {_key(v.fn): v.fn for v in mod.VARIANTS if v.minutes == minutes}
        for start, n in ((60, 40), (100, 40), (10, 40), (150, 40), (190, 40)):
            if left:
                got = {k: n_ for k, n_ in RD.check_rules(left, whole, start, n, minutes=minutes).items()
                       if n_}  # fmt: skip
                out |= got
                left = {k: f for k, f in left.items() if k not in got}
        out |= dict.fromkeys(left, -1)
    return out


def _resting(x: pl.DataFrame, entry: str, year: int) -> pl.DataFrame:
    """The auction limit orders that fill, by the engine's own test; most never do, and millions
    of them would only take memory. Orders without a reference row stay, for the engine to count."""
    px = "open" if entry == "loo" else "close"
    ref = r3.days(year).select(
        pl.col("date").alias("session"), "security_id", pl.col(px).alias("_px")
    )
    x = x.join(ref, on=["session", "security_id"], how="left", maintain_order="left")
    miss = pl.col("side") * (pl.col("limit") - pl.col("_px")) <= 0
    return x.filter(~miss.fill_null(False)).drop("_px")


def trades(module: str, window: str = "ex", variants=None, unfilled: dict | None = None
           ) -> dict[str, pl.DataFrame]:  # fmt: skip
    """The trades of every distinct rule of a module over the window's years. Auction limit orders
    that do not fill are left out and counted in ``unfilled`` (rule -> orders)."""
    mod = importlib.import_module(f"veyra.research.intraday.rules.{module}")
    use = variants or mod.VARIANTS
    fns = {_key(v.fn): v.fn for v in use}
    entries = {k: {v.spec.entry for v in use if _key(v.fn) == k} for k in fns}
    a, z = ph.window(window)
    parts: dict[str, list] = {k: [] for k in fns}
    for y in range(a.year, z.year + 1):
        D = RD.load(y)
        for k, fn in fns.items():
            x = fn(D)
            if entries[k] in ({"loo"}, {"loc"}):
                n = x.height
                x = _resting(x, *entries[k], y)
                if unfilled is not None:
                    unfilled[k] = unfilled.get(k, 0) + n - x.height
            parts[k].append(x)
        del D
        gc.collect()
        log.info("%s %d: %d trades", module, y, sum(p[-1].height for p in parts.values()))
    return {k: pl.concat(v, how="diagonal_relaxed") for k, v in parts.items()}


def family(module: str, window: str = "ex", save: bool = True) -> list[r3.Result]:
    mod = importlib.import_module(f"veyra.research.intraday.rules.{module}")
    fam = "F" + str(int(module[1:].split("_")[0]))
    if window != "ex":
        raise ValueError("a family is explored on 'ex'; confirm one chosen variant by hand")
    t0 = time.time()
    unfilled: dict[str, int] = {}
    tr = trades(module, window, unfilled=unfilled)
    log.info("%s: signals in %.0f s", module, time.time() - t0)
    out = []
    for v in mod.VARIANTS:
        r = r3.run(tr[_key(v.fn)], v.spec, window, f"{fam} {v.thesis} {v.name}")
        if _key(v.fn) in unfilled:
            r.drops["limit not filled"] = r.drops.get("limit not filled", 0) + unfilled[_key(v.fn)]
        log.info("%r", r)
        if save:
            r3.log_result(r, fam, v.thesis, v.name, v.note)
        r.trades = r.trades.head(0)
        out.append(r)
    log.info("%s: %d variants in %.0f s", module, len(out), time.time() - t0)
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modules", nargs="+")
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for m in a.modules:
        for k, n in check(m).items():
            log.info("look-ahead test %s: %s", "ok" if n > 0 else "NOTHING TESTED", (k, n))
        if not a.check:
            family(m)


if __name__ == "__main__":
    main()
