"""The analyst signals of ``sentiment_test`` on 2024-2026, once (``python -m veyra.research.intraday.sentiment_holdout rules | look``).

With ``VEYRA_HOLDOUT=open`` on its own data root and from committed code only. Fixed on 2027-01-01 before any of these returns was read:

- **analyst items**, opening auction to the close and to the next open: "first in 60 sessions", "not confirmed", "confirm", and the level;
- **stories**, closing auction to the next open: the level, the one signal on stories that held on 2022-2023;
- **as a filter**: EV122 (ranks 1001-2000, and 1-1000) and the broker score NE65: all their trades, those that only confirm the company's recent
  items, and the rest. EV122's own result on these years is known (-15.5 bp); what the filter does to it is not.

"First in 60" is worth going on with if it earns more than its cost on 2024-2026 as a whole; the filter is if the trades that only confirm do worse
than the rest in both rules. Nothing else is looked at, and no number is chosen here."""

from __future__ import annotations

import gc
import importlib
import logging
import sys

import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r6_holdout as H
from veyra.research.intraday import sentiment as X
from veyra.research.intraday import sentiment_test as Q

K = ["security_id", "session"]
EX = ("close", "next open")
SIGNALS = ("first in 60 sessions", "not confirmed", "confirm", "L0")
RULES = {
    ("f142_rating_changes", "EV122", "ranks 1001-2000"): "EV122, ranks 1001-2000",
    ("f142_rating_changes", "EV122", "main: gap agrees, open to close"): "EV122, ranks 1-1000",
    ("f212_brokers", "NE65", "main: score over 10 bp, open to next close"): "NE65 broker score",
}


def _file():
    return Q.outdir("ho") / "rule_trades.parquet"


def rules() -> None:
    H._open()
    parts = []
    for y in H.YEARS:
        D = RD.load(y)
        for (m, thesis, name), label in RULES.items():
            (v,) = [v for v in importlib.import_module(f"veyra.research.intraday.rules.{m}").VARIANTS if (v.thesis, v.name) == (thesis, name)]
            x = v.fn(D).select(*K, pl.col("t").cast(pl.Int32), pl.col("side").cast(pl.Int8), rule=pl.lit(label))
            parts.append(x.filter(pl.col("t") <= X.LAST_OPEN).unique([*K, "side"]))
            print(y, label, parts[-1].height, flush=True)
        del D
        gc.collect()
    pl.concat(parts).write_parquet(_file())


def look() -> None:
    H._open()
    X.build(list(range(H.YEARS[0] - 2, H.YEARS[-1] + 1)))
    ses, rows = Q.sessions("ho"), []

    def add(what: str, ex: str, t: pl.DataFrame, e: pl.DataFrame, side: pl.Expr, days: int = 1) -> None:
        c = Q.stats(Q.pick(t, e, side), ses, days)
        by = {r["key"]: round(r["bps"], 1) for r in c.filter(pl.col("value") == "hedged", pl.col("cut") == "year").iter_rows(named=True)
              if r["bps"] is not None}  # fmt: skip
        rows.append({"what": what, "exit": ex, **Q.line(c), "by year": " / ".join(str(by[k]) for k in sorted(by))})

    e = Q.decisions("ho", "open", kinds=("rating",))
    q = Q.turns(e) | Q.variants(e)
    for (_, ex), t in Q.priced("ho", {"open": e}, EX, "ratings").items():
        for s in SIGNALS:
            add(f"analyst: {s}", ex, t, e, q[s])
    confirms = e.select(*K, side=q["confirm"]).filter(pl.col("side") != 0)
    r = pl.read_parquet(_file())
    w = r.select(K).unique().join(Q.r3.calendar().select("s", session="date"), on="session")
    w = w.join(X.sectors(list(H.YEARS)), on=["security_id", "s"], how="left").with_columns(t=pl.lit(X.LAST_OPEN, pl.Int32))
    for (_, ex), t in Q.priced("ho", {"open": w}, EX, "rules").items():
        for label in RULES.values():
            x = r.filter(pl.col("rule") == label).with_columns(pl.col("side").cast(pl.Int32), t=pl.lit(X.LAST_OPEN, pl.Int32))
            c = confirms.with_columns(pl.col("side").cast(pl.Int32))
            for part, o in (("all", x), ("only confirm", x.join(c, on=[*K, "side"], how="semi")), ("the rest", x.join(c, on=[*K, "side"], how="anti"))):
                add(f"{label}: {part}", ex, t, o, pl.col("side"))
    e = Q.decisions("ho", "close")
    for (_, ex), t in Q.priced("ho", {"close": e}, ("next open",), "main").items():
        add("stories: L0", f"close to {ex}", t, e, Q.variants(e)["L0"])
    z = pl.DataFrame(rows, infer_schema_length=None)
    z.write_parquet(Q.outdir("ho") / "final.parquet")
    with pl.Config(tbl_rows=-1, tbl_cols=-1, tbl_width_chars=240, tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=60):
        print(z)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    assert config.HOLDOUT_OPEN and "ho_book" in str(config.DATA_DIR)
    {"rules": rules, "look": look}[sys.argv[1]]()
