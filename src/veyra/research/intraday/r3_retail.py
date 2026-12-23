"""Where the retail marks can be trusted (``r3/retail_ok/<year>.npy``, (D, N) booleans on the grid
of ``r3_data``, known before the open; ``Data.retail_ok``).

Retail trades are recognised by a sub-penny price off exchange. In the SEC's tick pilot (October 2016
to September 2018) many small stocks traded in nickels and lost most of their marks: a fifth of ranks
1,501-2,000 lost over 70% of their usual retail share, a tenth of ranks 1,001-1,500, about 1% above.
The marks can't be recovered, so the days are flagged instead. A name counts on a session when over
its previous 20 sessions

- it had at least ``LEAST`` retail prints a day;
- retail's share of its trades was between ``LOW`` and ``HIGH`` times that of its previous 250
  sessions;
- and at least ``PEAK`` times the highest such 250-session share of the last 500 sessions. The
  250-session average itself forgets the old level within a year, half-way through the pilot.

A name whose marks come back (late 2018) is out for some months more, until its average has caught up.
"""

from __future__ import annotations

import logging
from datetime import date
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import trades as TR
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
LEAST, LOW, HIGH, PEAK = 40.0, 0.5, 2.0, 0.4
FIRST, LAST = 2012, config.RESEARCH_END.year  # the years with a minute grid


def path(year: int):
    return R.ROOT / "retail_ok" / f"{year}.npy"


def flags(x: pl.DataFrame) -> pl.DataFrame:
    """(security_id, session_date, ok) from ``retail`` and ``n_trades`` per name and session."""
    me = "security_id"

    def total(c: str, w: int, least: int) -> pl.Expr:
        return pl.col(c).rolling_sum(w, min_samples=least).shift(1).over(me)

    x = x.sort(me, "session_date").with_columns(
        (total("retail", 20, 10) / total("n_trades", 20, 10)).alias("now"),
        (total("retail", 250, 60) / total("n_trades", 250, 60)).alias("usual"),
        pl.col("retail").rolling_mean(20, min_samples=10).shift(1).over(me).alias("prints"),
    )
    x = x.with_columns(pl.col("usual").rolling_max(500, min_samples=1).over(me).alias("peak"))
    ok = (
        (pl.col("prints") >= LEAST)
        & pl.col("now").is_between(LOW * pl.col("usual"), HIGH * pl.col("usual"))
        & (pl.col("now") >= PEAK * pl.col("peak"))
    )
    return x.select(me, "session_date", ok.fill_null(False).alias("ok"))


def build(years: list[int] | None = None) -> None:
    years = years or [y for y in B.years_built() if FIRST <= y <= LAST]
    if max(years) > LAST:
        raise PermissionError("2024 on is sealed")
    n = [pl.col(c).fill_null(0).cast(pl.Float64) for c in ("retail_buy_trades", "retail_sell_trades")]
    x = (
        TR.scan(list(range(min(years) - 4, max(years) + 1)))
        .filter(pl.col("session_date") <= date(LAST, 12, 31))
        .select("security_id", "session_date", (n[0] + n[1]).alias("retail"),
                pl.col("n_trades").fill_null(0).cast(pl.Float64))
        .collect().unique(["security_id", "session_date"], keep="first")
    )  # fmt: skip
    f = flags(x).filter("ok")
    for y in years:
        m = MP.load_year(y, ())
        a = np.zeros((len(m.dates), len(m.ids)), bool)
        g = (
            f.join(pl.DataFrame({"security_id": list(m.ids), "j": np.arange(len(m.ids))}), on="security_id")
            .join(pl.DataFrame({"session_date": m.dates, "d": np.arange(len(m.dates))}), on="session_date")
        )  # fmt: skip
        a[g["d"].to_numpy(), g["j"].to_numpy()] = True
        path(y).parent.mkdir(parents=True, exist_ok=True)
        np.save(path(y), a)
        log.info("retail marks %d: %.1f%% of the grid usable", y, 100 * a.mean())


@lru_cache(maxsize=2)
def load(year: int) -> np.ndarray:
    return np.load(path(year))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
