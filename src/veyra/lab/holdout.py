"""``veyra lab holdout TEST...``: chosen tests of the lab on the sealed years 2024-2026.

The service never opens these years. This is a process of its own, started by whoever runs the PC
and only with ``--yes`` and ``--approved`` (who allowed it, and when or in which words): with the holdout open (``VEYRA_HOLDOUT=open``) on the data root that holds
them (``ROOT`` under the data folder), where its panel and caches lie too.

Each idea is computed once from the code the lab stored, on the panel that goes on to 2026, and
evaluated twice: on 2024-2026 (window ``ho``), and on 2012-2023 again. The second must give what the
lab gave; when it does not, the tables of the two roots differ and the first is not to be trusted.

What comes out is kept apart from the lab's answers, in ``lab_holdout/`` beside the panel: one line
of ``looks.jsonl`` per idea and its daily P&L. No search of the lab shows it, ideas cannot open the
folder, and agents who look for ideas must not. Every run is written into ``LOG`` before anything is
computed, and its results before anything is printed: a look that nobody knows of makes the next one
worth less. What an idea prints goes nowhere, and of an error in it only the kind and the line are told:
its text is the idea's own and may hold a number of these years.
"""

from __future__ import annotations

import argparse
import importlib
import json
import math
import os
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

from veyra import config
from veyra.lab.store import Store

ROOT = "ho_book"  # under the data folder: the data root with the years after 2023
LOG = config.PROJECT_ROOT / "docs" / "alpha_research" / "holdout_log.md"
SETUP = "veyra.lab.holdout:real_context"
THREADS = 6
ROOM = 6.0  # GB that must be free
AGREE = 0.1  # Sharpe by which the repeated in-sample result may differ


def problems(st: Store, tests: list[int]) -> list[str]:
    """Why these tests cannot be looked at."""
    out = []
    for i in tests:
        t = st.test(i)
        if t is None or t["status"] != "ok":
            out.append(f"#{i}: {'no such test' if t is None else 'it failed: ' + t['error'][:80]}")
        elif t["verdict"].startswith("look-ahead suspected"):
            out.append(f"#{i} {t['name']}: look-ahead suspected, its result means nothing")
    return out


def start(st: Store, tests: list[int], approved: str, root: Path, log: Path = LOG,
          setup: str = SETUP) -> int:  # fmt: skip
    """Run ``main`` in a process with the holdout open; its exit code."""
    env = os.environ | {"VEYRA_HOLDOUT": "open", "VEYRA_DATA_DIR": str(root), "PYTHONUTF8": "1"}
    names = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "POLARS_MAX_THREADS")
    env |= dict.fromkeys(names, str(THREADS))
    env.setdefault("NUMBA_CACHE_DIR", str(Path(sys.prefix) / "numba_cache"))
    cmd = [sys.executable, "-m", "veyra.lab.holdout", str(st.path), *map(str, tests),
           "--approved", approved, "--log", str(log), "--setup", setup]  # fmt: skip
    return subprocess.run(cmd, env=env).returncode


# --------------------------------------------------------------------------- with the holdout open


def real_context():
    from veyra.lab import worker

    return worker.real_context()


class Looker:
    """The engines of both windows and both auctions on one panel, each made when needed."""

    def __init__(self, ctx, out: Path):
        from veyra.lab import guard
        from veyra.research import views

        views.recording = False
        self.p, self.ctx, self.engines = ctx.p, ctx, {}
        guard.keep = str(out / "cache")
        guard.read_only_memos()

    def engine(self, at: str, window: str):
        from veyra.lab import trading, worker
        from veyra.research import fast_eval

        if (at, window) not in self.engines:
            self.engines[at, window] = (
                trading.prepare(fast_eval.Engine(self.p, self.ctx, None, window, THREADS), "close")
                if at == "close" else worker.open_engine(self.engine("close", window), THREADS)
            )  # fmt: skip
        return self.engines[at, window]

    def evaluate(self, t: dict) -> dict:
        """window -> (result like that of the lab, daily P&L) of a stored test."""
        import contextlib

        import numpy as np

        from veyra.lab import answer, guard, trading, worker

        code = t["code"] or ""
        loaded = guard.private(code) if code else contextlib.nullcontext([worker.named(t["name"])])
        out = {}
        with loaded as alphas:
            a = next(a for a in alphas if a.name == t["name"])
            with guard.fence():
                raw = np.asarray(a.fn(self.p, self.ctx.view(a.at)))
            raw = raw if raw.dtype.kind == "f" else raw.astype(np.float32)
            for window in ("ho", "is"):
                eng = self.engine(a.at, window)
                view = eng.lay_w.gather(raw[eng.rows])
                names = float((np.isfinite(view) & (view != 0)).sum(axis=1).mean())
                if names == 0:
                    raise guard.Refused(f"no score other than 0 or NaN from {eng.dates[0]} to "
                                        f"{eng.dates[-1]}: does a table it reads end before?")  # fmt: skip
                with guard.quiet():
                    ev, later = trading.evaluated(eng, a, raw)
                near = {"nearest": [], "rest_sharpe": None, "rest_t": None, "rest_r2": None}
                out[window] = answer.result(ev, near, eng.factors, names, later), ev.pnl
        self.ctx.evict(set())
        return out


def _f(x, how: str = ".2f") -> str:
    return "-" if x is None else format(x, how)


def table(t: dict, new: dict, again: dict, before: list[str]) -> str:
    """In-sample beside out-of-sample, for the one who asked."""
    was = t["result"]
    head = f"#{t['id']} {t['name']} at the {t['at']}  (in the lab: {t['verdict']})"
    rows = [("", "2012-2023", "computed again", new["window"].replace(" to ", " .. "))]
    for name, key, how in (
        ("gross Sharpe", "sharpe", ".2f"), ("t of the gross P&L", "t", ".1f"),
        ("gross a year", "ann", ".1%"), ("net of 5 bps, Sharpe", "net", ".2f"),
        ("best gross Sharpe, smoothed", "sharpe_best", ".2f"),
        ("net there", "net_best", ".2f"), ("gross, traded at 09:35", "sharpe_0935", ".2f"),
        ("gross, 09:35-10:00 average", "sharpe_1000", ".2f"),
        ("net there, modelled costs", "net_1000", ".2f"),
        ("rank IC", "ic", ".4f"),
        ("not neutral to styles" if was["neutral"].endswith("style") else "other neutralisation",
         "other_sharpe", ".2f"),
        ("returns cut at 30%", "clipped", ".2f"), ("turnover a day", "turnover", ".0%"),
        ("names a day", "names_a_day", ".0f"),
    ):  # fmt: skip
        rows.append((name, *(_f(r.get(key), how) for r in (was, again, new))))
    years = "  ".join(f"{y}: {_f(v, '.1f')}" for y, v in {**was["years"], **new["years"]}.items())
    out = [head, *(f"{a:<28}{b:>12}{c:>16}{d:>26}" for a, b, c, d in rows), f"by year  {years}"]
    if (gap := differs(was, again)) is not None:
        out.append(f"CAREFUL: computed again, 2012-2023 gives a Sharpe {gap:+.2f} away from the lab's: "
                   "the tables of the two data roots differ")  # fmt: skip
    if before:
        out.append(f"looked at before: {', '.join(before)}. This is no first look")
    return "\n".join(out)


def differs(was: dict, again: dict) -> float | None:
    """How far the repeated in-sample Sharpe is from the lab's, when that is too far."""
    gap = (again["sharpe"] or 0.0) - (was["sharpe"] or 0.0)
    return gap if abs(gap) > AGREE else None


def begin_row(tests: list[dict], approved: str) -> str:
    """The entry of a run that begins, in the table of ``LOG``."""
    ids = " ".join(str(t["id"]) for t in tests)
    names = ", ".join(f"`{t['name']}` (#{t['id']}, {t['at']})" for t in tests)
    return _row(f"**Ideas of the alpha lab on the holdout** (`veyra lab holdout {ids}`): begun, for "
                f"{names}. What came out stands in the next line; without one the run broke off.",
                approved)  # fmt: skip


def _row(text: str, approved: str) -> str:
    cells = (f"{date.today()}", text, "returns of the named ideas 2024-2026", "**yes**", approved)
    return "| " + " | ".join(" ".join(c.replace("|", "/").split()) for c in cells) + " |"


def log_row(got: list[tuple[dict, dict, dict]], failed: list[str], approved: str) -> str:
    """The entry of its results."""
    ids = " ".join(str(t["id"]) for t, _, _ in got)
    said = "; ".join(f"`{t['name']}` (#{t['id']}, {t['at']}) {_f(new['sharpe'])}, in-sample "
                     f"{_f(t['result']['sharpe'])}" for t, new, _ in got)  # fmt: skip
    window = got[0][1]["window"]
    text = (f"**Ideas of the alpha lab on the holdout** (`veyra lab holdout {ids}`), {window}. "
            f"Gross Sharpe: {said}.")  # fmt: skip
    if failed:
        text += f" Without a result: {'; '.join(failed)}."
    return _row(text, approved)


def kind(e: BaseException) -> str:
    """What went wrong, without a word of the idea's own: a class of Python's or of a package, and
    the place."""
    from veyra.lab import guard

    own = type(e).__module__ not in sys.modules or type(e).__module__ == guard.MODULE
    said, place, tb = "an error of its own" if own else type(e).__name__, "", e.__traceback__
    while tb is not None:
        file = tb.tb_frame.f_code.co_filename
        if file == guard.FILE or not place.startswith("line"):
            place = (f"line {tb.tb_lineno} of the idea" if file == guard.FILE
                     else f"{Path(file).name} {tb.tb_lineno}")  # fmt: skip
        tb = tb.tb_next
    return f"{said}, {place} (the text of the error is not shown: it may hold a result)"


def append(path: Path, row: str) -> None:
    """Add a line to a text file in the way its lines end."""
    old = path.read_bytes()
    end = b"\r\n" if b"\r\n" in old else b"\n"
    with open(path, "ab") as f:
        f.write((b"" if old.endswith(b"\n") else end) + row.encode("utf-8") + end)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="veyra.lab.holdout")
    ap.add_argument("db", type=Path)
    ap.add_argument("tests", type=int, nargs="+")
    ap.add_argument("--approved", required=True)
    ap.add_argument("--log", type=Path, default=LOG)
    ap.add_argument("--setup", default=SETUP)
    args = ap.parse_args(argv)
    if not config.HOLDOUT_OPEN:
        raise PermissionError("the holdout is closed: start this with 'veyra lab holdout'")
    from veyra.lab import guard, memory, service, worker
    from veyra.research import panel

    if not args.approved.strip():
        sys.exit("--approved is empty: who allowed this look?")
    if not args.log.exists():
        sys.exit(f"no log at {args.log}: nothing is computed without one")
    if (free := memory.free_gb()) < ROOM:
        sys.exit(f"only {free:.1f} GB of memory are free, {ROOM:g} are needed: try later")
    memory.cap(worker.CAP)
    guard.no_keys()
    st, out = Store(args.db), panel.research_dir() / "lab_holdout"
    (out / "pnl").mkdir(parents=True, exist_ok=True)
    looks = out / "looks.jsonl"
    earlier = [json.loads(x) for x in looks.read_text("utf-8").splitlines()] if looks.exists() else []
    mod, fn = args.setup.split(":")
    looker = Looker(getattr(importlib.import_module(mod), fn)(), out)
    append(args.log, begin_row([st.test(i) for i in args.tests], args.approved))
    screen = os.fdopen(os.dup(1), "w", encoding="utf-8")
    service.silence()  # from here on only ``screen`` is seen
    got, failed = [], []
    for i in args.tests:
        t = st.test(i)
        try:
            res = looker.evaluate(t)
        except (Exception, SystemExit, KeyboardInterrupt) as e:  # noqa: BLE001 - the others are still looked at
            failed.append(f"#{i} {t['name']}: {kind(e)}")
            continue
        got.append((t, res["ho"][0], res["is"][0], res["ho"][1]))
    if not got:
        append(args.log, _row(f"Nothing came out: {'; '.join(failed)}.", args.approved))
        print("nothing was looked at:\n" + "\n".join(failed), file=screen, flush=True)
        sys.exit(1)
    now = datetime.now().isoformat(timespec="seconds")
    append(args.log, log_row([x[:3] for x in got], failed, args.approved))
    with open(looks, "a", encoding="utf-8", newline="\n") as f:
        for t, new, again, pnl in got:
            name = f"{now.replace(':', '')}_{t['id']}.parquet"
            pnl.write_parquet(out / "pnl" / name)
            f.write(json.dumps({"at_time": now, "test": t["id"], "config": t["config"], "name": t["name"],
                                "at": t["at"], "approved": args.approved, "pnl": name,
                                "lab": t["result"], "again": again, "holdout": new}) + "\n")  # fmt: skip
    for t, new, again, _ in got:
        before = [x["at_time"][:10] for x in earlier if x["config"] == t["config"]]
        print(table(t, new, again, before) + "\n", file=screen)
    years = len(got[0][3]) / 252
    print(f"One standard error of a Sharpe over these {years:.1f} years: {1 / math.sqrt(years):.2f}",
          file=screen)  # fmt: skip
    print("\n".join(f"FAILED {x}" for x in failed), file=screen)
    print(f"written in {args.log} and {looks}", file=screen, flush=True)


if __name__ == "__main__":
    main()
