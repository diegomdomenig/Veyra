"""A company's figures from the first page that shows them: the earnings release where the number can
be read there, else the 10-Q or 10-K.

``figures.figure(ctx, "cfo_q")`` changes when the report is filed. Many releases print the cash flow
statement and the balance sheet days or weeks before. ``clean/sec/text/release_lines`` has the lines of
all releases as printed (``sec.release_lines``); nothing in it says whether a line is the one it seems.
Here it is checked, by what was known before the release alone::

    cash = released.first(ctx, "cfo_q")
    cash.value   # the quarter's cash flow where a release gave it and no report yet, else NaN
    cash.age     # sessions since the latest quarter's number was first public, by either way
    cash.early   # whether that was a release

**The check.** A number counts when the one beside it is the company's number of a year before, as the
10-Q and 10-K had it: for a flow the same quarter, or the same two, three or four quarters together (a statement of the year
to date: then the quarters of this year that are known are taken off); for a balance any of the last five
quarter's ends. That settles name, place, sign and unit at once. 93% of the cash flows equal the
10-Q that follows to 1%, 99% of the inventories, 98% of the receivables, 94% of the capital spending.

Only a release 98 to 200 days after the end of the latest quarter on file counts (the next quarter's).
For the quarter after that of ``value``, ``figures.figure(ctx, item, ago=3)`` is the same quarter of the year before,
not ``ago=4``: no report has come since.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import reduce

import numpy as np
import polars as pl

from veyra.research import figures, ops, timing

TABLE = "clean/sec/text/release_lines/*.parquet"
# {item of ``figures``: (line of a release, whether the sign is the statement's own)}. Revenue, net income
# and EPS are not here: ``figures`` has them from the release already.
FLOWS = {"cfo_q": ("cfo", True), "capex_q": ("capex", False), "buyback_q": ("buybacks", False),
         "dividends_paid_q": ("dividends", False), "sbc_q": ("stock_comp", False), "acquisitions_q": ("acquisitions", False),
         "gross_profit_q": ("gross_profit", True), "op_income_q": ("op_income", True),
         "rnd_q": ("rnd", False), "sga_q": ("sga", False)}  # fmt: skip
BALANCES = {"receivables": "receivables", "inventory": "inventory", "assets": "assets", "goodwill": "goodwill",
            "payables": "payables", "deferred_rev_cur": "deferred_revenue", "cash": "cash"}  # fmt: skip
UNITS = (1e3, 1e6, 1.0)
WAIT = (98, 200)  # days from the end of the latest quarter on file to the release
KEEP = 130  # sessions a number of a release stands without a report


@dataclass(frozen=True)
class First:
    """See the module. All (T, N)."""

    value: np.ndarray
    age: np.ndarray
    early: np.ndarray


def lines(ctx, name: str, columns: tuple[str, ...] = (), where: pl.Expr | None = None) -> pl.DataFrame:
    """The lines ``name`` of all releases as printed, with the row ``_t`` from which they may be used and
    the company's column ``_i`` (a row for each share class), in the order of time and text."""
    last = int(str(np.asarray(ctx.p.dates[-1]).astype("datetime64[Y]")))
    files = [f for f in timing.files(TABLE) if f[-12:-8].isdigit() and int(f[-12:-8]) <= last]
    if not files:
        raise FileNotFoundError(f"{TABLE}: no year up to {last} (veyra.sec.release_lines.build makes it)")
    need = ("cik", "accn", "accepted", "line", "pair", "percent", "value", "prior", "decimals", "digits", *columns)
    keep = pl.col("item") == name
    e = ctx.events(files, list(dict.fromkeys(need)), where=keep if where is None else keep & where)
    e = e.filter((pl.col("_t") > 0) & (pl.col("_t") < ctx.p.T))  # (row 0 has all that came before the panel)
    who = pl.DataFrame({"cik": pl.Series(ctx.p.cik, dtype=pl.String), "_i": np.arange(ctx.p.N)}).drop_nulls()
    return e.join(who, on="cik").sort("_t", "_i", "accepted", "accn", "line", "percent", "pair")


def _is(x, known, half):
    """Whether a printed number is a known one: to half a unit of its last digit and 0.2%."""
    with np.errstate(invalid="ignore"):
        return (known != 0) & (np.abs(x - known) <= 1.01 * half + 0.002 * np.abs(known))


def read(ctx, item: str) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """(row, column, value, end of the period in days since 1970) of every release whose line ``item`` (of
    ``FLOWS`` or ``BALANCES``) passes the check, in the order of time."""
    flow = item in FLOWS
    name, signed = FLOWS[item] if flow else (BALANCES[item], True)
    e = lines(ctx, name, where=~pl.col("percent") & (pl.col("digits") >= 2) & (pl.col("prior") != 0))
    t, j = (e[c].to_numpy().astype(np.int64) for c in ("_t", "_i"))
    end = figures.period(ctx, item)[t, j].astype(float)
    wait = ctx.p.dates.astype("datetime64[D]").astype(np.int64)[t] - end
    with np.errstate(invalid="ignore"):
        ok = np.flatnonzero((wait > WAIT[0]) & (wait < WAIT[1]))
    e, t, j, end = e[ok], t[ok], j[ok], end[ok]
    now, before = (e[c].to_numpy().astype(float) for c in ("value", "prior"))
    if not signed:
        now, before = np.abs(now), np.abs(before)
    half = 0.5 * 10.0 ** -e["decimals"].to_numpy().astype(float)
    past = [figures.figure(ctx, item, ago=i)[t, j].astype(float) for i in range(7 if flow else 5)]
    value, fine = np.full(len(t), np.nan), np.full(len(t), np.inf)
    for k in range(4 if flow else 5):  # quarters covered, or the balance it is compared with
        if flow:
            known = reduce(np.add, past[3 : 4 + k])  # the same quarters of last year
            off = reduce(np.add, past[:k], np.zeros(len(t)))  # those of this year that are on file
        else:
            known, off = past[k], 0.0
        for u in UNITS:
            hit = np.isnan(value) & _is(before * u, known, half * u)
            if not flow:
                hit &= now > 0
            value, fine = np.where(hit, now * u - off, value), np.where(hit, half * u, fine)
    good = np.flatnonzero(np.isfinite(value))
    # the most exact line of a release, the first of equals (a summary in front is often in millions); of
    # two releases that count from one session the later
    e = e[good].with_columns(pl.Series("_n", good), pl.Series("_fine", fine[good])).sort(
        "_t", "_i", "accepted", "accn", "_fine", "_n")  # fmt: skip
    best = e.group_by("_t", "_i", "accn", maintain_order=True).agg(pl.col("_n").first())
    n = best.group_by("_t", "_i", maintain_order=True).agg(pl.col("_n").last())["_n"].to_numpy()
    return t[n], j[n], value[n], end[n] + figures.QUARTER


def first(ctx, item: str) -> First:
    """The number ``item`` from the first page that shows it. See the module."""
    value, age, early = ctx.get(f"released_{item}_{ctx.at}", lambda: _first(ctx, item))
    return First(value, age, early > 0)


def _first(ctx, item: str) -> np.ndarray:
    p = ctx.p
    value, since, of = (np.full(p.ret.shape, np.nan, np.float32) for _ in range(3))
    period, age = figures.period(ctx, item), figures.age(ctx, item)
    t, j, q, end = read(ctx, item)
    value[t, j], since[t, j], of[t, j] = q, t, end
    value, since, of = (ops.ffill(x, KEEP) for x in (value, since, of))
    with np.errstate(invalid="ignore"):
        ahead, same = of - period > 45, np.abs(of - period) <= 45  # not filed yet; filed, and told before
    row = np.arange(p.T, dtype=np.float32)[:, None]
    early = ahead | same
    return np.stack([np.where(ahead, value, np.nan), np.where(early, row - since, age), early]).astype(np.float32)
