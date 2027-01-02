"""The Daily tab: the good alphas of the lab's daily research, as JSON.

Display only. ``veyra lab pages`` (``veyra.lab.pages``) chooses them and writes what is read here, to ``ROOT``: ``list.json`` with the words, and for
each test its days and what it held. All of it is 2012-2023, the years on which the alphas were found; nothing of 2024-2026 is in these files.

Profit is a share of the book: a book of $1M holds $1M of stock, about half of it long and half short.
"""

from __future__ import annotations

import json
import math
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.dashboard.intraday import DAYS, _clean, _f, _mdd, _sr, spark

ROOT = config.DATA_DIR / "research" / "u2000" / "lab" / "pages"
CAPITAL = 1e6
SPANS = {"all": (2012, 2023), "early": (2012, 2017), "late": (2018, 2023), "recent": (2020, 2023)}
SERIES = ("gross", "cost", "borrow", "net", "turnover", "long", "short")
FAR = date(9999, 1, 1)  # nothing here is tracked in paper
C = pl.col

_cache: dict = {}


def stats(d: pl.DataFrame) -> dict:
    """Summary of the sessions ``d``, as shares of the book a year."""
    if d.height < 20:
        return {}
    x = {k: d[k].to_numpy() for k in (*SERIES, "names")}
    g, n = x["gross"], x["net"]
    mdd, under = _mdd(n)
    traded = float(x["turnover"].sum())
    out = {"days": d.height, "sr_gross": _sr(g), "sr_net": _sr(n), "t": _sr(g) * math.sqrt(d.height / DAYS),
           "vol": float(n.std(ddof=1)) * math.sqrt(DAYS), "mdd": mdd, "under": under, "hit": float((n > 0).mean()),
           "best": n.max(), "worst": n.min(), "turnover": x["turnover"].mean(), "names": x["names"].mean(),
           "sr_long": _sr(x["long"]), "sr_short": _sr(x["short"])}  # fmt: skip
    out |= {f"ret_{k}": float(x[k].mean()) * DAYS for k in SERIES if k != "turnover"}
    out |= {f"bp_{k}": float(v.sum()) / traded * 1e4 if traded > 0 else None for k, v in (("gross", g), ("cost", x["cost"] + x["borrow"]), ("net", n))}
    return _clean(out)


def periods(d: pl.DataFrame) -> dict:
    y = C("date").dt.year()
    spans = SPANS | {str(k): (k, k) for k in d["date"].dt.year().unique().sort()}
    return {k: stats(d.filter(y.is_between(a, b))) for k, (a, b) in spans.items()}


class Alphas:
    """The list with every alpha's numbers. Loaded once and kept until a file changes."""

    def __init__(self, root: Path) -> None:
        self.root, self.about = root, json.loads((root / "list.json").read_text(encoding="utf-8"))
        self.days = {a["id"]: pl.read_parquet(f) for a in self.about["alphas"] if (f := root / f"{a['id']}.parquet").exists()}
        self.stats = {i: periods(d) for i, d in self.days.items()}
        self.ids = list(self.days)
        net = None
        for i, d in self.days.items():
            x = d.select("date", C("net").alias(str(i)))
            net = x if net is None else net.join(x, on="date", how="inner")
        with np.errstate(invalid="ignore", divide="ignore"):
            self.corr = np.atleast_2d(np.corrcoef(net.drop("date").to_numpy().T)) if net is not None else np.zeros((0, 0))

    def _base(self, a: dict) -> dict:
        w = a.get("words") or {}
        text = [x.strip() for x in a["thesis"].split("\n") if x.strip()]
        out = {k: a[k] for k in ("id", "name", "at", "author", "created", "check", "lab")} | {"trouble": a["error"]}
        return out | {"title": w.get("title") or text[0][:90], "idea": w.get("idea") or " ".join(text[1:])[:600]}

    def row(self, a: dict) -> dict:
        out = self._base(a) | {"missing": a["id"] not in self.days, "alike": len(a["like"]), "stats": {}, "spark": {"v": [], "from": 0}}
        if out["missing"]:
            return out
        d, s = self.days[a["id"]], self.stats[a["id"]]
        # its gross profit no better than the best of as many tries without any edge would show
        return out | {"stats": {k: s[k] for k in SPANS}, "spark": spark(d["date"].to_list(), d["net"].to_numpy(), FAR),
                      "luck": (s["all"].get("sr_gross") or 0) < self.about["luck"]}  # fmt: skip

    def overview(self) -> dict:
        keep = ("built", "tested", "good", "bar", "alike", "luck", "out")
        return {k: self.about[k] for k in keep} | {"capital": CAPITAL, "first": self._edge(min), "last": self._edge(max),
                                                   "alphas": [self.row(a) for a in self.about["alphas"]]}  # fmt: skip

    def _edge(self, which) -> str | None:
        return str(which(which(d["date"]) for d in self.days.values())) if self.days else None

    def page(self, test: str) -> dict | None:
        """The page of one alpha; None when there is no such alpha."""
        a = next((x for x in self.about["alphas"] if str(x["id"]) == test or x["name"] == test), None)
        if a is None:
            return None
        row, w = self.row(a), a.get("words") or {}
        out = row | {k: w.get(k) for k in ("signal", "data", "watch")} | {"thesis": a["thesis"], "like": a["like"], "capital": CAPITAL, "first": self._edge(min), "last": self._edge(max)}
        if row["missing"]:
            return out
        d, j = self.days[a["id"]], self.ids.index(a["id"])
        title = {x["id"]: self._base(x) for x in self.about["alphas"]}
        daily = {"date": [str(x) for x in d["date"]], "names": d["names"].to_list()} | {k: [_f(v, 7) for v in d[k]] for k in SERIES}
        return out | {"stats": self.stats[a["id"]], "daily": daily, "held": json.loads((self.root / f"{a['id']}.json").read_text(encoding="utf-8")),
                      "corr": [{"id": i, "title": title[i]["title"], "at": title[i]["at"], "v": _f(self.corr[j, k], 3)} for k, i in enumerate(self.ids) if k != j]}  # fmt: skip


# --------------------------------------------------------------------------- what the page asks for


def _alphas() -> Alphas:
    if not (f := ROOT / "list.json").exists():
        raise FileNotFoundError("the list of daily alphas has not been made yet: run `veyra lab pages`")
    key = tuple((p.name, p.stat().st_mtime_ns) for p in (f, *sorted(ROOT.glob("*.parquet"))))
    if _cache.get("key") != key:
        _cache.clear()
        _cache.update(key=key, got=Alphas(ROOT))
    return _cache["got"]


def overview() -> dict:
    return _alphas().overview()


def alpha_page(test: str) -> dict | None:
    return _alphas().page(test)
