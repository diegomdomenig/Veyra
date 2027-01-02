"""``veyra lab pages``: the good tests of the lab, day by day, for the Daily tab of the dashboard.

The lab keeps the gross profit of a test and its summary. Somebody who looks at an alpha wants its
profit after costs, its longs and shorts and its largest positions on every day, so this computes the
chosen tests once more and keeps the days, in ``pages/`` beside the lab's database:

- ``list.json``: which tests were chosen, with their words, and how many there were to choose from;
- ``<test>.parquet`` (``COLUMNS``): a share of the book a day, for a book of ``trading.BOOK``
  dollars with the lab's modelled costs, at the smoothing that left most after flat costs;
- ``<test>.json``: what it held.

Chosen is what nets more than ``NET`` and is clearly different from every better one: the daily gross
profits move together by less than ``ALIKE``. A test that cannot be trusted is left out: the lab
suspects look-ahead, or ``pages.json`` gives the number of a run of it with the reason. ``pages.json`` also holds the words
of each alpha, and the names that go first where there are several forms of the same idea.

Only 2012-2023, like the lab. A test is computed once: its number stands for one code on one state of
the tables. What changes later (look-ahead checks, the choice) is read anew on every run.
"""

from __future__ import annotations

import contextlib
import io
import json
import logging
import os
from datetime import datetime
from pathlib import Path

import numpy as np

from veyra.lab import answer
from veyra.lab.store import NEWEST, Store

log = logging.getLogger("veyra.lab.pages")

NET, ALIKE = 0.5, 0.5
ROOM = 5.0  # GB that must be free
THREADS = 4
AGREE = 0.02  # Sharpe by which the repeated result may differ from the lab's
WORDS = Path(__file__).with_name("pages.json")
COLUMNS = ("gross", "cost", "borrow", "net", "turnover", "long", "short", "names")


def folder(st: Store) -> Path:
    return st.path.parent / "pages"


def words(path: Path = WORDS) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def state(r: dict) -> str:
    """Where the look-ahead check stands: ``passed``, ``waiting``, ``failed`` or ``open`` (it ran and could not tell)."""
    look = r.get("lookahead") or {}
    real, made_up = (str(look.get(k) or answer.UNCHECKED) for k in ("real", "synthetic"))
    if "found" in (real.split(":")[0], made_up.split(":")[0]):
        return "failed"
    if answer.UNCHECKED in (real, made_up) or look.get("pending"):
        return "waiting"
    return "passed" if real == "pass" else "open"


def checked(st: Store) -> set[str]:
    """The configurations that passed once: a repeat on newer tables waits for its check again, though its code is the same."""
    return {t["config"] for t in st.rows("SELECT DISTINCT config FROM tests WHERE status = 'ok' "
                                         "AND json_extract(result, '$.lookahead.real') = 'pass'")}  # fmt: skip


def candidates(st: Store) -> tuple[list[dict], dict[int, np.ndarray], dict]:
    """The newest run of every test that counts, their daily gross profit, and how many there were."""
    rows = st.rows(
        "SELECT t.id, t.name, t.at, t.author, t.created, t.thesis, t.suspect, t.config, t.sharpe, t.result FROM tests t "
        f"WHERE t.status = 'ok' AND t.source = 'lab' AND t.result IS NOT NULL AND {NEWEST}")  # fmt: skip
    for t in rows:
        t["result"] = json.loads(t["result"]) if isinstance(t["result"], str) else t["result"]
    # (before the costs went by the time of the trade they were far too low at the open: such a test must be repeated first)
    good = [t for t in rows if (t["result"].get("net_model") or -9) > NET and (t["at"] == "close" or t["result"].get("spread_part") is not None)]
    pnl = {t["id"]: np.frombuffer(st.row("SELECT gross_h0 FROM pnl WHERE test = ?", t["id"])["gross_h0"], np.float32).astype(float)
           for t in good}  # fmt: skip
    return good, pnl, {at: sum(t["at"] == at for t in rows) for at in ("close", "open")}


def faults(st: Store, said: dict) -> dict[str, str]:
    """Why a test is not to be trusted, by configuration: a repeat has the fault of the run that is named."""
    ran = {i: st.row("SELECT config FROM tests WHERE id = ?", int(i)) for i in said.get("out", {})}
    return {t["config"]: said["out"][i] for i, t in ran.items() if t}


def choose(good: list[dict], pnl: dict[int, np.ndarray], first: list[str], bad: dict[str, str]) -> tuple[list[dict], list[dict]]:
    """(the chosen, those left out as not to be trusted). Each of the chosen knows the tests that are ``like`` it."""
    rank = {k: i for i, k in enumerate(first)}
    out = [t | {"why": bad.get(t["config"]) or "It may have seen the future"} for t in good
           if t["config"] in bad or t["suspect"] or state(t["result"]) == "failed"]  # fmt: skip
    gone, chosen = {t["id"] for t in out}, []
    order = sorted((t for t in good if t["id"] not in gone),
                   key=lambda t: (rank.get(t["name"], len(rank)), -t["result"]["net_model"], t["id"]))  # fmt: skip
    for t in order:
        near = [(float(np.corrcoef(pnl[t["id"]], pnl[c["id"]])[0, 1]), c) for c in chosen if c["at"] == t["at"]]
        corr, c = max(near, key=lambda x: x[0], default=(-1.0, None))
        if corr >= ALIKE:
            c["like"].append({"id": t["id"], "name": t["name"], "corr": corr, "gross": t["sharpe"], "net": t["result"]["net_model"]})
        else:
            chosen.append(t | {"like": []})
    return sorted(chosen, key=lambda t: -t["result"]["net_model"]), out


# --------------------------------------------------------------------------- day by day


class Pages:
    """The engines of both auctions, each made when a test needs it."""

    def __init__(self, st: Store):
        from veyra.lab import guard, memory, worker
        from veyra.research import views

        memory.cap(worker.CAP)
        guard.no_keys()
        views.recording = False
        guard.keep = str(st.path.parent / "cache")
        self.st, self.engines = st, {"close": worker.real_engine(THREADS)}
        guard.read_only_memos()

    def engine(self, at: str):
        from veyra.lab import worker

        if at not in self.engines:
            self.engines[at] = worker.open_engine(self.engines["close"], THREADS)
        return self.engines[at]

    def days(self, t: dict):
        """(the days of a test as a table, what it held)."""
        import polars as pl

        from veyra.lab import guard
        from veyra.research import backtest, fast_kernels

        eng, r = self.engine(t["at"]), t["result"]
        with guard.private(self.st.test(t["id"])["code"]) as alphas:
            a = next(a for a in alphas if a.name == t["name"])
            with guard.fence(), contextlib.redirect_stdout(io.StringIO()):
                raw = np.asarray(a.fn(eng.p, self.engines["close"].ctx.view(a.at)))
        raw = raw if raw.dtype.kind == "f" else raw.astype(np.float32)
        with guard.quiet():
            x = eng.prepare(eng.transformed(raw, r["transform"]), r["neutral"], r["gated"])
            w = eng.weights(x, r["neutral"], r["net_halflife"], r["scale"], r["gated"])
            book = eng.book(w)
            s = eng.run(book, model=True)
            prev = eng._prev(book)
            long, short = np.empty(len(prev)), np.empty(len(prev))
            fast_kernels.legs(prev, eng.ex[eng.lo - eng.b0 :], long, short)
            size = np.abs(prev)
            held = {"positions": float((size > 0).sum(axis=1).mean()), "largest": float(np.median(size.max(axis=1))),
                    "exposure": float(size.sum(axis=1).mean())}  # fmt: skip
            names = (size > 0).sum(axis=1).astype(np.int32)
            part = eng.attribute(w, r["net_halflife"])
        self.engines["close"].ctx.evict(set())
        got = backtest.sharpe(s["net"])
        if abs(got - r["net_model"]) > AGREE:
            raise ValueError(f"net Sharpe {got:.2f}, the lab has {r['net_model']:.2f}: its tables have changed, test it again")
        d = pl.DataFrame({"date": eng.dates, **{k: s[k] for k in ("gross", "cost")}, "borrow": s["gross"] - s["cost"] - s["net"],
                          "net": s["net"], "turnover": s["turnover"], "long": long, "short": short, "names": names})  # fmt: skip
        held |= {"names": [{k: n[k] for k in ("id", "ticker", "pnl_ann", "share", "days_held")} for n in part["names"]],
                 "size": part["size"], "sides": part["sides"]}  # fmt: skip
        return d.with_columns(pl.col("date").cast(pl.Date)), held


def _write(path: Path, text: str) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def build(st: Store, make=Pages, said: dict | None = None) -> dict:
    """Choose, compute what is new, and write the list. What it did, in numbers and words."""
    said = words() if said is None else said
    good, pnl, tested = candidates(st)
    chosen, out = choose(good, pnl, said.get("first", []), faults(st, said))
    to = folder(st)
    to.mkdir(parents=True, exist_ok=True)
    new = [t for t in chosen if not (to / f"{t['id']}.parquet").exists()]
    failed, before = {}, checked(st)

    def listed() -> list[dict]:
        alphas = []
        for t in chosen:
            r, check = t["result"], state(t["result"])
            check = "passed" if check == "waiting" and t["config"] in before else check
            keep = ("neutral", "sharpe", "t", "net_model", "net_best", "net_halflife", "turnover")
            alphas.append({k: t[k] for k in ("id", "name", "at", "author", "created", "thesis", "like")}
                          | {"lab": {k: r.get(k) for k in keep}, "check": check, "words": said.get("alphas", {}).get(t["name"]),
                             "error": failed.get(t["id"])})  # fmt: skip
        _write(to / "list.json", json.dumps({
            "built": datetime.now().isoformat(timespec="seconds"), "tested": tested, "good": len(good), "bar": NET, "luck": st.luck()["bar"],
            "alike": ALIKE, "alphas": alphas,
            "out": [{"id": t["id"], "name": t["name"], "at": t["at"], "net": t["result"]["net_model"], "why": t["why"]} for t in out]}))  # fmt: skip
        return alphas

    alphas = listed()  # (at once: the days of each alpha follow, about a minute for one)
    pages = make(st) if new else None
    for t in sorted(new, key=lambda t: t["at"]):  # (the opening auction's engine comes last, and only if needed)
        try:
            d, held = pages.days(t)
        except Exception as e:  # noqa: BLE001 - the others still get their page, and the list says so
            log.exception("%s", t["name"])
            failed[t["id"]] = f"{type(e).__name__}: {e}"[:300]
            continue
        tmp = to / f"{t['id']}.parquet.tmp"
        d.write_parquet(tmp)
        _write(to / f"{t['id']}.json", json.dumps(held))
        os.replace(tmp, to / f"{t['id']}.parquet")  # (last: the dashboard goes by it)
        log.info("#%d %s", t["id"], t["name"])
    if failed:
        alphas = listed()
    return {"chosen": len(chosen), "new": len(new) - len(failed), "failed": failed, "no_words": [a["name"] for a in alphas if not a["words"]]}


def main() -> None:
    from veyra.lab import memory

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    if (free := memory.free_gb()) < ROOM:
        raise SystemExit(f"only {free:.1f} GB of memory are free, {ROOM:g} are needed: try later")
    got = build(Store())
    print(f"{got['chosen']} alphas on the list, {got['new']} computed now")
    for i, why in got["failed"].items():
        print(f"FAILED #{i}: {why}")
    if got["no_words"]:
        print(f"without words of their own in {WORDS.name}: {', '.join(got['no_words'])}")


if __name__ == "__main__":
    main()
