"""Build the 2022+ data in the holdout root. Run with VEYRA_HOLDOUT=open and
VEYRA_DATA_DIR=<repo>/data/ho_root.  Usage: python build.py STAGE [STAGE ...]

Every intermediate dataset is rebuilt through 2026, then its part up to the sealed copy's last
date is compared with the sealed copy; if they differ, the sealed rows are kept and only the
later rows are taken from the rebuild (splice), so in-sample inputs stay identical.
"""

import json
import logging
import shutil
import sys
import time
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P

assert config.HOLDOUT_OPEN and P.DEV_END == date(2026, 12, 31), "run in open mode"
SEALED = config.PROJECT_ROOT / "data" / "research"
HO = config.DATA_DIR / "research"
assert SEALED.resolve() != HO.resolve()
log = logging.getLogger("ho_build")


def reconcile(name: str, new_path: Path, sealed_path: Path, key: str) -> None:
    new, old = pl.read_parquet(new_path), pl.read_parquet(sealed_path)
    extra = [c for c in old.columns if c not in new.columns]
    if extra:  # columns an older build wrote that no code reads
        log.warning("%s: sealed file has extra columns %s; compared without them", name, extra)
        old = old.drop(extra)
    cut = old[key].max()
    a = new.filter(pl.col(key) <= cut).select(old.columns)
    later = new.filter(pl.col(key) > cut).select(old.columns)
    try:
        same = a.height == old.height and a.sort(old.columns).equals(old.sort(old.columns))
    except Exception as e:  # unsortable columns
        log.warning("%s: cannot sort to compare (%s); comparing as sets of rows", name, e)
        same = a.height == old.height
    log.warning("%s: sealed %d rows to %s; rebuild %d rows to the cut (%s), %d after",
                name, old.height, cut, a.height, "IDENTICAL" if same else "DIFFERENT", later.height)
    if not same:
        pl.concat([old, later]).write_parquet(new_path)
        log.warning("%s: spliced sealed rows + %d later rows", name, later.height)


def stage_panel() -> None:
    from veyra.research import exec1530

    p = P.cached()
    log.warning("panel: %d sessions %s..%s, %d securities", p.T, p.dates[0], p.dates[-1], p.N)
    p1530, _, q = exec1530.cached()
    cov = exec1530.coverage(p1530, q)
    log.warning("15:30 coverage by year:\n%s", cov.filter(pl.col("year") >= 2016))


def stage_own() -> None:
    from veyra.research.alphas.rx import _own_build as B

    B.build_positions(refresh=True)
    reconcile("rx_own positions", B.POS_PATH, SEALED / "rx_own" / "positions.parquet", "period")
    reconcile("rx_own filers", B.FILER_PATH, SEALED / "rx_own" / "filers.parquet", "period")


def stage_comp() -> None:
    from veyra.research.alphas.rx import _comp_build as B

    B.OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SEALED / "rx_comp" / "aliases.parquet", B.ALIASES)
    B.build_mentions()
    reconcile("rx_comp mentions", B.MENTIONS, SEALED / "rx_comp" / "mentions.parquet", "known")


def stage_sim() -> None:
    from veyra.research.alphas.rx import _sim_build as B

    for f in sorted((SEALED / "rx_sim").glob("edges_*.parquet")):
        kind = f.stem.removeprefix("edges_")
        t0 = time.time()
        B.build_text_edges(kind)
        log.warning("rx_sim %s built in %.0fs", kind, time.time() - t0)
        reconcile(f"rx_sim {kind}", B.CACHE / f.name, f, "period")


def stage_supply() -> None:
    from veyra.research.alphas.rx import _supply_build as B

    B.OUT.mkdir(parents=True, exist_ok=True)
    src = SEALED / "rx_supply"
    shutil.copytree(src / "mentions", B.MENTIONS_DIR, dirs_exist_ok=True)
    for n in ("aliases.parquet", "lowc.pkl"):
        if (src / n).exists():
            shutil.copy2(src / n, B.OUT / n)
    B.scan_all()
    B.build_snapshots()
    for f in sorted(src.glob("snap_*.parquet")):
        if (B.OUT / f.name).exists():
            reconcile(f"rx_supply {f.stem}", B.OUT / f.name, f, "period")
        else:
            log.warning("rx_supply %s: not rebuilt", f.name)


def stage_analyst() -> None:
    from veyra.research.alphas.dx import _ev_news as N
    from veyra.research.intraday.alphas import r2_earnings as R

    old = pl.read_parquet(SEALED / "intraday" / "r2_earnings" / "analyst_articles.parquet")
    lo = old["ny"].min().date()
    new = R.analyst_articles(lo, P.DEV_END)
    N.ANALYST_PATH.parent.mkdir(parents=True, exist_ok=True)
    new.write_parquet(N.ANALYST_PATH)
    reconcile("analyst_articles", N.ANALYST_PATH,
              SEALED / "intraday" / "r2_earnings" / "analyst_articles.parquet", "ny")


def stage_bars5() -> None:
    from veyra.research.intraday import bars as B

    p = P.cached()
    pos = {s: i for i, s in enumerate(p.ids)}
    src = SEALED / "intraday" / "bars5"
    for y in range(2011, 2022):
        d, out = src / str(y), B.year_dir(y)
        if not (d / "meta.json").exists():
            continue
        shutil.copytree(d, out, dirs_exist_ok=True)
        meta = json.loads((d / "meta.json").read_text())
        n_etf = len(meta["etf"])
        stocks = meta["ids"][: len(meta["ids"]) - n_etf]
        # the members of the year are the same in the longer panel: remap their columns
        ids_new, _ = B._columns(p, y, {})
        assert sorted(ids_new) == sorted(stocks), f"{y}: members differ"
        meta["col"] = [pos[s] for s in stocks] + [-1] * n_etf
        meta["remapped_from"] = str(d)
        (out / "meta.json").write_text(json.dumps(meta))
        log.warning("bars5 %d: copied, %d columns remapped", y, len(stocks))
    for y in range(2022, P.DEV_END.year + 1):
        t0 = time.time()
        B.build_year(y, p)
        log.warning("bars5 %d built in %.0fs", y, time.time() - t0)


STAGES = {"panel": stage_panel, "own": stage_own, "comp": stage_comp, "sim": stage_sim,
          "supply": stage_supply, "analyst": stage_analyst, "bars5": stage_bars5}

if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    for s in sys.argv[1:]:
        t0 = time.time()
        log.warning("=== stage %s", s)
        try:
            STAGES[s]()
            log.warning("=== stage %s done in %.0fs", s, time.time() - t0)
        except Exception:
            log.exception("=== stage %s FAILED", s)
