"""The frozen slow daily book: how scores are prepared and mixed, its three books, the simulator, and the
switch before 2024. The slow test at the end cuts the real data at a day."""

import sys
from datetime import date
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import ops
from veyra.research.daily import book, run, scores, simulate
from veyra.research.daily import market as mk

N, T = 400, 60


@pytest.fixture
def made_up():
    """(score, groups, market): 400 stocks in 12 industries, returns that follow the score a little."""
    rng = np.random.default_rng(3)
    x = np.cumsum(rng.standard_normal((T, N)) * 0.2, axis=0).astype(np.float32)
    x += rng.standard_normal(N).astype(np.float32)
    industry = np.repeat(rng.integers(0, 12, N)[None], T, axis=0).astype(np.int16)
    styles = np.repeat(rng.standard_normal((3, 1, N)), T, axis=1).astype(np.float32)
    g = book.Groups(0, np.ones((T, N), bool), industry, styles)
    r = (0.02 * rng.standard_normal((T, N))).astype(np.float32)
    r[1:] += 0.002 * x[:-1]
    close = (50 * np.cumprod(1 + r, axis=0)).astype(np.float32)
    flat = lambda v: np.full((T, N), v, np.float32)  # noqa: E731
    days = np.arange("2012-01-03", "2012-06-01", dtype="datetime64[D]")
    m = mk.Market(
        dates=days[np.is_busday(days)][:T],
        ids=[f"S{i}" for i in range(N)],
        r=r,
        split=flat(1),
        close=close,
        gone=np.zeros((T, N), bool),
        price=close * 0.999,
        fill=close * 1.001,
        spread=flat(2e-4),
        impact=flat(1e-7),
        s2=flat(4e-4),
        hard=rng.random((T, N)) < 0.1,
        fee=flat(0.01),
    )
    return x, g, m


# --------------------------------------------------------------------------- the score


def test_members_are_data():
    v1 = scores.VERSIONS[1]
    assert [m.test for m in v1] == [306, 299, 197, 151, 267, 65, 232, 240, 207, 274]
    assert len({m.name for m in v1}) == 10
    m = scores.Member("x", 0, lambda ctx: np.array([[1.0, np.nan]]), sign=-1)
    got = m.score(None)
    assert got.dtype == np.float32 and got[0, 0] == -1 and np.isnan(got[0, 1])


def test_ranks_are_the_labs():
    x = np.array([3.0, 1.0, np.nan, 1.0, 7.0, 3.0])
    want = ops.cs_rank(x[None], np.ones((1, 6), bool))[0]
    np.testing.assert_allclose(book._ranks(x), want, atol=1e-7)


def test_prepared_is_neutral():
    rng = np.random.default_rng(0)
    x, g, f = rng.standard_normal(300), rng.integers(-1, 9, 300), rng.standard_normal((3, 300))
    x[:40] = np.nan
    y = book.prepared(x, "rank", g, f)
    assert np.isfinite(y).all()
    for c in np.unique(g):
        assert abs(y[g == c].sum()) < 1e-9
    assert np.abs(f @ y).max() < 1e-9
    assert not book.prepared(np.full(300, np.nan), "z", g, f).any()


def test_mix_is_the_plain_mean(made_up):
    x, g, _ = made_up
    members = [scores.Member("a", 1, None), scores.Member("b", 2, None, transform="z")]
    mix = book.Mix(g, members)
    a = mix.add("a", x)
    with pytest.raises(ValueError, match="missing: b"):
        mix.mean()
    b = mix.add("b", -x)
    np.testing.assert_allclose(mix.mean(), (a + b) / 2, atol=1e-6)
    with pytest.raises(KeyError):
        mix.add("b", x)


@pytest.mark.parametrize(
    ("line", "last", "now", "want"),
    [
        ("Net cash provided by operating activities 1,250 1,000", [1e6], [], 1.25e6),
        ("Net cash used in operating activities (3.5) 2.0", [2e6], [], -3.5e6),
        # six months: the quarter is what the first one does not explain
        ("Net cash provided by operating activities 900 700", [3e5, 4e5], [5e5], 4e5),
        ("Net cash provided by operating activities 900 701", [3e5, 9e5], [5e5], np.nan),
    ],
)
def test_cash_flow_is_read_by_the_number_of_a_year_before(line, last, now, want):
    last, now = (np.array(a + [np.nan] * (4 - len(a))) for a in (last, now))
    np.testing.assert_equal(scores.read_cash([line], last, now), want)


# --------------------------------------------------------------------------- the books


def test_few_holds_fifty_neutral_names_a_side(made_up):
    x, g, _ = made_up
    b, held, can = book.Few(x, g), np.zeros(N), np.ones(N, bool)
    w = b(0, held, can)
    assert (w > 0).sum() == 50 and (w < 0).sum() == 50
    assert np.abs(w).max() <= 0.02 + 1e-12 and np.abs(w[w != 0]).min() >= 0.005 - 1e-12
    assert abs(w.sum()) < 0.02 and np.abs(g.styles[:, 0] @ w).max() < 0.05
    for side in (1, -1):
        assert np.bincount(g.industry[0][np.sign(w) == side]).max() <= 10
    # a name stays while it is among the best 150, and is not resized for little
    nudged = x.copy()
    order = np.argsort(-x[0])
    first = np.flatnonzero(w > 0)[0]
    nudged[1] = x[0]
    nudged[1, first] = (x[0, order[139]] + x[0, order[140]]) / 2
    b.x = nudged
    again = b(1, w, can)
    assert again[first] > 0 and (again == w).mean() > 0.9
    nudged[1, first] = x[0, order[200]]
    b.side = np.sign(w).astype(np.int8)
    assert b(1, w, can)[first] <= 0


def test_no_new_short_that_is_hard_to_borrow(made_up):
    x, g, m = made_up
    b = book.Few(x, g, m.hard)
    w = b(0, np.zeros(N), np.ones(N, bool))
    assert (w < 0).sum() == 50 and not (w[m.hard[0]] < 0).any()
    held = np.zeros(N)
    old = np.flatnonzero(m.hard[0])[np.argmin(x[0, m.hard[0]])]
    held[old], b.side[old] = -0.004, -1
    assert b(0, held, np.ones(N, bool))[old] == -0.004  # kept, not added to


def test_repaired_target_is_neutral_again(made_up):
    x, g, m = made_up
    w = book.scaled(np.stack([book.prepared(x[0], "rank", g.industry[0], g.styles[:, 0])]))[0]
    held = np.zeros(N)
    some = np.flatnonzero(m.hard[0] & (w < 0))[:2]
    held[some] = w[some] * [0.5, 2]
    y = book.repaired(w, held, m.hard[0], g.universe[0], g.industry[0], g.styles[:, 0])
    assert y[some[0]] == held[some[0]] and y[some[1]] == w[some[1]]
    new = m.hard[0] & (w < 0)
    new[some] = False
    assert not y[new].any()
    assert np.abs(g.styles[:, 0] @ y).max() < 1e-7
    assert np.abs(np.bincount(g.industry[0], y)).max() < 1e-7
    same = book.repaired(w, held, np.zeros(N, bool), g.universe[0], g.industry[0], g.styles[:, 0])
    np.testing.assert_array_equal(same, w)


def test_band_trades_to_the_edge(made_up):
    x, g, m = made_up
    b = book.Band(x, g, m.r, m.dates, m.s2, m.spread, m.impact, 1e6)
    days, lam = b.worth[2012]
    held = b.target[5] + np.where(np.arange(N) % 2, 1e-7, 0.05)
    w = b(5, held, np.ones(N, bool))
    far = np.arange(N) % 2 == 0
    np.testing.assert_array_equal(w[~far], held[~far])
    c = 2e-4 + 1e-7 * np.sqrt(0.05 * 1e6)
    np.testing.assert_allclose(w[far], b.target[5][far] + c / (days * lam * 4e-4), rtol=1e-3)


@pytest.mark.parametrize("name", run.BOOKS)
@pytest.mark.parametrize("way", mk.WAYS)
def test_a_day_knows_nothing_later(made_up, name, way):
    x, g, m = made_up
    t, day = 40, made_up[2].dates[40].astype(object)
    full, _ = run.decision(name, way, day, x, g, m)
    rng = np.random.default_rng(5)
    x2, late = x.copy(), lambda a: np.where(np.arange(T)[:, None] > t, rng.permuted(a, axis=1), a)
    x2[t + 1 :] = rng.standard_normal((T - t - 1, N))
    cut = {
        k: late(getattr(m, k)) for k in ("r", "close", "price", "fill", "spread", "impact", "s2")
    }
    # of the day itself only what comes after the decision: its close and the fill
    for k in ("close", "fill"):
        cut[k][t] = cut[k][t] * 1.1
    cut |= {"hard": late(m.hard), "fee": late(m.fee)}
    cut["r"][t] = m.r[t] * 0.9
    m2 = mk.Market(m.dates, m.ids, split=m.split, gone=m.gone, **cut)
    got, _ = run.decision(name, way, day, x2, g, m2)
    np.testing.assert_array_equal(got.change, full.change)
    np.testing.assert_allclose(got.wanted, full.wanted, atol=1e-12)
    assert np.abs(full.change).sum() > 0


# --------------------------------------------------------------------------- the simulator


def _market(**given) -> mk.Market:
    base = {
        "r": [[0, 0], [0.10, 0], [0, -0.5], [0, 0]],
        "split": [[1, 1], [1, 1], [2, 1], [1, 1]],
        "close": [[10, 20], [11, 20], [5.5, np.nan], [5.5, np.nan]],
        "price": [[10, 20], [11, 20], [5.5, np.nan], [5.5, np.nan]],
        "fill": [[10.1, 20], [np.nan, 20], [5.5, np.nan], [5.5, np.nan]],
    } | given
    a = {k: np.array(v, np.float32) for k, v in base.items()}
    flat = lambda v: np.full((4, 2), v, np.float32)  # noqa: E731
    gone = np.array([[0, 0], [0, 0], [0, 1], [0, 0]], bool)
    return mk.Market(dates=np.arange("2012-01-03", "2012-01-07", dtype="datetime64[D]"), ids=["A", "B"],
                     gone=gone, spread=flat(0.001), impact=flat(0.0), s2=flat(4e-4),
                     hard=np.zeros((4, 2), bool), fee=flat(0.0252), **a)  # fmt: skip


def test_simulate_by_hand():
    want = np.array([[0.5, -0.5], [0.0, -0.5], [0.0, 0.0], [0.5, 0.0]])
    r = simulate.simulate(lambda t, w, can: want[t], _market(), 10_000, keep=True)
    # day 0: 500 shares of A at 10.1 (close 10), 250 of B sold at 20
    np.testing.assert_allclose(r.gross[0], -500 * 0.1 / 1e4, rtol=1e-5)
    np.testing.assert_allclose(r.cost[0], (5050 + 5000) * 0.001 / 1e4, rtol=1e-5)
    # day 1: A rises by a tenth and its order is not filled; the night short of B costs a hundredth of a percent
    np.testing.assert_allclose(r.gross[1], 500 / 1e4, rtol=1e-5)
    np.testing.assert_allclose(r.fee[1], 5000 * 0.0001 / 1e4, rtol=1e-5)
    assert r.orders.tolist() == [2, 0, 1, 1]
    # day 2: A splits in two and is sold; B is delisted at half its price and leaves
    np.testing.assert_allclose(r.gross[2], 2500 / 1e4, rtol=1e-5)
    assert r.names.tolist() == [2, 2, 0, 1]
    np.testing.assert_allclose(r.traded[2], 1000 * 5.5 / 1e4, rtol=1e-5)
    # day 3: whole shares
    assert r.last.change.tolist() == [round(5000 / 5.5), 0]


def test_small_orders_wait_unless_they_close():
    m = _market(
        r=np.zeros((4, 2)),
        split=np.ones((4, 2)),
        **{k: np.full((4, 2), 10.0) for k in ("close", "price", "fill")},
    )
    m.gone[:] = False
    want = np.array([[0.10, 0.015], [0.115, 0.03], [0.15, 0.0], [0.0, 0.0]])
    r = simulate.simulate(lambda t, w, can: want[t], m, 10_000)
    assert r.orders.tolist() == [1, 1, 2, 1]


def test_a_stock_without_a_bar_leaves_in_the_end():
    days, q = 30, simulate.QUIET
    a = np.full((days, 1), 10.0, np.float32)
    a[5:] = np.nan
    one = np.ones((days, 1), np.float32)
    m = mk.Market(np.arange(days), ["A"], r=one * 0, split=one, close=a, gone=np.isnan(a) & False, price=a,
                  fill=a, spread=one * 0, impact=one * 0, s2=one, hard=one < 0, fee=one * 0)  # fmt: skip
    r = simulate.simulate(lambda t, w, can: np.array([1.0]), m, 1000)
    assert r.names.tolist() == [1] * (4 + q) + [0] * (days - 4 - q)


def test_summary_by_period():
    days = np.array(["2012-01-03", "2012-01-04", "2018-01-03", "2018-01-04"], "datetime64[D]")
    z = np.zeros(4)
    r = simulate.Result(
        days, np.array([0.01, 0.03, -0.01, 0.0]), z, z + 0.001, z, z, z, z, None, None
    )
    s = simulate.summary(r)
    assert set(s["sharpe"]) == {"all", "2012-17", "2018-23"}
    assert s["years"][2012] == pytest.approx((0.04, 0.038))
    assert s["worst fall"] == pytest.approx(0.012)


# --------------------------------------------------------------------------- the switch before 2024


def _panel(last: str):
    return SimpleNamespace(dates=np.array(["2012-01-03", last], "datetime64[D]"))


@pytest.fixture
def shut(monkeypatch):
    monkeypatch.setattr(run, "_open", False)


def test_nothing_runs_past_2023(shut):
    run.allowed(_panel("2023-12-29"))
    for f in (run.allowed, lambda p: run.context("auction", p), lambda p: run.made(SimpleNamespace(p=p), "auction")):  # fmt: skip
        with pytest.raises(PermissionError, match="holdout"):
            f(_panel("2024-01-02"))


def test_a_look_is_written_down_first(shut, tmp_path, monkeypatch):
    log = tmp_path / "log.md"
    log.write_bytes(b"| date | what |\r\n")
    with pytest.raises(PermissionError):  # not in a process of the holdout
        run.opened(log, "me", "look")
    monkeypatch.setattr(config, "HOLDOUT_OPEN", True)
    with pytest.raises(ValueError, match="approved"):
        run.opened(log, " ", "look")
    with pytest.raises(FileNotFoundError):
        run.opened(tmp_path / "none.md", "me", "look")
    with pytest.raises(PermissionError):
        run.allowed(_panel("2026-12-31"))
    assert log.read_bytes().count(b"\n") == 1
    run.opened(log, "me, today", "a | look")
    assert b"| a / look |" in log.read_bytes() and log.read_bytes().endswith(b"| me, today |\r\n")
    run.allowed(_panel("2026-12-31"))


def test_look_logs_before_it_computes(shut, tmp_path, monkeypatch, made_up, capsys):
    log = tmp_path / "log.md"
    log.write_text("| date |\n", "utf-8")
    monkeypatch.setattr(config, "HOLDOUT_OPEN", True)
    monkeypatch.setattr("veyra.lab.memory.cap", lambda gb: None)
    monkeypatch.setattr("veyra.lab.memory.free_gb", lambda: 99.0)
    monkeypatch.setattr(run, "context", lambda way: None)

    def broken(ctx, way):
        assert "begun" in log.read_text("utf-8")
        raise RuntimeError("secret 1.23")

    monkeypatch.setattr(run, "made", broken)
    with pytest.raises(SystemExit) as e:
        run.look("me", log)
    text = log.read_text("utf-8")
    assert "RuntimeError" in text and "secret" not in text + str(e.value)

    x, g, m = made_up
    days = np.r_[m.dates[:30], m.dates[:30] + np.timedelta64(12 * 365 + 20, "D")]
    monkeypatch.setattr(run, "made", lambda ctx, way: (x, g, mk.replace(m, dates=days)))
    run.look("me", log)
    assert log.read_text("utf-8").count("auction P6") == 1
    assert "2024-26" in capsys.readouterr().out


def test_holdout_command(shut, tmp_path, monkeypatch):
    with pytest.raises(SystemExit, match="--approved"):
        run.main(["holdout", "--yes"])
    ran = []
    monkeypatch.setattr(run.subprocess, "run", lambda cmd, env: ran.append((cmd, env)) or SimpleNamespace(returncode=0))  # fmt: skip
    run.main(["holdout", "--yes", "--approved", "me"])
    (cmd, env) = ran[0]
    assert cmd[:4] == [sys.executable, "-m", "veyra.research.daily", "look"] and str(run.LOG) in cmd
    assert env["VEYRA_HOLDOUT"] == "open" and env["VEYRA_DATA_DIR"].endswith(run.ROOT)


def test_an_input_that_ends_is_noticed():
    days = np.arange("2012-01-01", "2014-12-31", dtype="datetime64[D]")
    known, all_ = np.ones((len(days), 4), bool), np.ones((len(days), 4), bool)
    known[::2] = False  # (no view on some days is no hole)
    run.there("a", known, all_, days)
    known[days >= np.datetime64("2014-01-01"), 1:] = False
    with pytest.raises(run.Hollow, match="a is missing for most stocks in 2014"):
        run.there("a", known, all_, days)


# --------------------------------------------------------------------------- one day


def test_orders_from_an_account(made_up):
    x, g, m = made_up
    held = pl.DataFrame({"security_id": ["S3"], "shares": [25]})
    o, until = run.decision("P5", "executable", m.dates[10].astype(object), x, g, m, held)
    df = run.positions(o, until)
    assert len(until.dates) == 11 and o.shares[3] == 25
    assert 95 <= df.filter(pl.col("after") != 0).height <= 101
    with pytest.raises(ValueError, match="no session"):
        run.decision("P5", "executable", date(2012, 1, 1), x, g, m)
    with pytest.raises(ValueError, match="not in the panel"):
        run.decision("P5", "executable", m.dates[10].astype(object), x, g, m, held.with_columns(security_id=pl.lit("Z")))  # fmt: skip


# --------------------------------------------------------------------------- the real data, cut at a day


@pytest.mark.slow
@pytest.mark.parametrize("way", mk.WAYS)
@pytest.mark.parametrize("day", [date(2014, 5, 8), date(2022, 11, 3)])
def test_nothing_later_is_read(way, day, monkeypatch):
    """Scores, mix and orders of a day are the same when the panel and every table end at its decision
    (``real_leak.World``, here without a row after the day). About five minutes each."""
    from veyra.qa import nyse_calendar
    from veyra.research import panel, real_leak

    if not (config.DATA_DIR / "clean/intraday/trade_buckets").exists():
        pytest.skip("no data")

    class Cut(real_leak.World):
        def cut_table(self, lf, rel):
            if "/trade_buckets/" not in rel:
                return super().cut_table(lf, rel)
            self.read[rel], d = "session", pl.col("session_date")
            n = (nyse_calendar.cutoff_minute(self.day) - 570) // 5 + 3 * (self.when == "close")
            return lf.filter((d < self.day) | ((d == self.day) & (pl.col("bucket") < n)))

    monkeypatch.setattr(real_leak, "PAD", 0)
    got = []

    def decide(p, ctx):
        x, g, m = run.made(ctx, way)
        orders = [run.decision(n, way, day, x, g, m)[0] for n in run.BOOKS]
        got.append((x[m.dates.astype("datetime64[D]") == np.datetime64(day)], orders))
        return np.zeros(p.ret.shape, np.float32)

    p = panel.cached()
    decide(p, run.context(way, p))
    w = Cut(p, run.context(way, p), p.index(day), True)
    w.score(decide)
    assert p.index(day) + 1 == w.p.T and not w.unmapped | w.uncovered
    (x, full), (x2, cut) = got
    np.testing.assert_allclose(x2, x, atol=1e-5)
    for a, b in zip(full, cut, strict=True):
        np.testing.assert_array_equal(b.change, a.change)
        np.testing.assert_allclose(b.wanted, a.wanted, atol=1e-7)
