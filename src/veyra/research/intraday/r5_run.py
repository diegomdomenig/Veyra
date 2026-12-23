"""Run round-5 rules in two steps, so that 2018-2021 can judge them.

``python -m veyra.research.intraday.r5_run check f301_x`` runs the look-ahead test;
``... early f301_x [text ...]`` prices the module's variants on 2012-2017 only;
``... judge f301_x`` prices them on 2012-2021, prints 2018-2021 apart and writes the ledger.

``judge`` refuses to run while any module of this package that the rules use differs from the last
commit: the rule is fixed, and can be seen to have been fixed, before the judging years are looked
at. 2022-2023 can't be reached from here.

A rule module has ``VARIANTS`` as in round 3 and may have ``DIFFS``, pairs (variant, control) of
names ("thesis name"): the difference of their means is tested by session, both on the same days.
"""

from __future__ import annotations

import argparse
import gc
import importlib
import json
import logging
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import polars as pl

from veyra.research.intraday import r3, r3_run
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
OUT = R.ROOT.parent / "r5"
EARLY, LATE = range(2012, 2018), range(2018, 2022)


def _module(name: str):
    return importlib.import_module(f"veyra.research.intraday.rules.{name}")


def label(v) -> str:
    return f"{v.thesis} {v.name}"


def uncommitted() -> list[str]:
    """Loaded modules of the intraday package that git does not hold in their present form."""
    here = Path(__file__).resolve().parent
    files = {Path(f).resolve() for m in list(sys.modules.values())
             if (f := getattr(m, "__file__", None))}  # fmt: skip
    files = sorted(str(f) for f in files if f.is_relative_to(here))
    git = ["git", "-C", str(here)]
    out = subprocess.run([*git, "status", "--porcelain", "--untracked-files=all", "--", *files],
                         capture_output=True, text=True, check=True)  # fmt: skip
    return [ln[3:] for ln in out.stdout.splitlines()]


def signals(use, years) -> tuple[dict[str, pl.DataFrame], dict[str, int]]:
    """The trades of every distinct rule over ``years``, and the auction limits left unfilled."""
    fns = {r3_run._key(v.fn): v.fn for v in use}
    entries = {k: {v.spec.entry for v in use if r3_run._key(v.fn) == k} for k in fns}
    parts, unfilled = {k: [] for k in fns}, dict.fromkeys(fns, 0)
    for y in years:
        D = RD.load(y)
        for k, fn in fns.items():
            x = fn(D)
            if entries[k] in ({"loo"}, {"loc"}):
                n = x.height
                x = r3_run._resting(x, *entries[k], y)
                unfilled[k] += n - x.height
            parts[k].append(x)
        del D
        gc.collect()
    return {k: pl.concat(p, how="diagonal_relaxed") for k, p in parts.items()}, unfilled


def _sums(t: pl.DataFrame, ses: np.ndarray):
    """Session number, weight and gross bp of each trade."""
    s = np.searchsorted(ses, t["session"].to_numpy().astype("datetime64[D]"))
    return s, (t["weight"] * t["frac"]).to_numpy(), t["gross"].to_numpy() * 1e4


def mean(t: pl.DataFrame) -> float | None:
    if not t.height:
        return None
    return round(float(np.average(t["gross"], weights=t["weight"] * t["frac"])) * 1e4, 1)


def _influence(t: pl.DataFrame, ses: np.ndarray) -> tuple[float, np.ndarray]:
    """The mean, and each session's part in its error."""
    s, w, g = _sums(t, ses)
    m = float(w @ g / w.sum())
    return m, np.bincount(s, w * (g - m), minlength=ses.size) / w.sum()


def tstat(t: pl.DataFrame, ses: np.ndarray, lag: int) -> float | None:
    if t["session"].n_unique() < 2:
        return None
    m, u = _influence(t, ses)
    return round(m / np.sqrt(r3._long_run(u, lag)), 1)


def difference(a: pl.DataFrame, b: pl.DataFrame, ses: np.ndarray, lag: int) -> dict:
    """Mean of ``a`` less mean of ``b`` in bp, with its t clustered by session."""
    if not a.height or not b.height:
        return {"diff": None, "t": None}
    (ma, ua), (mb, ub) = _influence(a, ses), _influence(b, ses)
    se = np.sqrt(r3._long_run(ua - ub, lag))
    return {"diff": round(ma - mb, 1), "t": round((ma - mb) / se, 1) if se > 0 else None}


def describe(t: pl.DataFrame, ses: np.ndarray, lag: int, years) -> dict:
    """The figures of the trades entered in ``years``."""
    y = pl.col("session").dt.year()
    t = t.filter(y.is_in(list(years)))
    if not t.height:
        return {"n": 0}
    p = t.group_by("session").agg(
        p=(pl.col("gross") * pl.col("weight") * pl.col("frac")).sum(), n=pl.len()
    )
    top = p.sort("p", descending=True).head(6)["session"].to_list()
    w = t["weight"] * t["frac"]
    return {
        "n": t.height, "days": p.height, "gross": mean(t), "t": tstat(t, ses, lag),
        "cost": round(float(np.average(t["cost"], weights=w)) * 1e4, 1),
        "no_6_best_days": mean(t.filter(~pl.col("session").is_in(top))),
        "median": round(float(t["gross"].median()) * 1e4, 1),
        "long": mean(t.filter(pl.col("side") > 0)), "short": mean(t.filter(pl.col("side") < 0)),
        "by_year": {k: mean(t.filter(y == k)) for k in years},
        "by_rank": {k: mean(t.filter(pl.col("tier") == k)) for k in t["tier"].unique().sort()},
        "size": round(float(t["frac"].mean()), 2),
    }  # fmt: skip


def run(name: str, years, only: list[str] | None = None, ledger: bool = False) -> list[dict]:
    mod = _module(name)
    use = [v for v in mod.VARIANTS if not only or any(s in label(v) for s in only)]
    tr, unfilled = signals(use, years)
    if ledger and (bad := uncommitted()):
        raise PermissionError(f"commit these first: {bad}")
    fam = "F" + name[1:].split("_")[0]
    spans = {"2012-17": EARLY} | ({"2018-21": LATE, "2012-21": years} if ledger else {})
    kept, out = {}, []
    for v in use:
        k = r3_run._key(v.fn)
        r = r3.run(tr[k], v.spec, "ex", f"{fam} {label(v)}")
        if unfilled[k]:
            r.drops["limit not filled"] = r.drops.get("limit not filled", 0) + unfilled[k]
        lag, ses = 2 * v.spec.days, r.sessions.astype("datetime64[D]")
        row = {"module": name, "variant": label(v), "drops": r.drops}
        if r.trades.height:
            row |= {s: describe(r.trades, ses, lag, ys) for s, ys in spans.items()}
            f = OUT / ("judged" if ledger else "early") / f"{r3.re.sub('[^A-Za-z0-9_.-]+', '_', f'{name}__{label(v)}')}.parquet"  # fmt: skip # noqa: E501
            f.parent.mkdir(parents=True, exist_ok=True)
            r.trades.write_parquet(f)
            kept[label(v)] = (r.trades.select("session", "gross", "weight", "frac"), ses, lag)
        print(json.dumps(row, default=str), flush=True)
        if ledger:
            r3.log_result(r, fam, v.thesis, v.name, v.note)
        out.append(row)
        del r
    for a, b in getattr(mod, "DIFFS", ()):
        if a in kept and b in kept:
            (ta, ses, la), (tb, _, lb) = kept[a], kept[b]
            row = {"module": name, "variant": f"{a} LESS {b}"}
            for s, ys in spans.items():
                on = pl.col("session").dt.year().is_in(list(ys))
                row[s] = difference(ta.filter(on), tb.filter(on), ses, max(la, lb))
            print(json.dumps(row), flush=True)
            out.append(row)
    with (OUT / ("judged.jsonl" if ledger else "early.jsonl")).open("a", encoding="utf-8") as h:
        for row in out:
            h.write(json.dumps(row | {"at": time.strftime("%Y-%m-%d %H:%M")}, default=str) + "\n")
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("what", choices=("check", "early", "judge"))
    p.add_argument("module")
    p.add_argument("only", nargs="*", help="only variants whose name contains one of these")
    a = p.parse_args()
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    OUT.mkdir(parents=True, exist_ok=True)
    if a.what == "check":
        for k, n in r3_run.check(a.module).items():
            print("look-ahead test", "ok" if n > 0 else "NOTHING TESTED", k, n, flush=True)
    elif a.what == "early":
        run(a.module, EARLY, a.only)
    else:
        if a.only:
            raise SystemExit("judge runs the whole module: every variant is reported")
        run(a.module, (*EARLY, *LATE), ledger=True)


if __name__ == "__main__":
    main()
