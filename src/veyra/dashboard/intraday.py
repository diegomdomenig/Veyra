"""The Intraday tab: the alphas that are tracked in paper, and the strategies built from them, as JSON.

Display only: it prices no trade. ``research/intraday/tracked.json`` is the register: which alphas are on the pile, what each one does, when it was
written down and since when it is *tracked in paper*. The numbers come from what these wrote to ``ROOT``:

- ``veyra.research.intraday.alone``: every alpha traded on its own, for its page;
- ``veyra.research.intraday.strategy``: the alphas in one $1M book, for the strategy's page;
- the live program's comparison (``PAPER``): what the paper account made with each trade.

These files hold 2024-2026: they are results of looks the owner ordered and that are logged in ``docs/alpha_research/holdout_log.md``. Three periods
of the backtest were used to pick the alphas: 2012-2021, where they were found; 2022-2023, to choose them; 2024 until the tracking began, to take
seven out of 22. Only the sessions since then are new to them.
"""

from __future__ import annotations

import json
import math
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config

ROOT = config.PROJECT_ROOT / "data" / "ho_book" / "research" / "intraday" / "strategy"
PAPER = config.PROJECT_ROOT / "data" / "live" / "paper" / "compare" / "lots.parquet"
REGISTER = Path(__file__).parents[1] / "research" / "intraday" / "tracked.json"
DAYS = 252
CAPITAL, UNIT = 1e6, 25_000.0
RECENT, EXTREMES, BINS, SPARK = 25, 10, 41, 160
SIZINGS = {"tilt": "Volatility + alpha weights", "vol": "Volatility", "equal": "Equal dollars"}
MEANS = ("trades", "names", "n_long", "n_short", "alphas", "n_overnight", "etfs", "p10", "p50", "p90", "bought", "long", "short",
         "overnight", "peak", "max_pos", "top10", "turnover", "hedge_turnover")  # fmt: skip
MONEY = ("gross", "net", "cost", "pnl_long", "pnl_short", "bought", "long", "short", "overnight", "peak", "max_pos", "top10",
         "turnover", "hedge_turnover")  # fmt: skip
COUNTS = ("trades", "names", "n_long", "n_short", "alphas", "n_overnight")
C = pl.col

_cache: dict = {}


# --------------------------------------------------------------------------- small numbers


def _f(x, nd: int = 4) -> float | None:
    if x is None:
        return None
    x = float(x)
    return round(x, nd) if math.isfinite(x) else None


def _clean(d: dict, nd: int = 6) -> dict:
    return {k: _f(v, nd) if isinstance(v, float | np.floating) else int(v) if isinstance(v, np.integer) else v for k, v in d.items()}


def _sr(x: np.ndarray) -> float:
    sd = x.std(ddof=1) if len(x) > 2 else 0.0
    return float(x.mean() / sd * math.sqrt(DAYS)) if sd > 0 else float("nan")


def _mdd(x: np.ndarray) -> tuple[float, int]:
    """Largest fall of the cumulative sum from its running peak, and the longest stretch in sessions below a peak."""
    if not len(x):
        return float("nan"), 0
    c = np.concatenate(([0.0], np.cumsum(x)))
    dd = c - np.maximum.accumulate(c)
    under, longest = 0, 0
    for v in dd[1:]:
        under = under + 1 if v < -1e-12 else 0
        longest = max(longest, under)
    return float(dd.min()), longest


def tstat(session: np.ndarray, weight: np.ndarray, gross: np.ndarray, cal: np.ndarray, lag: int) -> float | None:
    """Of the weighted mean, clustered by session with Newey-West over ``lag`` sessions: ``r5_run.tstat``, whose reports these numbers match."""
    if np.unique(session).size < 2:
        return None
    m = float(weight @ gross / weight.sum())
    u = np.bincount(np.searchsorted(cal, session), weight * (gross - m), minlength=cal.size) / weight.sum()
    v = float(u @ u)
    s = v + 2 * sum((1 - k / (lag + 1)) * float(u[k:] @ u[:-k]) for k in range(1, lag + 1))
    s = s if s > 0 else v
    return m / math.sqrt(s) if s > 0 else None


# --------------------------------------------------------------------------- the register and the periods


def register(path: Path | None = None) -> dict:
    d = json.loads((path or REGISTER).read_text(encoding="utf-8"))
    for a in d["alphas"]:
        a.setdefault("tracked_since", d["tracked_since"])
    return d


def periods(since: date, last: date) -> dict[str, tuple[date, date]]:
    """First and last day of each period. The backtest's three end where the tracking begins; ``y1`` is the last twelve months."""
    eve, far = since - timedelta(days=1), date(9999, 12, 31)
    return {
        "all": (date(2012, 1, 1), far), "is": (date(2012, 1, 1), date(2021, 12, 31)), "cf": (date(2022, 1, 1), date(2023, 12, 31)),
        "ho": (date(2024, 1, 1), eve), "before": (date(2012, 1, 1), eve), "y1": (last - timedelta(days=365), far), "tracked": (since, far),
    }  # fmt: skip


def _within(d: pl.DataFrame, col: str, a: date, b: date) -> pl.DataFrame:
    return d.filter(C(col).is_between(a, b))


def spark(dates: list[date], net: np.ndarray, since: date) -> dict:
    """The cumulative net profit in about ``SPARK`` points, and the first of them that is tracked."""
    if not len(net):
        return {"v": [], "from": 0}
    c = np.cumsum(net)
    i = np.unique(np.linspace(0, len(c) - 1, min(SPARK, len(c))).round().astype(int))
    return {"v": [_f(v, 6) for v in c[i]], "from": int(sum(dates[k] < since for k in i))}


# --------------------------------------------------------------------------- one alpha on its own


def alpha_stats(d: pl.DataFrame, z: pl.DataFrame, lag: int) -> dict:
    """One period: ``d`` its sessions, ``z`` the trades entered in it. Profit in dollars, edges in basis points a trade.

    Edges count every trade by the part of a full unit that could be filled (``w``), like the reports and the strategy's table."""
    g, n = d["gross"].to_numpy(), d["net"].to_numpy()
    out: dict = {"days": d.height, "n": z.height}
    if d.height:
        mdd, under = _mdd(n)
        out |= {"net_usd": n.sum(), "gross_usd": g.sum(), "cost_usd": d["cost"].sum(), "net_year": n.mean() * DAYS, "gross_year": g.mean() * DAYS,
                "mdd": mdd, "under": under, "best_day": n.max(), "worst_day": n.min(),
                "long_usd": (d["gross_long"] - d["cost_long"]).sum(), "short_usd": (d["gross_short"] - d["cost"] + d["cost_long"]).sum()}  # fmt: skip
        if d.height >= 20:
            out |= {"sr_net": _sr(n), "sr_gross": _sr(g), "vol": n.std(ddof=1) * math.sqrt(DAYS)}
            active = n[(d["n"] > 0).to_numpy()]
            out |= {"days_active": len(active), "days_up": float((active > 0).mean()) if len(active) else None}
    if z.height:
        w, x, c = (z[k].to_numpy() for k in ("w", "gross", "cost"))
        net = x - c
        up, down = net[net > 0], net[net <= 0]
        s = z["session"].to_numpy().astype("datetime64[D]")
        cal = d["date"].to_numpy().astype("datetime64[D]")
        cash = net * z["usd"].to_numpy()
        lost = -cash[cash < 0].sum()
        out |= {
            "a_year": z.height / max(1, d.height) * DAYS, "traded_days": int(np.unique(s).size), "busiest": int(np.unique(s, return_counts=True)[1].max()),
            "gross": w @ x / w.sum() * 1e4, "cost": w @ c / w.sum() * 1e4, "net": w @ net / w.sum() * 1e4, "median": float(np.median(x)) * 1e4,
            "t": tstat(s, w, x, cal, lag), "hit": float((x > 0).mean()), "hit_net": float((net > 0).mean()),
            "win": up.mean() * 1e4 if len(up) else None, "loss": down.mean() * 1e4 if len(down) else None,
            "factor": cash[cash > 0].sum() / lost if lost > 0 else None, "sd": float(x.std(ddof=1)) * 1e4 if len(x) > 1 else None,
            "size": z["usd"].mean(), "stocks": z["security_id"].n_unique(),
        }  # fmt: skip
        for side, q in (("long", z.filter(C("side") > 0)), ("short", z.filter(C("side") < 0))):
            out[f"n_{side}"] = q.height
            for k in ("gross", "cost"):
                out[f"{k}_{side}"] = (q["w"] * q[k]).sum() / q["w"].sum() * 1e4 if q.height else None
            out[f"hit_{side}"] = float((q["gross"] > 0).mean()) if q.height else None
    return _clean(out, 5)


def _symbol(security_id: str) -> str:
    return security_id.split("@")[0]


def _rows(z: pl.DataFrame) -> list[dict]:
    """Trades for a table. Minutes count from 09:30: before it and at it is the opening auction, 390 the closing one."""
    return [_clean({"symbol": _symbol(r["security_id"]), "session": str(r["session"]), "exit": str(r["x_session"]), "t": r["t"], "x_t": r["x_t"],
                    "side": r["side"], "hedge": r["hedge"], "usd": r["usd"], "gross": r["gross"] * 1e4, "cost": r["cost"] * 1e4,
                    "net_usd": (r["gross"] - r["cost"]) * r["usd"]}, 2) for r in z.iter_rows(named=True)]  # fmt: skip


def histogram(z: pl.DataFrame, spans: dict) -> dict:
    """Trades by gross result in ``BINS`` equal steps around zero; the ends take what lies beyond."""
    x = z["gross"].to_numpy() * 1e4
    if not len(x):
        return {"mid": [], "counts": {}}
    reach = max(float(np.quantile(np.abs(x), 0.98)), 10.0)
    nice = 10 ** math.floor(math.log10(2 * reach / BINS))
    step = next(m * nice for m in (1, 2, 2.5, 5, 10) if m * nice >= 2 * reach / BINS)
    half = BINS // 2
    k = np.clip(np.floor(x / step + 0.5).astype(int), -half, half) + half
    s = z["session"]
    return {"mid": [_f((i - half) * step, 3) for i in range(BINS)], "step": step,
            "counts": {p: np.bincount(k[s.is_between(a, b).to_numpy()], minlength=BINS).tolist() for p, (a, b) in spans.items()}}  # fmt: skip


def paper(path: Path, since: dict[str, date]) -> dict:
    """The paper account by alpha, from the live program's comparison: our own system on the same decisions at the market's prices, and the account."""
    if not path.exists():
        return {"last": None, "alphas": {}}
    x = pl.read_parquet(path)
    if x.is_empty():
        return {"last": None, "alphas": {}}
    out = {}
    for name, a in since.items():
        q = x.filter((C("trade") == name) & (C("session") >= a))
        known = q.filter(C("difference").is_not_null())
        wanted = known.filter(C("wanted") > 0)
        out[name] = _clean({
            "n": q.height, "open": q.filter(C("state") == "open").height, "unknown": q.height - known.height,
            "filled": wanted.filter(C("filled") > 0).height, "wanted": wanted.height,
            "fill": float((wanted["filled"] / wanted["wanted"]).mean()) if wanted.height else None,
            "value": known["value"].sum(), "model": known["model"].sum(), "paper": known["paper"].sum(), "difference": known["difference"].sum(),
            "entry": known["entry"].sum(), "exit": known["exit"].sum(), "shares": known["shares"].sum(), "hedge": known["hedge"].sum(),
            "first": str(q["session"].min()) if q.height else None, "last": str(q["session"].max()) if q.height else None,
        }, 2)  # fmt: skip
        out[name]["trades"] = [
            _clean({k: r[k] for k in ("symbol", "side", "wanted", "filled", "model_entry", "paper_entry", "model_exit", "paper_exit", "model", "paper",
                                      "difference", "value", "state", "why")} | {"session": str(r["session"]), "exit": str(r["exit_session"])}, 4)
            for r in q.sort("session", "symbol", descending=[True, False]).head(RECENT).iter_rows(named=True)]  # fmt: skip
    return {"first": str(x["session"].min()), "last": str(x["session"].max()), "alphas": out}


class Alphas:
    """The register with every alpha's numbers. Loaded once and kept until a file changes."""

    def __init__(self, root: Path, reg: dict, lots: Path) -> None:
        self.reg = reg
        self.daily = pl.read_parquet(root / "alone_daily.parquet").sort("trade", "date")
        self.trades = pl.read_parquet(root / "alone_trades.parquet").sort("trade", "session", "t")
        self.first, self.last = self.daily["date"].min(), self.daily["date"].max()
        self.names = [a["name"] for a in self.reg["alphas"]]
        got = set(self.daily["trade"])
        if missing := [k for k in self.names if k not in got]:
            raise ValueError(f"no stand-alone results for {missing}: run `python -m veyra.research.intraday.alone` in open mode")
        self.since = {a["name"]: date.fromisoformat(a["tracked_since"]) for a in self.reg["alphas"]}
        self.paper = paper(lots, self.since)
        table = root / "table_tilt.json"
        self.table = {r["trade"]: r for r in json.loads(table.read_text(encoding="utf-8"))} if table.exists() else {}
        net = self.daily.pivot(on="trade", index="date", values="net").sort("date").select(self.names).to_numpy()
        with np.errstate(invalid="ignore", divide="ignore"):
            self.corr = np.atleast_2d(np.corrcoef(net.T))
        self.stats = {k: self._stats(k) for k in self.names}

    def _of(self, name: str) -> tuple[pl.DataFrame, pl.DataFrame]:
        return self.daily.filter(C("trade") == name), self.trades.filter(C("trade") == name)

    def _spans(self, name: str) -> dict:
        years = range(self.first.year, self.last.year + 1)
        return periods(self.since[name], self.last) | {str(y): (date(y, 1, 1), date(y, 12, 31)) for y in years}

    def _stats(self, name: str) -> dict:
        d, z = self._of(name)
        lag = 2 * int(self.table.get(name, {}).get("days", 0))
        return {p: alpha_stats(_within(d, "date", *s), _within(z, "session", *s), lag) for p, s in self._spans(name).items()}

    def row(self, a: dict) -> dict:
        d, z = self._of(a["name"])
        s = self.stats[a["name"]]
        p = {k: v for k, v in self.paper["alphas"].get(a["name"], {}).items() if k != "trades"}
        return a | {"stats": {k: s[k] for k in ("all", "is", "cf", "ho", "before", "tracked")}, "paper": p or None,
                    "last": str(z["session"].max()) if z.height else None, "spark": spark(d["date"].to_list(), d["net"].to_numpy(), self.since[a["name"]])}  # fmt: skip

    def page(self, name: str) -> dict:
        a = next(x for x in self.reg["alphas"] if x["name"] == name)
        d, z = self._of(name)
        i, spans = self.names.index(name), self._spans(name)
        daily = {"date": [str(x) for x in d["date"]]} | {k: [_f(v, 2) for v in d[k]] for k in ("gross", "net", "cost", "gross_long", "cost_long")}
        daily |= {k: d[k].to_list() for k in ("n", "n_long")}
        by = z.with_columns(p=(C("gross") - C("cost")) * C("usd"))
        t = self.table.get(name)
        now = _clean({k: t["ho"].get(k) for k in ("size", "ret", "sharpe", "a_year")}) | {"weight": (t.get("weights") or [None])[-1]} if t else None
        return a | {
            "stats": self.stats[name], "daily": daily, "hist": histogram(z, {k: v for k, v in spans.items() if len(k) != 4}),
            "recent": _rows(z.tail(RECENT).reverse()), "best": _rows(by.sort("p", descending=True).head(EXTREMES)), "worst": _rows(by.sort("p").head(EXTREMES)),
            "corr": [{"name": k, "v": _f(self.corr[i, j], 3)} for j, k in enumerate(self.names) if j != i],
            "paper": self.paper["alphas"].get(name), "paper_last": self.paper["last"], "book": now,
            "strategies": [{"key": s["key"], "title": s["title"]} for s in self.reg.get("strategies", []) if name in s["alphas"]],
            "first": str(self.first), "last": str(self.last), "last_trade": str(z["session"].max()) if z.height else None, "unit": UNIT,
        }  # fmt: skip


# --------------------------------------------------------------------------- the strategy: the alphas in one book


def stats(d: pl.DataFrame) -> dict:
    """Summary of the sessions ``d``: money as a share of the capital a year, counts as means a session."""
    g, n, spy = (d[c].to_numpy() for c in ("gross", "net", "spy"))
    if len(n) < 3:
        return {}
    mdd, under = _mdd(n)
    bought = d["bought"].to_numpy()
    out = {
        "days": len(n), "sr_gross": _sr(g), "sr_net": _sr(n), "ret_gross": g.mean() * DAYS, "ret_net": n.mean() * DAYS, "sum_net": n.sum(),
        "sum_gross": g.sum(), "vol": n.std(ddof=1) * math.sqrt(DAYS), "mdd": mdd, "under": under, "hit": float((n > 0).mean()), "best": n.max(),
        "worst": n.min(), "cost_ann": d["cost"].mean() * DAYS, "trades_year": d["trades"].mean() * DAYS, "trades_max": d["trades"].max(),
        "auction_share": d["auction"].sum() / bought.sum() if bought.sum() > 0 else None,
        "ret_long": d["pnl_long"].mean() * DAYS, "ret_short": d["pnl_short"].mean() * DAYS,
        "sr_long": _sr(d["pnl_long"].to_numpy()), "sr_short": _sr(d["pnl_short"].to_numpy()),
        "beta": float(np.cov(g, spy)[0, 1] / spy.var(ddof=1)) if spy.std() > 0 else None,
        "corr_spy": float(np.corrcoef(g, spy)[0, 1]) if spy.std() > 0 and g.std() > 0 else None,
    }  # fmt: skip
    for c in ("gross", "cost", "net"):  # basis points per dollar of stock bought or shorted
        out[f"bp_{c}"] = d[c].sum() / bought.sum() * 1e4 if bought.sum() > 0 else None
    for bp in (5, 10):
        x = n - bought * bp / 1e4
        out[f"plus{bp}"] = {"ret_net": _f(x.mean() * DAYS, 6), "sr_net": _f(_sr(x), 4), "mdd": _f(_mdd(x)[0], 6)}
    out |= {c: d[c].mean() for c in MEANS}
    out["order_mean"] = CAPITAL * bought.sum() / d["trades"].sum() if d["trades"].sum() else None
    return _clean(out)


def book(root: Path, how: str, since: date, titles: dict[str, str]) -> dict:
    """One sizing of the strategy, from the files ``*_{how}``."""
    d = pl.read_parquet(root / f"daily_{how}.parquet").sort("date")
    a = pl.read_parquet(root / f"alphas_{how}.parquet")
    table = json.loads((root / f"table_{how}.json").read_text(encoding="utf-8"))
    names = [r["trade"] for r in table]
    net, gross = (a.pivot(on="trade", index="date", values=c).sort("date").select("date", *names) for c in ("net", "gross"))
    if not np.allclose(net.drop("date").to_numpy().sum(axis=1), d["net"].to_numpy()):
        raise ValueError(f"{how}: the trades don't add up to the strategy")
    series = {"date": [str(x) for x in d["date"]]}
    series |= {c: [int(v) for v in d[c]] for c in COUNTS}
    series |= {c: [_f(v, 7) for v in d[c]] for c in MONEY}
    series |= {c: [_f(v, 0) for v in d[c]] for c in ("p10", "p50", "p90")}
    spans = periods(since, d["date"].max()) | {str(y): (date(y, 1, 1), date(y, 12, 31)) for y in d["date"].dt.year().unique().sort()}
    x = _within(net, "date", *spans["is"]).drop("date").to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        corr = [[_f(v, 3) for v in row] for row in np.atleast_2d(np.corrcoef(x.T))]
    for r in table:
        r["title"] = titles.get(r["trade"], r["trade"])
        r["tracked"] = _f(_within(net, "date", *spans["tracked"])[r["trade"]].sum(), 7)
    return {
        "key": how, "label": SIZINGS[how], "stats": {k: s for k, v in spans.items() if (s := stats(_within(d, "date", *v)))},
        "daily": series, "alphas": table, "corr": corr, "alpha_net": {k: [_f(v, 7) for v in net[k]] for k in names},
    }  # fmt: skip


def _sizings(root: Path) -> list[str]:
    return [k for k in SIZINGS if all((root / f).exists() for f in (f"daily_{k}.parquet", f"alphas_{k}.parquet", f"table_{k}.json"))]


def account(p: dict) -> dict | None:
    """The paper account over all alphas."""
    rows = [v for v in p["alphas"].values() if v["n"]]
    if not rows:
        return None
    return {"first": p["first"], "last": p["last"]} | {
        k: _f(sum(r[k] or 0 for r in rows), 2) for k in ("n", "open", "unknown", "filled", "wanted", "value", "model", "paper", "difference",
                                                         "entry", "exit", "shares", "hedge")}  # fmt: skip


def strategy(key: str, root: Path, reg: dict, lots: Path) -> dict | None:
    """The page of one strategy; None when there is no such strategy."""
    s = next((x for x in reg.get("strategies", []) if x["key"] == key), None)
    if s is None:
        return None
    if not (got := _sizings(root)):
        raise FileNotFoundError("the strategy has not been built: run `python -m veyra.research.intraday.strategy tilt` (and `vol`, `equal`) in open mode")
    since = date.fromisoformat(s["tracked_since"])
    titles = {a["name"]: a["title"] for a in reg["alphas"]}
    books = [book(root, k, since, titles) for k in got]
    dates = books[0]["daily"]["date"]
    acc = account(paper(lots, dict.fromkeys(s["alphas"], since)))
    return s | {"capital": CAPITAL, "first": dates[0], "last": dates[-1], "sizings": books, "account": acc}


# --------------------------------------------------------------------------- what the page asks for


def _stamp(root: Path, lots: Path) -> tuple:
    files = [*sorted(root.glob("*_*.*")), lots, REGISTER]
    return tuple((p.name, p.stat().st_mtime_ns) for p in files if p.exists() and p.suffix != ".tmp")


def _kept(what: str, make):
    """``make()``, kept until one of the files changes."""
    key = _stamp(ROOT, PAPER)
    if _cache.get("key") != key:
        _cache.clear()
        _cache["key"] = key
    if what not in _cache:
        _cache[what] = make()
    return _cache[what]


def _alphas() -> Alphas:
    if not (ROOT / "alone_daily.parquet").exists():
        raise FileNotFoundError("the alphas have not been traded on their own yet: run `python -m veyra.research.intraday.alone` in open mode")
    return _kept("alphas", lambda: Alphas(ROOT, register(), PAPER))


def overview() -> dict:
    """The two lists."""
    a = _alphas()

    def make() -> dict:
        out = []
        for s in a.reg.get("strategies", []):
            p = strategy_page(s["key"])
            b = p["sizings"][0]
            days = [date.fromisoformat(x) for x in b["daily"]["date"]]
            out.append(s | {"stats": {k: b["stats"].get(k) for k in ("all", "is", "cf", "ho", "before", "tracked")}, "capital": CAPITAL, "account": p["account"],
                            "last": p["last"], "spark": spark(days, np.array(b["daily"]["net"]), date.fromisoformat(s["tracked_since"]))})  # fmt: skip
        return {"built": datetime.now(UTC).isoformat(timespec="seconds"), "first": str(a.first), "last": str(a.last), "tracked_since": a.reg["tracked_since"],
                "paper_first": a.paper.get("first"), "paper_last": a.paper["last"], "unit": UNIT, "alphas": [a.row(x) for x in a.reg["alphas"]],
                "strategies": out}  # fmt: skip

    return _kept("overview", make)


def alpha_page(name: str) -> dict | None:
    a = _alphas()
    return _kept(f"a:{name}", lambda: a.page(name)) if name in a.names else None


def strategy_page(key: str) -> dict | None:
    return _kept(f"s:{key}", lambda: strategy(key, ROOT, register(), PAPER))
