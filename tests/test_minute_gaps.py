"""Minute bars of stocks that joined the universe after the download (``veyra.intraday.gaps``)."""

from datetime import date, datetime

import polars as pl
import pytest

from veyra import config
from veyra.intraday import gaps as G
from veyra.intraday import minute as M
from veyra.intraday import preclose as PC
from veyra.intraday import premarket as PM

D1, D2, D3, D4 = (date(2019, 7, d) for d in (1, 2, 5, 8))  # sessions (the 3rd and the 4th left out)


def _bars(sid, day, price, source=None):
    df = pl.DataFrame({
        "security_id": sid, "ticker": sid, "session_date": day,
        "ts": [datetime(day.year, day.month, day.day, h, 0) for h in (8, 12)], "regular": [False, True],
        **{c: [price, price] for c in ("open", "high", "low", "close", "vwap")}, "volume": 100.0, "trades": 1,
    }, schema_overrides={"vwap": pl.Float32, "close": pl.Float32}).with_columns(
        pl.col("ts").dt.cast_time_unit("ms").dt.replace_time_zone("America/New_York"))  # fmt: skip
    return df.with_columns(source=pl.lit(source)) if source else df


@pytest.fixture
def data(tmp_path, monkeypatch):
    """A has bars of the first two days; B none; C is a member of 2019 whose bars Massive has not."""
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(M, "MINUTE_DIR", tmp_path / "minute")
    monkeypatch.setattr(G, "DIR", tmp_path / "minute/gaps")
    monkeypatch.setattr(PM, "DIR", tmp_path / "premarket")
    monkeypatch.setattr(PC, "DIR", tmp_path / "preclose")
    monkeypatch.setattr(M, "trading_sessions", lambda: [D1, D2, D3, D4])
    f = tmp_path / "minute/flat/2019/2019-07.parquet"
    f.parent.mkdir(parents=True)
    pl.concat([_bars("A", D1, 1.0), _bars("A", D2, 2.0)]).write_parquet(f)
    want = [("A", d) for d in (D1, D2, D3)] + [("B", D1), ("B", D2), ("B", D4), ("C", D4)]
    monkeypatch.setattr(G, "wanted", lambda years=None: pl.DataFrame(
        [(s, d, s, True) for s, d in want], orient="row",
        schema=["security_id", "session_date", "ticker", "member"]))  # fmt: skip
    for module, make, tag in G.TABLES.values():
        assert PM.build_year(2019, module.path(2019), f.parents[1], tmp_path / "minute", make, tag)
    return tmp_path


def _fetch(client, task):
    out = [_bars(task.security_id, d, 5.0) for _, a, b in task.pieces for d in (D1, D2, D3, D4)
           if a <= d <= b and task.security_id != "C"]  # fmt: skip
    return (pl.concat(out) if out else pl.DataFrame(schema=M.BAR_SCHEMA)), len(task.pieces)


def test_from_the_gap_to_the_tables(data, monkeypatch):
    got = {t.security_id: t.pieces for t in G.tasks(G.missing([2019]))}
    assert got == {"A": (("A", D3, D3),), "B": (("B", D1, D2), ("B", D4, D4)), "C": (("C", D4, D4),)}
    t = G.check([2019])
    assert t.row(0, named=True) == {"year": 2019, "stock_days": 7, "missing": 5, "not_asked": 5,
                                    "not_built": 0, "securities": 3, "share": 5 / 7}  # fmt: skip
    assert "5 stock-days never asked for" in G.warning(t)

    monkeypatch.setattr(M, "fetch_task", _fetch)
    assert G.download([2019], client=object())["tasks"] == 3
    assert not (data / "minute/2019").exists()  # (what ``features`` and ``month_bars`` read)
    t = G.check([2019])
    assert (t["not_asked"][0], t["not_built"][0], t["securities"][0]) == (0, 4, 2) and "4 not in" in G.warning(t)

    old = {n: pl.read_parquet(m.path(2019)) for n, (m, *_) in G.TABLES.items()}
    G.build([2019])
    for n, (m, _, tag) in G.TABLES.items():
        assert pl.read_parquet(m.path(2019)).equals(old[n])  # the real table is not touched
        new = pl.read_parquet(data / f"{n}_new/2019.parquet")
        assert new.filter(pl.col("source") != "gap").equals(old[n]) and new.height == 6
        assert new.filter(pl.col("source") == "gap")[f"last_{tag}"].to_list() == [5.0] * 4
        whole = data / f"{n}_whole.parquet"  # the ordinary build takes the gaps too
        m2, make, tag = G.TABLES[n]
        PM.build_year(2019, whole, data / "minute/flat", data / "minute", make, tag)
        assert pl.read_parquet(whole).equals(new)
        m.DIR.rename(data / f"{n}_old")
        (data / f"{n}_new").rename(m.DIR)
    t = G.check([2019])
    assert (t["missing"][0], t["not_asked"][0], t["not_built"][0]) == (1, 0, 0) and G.warning(t) == ""
    assert G.download([2019], client=object())["tasks"] == 0  # the same is not asked for again


def test_wanted_are_the_members_sessions_with_a_bar(monkeypatch, tmp_path):
    from veyra import universe
    from veyra.clean import prices

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    (tmp_path / "clean").mkdir()
    pl.DataFrame({"security_id": ["A", "B"], "ticker": ["A", "B"], "start_date": [D1, D1],
                  "end_date": [D4, D4]}).write_parquet(tmp_path / "clean/ticker_map.parquet")  # fmt: skip
    monkeypatch.setattr(M, "trading_sessions", lambda: [D1, D2, D3, D4])
    monkeypatch.setattr(universe, "load", lambda: pl.DataFrame({
        "security_id": ["A", "B"], "member": [True, False], "effective_start": D2, "effective_end": D3}))
    monkeypatch.setattr(prices, "scan", lambda: pl.LazyFrame({
        "security_id": ["A", "A", "A", "B"], "date": [D1, D2, D4, D2]}))  # (none of A on D3)
    got = G.wanted([2019]).sort("session_date").select("session_date", "member").rows()
    assert got == [(D1, False), (D2, True), (D4, False)]


@pytest.mark.parametrize("do", [G.missing, G.download, G.build, G.check])
def test_the_holdout_stays_closed(do):
    with pytest.raises(PermissionError):
        do([2023, 2024])
