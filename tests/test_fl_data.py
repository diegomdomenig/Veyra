"""Point-in-time checks of the shared loaders (alphas/dx/_fl_data.py) on small panels."""

from __future__ import annotations

import numpy as np
import polars as pl
import pytest

from veyra.research.panel import Panel


def _panel(T: int = 40, N: int = 4, start: str = "2015-03-02") -> Panel:
    dates = np.busday_offset(np.datetime64(start, "D"), np.arange(T), roll="forward")
    rng = np.random.default_rng(0)
    ret = rng.normal(0, 0.01, (T, N))
    close = 100 * np.exp(np.cumsum(np.log1p(ret), axis=0))
    mem = np.ones((T, N), bool)
    f32 = np.float32
    return Panel(
        dates=dates.astype("datetime64[D]"), ids=[f"S{i}@2004-01-02" for i in range(N)],
        ret=ret, logp=np.cumsum(np.log1p(ret), axis=0), dv=np.full((T, N), 1e7),
        suspect=np.zeros((T, N), bool), member=mem, primary=mem,
        sic2=np.full((T, N), 10, np.int16), cik=[str(i) for i in range(N)],
        formation=np.zeros(T, bool), open=close.astype(f32), high=close.astype(f32),
        low=close.astype(f32), close=close.astype(f32), vwap=close.astype(f32),
        volume=np.full((T, N), 1e5, f32), trades=np.full((T, N), 100.0, f32),
        split=np.ones((T, N), f32), div=np.zeros((T, N), f32),
        r_on=np.zeros((T, N)), r_id=ret, r_vwap=ret,
    )  # fmt: skip


def test_lay_and_lag_known():
    from veyra.research.alphas.dx import _fl_data as D

    p = _panel()
    df = pl.DataFrame({
        "security_id": [p.ids[1], p.ids[1], p.ids[2], "XX@2004-01-02"],
        "date": [p.dates[5].item(), p.dates[5].item(), p.dates[7].item(), p.dates[3].item()],
        "v": [1.0, 2.0, 5.0, 9.0],
    })  # fmt: skip
    a = D.lay(p, df, ["v"], "date", agg="sum")["v"]
    assert a[5, 1] == 3.0 and a[7, 2] == 5.0
    assert np.isfinite(a).sum() == 2  # unknown security dropped
    b = D.lag_known(a)  # day d's FINRA value is usable on the next session only
    assert np.isnan(b[5, 1]) and b[6, 1] == 3.0


def test_memo_is_per_panel():
    """Per-process intermediates (peer graphs, event tables) are not reused across panels:
    they used to sit in module dicts under a constant key, so a second panel in the same
    process got the first panel's graph."""
    from veyra.research.alphas.dx import _fl_data as D

    p1, p2 = _panel(N=4), _panel(N=5)
    assert D.memo(p1, "t_memo", lambda: p1.N) == 4
    assert D.memo(p2, "t_memo", lambda: p2.N) == 5
    assert D.memo(_panel(N=4), "t_memo", lambda: -1) == 4  # same sessions and ids: reused


def test_finra_known_is_next_session():
    """The FINRA file's ``known`` is the session after ``date`` (what lag_known assumes)."""
    from veyra.research.alphas.dx import _fl_data as D

    f = D.FINRA_DIR / "2015.parquet"
    if not f.exists():
        pytest.skip("no FINRA data")
    d = pl.read_parquet(f, columns=["date", "known"]).unique().sort("date")
    cal = np.array(sorted(set(d["date"].to_list()) | set(d["known"].to_list())),
                   dtype="datetime64[D]")  # fmt: skip
    dd = d["date"].to_numpy().astype("datetime64[D]")
    kk = d["known"].to_numpy().astype("datetime64[D]")
    assert (kk > dd).all()
    # known is the next trading date in the file's own calendar
    nxt = cal[np.searchsorted(cal, dd, side="right")]
    assert (nxt == kk).mean() > 0.99


def test_sp500_members_pit_ignores_future_changes(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import _fl_data as E

    p = _panel(T=30, N=3)
    d = p.dates.astype("datetime64[D]")
    day = d[20].astype(object)
    pl.DataFrame({
        "security_id": [p.ids[0]], "action": ["add"], "known": [day], "effective": [day],
    }).write_parquet(tmp_path / "sp.parquet")  # fmt: skip
    monkeypatch.setattr(E, "SP500", tmp_path / "sp.parquet")
    mcap = np.tile(np.array([3.0, 2.0, 1.0]), (30, 1))
    mem = E.sp500_members_pit(d, list(p.ids), mcap, size=1)
    # before its addition is public, name 0 is filled by market cap like any other name
    # (no knowledge that it will be added); afterwards it is a member from the change
    assert mem[:20, 0].all() and not mem[:20, 1:].any()
    mem2 = E.sp500_members_pit(d, list(p.ids), mcap[:, ::-1].copy(), size=1)
    assert not mem2[:20, 0].any() and mem2[:20, 2].all()  # biggest unknown name filled
    assert mem2[20:, 0].all()
    # a column that is not in the universe yet neither is a member nor takes a place
    among = np.ones((30, 3), bool)
    among[:10, 0] = among[25:, 0] = False
    mem3 = E.sp500_members_pit(d, list(p.ids), mcap, size=1, among=among)
    assert mem3[:10, 1].all() and mem3[10:25, 0].all() and mem3[25:, 1].all()
    assert (mem3.sum(1) == 1).all()


# --------------------------------------------------------------------------- decision 12
