"""A test's result: numbers (``result``), verdict in words, and the short text an agent reads.

Everything is about gross P&L on 2012-2021, judged without smoothing (``h0``), as in the
library (decisions 14 and 16 of docs/alpha_research/decisions.md); costs are shown beside it.
The verdict informs, it removes nothing.

``Known`` holds the daily gross P&L of everything tested before, the library's and the lab's,
and finds the nearest ones by correlation. ``luck_bar`` is what the best of N worthless ideas
would show. ``text`` runs in the client: nothing heavy is imported at the top.
"""

from __future__ import annotations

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
COPY = 0.85  # correlation of daily P&L from which two alphas are the same bet
WEAK_T = 2.0  # t of the gross P&L below which there is nothing to see
NEAR = 5
UNCHECKED = "not checked"


def luck_bar(n: int, sessions: int) -> float:
    """The annualised Sharpe ratio expected of the best of ``n`` independent worthless ideas
    over ``sessions`` days: each one's daily Sharpe is luck with variance 1 / sessions. Tests
    that resemble each other make the true bar a little lower."""
    from veyra.research import stats

    return stats.expected_max_sharpe(n, 1 / sessions) * math.sqrt(ANN) if sessions else 0.0


# --------------------------------------------------------------------------- everything before


def library_matrix(source: Path, folder: Path, days: np.ndarray) -> tuple[list[str], np.ndarray]:
    """(names, matrix) of the library's stored gross P&L without smoothing: thousands of small
    files read once into one float32 matrix in ``folder``, which the workers map and which is
    made again when a file changed. Alphas stored over other sessions are left out."""
    import numpy as np
    import polars as pl

    from veyra.research import slots

    h = hashlib.sha1(np.asarray(days).tobytes())
    files = []
    if source.is_dir():
        with os.scandir(source) as it:
            files = sorted(
                (e.name, e.stat().st_mtime_ns) for e in it if e.name.endswith(".parquet")
            )
    h.update(repr(files).encode())
    path = folder / f"library_{h.hexdigest()[:12]}.npy"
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
            for old in folder.glob("library_*"):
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


class Known:
    """Daily gross P&L of every alpha tested before, one row each."""

    def __init__(self, source: Path, store: Store, days: np.ndarray):
        import numpy as np

        self.source, self.store, self.days = source, store, days
        self.lab: list[dict] = []
        self.lab_pnl = np.empty((0, len(days)), dtype=np.float32)
        self.lab_sd = np.empty(0)
        self.refresh_library()

    def refresh_library(self) -> None:
        self.names, self.pnl = library_matrix(self.source, self.store.path.parent, self.days)
        self.sd = _spread(self.pnl)

    def refresh_lab(self) -> None:
        import numpy as np

        new, x = self.store.pnl(self.days, self.lab[-1]["id"] if self.lab else 0)
        if new:
            self.lab += new
            self.lab_pnl = np.concatenate([self.lab_pnl, x])
            self.lab_sd = np.concatenate([self.lab_sd, _spread(x)])

    def nearest(self, y: np.ndarray, name: str = "", config: str = "", job: int = 0) -> dict:
        """The ``NEAR`` alphas whose daily P&L correlates most with ``y``, either sign, and what
        is left of ``y`` after a regression on them. ``name`` (a library alpha) and ``config``
        are the tested alpha itself, left out; those of the same ``job`` are marked."""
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
        skip = [k for k, t in enumerate(self.lab) if t["config"] == config]
        for i, c in _strongest(self.lab_pnl, self.lab_sd, yc, norm, skip):
            t = self.lab[i]
            found.append((c, {"name": t["name"], "id": t["id"], "sibling": t["job"] == job},
                          self.lab_pnl[i]))  # fmt: skip
        found = sorted(found, key=lambda f: -abs(f[0]))[:NEAR]
        out["nearest"] = [f[1] | {"corr": f[0], "sharpe": _sharpe(f[2])} for f in found]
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


def _strongest(x, sd, yc, norm, skip=()) -> list[tuple[int, float]]:
    import numpy as np

    if not len(x):
        return []
    with np.errstate(divide="ignore", invalid="ignore"):
        c = np.nan_to_num(np.where(sd > 0, (x @ yc) / (sd * norm), 0.0))
    c[list(skip)] = 0.0
    best = np.argsort(-np.abs(c))[: NEAR + 1]
    return [(int(i), float(c[i])) for i in best if c[i] != 0]


def _sharpe(x) -> float:
    sd = float(x.std(ddof=1, dtype="float64"))
    return float(x.mean(dtype="float64")) / sd * math.sqrt(ANN) if sd > 0 else 0.0


# --------------------------------------------------------------------------- numbers


def result(ev, near: dict, count: dict, factors, names_a_day: float) -> dict:
    """What is stored and shown of an evaluation (``fast_eval``, both neutralisations)."""
    from veyra.research import risk

    s, a = ev.summary, ev.alpha
    h0 = next(r for r in ev.by_halflife if r["halflife"] == 0)
    at = ev.attribution["h0"]
    g = ev.pnl["gross_h0"].to_numpy()
    style = risk.attribute(g, g, factors)
    corr = {k[5:]: v for k, v in style.items() if k.startswith("corr_") and v == v}
    other = ev.other.summary if ev.other else {}
    n = {
        "window": f"{ev.start} to {ev.end}", "neutral": a.neutral, "transform": a.transform,
        "scale": a.scale, "gated": a.gated,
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
        "after_mom_rev": s["mr_resid_sharpe_h0"], "mom_rev_r2": s["mr_r2_h0"],
        "after_styles": style["sharpe_resid_net"], "style_r2": style["style_r2"],
        "styles": dict(sorted(corr.items(), key=lambda kv: -abs(kv[1]))[:3]),
        "coverage": s["coverage"], "names_a_day": names_a_day, "zeros": s["sparsity"],
        **near,
        "count": count, "bar": luck_bar(count["ideas"] + count["library"], count["sessions"]),
        "bar_lab": luck_bar(count["ideas"], count["sessions"]),
        "lookahead": {"synthetic": UNCHECKED, "real": UNCHECKED, "note": ""},
    }  # fmt: skip
    n["verdict"] = verdict(n)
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


def judge_check(problems: list[str]) -> str:
    """The outcome of a look-ahead check from the problems it returned: "pass", "untestable: ..",
    "error: .." (neither is a pass) or "found: ..."."""
    if not problems:
        return "pass"
    text = " | ".join(problems)[:500]
    known = [k for m in problems for k in ("untestable", "error:") if k in m]
    if len(known) < len(problems):
        return f"found: {text}"
    return ("error: " if "error:" in known else "untestable: ") + text


def verdict(r: dict) -> str:
    """One line in words; the numbers it rests on stand beside it in the answer."""
    look = r["lookahead"]
    if any(look[k].startswith("found") for k in ("synthetic", "real")):
        return "look-ahead suspected"
    t, s = r["t"] or 0.0, r["sharpe"] or 0.0
    if not t >= WEAK_T:  # NaN too
        return "nothing" if t > -WEAK_T else f"nothing as sent; the opposite sign has t {-t:.1f}"
    twin = next((n for n in r["nearest"] if abs(n["corr"]) >= COPY and not n.get("sibling")), None)
    if twin:
        sign = "" if twin["corr"] > 0 else "the opposite of "
        return f"copy of {sign}{twin['name']}" + (f" (#{twin['id']})" if twin["id"] else "")
    if s <= r["bar"]:
        return "weak"
    if look["real"] == "pass" or (look["synthetic"] == "pass" and look["real"].startswith("unt")):
        return "clear"
    return "clear on the numbers; look-ahead not ruled out"


# --------------------------------------------------------------------------- text


def _f(x, how: str = ".2f") -> str:
    return "-" if x is None else format(x, how)


def text(t: dict) -> str:
    """A stored test (``Store.test``) as the answer an agent reads: under 40 lines."""
    head = f"#{t['id']} {t['name']}  by {t['author']}, {t['created'][:16].replace('T', ' ')}"
    if t["status"] != "ok":
        return f"{head}\nFAILED: {t['error']}" + _notes(t)
    r = t["result"]
    c, look = r["count"], r["lookahead"]
    extra = "".join(f", {x}" for x in (r["transform"] != "rank" and "z-scores",
                                       r["scale"] != "rank" and "sized by volatility",
                                       r["gated"] and "gated") if x)  # fmt: skip
    size = "  ".join(f"{k} {_f(v['sharpe'])} ({_f(v['share'], '.0%')} of P&L)"
                     for k, v in r["size"].items())  # fmt: skip
    out = [
        head,
        f"VERDICT: {r['verdict']}",
        f"window {r['window']}, neutral to {r['neutral']}{extra}; Sharpe ratios are gross unless said",
        f"Sharpe       {_f(r['sharpe'])} unsmoothed (t {_f(r['t'])}, {_f(r['ann'], '.1%')} a year);"
        f" best {_f(r['sharpe_best'])} at half-life {_f(r['halflife'], 'g')};"
        f" {r['other_neutral']}: {_f(r['other_sharpe'])}",
        f"Luck bar     {_f(r['bar'])} = best of {c['ideas'] + c['library']:,} worthless ideas"
        f" ({c['ideas']:,} of the lab, alone {_f(r['bar_lab'])})",
        f"Rank IC      {_f(r['ic'], '.4f')} (t {_f(r['ic_t'], '.1f')}) next day; 5th day"
        f" {_f(r['ic_5'], '.4f')}, 20th {_f(r['ic_20'], '.4f')}",
        "By year      " + "  ".join(f"{y[2:]}: {_f(v, '.1f')}" for y, v in r["years"].items()),
        f"Sides        long {_f(r['long_sharpe'])} ({_f(r['long_ann'], '.1%')} a year over the market),"
        f" short {_f(r['short_sharpe'])} ({_f(r['short_ann'], '.1%')})",
        f"By liquidity {size}",
        f"Turnover     {_f(r['turnover'], '.0%')} a day unsmoothed, {_f(r['turnover_best'], '.0%')}"
        " at the best half-life",
        f"Net of 5 bps {_f(r['net'])} unsmoothed; best {_f(r['net_best'])} at half-life"
        f" {_f(r['net_halflife'], 'g')} ({_f(r['net_model'])} with modelled spread and impact)",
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
    out.append("Nearest      by correlation of daily P&L" + ("" if r["nearest"] else ": none yet"))
    for n in r["nearest"]:
        out.append(f"  {n['corr']:+.2f}  {n['name']}" + (f" (#{n['id']})" if n["id"] else " (library)")
                   + f"  Sharpe {_f(n['sharpe'])}" + ("  (same file)" if n.get("sibling") else ""))  # fmt: skip
    if r["nearest"]:
        out.append(f"  after a regression on these {len(r['nearest'])}: Sharpe {_f(r['rest_sharpe'])}"
                   f" (t {_f(r['rest_t'], '.1f')}, R2 {_f(r['rest_r2'], '.0%')})")  # fmt: skip
    out.append(f"Look-ahead   synthetic data: {look['synthetic'][:300]}")
    out.append(f"             real data: {look['real'][:300]}")
    out += [f"             {look[k][:300]}" for k in ("note", "stopped") if look.get(k)]
    return "\n".join(out) + _notes(t)


def _notes(t: dict) -> str:
    return "".join(f"\nNote {n['created'][:10]} {n['author']}: {n['text']}" for n in t["notes"])
