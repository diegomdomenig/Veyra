"""Open alphas: the opening price, open-to-open returns, the market at 09:25
and at 15:45, and an engine equal to
the slow evaluation on the trading panel. Synthetic data only."""

from __future__ import annotations

from dataclasses import replace
from datetime import date, datetime

import numpy as np
import polars as pl
import pytest
from test_alpha_harness import _fund, _panel
from test_fast_eval import _same, _score

from veyra import config
from veyra.intraday import preclose as PC
from veyra.intraday import premarket as PM
from veyra.qa.nyse_calendar import is_early_close
from veyra.research import closing, costs, evaluate, fast_eval, opening, ops, risk, views
from veyra.research.alphas import Alpha, Ctx
from veyra.research.alphas.base import SNAP_1545
from veyra.research.panel import Panel

NAN = np.nan


# --------------------------------------------------------------------------- prices and returns


def _small(close, opn, split=None, div=None, unknown=(), dlret=None) -> Panel:
    """One stock; ``unknown``: rows with a bar and no return, ``dlret``: {row: return}."""
    T = len(close)
    c, o = np.array(close, dtype=float), np.array(opn, dtype=float)
    split = np.ones(T) if split is None else np.array(split, dtype=float)
    div = np.zeros(T) if div is None else np.array(div, dtype=float)
    ret, last = np.full(T, NAN), None
    for t in range(T):
        if np.isfinite(c[t]):
            if last is not None and t not in unknown:
                ret[t] = (c[t] * split[t] + div[t]) / c[last] - 1
            last = t
    for t, r in (dlret or {}).items():
        ret[t] = r
    col = lambda x, dt=np.float32: np.asfortranarray(np.asarray(x, dtype=dt)[:, None])  # noqa: E731
    one = np.ones((T, 1), bool)
    logp = np.where(np.isfinite(c), np.cumsum(np.log1p(np.nan_to_num(ret))), NAN)
    return Panel(
        dates=np.datetime64("2019-01-07") + np.arange(T).astype("timedelta64[D]"),
        ids=["S"], ret=col(ret), logp=col(logp, float), dv=col(np.full(T, 1e8)), suspect=~one,
        member=one, primary=one, sic2=np.full((T, 1), 35, np.int16), cik=["1"],
        formation=np.zeros(T, bool), open=col(o), high=col(np.fmax(o, c) * 1.05),
        low=col(np.fmin(o, c) * 0.95), close=col(c), split=col(split), div=col(div),
    )  # fmt: skip


def _auctions(p: Panel, rows) -> pl.DataFrame:
    return pl.DataFrame(
        [("S", p.dates[t].item(), x, n) for t, x, n in rows], orient="row",
        schema={"security_id": pl.String, "session_date": pl.Date, "price": pl.Float64,
                "shares": pl.Float64},
    )  # fmt: skip


def test_the_auction_price_unless_it_is_a_false_one():
    p = _small([100] * 7, [100] * 7)
    got = opening._prices(p, _auctions(p, [
        (0, 101.0, 5000),
        (1, 104.0, 1),  # one odd lot
        (2, 120.0, 5000),  # outside the day's range
        (3, 101.273, 5000),  # the mean of two prints
        (4, 101.005, 5000),  # a midpoint
        (5, 0.0, 5000),
    ]))  # fmt: skip
    np.testing.assert_allclose(got["open_price"][:, 0], [101, 100, 100, 100, 101.005, 100, 100])
    assert got["from_auction"][:, 0].tolist() == [True, False, False, False, True, False, False]
    assert got["auction_dollars"][0, 0] == 505000 and np.isnan(got["auction_dollars"][1, 0])


def test_returns_from_open_to_open():
    #        0    1    2 (2:1)  3 (div)  4 none  5   6 unknown  7   8 none: delisted  9
    close = [10, 11, 6.0, 6.2, NAN, 7.0, 3.0, 3.3, NAN, NAN]
    opn = [9.5, 10.5, 5.8, 6.0, NAN, 6.8, 2.9, 3.1, NAN, NAN]
    p = _small(close, opn, split=[1, 1, 2, 1, NAN, 1, 1, 1, NAN, NAN],
               div=[0, 0, 0, 0.1, NAN, 0, 0, 0, NAN, NAN], unknown={6}, dlret={8: -0.5})  # fmt: skip
    r = opening._prices(p, _auctions(p, []))["ret"][:, 0]
    want = [
        NAN,  # nothing before the first open
        10.5 / 9.5 - 1,
        5.8 * 2 / 10.5 - 1,
        6.1 / 5.8 - 1,
        6.2 / 6.0 - 1,  # no bar: what it did after its last open
        6.8 / 6.2 - 1,
        7.0 / 6.8 - 1,  # the night is unknown, the day before it is not
        3.1 / 2.9 - 1,
        3.3 / 3.1 * 0.5 - 1,  # the delisting return, once
        NAN,
    ]
    np.testing.assert_allclose(r, want, rtol=1e-5)


def test_open_and_close_returns_compound_to_the_same():
    rng = np.random.default_rng(1)
    close = 50 * np.exp(np.cumsum(rng.normal(0, 0.02, 300)))
    opn = close * np.exp(rng.normal(0, 0.01, 300))
    split = np.where(rng.random(300) < 0.02, 2.0, 1.0)
    p = _small(close / np.cumprod(split), opn / np.cumprod(split), split=split)
    r = opening._prices(p, _auctions(p, []))["ret"][:, 0].astype(float)
    whole = np.log1p(r[1:]).sum() + np.log(close[-1] / opn[-1]) - np.log(close[0] / opn[0])
    assert whole == pytest.approx(np.log1p(p.ret[1:, 0].astype(float)).sum(), abs=1e-5)


def test_suspect_days_reach_into_the_next():
    p = _small([10] * 4, [10] * 4)
    p.suspect[1] = True
    _, sus = opening.open_to_open(p, p.open)
    assert sus[:, 0].tolist() == [False, True, True, False] and not p.suspect[2, 0]


def test_the_trading_panel_differs_in_its_returns_only():
    p = _small([10, 11, 12], [10, 10.5, 11.5])
    tp = opening.trading_panel(p)
    assert opening.trading_panel(p) is tp
    assert tp.dates is p.dates and tp.primary is p.primary and np.shares_memory(tp.close, p.close)
    from veyra.research.alphas.base import price_tag

    assert price_tag(tp) != price_tag(p)  # no cache takes one for the other


# --------------------------------------------------------------------------- 09:25


def test_the_state_at_0925():
    p = _small([10, 11, 6.0, 6.2, NAN, 7.0], [10, 10.5, 5.8, 6.0, NAN, 6.8],
               split=[1, 1, 2, 1, NAN, 1], div=[0, 0, 0, 0.1, NAN, 0])  # fmt: skip
    df = pl.DataFrame(
        [("S", p.dates[t].item(), x) for t, x in ((0, 9.9), (2, 5.9), (3, 6.1), (5, 7.1))],
        orient="row", schema={"security_id": pl.String, "session_date": pl.Date, "last_0925": pl.Float32},
    ).with_columns(pl.lit(1.0).alias(c) for c in opening.RAW[1:])  # fmt: skip
    s = {k: v[:, 0] for k, v in opening._snapshot(p, df).items()}
    assert tuple(s) == opening.FIELDS
    np.testing.assert_allclose(s["last_0925"], [9.9, NAN, 5.9, 6.1, NAN, 7.1], rtol=1e-6)
    r = [NAN, NAN, 5.9 * 2 / 11 - 1, (6.1 + 0.1) / 6.0 - 1, NAN, 7.1 / 6.2 - 1]
    np.testing.assert_allclose(s["r_0925"], r, rtol=1e-5)
    np.testing.assert_allclose(s["logp_0925"][2], p.logp[1, 0] + np.log1p(r[2]), rtol=1e-6)
    np.testing.assert_allclose(s["logp_0925"][5], p.logp[3, 0] + np.log1p(r[5]), rtol=1e-6)


def _bars(sid: str, rows) -> pl.DataFrame:
    """Minute bars (time, price, volume, vwap) of session 2019-03-05."""
    day = date(2019, 3, 5)
    return pl.DataFrame({
        "security_id": sid, "ticker": sid, "session_date": day,
        "ts": [datetime(2019, 3, d, h, m) for (d, h, m), *_ in rows],
        "regular": [(d, h * 60 + m) >= (5, 570) for (d, h, m), *_ in rows],
        **{c: [x for _, x, *_ in rows] for c in ("open", "high", "low", "close")},
        "volume": [float(v) for _, _, v, _ in rows], "vwap": [w for *_, w in rows], "trades": 2,
    }, schema_overrides={"vwap": pl.Float32, "close": pl.Float32}).with_columns(
        pl.col("ts").dt.cast_time_unit("ms").dt.replace_time_zone("America/New_York"))  # fmt: skip


def test_the_table_of_the_market_before_the_open(tmp_path):
    rest = _bars("A", [((4, 21, 0), 1.0, 9, 1.0), ((5, 3, 59), 2.0, 9, 2.0), ((5, 4, 0), 10.0, 100, 11.0),
                       ((5, 9, 24), 12.0, 300, 12.0), ((5, 9, 25), 50.0, 9, 50.0),
                       ((5, 9, 30), 60.0, 9, 60.0)])  # fmt: skip
    # (flat files: the same stock, which REST has, one REST has nothing of, one only late)
    flat = pl.concat([
        _bars("A", [((5, 8, 0), 99.0, 1, None)]), _bars("B", [((5, 8, 0), 5.0, 10, None)]),
        _bars("C", [((5, 9, 26), 7.0, 10, None)])])  # fmt: skip
    for f, df in ((tmp_path / "rest/2019/A.parquet", rest), (tmp_path / "flat/2019/2019-03.parquet", flat)):
        f.parent.mkdir(parents=True)
        df.write_parquet(f)
    out = tmp_path / "2019.parquet"
    assert PM.build_year(2019, out, tmp_path / "flat", tmp_path / "rest")
    assert not PM.build_year(2019, out, tmp_path / "flat", tmp_path / "rest")  # up to date
    a, b = pl.read_parquet(out).iter_rows(named=True)
    assert (a["last_0925"], a["high_0925"], a["low_0925"], a["volume_0925"]) == (12, 12, 10, 400)
    assert (a["n_minutes_0925"], a["minute_0925"], a["trades_0925"]) == (2, 564, 4)
    assert a["vwap_0925"] == pytest.approx((1100 + 3600) / 400) and a["source"] == "rest"
    assert (b["security_id"], b["last_0925"], b["vwap_0925"], b["source"]) == ("B", 5, 5, "flat")


@pytest.mark.parametrize("table", [PM, PC])
def test_the_holdout_years_are_read_only_when_it_is_open(table, tmp_path, monkeypatch):
    monkeypatch.setattr(table, "DIR", tmp_path / "a")
    monkeypatch.setattr(table, "DIR_HOLDOUT", tmp_path / "a_holdout")
    for y in (2023, 2024):
        table.path(y).parent.mkdir()
        table.path(y).write_bytes(b"")
    assert [f.stem for f in table.files()] == ["2023"]
    monkeypatch.setattr(config, "HOLDOUT_OPEN", True)
    assert [f.stem for f in table.files()] == ["2023", "2024"]


# --------------------------------------------------------------------------- 15:45


def _session(day, sid="A"):
    """A bar a minute from 9:29 to the close of a day, the n-th with price and volume n."""
    end = 780 if is_early_close(day) else 960
    m = np.arange(569, end + 1)
    x = (m - 569).astype(float)
    return pl.DataFrame({
        "security_id": sid, "ticker": sid, "session_date": day,
        "ts": [datetime(day.year, day.month, day.day, k // 60, k % 60) for k in m.tolist()],
        "regular": (m >= 570) & (m < end), **{c: x for c in ("open", "high", "low", "close")},
        "volume": x, "vwap": x, "trades": 2,
    }, schema_overrides={"vwap": pl.Float32, "close": pl.Float32}).with_columns(
        pl.col("ts").dt.cast_time_unit("ms").dt.replace_time_zone("America/New_York"))  # fmt: skip


def test_the_table_of_the_session_to_1545(tmp_path, monkeypatch):
    """The same construction as the 15:30 fields of ``features``, 15 minutes later."""
    from veyra.intraday import features

    bars = pl.concat([_session(date(2019, 7, 2)), _session(date(2019, 7, 3)), _session(date(2019, 7, 3), "B")])
    f = tmp_path / "flat/2019/2019-07.parquet"
    f.parent.mkdir(parents=True)
    bars.write_parquet(f)
    args = dict(flat_root=tmp_path / "flat", rest_root=tmp_path / "rest", make=PC.before_close,
                tag="1545", parts=2)  # fmt: skip
    assert PM.build_year(2019, tmp_path / "a.parquet", **args)
    full, half, _ = pl.read_parquet(tmp_path / "a.parquet").iter_rows(named=True)
    assert (full["last_1545"], full["low_1545"], full["n_minutes_1545"], full["minute_1545"]) == (375, 1, 375, 944)
    assert (half["last_1545"], half["minute_1545"]) == (195, 764)  # an early close: 12:45
    monkeypatch.setattr(PC, "BEFORE_CLOSE", 30)
    PM.build_year(2019, tmp_path / "b.parquet", **args)
    old = features.session_features(bars).sort("session_date", "security_id")
    new = pl.read_parquet(tmp_path / "b.parquet")
    for c in PC.FIELDS:
        a, b = old[c.replace("1545", "1530")], new[c]
        np.testing.assert_allclose(a.to_numpy(), b.to_numpy(), rtol=1e-6, err_msg=c)


def test_the_state_at_1545():
    p = _small([10, 11, 6.0, 6.2, NAN], [10, 10.5, 5.8, 6.0, NAN], split=[1, 1, 2, 1, NAN],
               div=[0, 0, 0, 0.1, NAN])  # fmt: skip
    last = {0: 9.9, 2: 5.9, 3: 6.1, 4: 6.1}
    df = pl.DataFrame({
        "security_id": "S", "session_date": [p.dates[t].item() for t in last], "last_1545": list(last.values()),
        **{c: 1.0 for c in PC.FIELDS[1:]}})  # fmt: skip
    s = {k: np.asarray(v)[:, 0] for k, v in closing._snapshot(p, df).items()}
    assert tuple(s) == closing.FIELDS == SNAP_1545
    np.testing.assert_allclose(s["r_1545"][2:4], (1 + p.ret[2:4, 0]) * [5.9 / 6.0, 6.1 / 6.2] - 1, rtol=1e-5)
    np.testing.assert_allclose(s["r_id_1545"][2], 5.9 / 5.8 - 1, rtol=1e-5)
    np.testing.assert_allclose(s["logp_1545"][3], p.logp[3, 0] + np.log(6.1 / 6.2), rtol=1e-6)
    assert np.isnan(s["r_1545"][[1, 4]]).all()


def test_arrays_of_a_panel_file_are_kept_on_disk(tmp_path, monkeypatch):
    from veyra.research import panel

    monkeypatch.setattr(opening, "ROOT", tmp_path / "opening")
    monkeypatch.setattr(opening, "_auction_files", lambda p: [])
    monkeypatch.setattr(opening, "auctions", lambda p: _auctions(p, [(1, 10.6, 500)]))
    p = _small([10, 11, 12], [10, 10.5, 11.5])
    assert not (tmp_path / "opening").exists()
    panel.save(p, tmp_path / "p.npz")
    q = panel.load_file(tmp_path / "p.npz")
    first = opening.prices(q)
    monkeypatch.setattr(opening, "_prices", None)  # it is read from now on
    again = opening.prices(q)
    for k, v in first.items():
        np.testing.assert_array_equal(v, again[k])
        assert not again[k].flags.writeable
    assert first["open_price"][1, 0] == np.float32(10.6)


# --------------------------------------------------------------------------- evaluation


@pytest.fixture(scope="module")
def setup():
    mp = pytest.MonkeyPatch()
    mp.setitem(evaluate.WINDOWS, "is", (date(2011, 8, 1), date(2012, 5, 31)))
    mp.setattr(views, "log_view", lambda *a, **k: None)
    rng = np.random.default_rng(5)
    p = _panel(T=430, N=150)
    p.ret = p.ret.astype(np.float32)
    p.dv = np.exp(rng.normal(18, 1, (1, p.N)) + rng.normal(0, 0.2, p.dv.shape)).astype(np.float32)
    gone = np.cumsum(rng.random(p.ret.shape) < 0.01, axis=0) % 2 == 1
    p.member &= ~gone
    p.primary = p.member.copy()
    out = rng.random(p.ret.shape) < 0.01  # days without a bar
    p.ret[out], p.close[out] = NAN, NAN
    p.open = (p.close * np.exp(rng.normal(0, 0.01, p.ret.shape))).astype(np.float32)
    p.high, p.low = np.fmax(p.open, p.close), np.fmin(p.open, p.close)
    mp.setattr(opening, "auctions", lambda p: _auctions(p, []))
    ctx = Ctx(p, start_row=60, fund=_fund(p))
    cm = {k: v.astype(np.float32) for k, v in costs.model(p).items()}
    yield p, ctx, cm
    mp.undo()


KINDS = [
    ("plain", "industry", {}), ("ties", "industry+style", {}), ("gaps", "market+style:barra", {}),
    ("gaps", "industry+style", {"gated": True, "scale": "vol"}),
    ("sparse", "industry+style", {"transform": "z"}),
]  # fmt: skip


@pytest.mark.filterwarnings("ignore::RuntimeWarning")
def test_the_engine_equals_the_slow_evaluation(setup):
    p, ctx, cm = setup
    close = fast_eval.Engine(p, ctx, cm, "is")
    alone, beside = opening.engine(p, ctx, cm, "is"), opening.engine(p, ctx, cm, "is", close=close)
    tp, tctx = opening.trading(p, ctx)
    for kind, neutral, more in KINDS:
        raw = _score(kind, p)
        seen = []
        a = Alpha("toy", "T", "-", "toy", lambda p, c, raw=raw, seen=seen: seen.append((p, c)) or raw,
                  neutral=neutral, **more)  # fmt: skip
        before = close.evaluate(a, two_way=True)
        old = evaluate.evaluate(a, tp, tctx, "is", cost_model=cm, raw=raw, two_way=True)
        seen.clear()
        for new in (alone.evaluate(a, two_way=True), beside.evaluate(a, two_way=True)):
            for v, e in evaluate.versions(old).items():
                n = evaluate.versions(new)[v]
                for part in ("summary", "by_halflife", "decay", "by_year", "by_size", "attribution"):
                    _same(getattr(e, part), getattr(n, part), f"{kind}.{v}.{part}")
                for c in e.pnl.columns[1:]:
                    np.testing.assert_allclose(n.pnl[c], e.pnl[c], atol=1e-8)
        assert all(q is p and c is ctx for q, c in seen) and seen  # the idea's panel and context
        after = close.evaluate(a, two_way=True)
        for c in before.pnl.columns:
            assert (before.pnl[c] == after.pnl[c]).all()  # the shared arrays are left as they were


def test_a_score_earns_from_its_own_open_to_the_next(setup):
    """Foresight: only the return from open t to open t+1 pays, and it is paid on day t+1."""
    p, ctx, cm = setup
    eng = opening.engine(p, ctx, cm, "is")
    r = opening.trading_panel(p).ret
    t0 = 200
    score = np.zeros(p.ret.shape, dtype=np.float32)
    score[t0] = np.nan_to_num(r[t0 + 1])
    a = Alpha("seer", "T", "-", "", lambda p, c: score, neutral="market")
    g = eng.evaluate(a, halflives=(0,)).pnl["gross_h0"].to_numpy()
    row = t0 + 1 - eng.lo
    assert g[row] > 0.005 and np.count_nonzero(g) == 1
    u = p.primary[t0]
    w = score[t0, u].argsort().argsort() - (u.sum() - 1) / 2  # its rank, half long and half short
    assert g[row] == pytest.approx((w / np.abs(w).sum() * np.nan_to_num(r[t0 + 1, u])).sum(), rel=0.02)
    every = replace(a, fn=lambda p, c: np.vstack([np.nan_to_num(r[1:]), np.zeros((1, p.N))]))
    assert eng.evaluate(every, halflives=(0,)).summary["sharpe_gross_h0"] > 50


def test_what_is_known_at_the_decision_comes_from_the_day_before(setup):
    p, ctx, _ = setup
    _, t = opening.trading(p, ctx)
    np.testing.assert_array_equal(risk.exposure(t, "beta", t.style_lag), risk.exposure(ctx, "beta", 1))
    np.testing.assert_array_equal(evaluate.inverse_vol(t), evaluate.inverse_vol(ctx))
    np.testing.assert_array_equal(t.liq_rank(63), ops.delay(ctx.liq_rank(63), 1))
    assert not np.array_equal(t.mkt, ctx.mkt)
    for name in ("vol63", "beta"):
        with pytest.raises(KeyError, match="ordinary"):
            getattr(t, name)


def test_a_fund_has_its_price_of_0925_before_it_has_a_bar_of_the_day(monkeypatch):
    from veyra.clean import prices as bars

    p = _small([10, 11, 12], [10, 10.5, 11.5])
    days = [d.item() for d in p.dates.astype("datetime64[D]")]
    daily = pl.DataFrame({
        "security_id": "F", "date": days[:2], "ret": [0.0, 0.1], "open": [20.0, 21.0],
        "close_clean": [20.0, 11.0], "split_factor": [1.0, 2.0], "dividend": [0.0, 0.0],
    })  # fmt: skip
    early = pl.DataFrame({"security_id": "F", "session_date": days[1:], "last_0925": [10.5, 11.55]})
    early = early.with_columns(pl.lit(1.0).alias(c) for c in opening.RAW if c != "last_0925")
    monkeypatch.setattr(bars, "scan_research", lambda: daily.lazy())
    monkeypatch.setattr(opening.PM, "scan", lambda: early.lazy())
    got = opening.etf_series(p, {"FUND": "F"})["FUND"]
    np.testing.assert_allclose(got["r_0925"], [np.nan, 0.05, 0.05], rtol=1e-12)
    assert np.isnan(got["ret"][2]) and got["ret"][1] == 0.1
