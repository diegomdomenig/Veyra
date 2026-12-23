"""The frozen intraday book on 2024-2026 (``python -m veyra.research.intraday.r6_holdout price <module> ... | book | singles``).

The owner's order of 2026-12-23: run the **combined book** of ``r6_book`` on the holdout, not its 22 trades one by one; whether those
are looked at is decided after the book. So this module keeps to three rules:

- ``price`` prices the book's trades with unchanged rules and saves them. It prints how many there are, by year, next to 2022
  and 2023 (that shows a missing table) and what the engine dropped. No return, not even of a group, is printed or written to the ledger;
- ``book`` prints the main book only: ``r6_book``'s trades, ``Rules()`` as they were. No line for one trade, no variant without
  one (the difference would give that trade away);
- it runs only from committed code, with ``VEYRA_HOLDOUT=open`` on its own data root (``r6_extend`` built the tables there).

Fixed before the run:

- **the book**: the 22 trades, $1M, $25,000 a trade, positions up to 1x, costs as modelled, 5 and 10 bp more as before. It goes on
  from the positions open at the end of 2023; the figures are of 2024 on. The rows to 2023 must repeat the known ones;
- **the peer list**: TNIC-3's last release (data year 2023) goes stale on 2 January 2026 by the rule all runs used (550 days). From
  then on our own 10-K list (``links.tenk``) stands in its place in every rule, as the owner decided for live trading the same day
  (``r6_extend peers``). Without it LL25, LL21 and LD-12 would end there;
- **ETF spreads**: no quotes were sampled after 2023; an ETF keeps its last measured spread;
- the data ends on 2026-12-08.

**Second order, 2026-12-23, after the book's result: the 22 trades one by one** (``singles``), to take out those that do badly. Fixed
before the look, on 2024-2026 as a whole, per dollar traded and hedged:

- **lost**: below zero before costs. Leaves the book;
- **under cost**: above zero, but below its modelled cost. The owner judges;
- **pays**: above its cost. Stays, also with a bad 2026; nothing else about a trade is changed.

The book without the lost ones, and without the under-cost ones too, is printed for 2024-2026. Both are chosen with hindsight on those
same years: they say what the removal does, not what to expect.
"""

from __future__ import annotations

import gc
import json
import logging
import re
import sys
from collections import defaultdict

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3, r3_confirm, r3_run, r5_run
from veyra.research.intraday import r3_book as B
from veyra.research.intraday import r6_book as K

OUT = K.ROOT / "r6" / "holdout"
PAST = config.PROJECT_ROOT / "data" / "research" / "intraday"  # the priced trades of 2012-2023
MAIN = (*K.OLD, *K.SECOND, *K.NEW)
YEARS = tuple(range(config.HOLDOUT_START.year, config.HOLDOUT_END.year + 1))


def _open() -> None:
    if not config.HOLDOUT_OPEN:
        raise PermissionError("set VEYRA_HOLDOUT=open and its own data root")
    if bad := r5_run.uncommitted():
        raise PermissionError(f"commit these first: {bad}")


def plan() -> dict[str, dict]:
    """Rule module -> trade -> its variant."""
    out: dict[str, dict] = defaultdict(dict)
    for m, thesis, name in r3_confirm.PLAN:
        if (k := B.label(thesis, name)) in K.OLD:
            out[m][k] = r3_confirm.variant(m, thesis, name)
    for k, (m, name) in K.SECOND.items():
        out[m][k] = r3_confirm.variant(m, k, name)
    for k, line in K.NEW.items():
        m, lab = line.split("__", 1)
        (out[m][k],) = [v for v in r5_run._module(m).VARIANTS if r5_run.label(v) == lab]
    got = sorted(k for x in out.values() for k in x)
    if got != sorted(MAIN):
        raise LookupError(f"the plan holds {got}")
    return dict(out)


def _file(trade: str):
    return OUT / f"{trade.replace(' ', '_')}.parquet"


def _past(trade: str) -> pl.DataFrame:
    line = K.NEW.get(trade)
    if line:
        f = re.sub("[^A-Za-z0-9_.-]+", "_", line) + ".parquet"
        fs = [PAST / "r5" / "judged" / f, PAST / "r6" / "checked" / f]
    else:
        d = PAST / ("r6" if trade in K.SECOND else "r3") / "book"
        fs = [d / f"{trade.replace(' ', '_')}__{w}.parquet" for w in ("ex", "cf")]
    return pl.concat([pl.read_parquet(f, columns=B.KEEP) for f in fs], how="vertical_relaxed")


def price(name: str) -> None:
    _open()
    use = plan()[name]
    tr, unfilled = r5_run.signals(list(use.values()), YEARS)
    OUT.mkdir(parents=True, exist_ok=True)
    for trade, v in use.items():
        k = r3_run._key(v.fn)
        r = r3.run(tr[k], v.spec, "ho", trade, allow_cf=True)
        t, drops = r.trades, r.drops
        if unfilled[k]:
            drops["limit not filled"] = unfilled[k]
        t.select(B.KEEP).write_parquet(_file(trade))
        n = pl.concat([_past(trade).select("session"), t.select("session")]).group_by(
            pl.col("session").dt.year()).len()  # fmt: skip
        n = {y: c for y, c in sorted(n.rows()) if y >= 2022}
        print(json.dumps({"trade": trade, "number of trades": n, "dropped": drops}), flush=True)
        gc.collect()


def book() -> None:
    _open()
    if missing := [k for k in MAIN if not _file(k).exists()]:
        raise FileNotFoundError(f"not priced yet: {missing}")
    x = pl.concat([pl.concat([_past(k), pl.read_parquet(_file(k))], how="vertical_relaxed").with_columns(trade=pl.lit(k))
                   for k in MAIN])  # fmt: skip
    x = x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")
    z = B.sizes(x, B.Rules())
    p = B.pnl(z, B.marks(x))
    g, n = (K.total(B.wide(p, c)) for c in ("gross", "net"))
    days = B.wide(p, "net")["date"]
    usd = B.wide(z.group_by(pl.col("session").alias("date")).agg(pl.col("usd").sum(), trade=pl.lit("usd")), "usd")["usd"].to_numpy()  # fmt: skip
    pl.DataFrame({"date": days, "gross": g, "net": n, "usd": usd}).write_parquet(OUT / "book_daily.parquet")
    yr = days.dt.year().to_numpy()
    ho = yr >= YEARS[0]

    def line(what: str, on: np.ndarray, extra: float = 0.0) -> None:
        a, b = B.stats(g[on]), B.stats(n[on] - usd[on] * extra / 1e4)
        print(f"{what:24} gross {a['ret']:7.1%} net {b['ret']:7.1%} | Sharpe {a['sharpe']:5.2f} / {b['sharpe']:5.2f} | t net {b['t']:5.1f} "
              f"| vol {b['vol']:.1%} | largest loss from a peak {b['dd']:.1%} | worst day {b['worst']:.2%}")  # fmt: skip

    line("2012-2021", yr < 2022)
    line("2022-2023", (yr >= 2022) & ~ho)
    line("2024-2026", ho)
    for bp in (5, 10):
        line(f"2024-2026, {bp} bp more", ho, bp)
    for y in range(2022, YEARS[-1] + 1):
        line(str(y), yr == y)
    s = z["session"].dt.year().to_numpy() >= YEARS[0]
    v = z.filter(pl.Series(s))
    print(f"2024-2026: {ho.sum()} sessions to {days.max()}, trades a session {v.filter(pl.col('usd') > 0).height / ho.sum():.0f}, "
          f"new positions ${usd[ho].mean() / 1e3:.0f}k a session, orders cut by the cap {(v['scaled'] < 1).mean():.0%}")  # fmt: skip


def singles() -> None:
    """Every trade of the book on 2024-2026 beside its earlier years, and the book without those that failed."""
    _open()
    spec = {k: v.spec for x in plan().values() for k, v in x.items()}
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    spans = {"2012-21": range(2012, 2022), "2022-23": (2022, 2023), "2024-26": YEARS} | {str(y): (y,) for y in YEARS}
    year = cal.astype("datetime64[Y]").astype(int) + 1970
    parts, rows = [], []
    for k in MAIN:
        t = pl.concat([_past(k), pl.read_parquet(_file(k))], how="vertical_relaxed").with_columns(tier=pl.lit("all"))
        row = {"trade": k}
        for s, ys in spans.items():
            row[s] = r5_run.describe(t, cal[np.isin(year, list(ys))], 2 * spec[k].days, ys)
        late = t.filter(pl.col("session") >= pl.date(YEARS[-1], 7, 1))
        row["second half of 2026"] = {"n": late.height, "gross": r5_run.mean(late) if late.height else None}
        h = row["2024-26"]
        row["verdict"] = "lost" if h["gross"] < 0 else "under cost" if h["gross"] < h["cost"] else "pays"
        rows.append(row)
        parts.append(t.drop("tier").with_columns(trade=pl.lit(k)))

    def run(names) -> tuple[pl.DataFrame, pl.DataFrame, np.ndarray]:
        x = pl.concat([p for k, p in zip(MAIN, parts, strict=True) if k in names])
        x = x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")
        p = B.pnl(B.sizes(x, B.Rules()), B.marks(x))
        g, n = B.wide(p, "gross"), B.wide(p, "net")
        return g, n, n["date"].dt.year().to_numpy()

    g, n, yr = run(MAIN)
    known = pl.read_parquet(OUT / "book_daily.parquet")
    if not np.allclose(K.total(n), known["net"].to_numpy()):
        raise ValueError("the parts don't add up to the book of the first look")
    for row in rows:
        v = n[row["trade"]].to_numpy()
        row["net $k a year in the book"] = {s: round(v[np.isin(yr, list(ys))].mean() * 252 / 1e3, 1) for s, ys in spans.items()}
        print(json.dumps(row, default=str), flush=True)
    (OUT / "singles.json").write_text(json.dumps(rows, default=str), encoding="utf-8")
    bad = {v: [r["trade"] for r in rows if r["verdict"] == v] for v in ("lost", "under cost")}
    for what, out in (("the book", []), ("without the lost", bad["lost"]),
                      ("without lost and under cost", bad["lost"] + bad["under cost"])):  # fmt: skip
        g, n, yr = run([k for k in MAIN if k not in out])
        for s, on in (("2012-21", yr < 2022), ("2022-23", (yr >= 2022) & (yr < YEARS[0])), ("2024-26", yr >= YEARS[0]),
                      *((str(y), yr == y) for y in YEARS)):  # fmt: skip
            a, b = B.stats(K.total(g)[on]), B.stats(K.total(n)[on])
            print(f"{what:28} {s:8} gross {a['ret']:6.1%} net {b['ret']:6.1%} Sharpe {a['sharpe']:.2f} / {b['sharpe']:.2f} "
                  f"t {b['t']:.1f} largest loss from a peak {b['dd']:.1%}", flush=True)  # fmt: skip


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    if sys.argv[1] == "price":
        for m in sys.argv[2:] or plan():
            price(m)
    elif sys.argv[1] == "book":
        book()
    elif sys.argv[1] == "singles":
        singles()
