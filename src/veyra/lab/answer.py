"""A test's result: numbers (``result``), verdict in words, and the short text an agent reads.

Everything is about gross P&L on 2012-2023, judged without smoothing (``h0``), as in the
library (decisions 14 and 16 of docs/alpha_research/decisions.md); costs are shown beside it.
The verdict informs, it removes nothing: first how strong the result is, then what to know
about it (a copy, one year, one name). A result holds facts alone; how strong it is depends on how
many ideas there are by now, so the verdict is made when it is shown (``Store._judge``).

``Known`` holds the daily gross P&L of everything tested before at one auction, the library's and
the lab's, and finds the nearest ones by correlation: a day from open to open is another one than
from close to close, so the two kinds are not compared. What the same idea gives at the other
auction stands beside the answer (``Store.test``). ``luck_bar`` is what the best of N worthless ideas
would show. ``text`` runs in the client: nothing heavy is imported at the top.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import math
import os
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import numpy as np

    from veyra.lab.store import Store

ANN = 252
NOTHING_LEFT = 0.99  # R2 on the nearest alphas above which the rest is rounding, whatever its Sharpe
COPY = 0.85  # correlation of daily P&L from which two alphas are the same bet
SAME = 0.8  # a twin with less than this part of the Sharpe is weaker, and what is new no copy
WEAK_T = 2.0  # t of the gross P&L below which there is nothing to see
ONE_YEAR, ONE_NAME = 0.5, 0.25  # shares of the P&L from which the verdict names them
NEAR = 5
AT_LEAST = 100  # ideas the luck bar counts from the start: the first ten are not lucky for nothing
UNCHECKED = "not checked"
PERIODS = {"2020-23": (2020, 2023), "2012-17": (2012, 2017), "2018-23": (2018, 2023)}


def luck_bar(n: int, sessions: int) -> float:
    """The annualised Sharpe ratio expected of the best of ``n`` independent worthless ideas
    over ``sessions`` days: each one's daily Sharpe is luck with variance 1 / sessions. Tests
    that resemble each other make the true bar a little lower. It never counts fewer than
    ``AT_LEAST``: who sends the first idea has thrown others away before."""
    from veyra.research import stats

    if not sessions:
        return 0.0
    return stats.expected_max_sharpe(max(n, AT_LEAST), 1 / sessions) * math.sqrt(ANN)


# --------------------------------------------------------------------------- everything before


def library_matrix(source: Path, folder: Path, days: np.ndarray, at: str = "close"
                   ) -> tuple[list[str], np.ndarray]:  # fmt: skip
    """(names, matrix) of the library's stored gross P&L without smoothing at one auction: thousands of small
    files read once into one float32 matrix in ``folder``, which the workers map and which is
    made again when a file changed. Alphas stored over other sessions are left out."""
    import numpy as np
    import polars as pl

    from veyra.research import slots
    from veyra.research.alphas.base import REGISTRY

    kind = {name: a.at for name, a in REGISTRY.items()}
    h = hashlib.sha1(np.asarray(days).tobytes())
    files = []
    if source.is_dir():
        with os.scandir(source) as it:
            files = sorted(
                (e.name, e.stat().st_mtime_ns) for e in it if e.name.endswith(".parquet")
                and kind.get(e.name.removesuffix(".parquet"), "close") == at
            )
    h.update(repr(files).encode())
    path = folder / f"library_{at}_{h.hexdigest()[:12]}.npy"
    with slots.registry_lock(name="lab_library"):
        if not path.exists():
            names, rows = [], []
            for f, _ in files:
                try:
                    d = pl.read_parquet(source / f, columns=["date", "gross_h0"])
                except (OSError, pl.exceptions.PolarsError):  # being replaced, or an older layout
                    continue
                if np.array_equal(d["date"].to_numpy().astype("datetime64[D]"), days):
                    names.append(f.removesuffix(".parquet"))
                    rows.append(d["gross_h0"].to_numpy().astype(np.float32))
            for old in folder.glob(f"library_{at}_*"):
                try:
                    old.unlink()
                except OSError:  # another worker still maps it
                    continue
            path.with_suffix(".json").write_text(json.dumps(names), encoding="utf-8")
            tmp = path.with_suffix(".tmp.npy")
            np.save(tmp, np.array(rows, dtype=np.float32).reshape(len(rows), len(days)))
            os.replace(tmp, path)
        names = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
        return names, np.asarray(np.load(path, mmap_mode="r"))


def lab_matrix(store: Store, days: np.ndarray, at: str = "close") -> np.ndarray:
    """The lab's own stored P&L at one auction, one record (``id`` of the test, ``pnl``) each: a file beside
    the database that the workers map together, since 100,000 of them take 1 GB. Whoever looks
    first after a test appends it."""
    import numpy as np

    from veyra.research import slots

    record = np.dtype([("id", "<i8"), ("pnl", "<f4", (len(days),))])
    axis = hashlib.sha1(np.asarray(days).tobytes()).hexdigest()[:8]
    path = store.path.parent / f"lab_{at}_{store.counter('born')}_{axis}.f32"
    with slots.registry_lock(poll=0.01, name="lab_pnl"):
        if not path.exists():
            for old in path.parent.glob(f"lab_{at}_*.f32"):  # of other sessions or another database
                with contextlib.suppress(OSError):  # another worker still maps it
                    old.unlink()
            path.touch()
        with open(path, "r+b") as f:
            n = path.stat().st_size // record.itemsize  # (a kill may have cut the last short)
            last = 0
            if n:
                f.seek((n - 1) * record.itemsize)
                last = int.from_bytes(f.read(8), "little")
            f.seek(n * record.itemsize)
            while (part := store.pnl(days, at, last))[0]:
                new = np.empty(len(part[0]), dtype=record)
                new["id"], new["pnl"] = part
                f.write(new.tobytes())
                n, last = n + len(new), part[0][-1]
    if n == 0:
        return np.empty(0, dtype=record)
    return np.asarray(np.memmap(path, dtype=record, mode="r", shape=(n,)))


class Known:
    """Daily gross P&L of every alpha tested before at the auction ``at``, one row each."""

    def __init__(self, source: Path, store: Store, days: np.ndarray, at: str = "close"):
        import numpy as np

        self.source, self.store, self.days, self.at = source, store, days, at
        self.lab = lab_matrix(store, days, at)
        self.lab_sd = np.empty(0)
        self.refresh_library()

    def refresh_library(self) -> None:
        folder = self.store.path.parent
        self.names, self.pnl = library_matrix(self.source, folder, self.days, self.at)
        self.sd = _spread(self.pnl)

    def refresh_lab(self) -> None:
        import numpy as np

        self.lab = lab_matrix(self.store, self.days, self.at)
        while len(self.lab_sd) < len(self.lab):  # in parts: the first look may see 1 GB
            x = self.lab["pnl"][len(self.lab_sd) :][:1000]
            self.lab_sd = np.concatenate([self.lab_sd, _spread(x)])

    def nearest(self, y: np.ndarray, name: str = "", config: str = "", idea: int | None = None
                ) -> dict:  # fmt: skip
        """The ``NEAR`` alphas whose daily P&L correlates most with ``y``, either sign, and what
        is left of ``y`` after a regression on them. ``name`` (a library alpha) and ``config``
        are the tested alpha itself, left out. Variants from the same file (``idea``), whenever they
        were tested, that are as near come on top, marked: the regression is on the others, or
        nothing would remain. Of repeats the newest counts; one that seems to see the future is
        nobody's neighbour."""
        import numpy as np

        from veyra.research import stats

        self.refresh_lab()
        yc = np.asarray(y - y.mean(), dtype=np.float32)
        norm = float(np.linalg.norm(yc))
        out = {"nearest": [], "rest_sharpe": None, "rest_t": None, "rest_r2": None}
        if norm == 0:
            return out
        found = []
        for i, c in _strongest(self.pnl, self.sd, yc, norm):
            if self.names[i] != name:
                found.append((c, {"name": self.names[i], "id": None}, self.pnl[i]))
        ids = lambda sql, *args: np.isin(  # noqa: E731
            self.lab["id"], [r["id"] for r in self.store.rows(f"SELECT id FROM tests {sql}", *args)]
        )
        mine = ids("WHERE config = ? OR suspect", config)
        mine |= ids("WHERE status = 'ok' AND id NOT IN (SELECT MAX(id) FROM tests "
                    "WHERE status = 'ok' GROUP BY config)")  # fmt: skip
        file = ids("WHERE idea = ?", idea) & ~mine
        siblings = []
        for skip, sibling, into in ((mine | file, False, found), (~file, True, siblings)):
            for i, c in _strongest(self.lab["pnl"], self.lab_sd, yc, norm, skip):
                t = self.store.row(
                    "SELECT id, name FROM tests WHERE id = ?", int(self.lab["id"][i])
                )
                into.append((c, t | {"sibling": sibling}, self.lab["pnl"][i]))
        found = sorted(found, key=lambda f: -abs(f[0]))[:NEAR]
        least = abs(found[-1][0]) if len(found) == NEAR else 0.0
        shown = found + [f for f in siblings if abs(f[0]) >= least][:3]
        shown.sort(key=lambda f: -abs(f[0]))
        out["nearest"] = [f[1] | {"corr": f[0], "sharpe": _sharpe(f[2])} for f in shown]
        if found:
            X = np.stack([f[2] for f in found]).T.astype(np.float64)
            A = np.column_stack([np.ones(len(X)), X])
            b = np.linalg.lstsq(A, y, rcond=None)[0]
            r = y - X @ b[1:]
            if r.std() > 1e-6 * y.std():
                out |= {"rest_sharpe": _sharpe(r), "rest_t": stats.newey_west_t(r, 10)}
            out["rest_r2"] = float(1 - r.var() / y.var())
        return out


def _spread(x: np.ndarray) -> np.ndarray:
    """Norm of each demeaned row, 0 for a row that never moves or holds a NaN."""
    import numpy as np

    return np.nan_to_num(x.std(axis=1, dtype=np.float64) * math.sqrt(x.shape[1]))


def _strongest(x, sd, yc, norm, skip=slice(0)) -> list[tuple[int, float]]:
    import numpy as np

    if not len(x):
        return []
    with np.errstate(divide="ignore", invalid="ignore"):
        c = np.nan_to_num(np.where(sd > 0, (x @ yc) / (sd * norm), 0.0))
    c[skip] = 0.0
    best = np.argsort(-np.abs(c))[: NEAR + 1]
    return [(int(i), float(c[i])) for i in best if c[i] != 0]


def _sharpe(x) -> float:
    sd = float(x.std(ddof=1, dtype="float64"))
    return float(x.mean(dtype="float64")) / sd * math.sqrt(ANN) if sd > 0 else 0.0


# --------------------------------------------------------------------------- numbers


def by_period(days: bytes, pnl: bytes) -> dict[str, float]:
    """Gross Sharpe ratio without smoothing in each of ``PERIODS`` that has sessions, from a test's
    stored P&L: so answers from before this line have it too."""
    import numpy as np

    year = np.frombuffer(days, np.int64).astype("datetime64[D]").astype("datetime64[Y]").astype(int) + 1970
    g = np.frombuffer(pnl, np.float32)
    parts = {k: g[(year >= a) & (year <= z)] for k, (a, z) in PERIODS.items()}
    return {k: _sharpe(x) for k, x in parts.items() if len(x) > 1}


def result(ev, near: dict, factors, names_a_day: float, later: dict | None = None) -> dict:
    """What is stored and shown of an evaluation (``fast_eval``, both neutralisations); ``later``:
    what ``trading`` adds, above all of an opening alpha whose trades are done after the auction."""
    from veyra.research import risk, timing

    s, a = ev.summary, ev.alpha
    h0 = next(r for r in ev.by_halflife if r["halflife"] == 0)
    at = ev.attribution["h0"]
    g = ev.pnl["gross_h0"].to_numpy()
    by_year = {str(y): float(g[ev.pnl["date"].dt.year() == y].sum())
               for y in ev.pnl["date"].dt.year().unique()}  # fmt: skip
    best = max(by_year, key=by_year.get)
    style = risk.attribute(g, g, factors)
    corr = {k[5:]: v for k, v in style.items() if k.startswith("corr_") and v == v}
    other = ev.other.summary if ev.other else {}
    n = {
        "window": f"{ev.start} to {ev.end}", "at": a.at, "decided": timing.clock(a.at),
        "neutral": a.neutral, "transform": a.transform, "scale": a.scale, "gated": a.gated,
        "sharpe": h0["sharpe_gross"], "t": s["pnl_t_h0"], "ann": h0["ann_ret_gross"],
        "sharpe_best": s["sharpe_gross_best"], "halflife": s["halflife_gross"],
        "other_neutral": ev.other.alpha.neutral if ev.other else None,
        "other_sharpe": other.get("sharpe_gross_h0"),
        "ic": s["ic_mean"], "ic_t": s["ic_t_nw"], "ic_5": ev.decay[4], "ic_20": ev.decay[19],
        "ic_event": s["ic_event_mean"], "ic_event_t": s["ic_event_t_nw"],
        "years": {str(r["year"]): r["sharpe_gross_h0"] for r in ev.by_year},
        "long_ann": at["sides"]["long_ann"], "short_ann": at["sides"]["short_ann"],
        "long_sharpe": at["sides"]["sharpe_long"], "short_sharpe": at["sides"]["sharpe_short"],
        "size": {b["bucket"]: {"sharpe": b["sharpe"], "share": b["share"]} for b in at["size"]},
        "turnover": h0["turnover"], "turnover_best": s["turnover_at_gross"],
        "net": h0["sharpe_net"], "net_best": s["sharpe_net"], "net_halflife": s["halflife"],
        "net_model": s["sharpe_net_model"],
        "clipped": at["clipped"]["sharpe_gross"], "top10_names": at["top10_names_share"],
        "top1pct_days": at["top1pct_share"],
        "top_names": [x["ticker"] or x["id"] for x in at["names"][:3]],
        "top1_name": at["names"][0]["share"] if at["names"] else None,
        "top_year": best, "top_year_share": by_year[best] / g.sum() if g.sum() > 0 else None,
        "after_mom_rev": s["mr_resid_sharpe_h0"], "mom_rev_r2": s["mr_r2_h0"],
        "after_styles": style["sharpe_resid_net"], "style_r2": style["style_r2"],
        "styles": dict(sorted(corr.items(), key=lambda kv: -abs(kv[1]))[:3]),
        "coverage": s["coverage"], "names_a_day": names_a_day, "zeros": s["sparsity"],
        **(later or {}), **near,
        "lookahead": {"synthetic": UNCHECKED, "real": UNCHECKED, "note": ""},
    }  # fmt: skip
    return _plain(n)


def _plain(x):
    """Numbers as Python's own, those that are not finite as None (valid JSON)."""
    if isinstance(x, dict):
        return {k: _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    if isinstance(x, (str, bool, int, type(None))):
        return x
    x = float(x)
    return x if math.isfinite(x) else None


STALE = "not ruled out: stored arrays out of date"
NOTHING_TO_COMPARE = "untestable: no score that varies"  # near the days compared: few events


def judge_check(problems: list[str]) -> str:
    """The outcome of a look-ahead check from the problems it returned: "pass", "found: ...",
    or one that is neither: "error: ..", "not ruled out: ..", "untestable: ..."."""
    if not problems:
        return "pass"
    # what was not looked at comes before "nothing to compare", which excuses nothing then
    problems = sorted(problems, key=lambda m: m.startswith(NOTHING_TO_COMPARE))
    text = " | ".join(problems)[:500]
    kinds = ["error" if "error:" in m else "stale" if m.startswith("stale:")
             else "untestable" if "untestable" in m else "found" for m in problems]  # fmt: skip
    if "found" in kinds:
        return f"found: {text}"
    if "error" in kinds:
        return f"error: {text}"
    if "stale" in kinds:
        return f"{STALE}: {text}"
    return text if text.startswith("untestable") else f"untestable: {text}"


def suspected(r: dict) -> bool:
    """Whether a look-ahead check found something."""
    return any(r["lookahead"].get(k, "").startswith("found") for k in ("synthetic", "real"))


def verdict(r: dict, bar: float) -> str:
    """How strong the result is beside the luck bar ``bar`` (of today), then what to know about
    it, in words; the numbers it rests on stand beside it in the answer (``_plain`` ones: None for
    what is no number)."""
    if suspected(r):
        return "look-ahead suspected"
    strength = _strength(r, bar)
    if r["lookahead"].get("pending"):
        strength = "above the luck bar" if strength.startswith("clear") else strength
        return "; ".join(["look-ahead check pending", strength, *_remarks(r)])
    return "; ".join([strength, *_remarks(r)])


def _strength(r: dict, bar: float) -> str:
    t, look = r["t"], r["lookahead"]
    if t is None:
        return "nothing: hardly a day with a P&L"
    if t < WEAK_T:
        return "nothing" if t > -WEAK_T else f"nothing as sent, the opposite sign has t {-t:.1f}"
    if (r["sharpe"] or 0.0) <= bar:
        return "weak"
    unseen = look["real"].startswith(NOTHING_TO_COMPARE)  # else the check saw what it can judge
    if look["real"] == "pass" or (look["synthetic"] == "pass" and unseen):
        return "clear"
    return "clear on the numbers, look-ahead not ruled out"


def _remarks(r: dict) -> list[str]:
    s, out = r["sharpe"] or 0.0, []
    if (r["t"] or 0.0) >= WEAK_T and r["lookahead"].get("synthetic", "").startswith(
        ("error", "untestable")
    ):
        out.append("made-up check not possible")
    # (a twin with the other sign is no copy: one of the two is wrong)
    twin = next((n for n in r["nearest"] if n["corr"] >= COPY
                 and not n.get("sibling") and not n.get("suspect")), None)  # fmt: skip
    if twin:
        weaker = s > 0 and twin["sharpe"] < SAME * s
        out.append(f"{'like' if weaker else 'copy of'} {twin['name']}"
                   + (f" (#{twin['id']})" if twin["id"] else "")
                   + (f", which has Sharpe {twin['sharpe']:.2f}" if weaker else ""))  # fmt: skip
    if (r["t"] or 0.0) >= WEAK_T:
        if (r.get("top_year_share") or 0.0) >= ONE_YEAR and len(r["years"]) > 2:
            out.append(f"mostly {r['top_year']}")
        if (r.get("top1_name") or 0.0) >= ONE_NAME:
            out.append(f"{r['top1_name']:.0%} of it {r['top_names'][0]}")
    return out


# --------------------------------------------------------------------------- text


def _f(x, how: str = ".2f") -> str:
    return "-" if x is None else format(x, how)


AUCTION = {  # kind -> where it trades, and what a day of its P&L is
    "close": "traded in the closing auction, held from close to close",
    "open": "traded in the opening auction, held from open to open",
}
# measured by ``opening.auction_dollars``: how little can be traded there
SMALL_OPEN = ("Capacity     the opening auction is about 0.75% of a median stock's daily volume, about"
              " $60k a day in the least liquid third (2023): P&L from there can hardly be traded")


def text(t: dict) -> str:
    """A stored test (``Store.test``) as the answer an agent reads: under 40 lines."""
    head = f"#{t['id']} {t['name']}  by {t['author']}, {t['created'][:16].replace('T', ' ')}"
    if t["status"] != "ok":
        return f"{head}\nFAILED: {t['error']}" + _notes(t)
    r = t["result"]
    luck, look = t["luck"], r["lookahead"]
    n = luck["ideas"] + luck["library"]
    extra = "".join(f", {x}" for x in (r["transform"] != "rank" and "z-scores",
                                       r["scale"] != "rank" and "sized by volatility",
                                       r["gated"] and "gated") if x)  # fmt: skip
    size = "  ".join(f"{k} {_f(v['sharpe'])} ({_f(v['share'], '.0%')} of P&L)"
                     for k, v in r["size"].items())  # fmt: skip
    periods = ", ".join(f"{k} {_f(v)}" for k, v in t.get("periods", {}).items())
    later = []
    if "sharpe_0935" in r:
        later = [f"Five min on  auction {_f(r['sharpe'])}, first price from 09:35 {_f(r['sharpe_0935'])}"
                 f" (t {_f(r['t_0935'])}, {_f(r['ann_0935'], '.1%')} a year)"]  # fmt: skip
    if "sharpe_1000" in r:
        later[0] += (f", average of 09:35-10:00 {_f(r['sharpe_1000'])} (t {_f(r['t_1000'])},"
                     f" {_f(r['ann_1000'], '.1%')}): the same book traded later")  # fmt: skip
        later += [f"             net at that average, with the modelled costs of those minutes:"
                  f" {_f(r['net_1000'])} unsmoothed" + (
                      f", {_f(r['net_best_1000'])} at half-life {_f(r['net_halflife'], 'g')}"
                      if r["net_halflife"] else "")]  # fmt: skip
    model = ("modelled slippage of the auction, and impact on its dollars" if "spread_part" in r else
             "one modelled spread for all hours, an older model: --again")  # fmt: skip
    out = [
        head,
        f"VERDICT: {t['verdict']}",
        f"auction {r['at']}: decided at {r['decided']}, {AUCTION[r['at']]}",
        f"window {r['window']}, neutral to {r['neutral']}{extra}; Sharpe ratios are gross unless said",
        f"Sharpe       {_f(r['sharpe'])} unsmoothed (t {_f(r['t'])}, {_f(r['ann'], '.1%')} a year)"
        + (f"; {periods}" if periods else ""),
        f"             best {_f(r['sharpe_best'])} at half-life {_f(r['halflife'], 'g')};"
        f" {r['other_neutral']}: {_f(r['other_sharpe'])}",
        f"Luck bar     {_f(luck['bar'])} today = best of {max(n, AT_LEAST):,} worthless ideas"
        + (f" ({luck['ideas']:,} of the lab, alone {_f(luck['bar_lab'])})" if luck["library"] else "")
        + (f" (so far there are {n:,})" if n < AT_LEAST else ""),
        f"Rank IC      {_f(r['ic'], '.4f')} (t {_f(r['ic_t'], '.1f')}) next day; 5th day"
        f" {_f(r['ic_5'], '.4f')}, 20th {_f(r['ic_20'], '.4f')}",
        "By year      " + "  ".join(f"{y[2:]}: {_f(v, '.1f')}" for y, v in r["years"].items()),
        f"Sides        long {_f(r['long_sharpe'])} ({_f(r['long_ann'], '.1%')} a year over the market),"
        f" short {_f(r['short_sharpe'])} ({_f(r['short_ann'], '.1%')})",
        f"By liquidity {size}",
        *([SMALL_OPEN] if r["at"] == "open" else []),
        *later,
        f"Turnover     {_f(r['turnover'], '.0%')} a day unsmoothed, {_f(r['turnover_best'], '.0%')}"
        " at the best half-life",
        f"Net of 5 bps {_f(r['net'])} unsmoothed; best {_f(r['net_best'])} at half-life"
        f" {_f(r['net_halflife'], 'g')} ({_f(r['net_model'])} for a book of $1M with"
        f" {model})",
        f"Outliers     {_f(r['clipped'])} with daily returns cut at 30%; top 10 names"
        f" {_f(r['top10_names'], '.0%')} of P&L ({', '.join(r['top_names'])}), top 1% of"
        f" name-days {_f(r['top1pct_days'], '.0%')}",
        f"What is left {_f(r['after_mom_rev'])} after momentum and reversal"
        f" (R2 {_f(r['mom_rev_r2'], '.0%')}), {_f(r['after_styles'])} after styles"
        f" (R2 {_f(r['style_r2'], '.0%')}; "
        + ", ".join(f"{k} {_f(v, '+.2f')}" for k, v in r["styles"].items()) + ")",
        f"Coverage     {_f(r['coverage'], '.0%')} of the universe, {_f(r['names_a_day'], '.0f')} names a day"
        " with a view",
    ]  # fmt: skip
    if (r["zeros"] or 0) > 0.5:
        out.append(f"Sparse       {_f(r['zeros'], '.0%')} of names score 0; IC of the others"
                   f" {_f(r['ic_event'], '.4f')} (t {_f(r['ic_event_t'], '.1f')})")  # fmt: skip
    if w := t.get("twin"):
        out.append(f"The same idea at the {w['at']}: Sharpe {_f(w['sharpe'])} (t {_f(w['t'], '.1f')}), "
                   f"{w['verdict']} (#{w['id']} {w['name']})")  # fmt: skip
    out.append(f"Nearest      by correlation of daily P&L, among those at the {r['at']}"
               + ("" if r["nearest"] else ": none yet"))  # fmt: skip
    for n in r["nearest"]:
        out.append(f"  {n['corr']:+.2f}  {n['name']}" + (f" (#{n['id']})" if n["id"] else " (library)")
                   + f"  Sharpe {_f(n['sharpe'])}" + ("  (same file)" if n.get("sibling") else "")
                   + ("  (look-ahead suspected since)" if n.get("suspect") else ""))  # fmt: skip
    if r["rest_r2"] is not None:
        others = sum(not n.get("sibling") for n in r["nearest"])
        out.append(f"  after a regression on the {others} not of this file: " + (
            f"Sharpe {_f(r['rest_sharpe'])} (t {_f(r['rest_t'], '.1f')}, R2 {_f(r['rest_r2'], '.0%')})"
            if r["rest_r2"] < NOTHING_LEFT else "nothing of its own is left (R2 over 99%)"))  # fmt: skip
    out.append(f"Look-ahead   synthetic data: {look['synthetic'][:300]}")
    out.append(f"             real data: {look['real'][:300]}")
    out += [f"             {look[k][:300]}" for k in ("note", "stopped") if look.get(k)]
    return "\n".join(out) + _notes(t)


def _notes(t: dict) -> str:
    return "".join(f"\nNote {n['created'][:10]} {n['author']}: {n['text']}" for n in t["notes"])
