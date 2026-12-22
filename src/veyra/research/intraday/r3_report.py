"""The round-3 results as tables (``uv run python -m veyra.research.intraday.r3_report``).

Reads the ledger (``r3.RUNS``) and the cuts by year, and writes
``docs/alpha_research/intraday3/results_2012_2021.md``: strongest effects first, then every thesis.
Gross comes first; nothing is dropped.
"""

from __future__ import annotations

import re

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3

DOCS = config.PROJECT_ROOT / "docs" / "alpha_research" / "intraday3"
OUT = DOCS / "results_2012_2021.md"
STRONG = 4.0  # with some two thousand variants tried, |t| up to about 3.5 comes from luck alone
LEAST = 200  # trades

INTRO = """# Intraday round 3: results on 2012-2021

*Written by `r3_report` from the ledger of every variant tried. Exploration window only. Eighteen
trades were checked once on 2022-2023 (`check_2022_2023.md`, `check2_2022_2023.md`); 2024-2026 is sealed. What matters is
picked out in `summary_2012_2021.md` (first batch) and `summary_second_batch.md`.*

**How to read the tables**

- **Gross** is the average return per dollar traded in basis points (0.01%), hedged with SPY or the
  sector ETF. **Cost** is the modelled spread, impact, fees and borrow of the same trade at $25,000.
- **t** says how clear the result is against its own noise, allowing for overlapping holding periods.
- **Years** counts the years, out of those traded, with a positive gross result.
- A negative result with a large t means the opposite trade had the edge.
- **{n} variants of {k} theses in {f} families** were tried. Among that many, a few reach t = 3 by
  luck alone, so the tables of clearest effects start at t = {strong:g}, and
  nothing counts as confirmed by this window alone.
"""


def _titles() -> dict[str, str]:
    x = {}
    for line in (DOCS / "merge" / "families.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"### F(\d+) · (.+)", line):
            x["F" + m[1]] = m[2].strip()
    return x


def _years() -> pl.DataFrame:
    """Positive years and years traded, by family, thesis and variant (hedged)."""
    key = ["family", "thesis", "variant"]
    x = pl.concat([pl.read_parquet(p) for p in sorted(r3.CUTS.glob("*__ex.parquet"))],
                  how="diagonal_relaxed")  # fmt: skip
    x = x.filter((pl.col("value") == "hedged") & (pl.col("cut") == "year") & (pl.col("n") > 0))
    return x.group_by(key).agg((pl.col("bps") > 0).sum().alias("up"), pl.len().alias("years"))


def table() -> pl.DataFrame:
    """One row per variant on 2012-2021, with the years count and whether it is the main one."""
    x = pl.read_parquet(r3.RUNS).filter(pl.col("window") == "ex")
    x = x.join(_years(), on=["family", "thesis", "variant"], how="left")
    first = pl.col("variant").str.starts_with("main")
    return x.with_columns(main=first, no=pl.col("family").str.slice(1).cast(pl.Int32)).sort(
        "no", "thesis", pl.col("main").not_()
    )


def _row(r: dict, name: str) -> str:
    def f(v, k=1):
        return "" if v is None or not np.isfinite(v) else f"{v:.{k}f}"

    up = "" if r["up"] is None else f"{r['up']}/{r['years']}"
    return (f"| {r['family']} | {r['thesis']} | {name} | {r['n'] or 0:,} | {f(r['bps'])} | {f(r['t'])} | "
            f"{f(r['day_bps'])} | {up} | {f(r['cost'])} | {f(r['net_bps'])} |")  # fmt: skip


HEAD = ("| Family | Thesis | Variant | Trades | Gross bp | t | Mean of days | Years | Cost bp | Net bp |\n"
        "|---|---|---|---|---|---|---|---|---|---|")  # fmt: skip


def write() -> None:
    x, title = table(), _titles()
    x = x.with_columns(variant=pl.col("variant").str.replace(r"^main: ", ""))
    ok = x.filter((pl.col("n") >= LEAST) & pl.col("t").is_finite())
    out = [
        INTRO.format(n=x.height, k=x["thesis"].n_unique(), f=x["family"].n_unique(), strong=STRONG)
    ]
    y = ok.filter(pl.col("t") >= 3).sort("bps", descending=True).head(40)
    out.append(f"\n## Largest gross effects\n\nThe 40 largest with t of 3 or more and at least {LEAST} "
               f"trades.\n\n{HEAD}")  # fmt: skip
    out += [_row(r, r["variant"]) for r in y.iter_rows(named=True)]
    for text, sign in (("Clearest effects", 1), ("Clearest in the opposite direction", -1)):
        y = ok.filter(pl.col("t") * sign >= STRONG).sort(pl.col("t") * sign, descending=True)
        out.append(f"\n## {text}\n\nEvery variant with |t| of {STRONG:g} or more and at least {LEAST} "
                   f"trades, clearest first.\n\n{HEAD}")  # fmt: skip
        out += [_row(r, r["variant"]) for r in y.iter_rows(named=True)]
    out.append("\n## Every thesis\n\nThe main version, then all others.\n")
    for (_, fam), g in x.group_by(["no", "family"], maintain_order=True):
        out.append(f"\n### {fam} · {title.get(fam, '')}\n\n{HEAD}")
        out += [_row(r, f"**{r['variant']}**" if r["main"] else r["variant"])
                for r in g.iter_rows(named=True)]  # fmt: skip
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write()
