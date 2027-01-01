"""The Intraday tab: the alphas that are tracked in paper, and the strategies built from them, as JSON.

Display only: it prices no trade. ``research/intraday/tracked.json`` is the register: which alphas are on the pile, what each one does, when it was
written down and since when it is *tracked in paper*. The numbers come from what these wrote to ``ROOT``:

- ``veyra.research.intraday.alone``: every alpha traded on its own, for its page;
- ``veyra.research.intraday.strategy``: the alphas in one $1M book, for the strategy's page;
- ``veyra_live.track`` (``TRACKED``): the alphas' sessions since then, one added every evening by the same rules at Massive's prices (:func:`join`).

What the broker's account made is no part of this: it belongs to the live program.

These files hold 2024-2026: they are results of looks the owner ordered and that are logged in ``docs/alpha_research/holdout_log.md``. Three periods
of the backtest were used to pick the alphas: 2012-2021, where they were found; 2022-2023, to choose them; 2024 until the tracking began, to take
seven out of 22. Only the sessions since then are new to them.
"""

from __future__ import annotations

import json
import logging
import math
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config

ROOT = config.PROJECT_ROOT / "data" / "ho_book" / "research" / "intraday" / "strategy"
TRACKED = config.PROJECT_ROOT / "data" / "live" / "tracked"
REGISTER = Path(__file__).parents[1] / "research" / "intraday" / "tracked.json"
DAYS = 252
ENOUGH = 20  # sessions a period needs for a Sharpe ratio, a t or a figure a year; below it there are sums, counts and basis points
CAPITAL, UNIT = 1e6, 25_000.0
RECENT, EXTREMES, BINS, SPARK = 25, 10, 41, 160
BACK = 10  # sessions before the backtest's end in which the seam is looked for
SIZINGS = {"tilt": "Volatility + alpha weights", "vol": "Volatility", "equal": "Equal dollars"}
MEANS = ("trades", "names", "n_long", "n_short", "alphas", "n_overnight", "etfs", "p10", "p50", "p90", "bought", "long", "short",
         "overnight", "peak", "max_pos", "top10", "turnover", "hedge_turnover")  # fmt: skip
MONEY = ("gross", "net", "cost", "pnl_long", "pnl_short", "bought", "long", "short", "overnight", "peak", "max_pos", "top10",
         "turnover", "hedge_turnover")  # fmt: skip
COUNTS = ("trades", "names", "n_long", "n_short", "alphas", "n_overnight")
C = pl.col

log = logging.getLogger(__name__)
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


def alpha_stats(d: pl.DataFrame, z: pl.DataFrame, lag: int | None) -> dict:
    """One period: ``d`` its sessions, ``z`` the trades entered in it. Profit in dollars, edges in basis points a trade. ``lag`` for the t, which is
    left out when it is not known how long a trade is held.

    Edges count every trade by the part of a full unit that could be filled (``w``), like the reports and the strategy's table."""
    g, n = d["gross"].to_numpy(), d["net"].to_numpy()
    out: dict = {"days": d.height, "n": z.height}
    if d.height:
        mdd, under = _mdd(n)
        out |= {"net_usd": n.sum(), "gross_usd": g.sum(), "cost_usd": d["cost"].sum(), "mdd": mdd, "under": under, "best_day": n.max(), "worst_day": n.min(),
                "long_usd": (d["gross_long"] - d["cost_long"]).sum(), "short_usd": (d["gross_short"] - d["cost"] + d["cost_long"]).sum()}  # fmt: skip
        if d.height >= ENOUGH:
            out |= {"net_year": n.mean() * DAYS, "gross_year": g.mean() * DAYS, "a_year": z.height / d.height * DAYS,
                    "sr_net": _sr(n), "sr_gross": _sr(g), "vol": n.std(ddof=1) * math.sqrt(DAYS)}  # fmt: skip
            active = n[(g != 0) | (d["cost"].to_numpy() != 0)]  # something was held or bought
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
            "traded_days": int(np.unique(s).size), "busiest": int(np.unique(s, return_counts=True)[1].max()),
            "gross": w @ x / w.sum() * 1e4, "cost": w @ c / w.sum() * 1e4, "net": w @ net / w.sum() * 1e4, "median": float(np.median(x)) * 1e4,
            "t": tstat(s, w, x, cal, lag) if d.height >= ENOUGH and lag is not None else None, "hit": float((x > 0).mean()), "hit_net": float((net > 0).mean()),
            "win": up.mean() * 1e4 if len(up) else None, "loss": down.mean() * 1e4 if len(down) else None,
            "factor": cash[cash > 0].sum() / lost if lost > 0 and d.height >= ENOUGH else None, "sd": float(x.std(ddof=1)) * 1e4 if len(x) > 1 else None,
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
    return [_clean({"symbol": _symbol(r["security_id"]), "session": str(r["session"]), "exit": str(r["x_session"]) if r["x_session"] else None, "open": r["open"], "t": r["t"], "x_t": r["x_t"],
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


def _evenings(tracked: Path, d: pl.DataFrame, z: pl.DataFrame) -> tuple[pl.DataFrame, pl.DataFrame, dict]:
    """What the evening's job has left, in the backtest's columns. Nothing yet, or a file that can't be read: the backtest stands alone."""
    try:
        if not (tracked / "daily.parquet").exists():
            return d.clear(), z.clear(), {}
        new = [pl.read_parquet(tracked / f).select(x.columns).cast(dict(x.schema)) for f, x in (("daily.parquet", d), ("trades.parquet", z))]
        return new[0], new[1], json.loads((tracked / "status.json").read_text(encoding="utf-8"))
    except Exception:
        log.exception("the evenings' results")
        return d.clear(), z.clear(), {}


def _end(d: pl.DataFrame, z: pl.DataFrame, dn: pl.DataFrame, zn: pl.DataFrame, dates: list[date], until: str | None) -> date:
    """The last session that one alpha takes from the backtest: the latest over which both have the same trades held, so that the days that these
    still earned are there once, whoever entered them. ``until``: the day with which the alpha's data end, though the backtest's rows go on."""
    if d.is_empty():
        return date.min
    last = d["date"].max()
    top = min(last, date.fromisoformat(until)) if until else last

    def held(x: pl.DataFrame, e: date) -> set:
        return set(x.filter((C("session") <= e) & (C("open") | (C("x_session") > e))).select("security_id", "session", "side", "t").iter_rows())

    began = dn["date"].min()
    for e in [x for x in reversed(dates) if x <= top][:BACK]:
        if began is None or began > min((x for x in dates if x > e), default=date.max):
            break  # the evenings do not go on from there
        if held(z, e) == held(zn, e):
            return e
    return min(last, max(top, z["x_session"].max() or date.min))


def _runs(days: list[date], dates: list[date]) -> list[dict]:
    """Days in stretches of sessions that follow each other."""
    at, out = {x: i for i, x in enumerate(dates)}, []
    for x in days:
        if out and at[x] == at[out[-1][-1]] + 1:
            out[-1].append(x)
        else:
            out.append([x])
    return [{"from": str(r[0]), "to": str(r[-1]), "n": len(r)} for r in out]


def join(root: Path, tracked: Path, alphas: list[dict]) -> tuple[pl.DataFrame, pl.DataFrame, dict[str, dict]]:
    """Sessions and trades by alpha, the backtest's and after its end those that ``veyra_live.track`` adds every evening, and where the seam is.

    Where the backtest ends: :func:`_end`. ``missing``: sessions after it without a result, in stretches: gaps, no zeros. A trade that was held over
    such a session may still have its profit there."""
    d, z = pl.read_parquet(root / "alone_daily.parquet"), pl.read_parquet(root / "alone_trades.parquet")
    z = z.with_columns(open=pl.lit(False))
    d2, z2, status = _evenings(tracked, d, z)
    gaps, sessions = {date.fromisoformat(x) for x in status.get("missing", [])}, status.get("sessions", {})
    dates = sorted(set(d["date"]) | set(d2["date"]) | gaps)
    days, trades, seam = [], [], {}
    for a in alphas:
        d_, z_, dn, zn = (x.filter(C("trade") == a["name"]) for x in (d, z, d2, z2))
        if d_.is_empty() and dn.is_empty():
            continue
        end = _end(d_, z_, dn, zn, dates, a.get("data_until"))
        days += [d_.filter(C("date") <= end), dn.filter(C("date") > end)]
        trades += [z_.filter(C("session") <= end), zn.filter(C("session") > end)]
        bad = [{"date": k, "why": v["incomplete"][a["name"]]} for k, v in sorted(sessions.items()) if a["name"] in v.get("incomplete", {}) and k > str(end)]
        got = (set(days[-2]["date"]) | set(days[-1]["date"]) | {date.fromisoformat(x["date"]) for x in bad}) - gaps
        first = end if end > date.min else min(dn["date"])
        seam[a["name"]] = {"backtest_to": str(end) if end > date.min else None, "incomplete": bad,
                           "missing": _runs([x for x in dates if x > first and x not in got], dates) if d2.height else []}  # fmt: skip
    return pl.concat(days).sort("trade", "date"), pl.concat(trades).sort("trade", "session", "t"), seam


class Alphas:
    """The register with every alpha's numbers. Loaded once and kept until a file changes."""

    def __init__(self, root: Path, reg: dict, tracked: Path) -> None:
        self.reg = reg
        self.daily, every, self.seam = join(root, tracked, reg["alphas"])
        self.trades, self.open = every.filter(~C("open")), every.filter(C("open"))
        self.first, self.last = self.daily["date"].min(), self.daily["date"].max()
        got = set(self.daily["trade"])
        self.names = [a["name"] for a in self.reg["alphas"] if a["name"] in got]  # the others have not been computed yet
        self.held = {a["name"]: a.get("days") for a in self.reg["alphas"]}  # sessions, of those that are in no strategy and so not in its table
        self.since = {a["name"]: date.fromisoformat(a["tracked_since"]) for a in self.reg["alphas"]}
        try:
            self.table = {r["trade"]: r for r in strategy_table(root, "tilt", date.fromisoformat(self.reg["tracked_since"]), self.trades)}
        except Exception:  # half a file of the strategy: its own page says so, the alphas do without its numbers
            log.exception("the strategy's table")
            self.table = {}
        net = self.daily.pivot(on="trade", index="date", values="net").sort("date").select(self.names).drop_nulls().to_numpy()
        with np.errstate(invalid="ignore", divide="ignore"):
            self.corr = np.atleast_2d(np.corrcoef(net.T))
        self.stats = {k: self._stats(k) for k in self.names}

    def _of(self, name: str) -> tuple[pl.DataFrame, pl.DataFrame]:
        return self.daily.filter(C("trade") == name), self.trades.filter(C("trade") == name)

    def _spans(self, name: str) -> dict:
        years = range(self.first.year, self.last.year + 1)
        last = self.daily.filter(C("trade") == name)["date"].max()  # its own: an evening can leave one alpha out
        return periods(self.since[name], last) | {str(y): (date(y, 1, 1), date(y, 12, 31)) for y in years}

    def _stats(self, name: str) -> dict:
        d, z = self._of(name)
        days = self.table.get(name, {}).get("days", self.held.get(name))
        lag = None if days is None else 2 * int(days)
        out = {p: alpha_stats(_within(d, "date", *s), _within(z, "session", *s), lag) for p, s in self._spans(name).items()}
        since = self.since[name]
        # positions of the backtest whose last days are tracked: their profit is in the sums, though they are no new trades
        out["tracked"]["carried"] = z.filter((C("session") < since) & (C("x_session") >= since)).height if d["date"].max() >= since else 0
        out["tracked"]["open"] = self.open.filter((C("trade") == name) & (C("session") >= since)).height
        return out

    def _without(self, a: dict) -> dict | None:
        """The trades that the strategy leaves out because another alpha has the same stock, and what the others make."""
        if (other := a.get("gives_way_to")) not in self.names:
            return None
        key = ["security_id", "session", "side"]
        z = self.trades.filter(C("trade") == a["name"])
        rest = z.join(self.trades.filter(C("trade") == other).select(key), on=key, how="anti")
        out = {"to": other, "n": z.height, "shared": z.height - rest.height}
        for p in ("before", "ho"):
            for k, q in (("with", z), ("without", rest)):
                q = _within(q, "session", *self._spans(a["name"])[p])
                net = (C("gross") - C("cost")) * C("usd")
                out[f"{p}_{k}"] = _clean({"n": q.height, "gross": (q["gross"] * q["w"]).sum() / q["w"].sum() * 1e4 if q.height else None,
                                          "net_usd": q.select(net.sum()).item()}, 2)  # fmt: skip
        return out

    def _missing(self, a: dict) -> dict:
        return a | {"missing": True, "stats": {}, "last": str(self.last), "spark": {"v": [], "from": 0}}

    def row(self, a: dict) -> dict:
        if a["name"] not in self.names:
            return self._missing(a)
        d, z = self._of(a["name"])
        s = self.stats[a["name"]]
        return a | {"stats": {k: s[k] for k in ("all", "is", "cf", "ho", "before", "tracked")}, "seam": self.seam[a["name"]],
                    "last": str(d["date"].max()), "spark": spark(d["date"].to_list(), d["net"].to_numpy(), self.since[a["name"]])}  # fmt: skip

    def page(self, name: str) -> dict | None:
        """The page of one alpha; None when there is no such alpha."""
        a = next((x for x in self.reg["alphas"] if x["name"] == name), None)
        if a is None or name not in self.names:
            return self._missing(a) if a else None
        d, z = self._of(name)
        i, spans = self.names.index(name), self._spans(name)
        daily = {"date": [str(x) for x in d["date"]]} | {k: [_f(v, 2) for v in d[k]] for k in ("gross", "net", "cost", "gross_long", "cost_long")}
        daily |= {k: d[k].to_list() for k in ("n", "n_long")}
        held = self.open.filter(C("trade") == name)
        by = z.with_columns(p=(C("gross") - C("cost")) * C("usd"))
        t = self.table.get(name)
        now = _clean({k: t["ho"].get(k) for k in ("size", "ret", "sharpe", "a_year")}) | {"weight": (t.get("weights") or [None])[-1]} if t else None
        return a | {
            "stats": self.stats[name], "daily": daily, "hist": histogram(z, {k: v for k, v in spans.items() if len(k) != 4}),
            "recent": _rows(pl.concat([z, held]).sort("session", "t").tail(RECENT).reverse()), "best": _rows(by.sort("p", descending=True).head(EXTREMES)), "worst": _rows(by.sort("p").head(EXTREMES)),
            "corr": [{"name": k, "v": _f(self.corr[i, j], 3)} for j, k in enumerate(self.names) if j != i],
            "seam": self.seam[name], "book": now, "without": self._without(a),
            "strategies": [{"key": s["key"], "title": s["title"]} for s in self.reg.get("strategies", []) if name in s["alphas"]],
            "first": str(self.first), "last": str(d["date"].max()), "last_trade": str(max(x["session"].max() for x in (z, held) if x.height)) if z.height + held.height else None, "unit": UNIT,
        }  # fmt: skip


# --------------------------------------------------------------------------- the strategy: the alphas in one book


def stats(d: pl.DataFrame) -> dict:
    """Summary of the sessions ``d``: money as a share of the capital a year, counts as means a session."""
    g, n, spy = (d[c].to_numpy() for c in ("gross", "net", "spy"))
    if not len(n):
        return {}
    enough = len(n) >= ENOUGH
    mdd, under = _mdd(n)
    bought = d["bought"].to_numpy()
    out = {
        "days": len(n), "sum_net": n.sum(), "sum_gross": g.sum(), "sum_cost": d["cost"].sum(), "mdd": mdd, "under": under, "hit": float((n > 0).mean()),
        "best": n.max(), "worst": n.min(), "trades_max": d["trades"].max(), "auction_share": d["auction"].sum() / bought.sum() if bought.sum() > 0 else None,
    }  # fmt: skip
    out |= {
        "sr_gross": _sr(g), "sr_net": _sr(n), "ret_gross": g.mean() * DAYS, "ret_net": n.mean() * DAYS, "vol": n.std(ddof=1) * math.sqrt(DAYS),
        "cost_ann": d["cost"].mean() * DAYS, "trades_year": d["trades"].mean() * DAYS,
        "ret_long": d["pnl_long"].mean() * DAYS, "ret_short": d["pnl_short"].mean() * DAYS,
        "sr_long": _sr(d["pnl_long"].to_numpy()), "sr_short": _sr(d["pnl_short"].to_numpy()),
        "beta": float(np.cov(g, spy)[0, 1] / spy.var(ddof=1)) if spy.std() > 0 else None,
        "corr_spy": float(np.corrcoef(g, spy)[0, 1]) if spy.std() > 0 and g.std() > 0 else None,
    } if enough else {}  # fmt: skip
    for c in ("gross", "cost", "net"):  # basis points per dollar of stock bought or shorted
        out[f"bp_{c}"] = d[c].sum() / bought.sum() * 1e4 if bought.sum() > 0 else None
    for bp in (5, 10) if enough else ():
        x = n - bought * bp / 1e4
        out[f"plus{bp}"] = {"ret_net": _f(x.mean() * DAYS, 6), "sr_net": _f(_sr(x), 4), "mdd": _f(_mdd(x)[0], 6)}
    out |= {c: d[c].mean() for c in MEANS}
    out["order_mean"] = CAPITAL * bought.sum() / d["trades"].sum() if d["trades"].sum() else None
    return _clean(out)


def strategy_table(root: Path, how: str, since: date, trades: pl.DataFrame | None = None) -> list[dict]:
    """What ``strategy`` wrote about its trades. Its 2024-26 holds all of these years; once the data has reached the tracked days, this period is counted
    again up to the day before them, so that it means the same on every page. ``trades``: those of the alphas alone, for the edge at a full unit."""
    f = root / f"table_{how}.json"
    if not f.exists():
        return []
    rows = json.loads(f.read_text(encoding="utf-8"))
    a = pl.read_parquet(root / f"alphas_{how}.parquet") if (root / f"alphas_{how}.parquet").exists() else None
    if a is None or a["date"].max() < since:
        return rows
    span = periods(since, a["date"].max())["ho"]
    if trades is None and (g := root / "alone_trades.parquet").exists():
        trades = pl.read_parquet(g)
    for r in rows:
        q = _within(a.filter(C("trade") == r["trade"]), "date", *span)
        n = q["net"].to_numpy()
        r["ho"] = {"ret": float(n.mean() * DAYS), "sharpe": _f(_sr(n), 6)} if len(n) else {}
        if len(n) and "n" in q.columns:
            r["ho"] |= {"a_year": q["n"].sum() / len(n) * DAYS, "size": q["usd"].sum() / q["n"].sum() if q["n"].sum() else None}
        z = _within(trades.filter(C("trade") == r["trade"]), "session", *span) if trades is not None else None
        if z is not None and z.height:
            r["ho"] |= {k: round((z[k] * z["w"]).sum() / z["w"].sum() * 1e4, 1) for k in ("gross", "cost")}
    return rows


def book(root: Path, how: str, since: date, titles: dict[str, str]) -> dict:
    """One sizing of the strategy, from the files ``*_{how}``."""
    d = pl.read_parquet(root / f"daily_{how}.parquet").sort("date")
    a = pl.read_parquet(root / f"alphas_{how}.parquet")
    table = strategy_table(root, how, since)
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


def strategy(key: str, root: Path, reg: dict) -> dict | None:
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
    late = {a["name"]: a["data_until"] for a in reg["alphas"] if a["name"] in s["alphas"] and a.get("data_until", "9") < min(dates[-1], s["tracked_since"])}
    return s | {"capital": CAPITAL, "first": dates[0], "last": dates[-1], "sizings": books, "late": late}


# --------------------------------------------------------------------------- what the page asks for


def _stamp(root: Path, tracked: Path) -> tuple:
    files = [*sorted(root.glob("*_*.*")), *sorted(tracked.glob("*.*")), REGISTER]
    return tuple((p.name, p.stat().st_mtime_ns) for p in files if p.exists() and p.suffix != ".tmp")


def _kept(what: str, make):
    """``make()``, kept until one of the files changes."""
    key = _stamp(ROOT, TRACKED)
    if _cache.get("key") != key:
        _cache.clear()
        _cache["key"] = key
    if what in _cache:
        return _cache[what]
    out = make()
    if _stamp(ROOT, TRACKED) == key == _cache.get("key"):  # a file that changed meanwhile is read again next time
        _cache[what] = out
    return out


def _alphas() -> Alphas:
    if not (ROOT / "alone_daily.parquet").exists():
        raise FileNotFoundError("the alphas have not been traded on their own yet: run `python -m veyra.research.intraday.alone` in open mode")
    return _kept("alphas", lambda: Alphas(ROOT, register(), TRACKED))


def overview() -> dict:
    """The two lists. A strategy that can't be read is listed with the reason and leaves the alphas alone."""

    def make() -> dict:
        a = _alphas()
        out = []
        for s in a.reg.get("strategies", []):
            try:
                p = strategy_page(s["key"])
            except Exception as e:
                log.exception("strategy %s", s["key"])
                out.append(s | {"error": str(e) or repr(e), "stats": {}, "capital": CAPITAL, "last": None, "spark": {"v": [], "from": 0}})
                continue
            b = p["sizings"][0]
            days = [date.fromisoformat(x) for x in b["daily"]["date"]]
            out.append(s | {"stats": {k: b["stats"].get(k) for k in ("all", "is", "cf", "ho", "before", "tracked")}, "capital": CAPITAL,
                            "last": p["last"], "spark": spark(days, np.array(b["daily"]["net"]), date.fromisoformat(s["tracked_since"]))})  # fmt: skip
        return {"built": datetime.now(UTC).isoformat(timespec="seconds"), "first": str(a.first), "last": str(a.last), "tracked_since": a.reg["tracked_since"],
                "unit": UNIT, "alphas": [a.row(x) for x in a.reg["alphas"]],
                "strategies": out}  # fmt: skip

    return _kept("overview", make)


def alpha_page(name: str) -> dict | None:
    return _kept(f"a:{name}", lambda: _alphas().page(name))


def strategy_page(key: str) -> dict | None:
    return _kept(f"s:{key}", lambda: strategy(key, ROOT, register()))
