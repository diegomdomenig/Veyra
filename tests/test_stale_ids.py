"""Tests for veyra.qa.stale_ids on a tiny synthetic data tree."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra.qa import stale_ids as S

A, B, OLD = "AAA@2004-01-02", "BBB@2010-05-03", "CCC@2004-01-02"


def _w(root: Path, rel: str, df: pl.DataFrame) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(p)


def _tree(root: Path) -> None:
    _w(root, "clean/security_master.parquet", pl.DataFrame({"security_id": [A, B]}))
    _w(root, "clean/security_master_before_recut.parquet", pl.DataFrame({"security_id": [OLD]}))
    _w(root, "clean/sec/fresh.parquet", pl.DataFrame({"security_id": [A, B, None], "x": [1, 2, 3]}))
    _w(root, "clean/sec/nport_holdings/2023q4.parquet", pl.DataFrame({"security_id": [A, OLD]}))
    _w(root, "clean/sec/u1000/old.parquet", pl.DataFrame({"security_id": [OLD]}))  # backup
    _w(root, "clean/finra/no_ids.parquet", pl.DataFrame({"v": [1.0]}))
    _w(
        root,
        "clean/links/edges.parquet",
        pl.DataFrame({"src_id": [A], "dst_id": [OLD], "kind": ["customer"]}),
    )
    _w(root, "clean/links/matches.parquet", pl.DataFrame({"security_ids": [[A, OLD], [], None]}))
    # an id column under another name, found by its values
    _w(root, "clean/alt/patents/firm_cpc.parquet", pl.DataFrame({"company": [OLD, B] * 3}))
    _w(root, "research/rx/table.parquet", pl.DataFrame({"security_id": [B], "s": [0.1]}))
    (root / "research" / "cache").mkdir(parents=True)
    np.save(root / "research" / "cache" / "arr.npy", np.zeros(3))  # arrays are not read
    # bars and parts: 2021 (feature tickers agree) and 2024 (a part keyed with a stale cut)
    d21, d24 = date(2021, 3, 1), date(2024, 3, 1)
    for y, d in ((2021, d21), (2024, d24)):
        _w(
            root,
            f"clean/bars/{y}/part-0.parquet",
            pl.DataFrame({"date": [d, d], "security_id": [A, B], "ticker": ["AAA", "BBB"]}),
        )
    _w(
        root,
        "clean/intraday/parts/2021/2021-03.parquet",
        pl.DataFrame({"security_id": [A, B], "session_date": [d21] * 2, "ticker": ["AAA", "BBB"]}),
    )
    _w(
        root,
        "clean/intraday/trades/parts/2021/2021-03.parquet",
        pl.DataFrame({"security_id": [A, B], "session_date": [d21] * 2, "ticker": ["AAA", "BBB"]}),
    )
    _w(
        root,
        "clean/intraday/trades/parts_holdout/2024/2024-03.parquet",
        pl.DataFrame(
            {
                "security_id": [A, B, OLD],
                "session_date": [d24] * 3,
                "ticker": ["BBB", "BBB", "CCC"],  # A carries B's ticker; OLD has no bar
            }
        ),
    )


def test_id_report_flags_stale_files(tmp_path):
    _tree(tmp_path)
    r = S.id_report(tmp_path)
    got = {(f, c): (n, m) for f, c, n, m in r.select("file", "column", "ids", "missing").rows()}
    assert got[("clean/sec/fresh.parquet", "security_id")] == (2, 0)
    assert got[("clean/sec/nport_holdings/2023q4.parquet", "security_id")] == (2, 1)
    assert got[("clean/links/edges.parquet", "src_id")] == (1, 0)
    assert got[("clean/links/edges.parquet", "dst_id")] == (1, 1)
    assert got[("clean/links/matches.parquet", "security_ids")] == (2, 1)
    assert got[("clean/alt/patents/firm_cpc.parquet", "company")] == (2, 1)
    assert got[("research/rx/table.parquet", "security_id")] == (1, 0)
    assert got[("clean/intraday/trades/parts_holdout/2024/2024-03.parquet", "security_id")] == (
        3,
        1,
    )
    files = set(r["file"])
    assert "clean/security_master.parquet" not in files
    assert "clean/finra/no_ids.parquet" not in files  # no id column
    # backups are skipped unless asked for
    assert not any("before" in f or "u1000" in f for f in files)
    rb = S.id_report(tmp_path, include_backups=True)
    assert {"clean/sec/u1000/old.parquet", "clean/security_master_before_recut.parquet"} <= set(
        rb["file"]
    )
    ex = r.filter(pl.col("file") == "clean/sec/nport_holdings/2023q4.parquet")["examples"]
    assert ex.to_list() == [[OLD]]


def test_ticker_report_per_year(tmp_path):
    _tree(tmp_path)
    t = S.ticker_report(tmp_path)
    got = {(r, y): (n, nb, m) for r, y, n, nb, m in t.select(
        "root", "year", "rows", "no_bar", "mismatch").rows()}  # fmt: skip
    assert got[("intraday/parts", 2021)] == (2, 0, 0)
    assert got[("intraday/trades/parts", 2021)] == (2, 0, 0)
    assert got[("intraday/trades/parts_holdout", 2024)] == (3, 1, 1)
    row = t.filter(pl.col("root") == "intraday/trades/parts_holdout").row(0, named=True)
    assert row["examples"] == [f"{A} 2024-03-01 BBB/AAA"]


def test_check_summary_and_exit_code(tmp_path, capsys):
    _tree(tmp_path)
    ids, tickers = S.check(tmp_path)
    assert not S.is_clean(ids, tickers)
    text = S.summarize(ids, tickers)
    assert "clean/links/edges.parquet [dst_id]: 1/1 missing" in text
    assert "clean/sec/fresh.parquet" not in text
    assert S.main(["--data-dir", str(tmp_path)]) == 1
    assert "ticker check" in capsys.readouterr().out
    # a clean tree passes
    clean = tmp_path / "clean_tree"
    _w(clean, "clean/security_master.parquet", pl.DataFrame({"security_id": [A]}))
    _w(clean, "clean/sec/t.parquet", pl.DataFrame({"security_id": [A]}))
    assert S.is_clean(*S.check(clean))
