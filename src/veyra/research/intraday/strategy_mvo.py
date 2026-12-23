"""The intraday strategy with its alphas weighted by a rolling mean-variance optimisation (owner's request, 2026-12-23).

``python -m veyra.research.intraday.strategy_mvo past`` runs all of ``PLANS`` on 2012-2023 with the holdout closed;
``... all <plan> ...`` runs the named ones to the end of the data (open mode, committed code). ``small`` in front of either: the same at $100,000.

**How.** Every trade is first sized by its stock's volatility, as in ``strategy``. On the first session of a quarter each alpha gets a multiplier m on
that size, from the net profit by session of the ``years`` before (up to the session before, of every alpha alone and at full size, so that
neither the cap nor earlier multipliers are in it):

- maximise the Sharpe ratio m'mu / sqrt(m'S m), with 0 <= m <= ``top`` and as many dollars traded as at m = 1 over those years;
- S is the sample covariance with its correlations shrunk by a tenth;
- until ``years`` of history exist, m = 1. So results are compared from 2014 on;
- a single trade never gets more than its $25,000, the size for which costs were modelled, and the book's caps hold as before.

**Main plan, the owner's words:** two years, every three months (``mvo``; ``top`` = 3). Everything else here is a neighbour that shows whether the
result hangs on a setting, or a control:

- ``risk only``: every alpha is taken to have the same Sharpe, so only volatilities and correlations are used. What ``mvo`` adds to it is worth of recent performance;
- ``no correlations``: recent performance and volatility only;
- ``drop losers``: m = 0 for an alpha with a net loss over the two years, else 1;
- ``more return``: the largest m'mu at no more risk and no more dollars than m = 1.

**Seen on 2012-2023, before 2024-2026 was opened** (all plans, 17 with the present one): no plan is clearly better. Net Sharpe 2014-2021 / 2022-2023: as it is 6.05 / 6.92,
``mvo`` 6.07 / 6.94, half way 6.20 / 7.12, risk only 5.72 / 6.95; look-backs of one to five years and solves every one to twelve months lie between 5.84 and 6.14, and 6.38 and 7.26.
On 2024-2026 all plans are run; ``mvo`` is the one that counts, whatever the others show.

**Seen on 2024-2026:** ``mvo`` 4.61 against 4.50 as it is (t of the difference 0.5). At $1M a large multiplier often can't be used: UD-03 at 3 trades only a tenth more, because of what its auctions
take and of the $25,000. So ``small`` was added afterwards: the owner starts with $100,000, where a trade is a tenth as large. In the units of the $1M book the market then takes ten times as much, a trade may grow to
three units, and a name holds three. Costs per dollar stay those of $25,000, which is too much rather than too little.

These years helped to choose the alphas, and 2024-2026 took seven out: every plan here is compared with the strategy as it is, on equal terms.
"""

from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass

import numpy as np
import polars as pl
from scipy.optimize import minimize

from veyra import config
from veyra.research.intraday import r3
from veyra.research.intraday import r3_book as B
from veyra.research.intraday import r6_book as K
from veyra.research.intraday import r6_holdout as H
from veyra.research.intraday import strategy as ST

C = pl.col
NAMES = list(ST.NAMES)
RISK = B.Rules(risk=True)
SMALL = B.Rules(risk=True, name=75_000.0)
FREE = B.Rules(risk=True, cap=1e6, name=1e12)


@dataclass(frozen=True)
class Plan:
    years: float = 2  # look-back; 0: everything so far, from two years on
    months: int = 3  # between two solves
    top: float = 3.0  # largest multiplier
    goal: str = "sharpe"  # sharpe, return, drop or none
    means: float = 1.0  # weight of an alpha's own Sharpe against the average one
    corr: float = 0.9  # weight of the sample correlations
    blend: float = 1.0  # weight of the solution against m = 1


PLANS = {
    "as it is": Plan(goal="none"),
    "mvo": Plan(),
    "mvo, half way": Plan(blend=0.5),
    "mvo, up to 2": Plan(top=2),
    "mvo, up to 5": Plan(top=5),
    "mvo, 1 year": Plan(years=1),
    "mvo, 3 years": Plan(years=3),
    "mvo, 5 years": Plan(years=5),
    "mvo, all years": Plan(years=0),
    "mvo, every month": Plan(months=1),
    "mvo, every 6 months": Plan(months=6),
    "mvo, every 12 months": Plan(months=12),
    "mvo, means half way": Plan(means=0.5),
    "risk only": Plan(means=0.0),
    "no correlations": Plan(corr=0.0),
    "drop losers": Plan(goal="drop"),
    "more return": Plan(goal="return"),
}


def solve(r: np.ndarray, usd: np.ndarray, p: Plan) -> np.ndarray:
    """Multipliers from daily net returns (T, N) and mean dollars a day (N)."""
    n = r.shape[1]
    one = np.ones(n)
    mu, sd = r.mean(axis=0), r.std(axis=0, ddof=1)
    if p.goal == "drop":
        return (mu > 0).astype(float)
    on = sd > 0
    m = np.zeros(n)
    s = np.where(on, mu / np.where(on, sd, 1), 0)
    s = p.means * s + (1 - p.means) * s[on].mean()
    c = p.corr * np.corrcoef(r[:, on].T) + (1 - p.corr) * np.eye(on.sum())
    # in units of today's risk per alpha: v = m * sd, scaled so that numbers are near one
    k = sd[on] / sd[on].mean()
    s, d = s[on], usd[on] / usd[on].sum()
    q = lambda x: x * k @ c @ (x * k)  # noqa: E731
    box = [(0.0, p.top)] * int(on.sum())
    if p.goal == "sharpe":
        f = lambda x: -(s @ (x * k)) / np.sqrt(q(x) + 1e-12)  # noqa: E731
        rules = [{"type": "eq", "fun": lambda x: d @ x - 1}]
    else:
        f = lambda x: -(s @ (x * k))  # noqa: E731
        rules = [{"type": "ineq", "fun": lambda x: 1 - d @ x}, {"type": "ineq", "fun": lambda x: 1 - q(x) / q(one[on])}]
    best = None
    for start in (one[on], np.clip(np.maximum(s, 0) / k, 0.05, p.top)):
        z = minimize(f, start, method="SLSQP", bounds=box, constraints=rules, options={"maxiter": 500, "ftol": 1e-10})
        if z.success and (best is None or z.fun < best.fun):
            best = z
    if best is None:
        raise RuntimeError("no solution")
    m[on] = np.clip(best.x, 0, p.top)
    return p.blend * m + (1 - p.blend) * one


def path(net: pl.DataFrame, usd: pl.DataFrame, p: Plan) -> pl.DataFrame:
    """The multipliers by session: ``date`` and one column per alpha."""
    day = net["date"].to_numpy().astype("datetime64[D]")
    r, u = net.select(NAMES).to_numpy() / B.CAPITAL, usd.select(NAMES).to_numpy()
    month = day.astype("datetime64[M]").astype(int)
    out, m = np.ones(r.shape), np.ones(len(NAMES))
    first = np.flatnonzero(np.diff(month // p.months, prepend=-1))
    for a, b in zip(first, np.append(first[1:], day.size), strict=True):
        back = round((p.years or 2) * 12)
        if p.goal != "none" and month[a] - month[0] >= back:
            lo = np.searchsorted(month, month[a] - back) if p.years else 0
            m = solve(r[lo:a], u[lo:a].mean(axis=0), p)
        out[a:b] = m
    return pl.DataFrame({"date": net["date"]} | {k: out[:, i] for i, k in enumerate(NAMES)})


def weighted(x: pl.DataFrame, w: pl.DataFrame, most: float = 1.0) -> pl.DataFrame:
    """The trades with the multiplier of their session in ``weight``; none grows over ``most`` x $25,000."""
    m = w.unpivot(index="date", variable_name="trade", value_name="m").rename({"date": "session"})
    part = (0.02 / C("sigma").fill_null(x["sigma"].mean())).clip(0.2, 1.0) * pl.when(C("trade").is_in(B.HALF)).then(0.5).otherwise(1.0)
    x = x.join(m, on=["session", "trade"], how="left", maintain_order="left")
    return x.with_columns(weight=C("weight") * pl.min_horizontal(C("m"), most / part)).drop("m")


def alone(x: pl.DataFrame, marks: pl.DataFrame) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Net profit and dollars traded by session of every alpha alone at full size."""
    z = B.sizes(x, FREE)
    u = z.group_by(date=C("session"), trade=C("trade")).agg(C("usd").sum())
    return B.wide(B.pnl(z, marks), "net"), B.wide(u, "usd")


def tilted(x: pl.DataFrame, marks: pl.DataFrame, plan: str = "mvo, half way") -> tuple[pl.DataFrame, dict]:
    """The strategy's trades with their multipliers in ``weight``, and the multipliers by quarter. The last ones, ``next``, are solved from
    all data there is: a first guess of the coming quarter's, to be solved again on its first session."""
    net, usd = alone(x, marks)
    p = PLANS[plan]
    w = path(net, usd, p)
    q = w.group_by(quarter=C("date").dt.truncate("3mo")).agg(C(NAMES).first()).sort("quarter")
    end = net["date"].max()
    last = net["date"] > pl.Series([end]).dt.offset_by(f"-{round(p.years * 12)}mo").item()
    r, u = (f.filter(last).select(NAMES).to_numpy() for f in (net, usd))
    return weighted(x, w), {
        "plan": plan, "quarters": [str(d) for d in q["quarter"]], "weights": {k: [round(v, 3) for v in q[k]] for k in NAMES},
        "next": {"data_to": str(end), "weights": dict(zip(NAMES, solve(r / B.CAPITAL, u.mean(axis=0), p).round(3).tolist(), strict=True))},
    }  # fmt: skip


def run(name: str, folder, small: bool = False) -> dict:
    x, marks = (pl.read_parquet(folder / f"{f}.parquet") for f in ("trades", "marks"))
    net, usd = (pl.read_parquet(folder / f"alone_{f}.parquet") for f in ("net", "usd"))
    w = path(net, usd, PLANS[name])
    z = B.sizes(weighted(x, w, 3.0), SMALL) if small else B.sizes(weighted(x, w), RISK)
    p = B.pnl(z, marks)
    d = z.group_by(date=C("session")).agg(C("usd").sum())
    d = net.select("date").join(d, on="date", how="left").fill_null(0.0).sort("date")
    f = "".join(q if q.isalnum() else "_" for q in name)
    w.write_parquet(folder / f"weights_{f}.parquet")
    n = B.wide(p, "net")
    n.write_parquet(folder / f"net_{f}.parquet")
    g = K.total(B.wide(p, "gross"))
    d.with_columns(gross=pl.Series(g), net=pl.Series(K.total(n))).write_parquet(folder / f"daily_{f}.parquet")
    return {"plan": name, "file": f}


def prepare(past: bool, small: bool = False):
    """Trades, their marks, and every alpha alone at full size."""
    if past:
        x = pl.concat([H._past(k).with_columns(trade=pl.lit(k)) for k in NAMES])
        x = x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")
        folder = config.PROJECT_ROOT / "data" / "research" / "intraday" / "r6" / "book" / "mvo"
    else:
        H._open()
        x, folder = ST.load(), ST.ROOT / "mvo"
    if small:
        x, folder = x.with_columns(C("frac") * 10), folder.with_name("mvo_small")
    folder.mkdir(parents=True, exist_ok=True)
    m = B.marks(x)
    net, usd = alone(x, m)
    x.write_parquet(folder / "trades.parquet")
    m.write_parquet(folder / "marks.parquet")
    net.write_parquet(folder / "alone_net.parquet")
    usd.write_parquet(folder / "alone_usd.parquet")
    return folder


def spans(past: bool) -> dict[str, tuple[int, int]]:
    s = {"2014-21": (2014, 2021), "2022-23": (2022, 2023)}
    return s if past else s | {"2024-26": (H.YEARS[0], H.YEARS[-1])}


def main(past: bool, names: list[str], small: bool = False) -> None:
    t0 = time.time()
    folder = prepare(past, small)
    print(f"prepared in {time.time() - t0:.0f} s", flush=True)
    with ProcessPoolExecutor(6) as ex:
        got = list(ex.map(run, names, [folder] * len(names), [small] * len(names)))
    base = pl.read_parquet(folder / "daily_as_it_is.parquet")["net"].to_numpy() / B.CAPITAL
    rows = []
    for q in got:
        d = pl.read_parquet(folder / f"daily_{q['file']}.parquet")
        y, v, u = d["date"].dt.year().to_numpy(), d["net"].to_numpy(), d["usd"].to_numpy()
        row = {"plan": q["plan"]}
        for s, (a, b) in spans(past).items():
            on = (y >= a) & (y <= b)
            k, e = B.stats(v[on]), (v / B.CAPITAL - base)[on]
            r5 = B.stats((v - u * 5e-4)[on])
            # the same risk as the strategy as it is: the difference in Sharpe, with its t
            x = v[on] / v[on].std() - base[on] / base[on].std()
            row[s] = {c: float(k[c]) for c in ("ret", "vol", "sharpe", "dd")} | {
                "t_diff": float(x.mean() * x.size / r3._long_run(x - x.mean(), 5) ** 0.5) if x.std() > 1e-9 else 0.0,
                "sharpe_5bp": float(r5["sharpe"]), "traded": float(u[on].mean() / B.CAPITAL), "ret_diff": float(e.mean() * 252)}  # fmt: skip
        row["by_year"] = {int(i): round(float(B.stats(v[y == i])["sharpe"]), 2) for i in np.unique(y)}
        rows.append(row)
        print(f"{q['plan']:22}" + " | ".join(
            f"{s} {row[s]['ret']:6.1%} Sh {row[s]['sharpe']:.2f} (t {row[s]['t_diff']:+.1f}) dd {row[s]['dd']:.1%} 5bp {row[s]['sharpe_5bp']:.2f} tr {row[s]['traded']:.0%}"
            for s in spans(past)), flush=True)  # fmt: skip
    (folder / "table.json").write_text(json.dumps(rows), encoding="utf-8")
    print(f"{time.time() - t0:.0f} s")


if __name__ == "__main__":
    a = sys.argv[1:]
    small = a[0] == "small"
    a = a[small:]
    main(a[0] == "past", a[1:] or list(PLANS), small)
