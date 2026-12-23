"""The rule-data layer of round 3 (``r3_data``, ``rules``): norms, news timing, look-ahead test."""

from datetime import UTC, date, datetime

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3, r3_ref
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday.rules import _events as E
from veyra.research.intraday.rules import demean, extremes

DAYS = 30
N = 60


def _data(seed=0):
    rng = np.random.default_rng(seed)
    dates = np.arange(np.datetime64("2016-03-01"), np.datetime64("2016-03-01") + DAYS)
    px = 50 * np.exp(np.cumsum(rng.normal(0, 1e-3, (DAYS, 78, N)), axis=1)).astype(np.float32)
    f = {k: px.copy() for k in ("open", "high", "low", "close", "vwap")}
    f |= {k: rng.uniform(1e3, 1e4, px.shape).astype(np.float32) for k in ("volume", "trades")}
    early = np.zeros(DAYS, bool)
    ids = [f"S{i}" for i in range(N - 1)] + ["SPYX"]
    b = B.Bars(2016, dates, ids, np.arange(N), {"SPY": N - 1}, early, f)
    m = {k: np.moveaxis(np.repeat(px, 5, axis=1), 1, 2).copy() for k in ("px", "high", "low")}
    m["volume"] = rng.uniform(1, 9, m["px"].shape).astype(np.float32)
    m |= {k: rng.uniform(49, 51, (DAYS, N, 114)).astype(np.float32) for k in MP.EXTENDED}
    mn = MP.Minutes(2016, dates, ids, {"SPY": N - 1}, early, m)

    def u(a, z):
        return rng.uniform(a, z, (DAYS, N))

    pre = {k: u(0.01, 0.02) for k in RD.PRE if k not in ("ref", "member", "rank", "ssr_prev")}
    pre |= {"pc": u(49, 51), "member": np.ones((DAYS, N), bool), "beta": u(0.5, 1.5),
            "rank": np.tile(np.arange(N), (DAYS, 1)), "ssr_prev": np.zeros((DAYS, N), bool)}  # fmt: skip
    pre["member"][:, -1] = False
    pre["dps"] = u(0, 0.1)
    pre["ref"] = pre["pc"] + pre["dps"]
    at = {"open": u(49, 51), "open_ok": np.ones((DAYS, N), bool), "open_vol": u(1, 9),
          "r_on": u(-0.02, 0.02), "open_t": np.where(u(0, 1) < 0.3, 45, 1)}  # fmt: skip
    after = {"close": u(49, 51), "close_vol": u(1, 9), "ret": u(-0.02, 0.02)}
    cell = rng.choice(DAYS * N, 200, replace=False)
    news = {"story": np.sort(cell * RD.T_MUL + RD.T_OFF + rng.integers(-900, 390, 200))}
    norm = [
        np.abs(rng.normal(1e-6, 1e-7, (DAYS, k, N))).astype(np.float32) for k in (78, 78, 13, 13)
    ]
    return RD.Data(2016, dates, np.array(ids, dtype=object), {"SPY": N - 1}, early, pre, at, after,
                   np.full((DAYS, N), -1), b, mn, *norm, news)  # fmt: skip


def _rule(peek):
    """Trades at every half hour of names whose value is in the top fifth; ``peek`` picks it."""

    def fn(D):
        out = []
        for t in range(0, 390, 30):
            x = peek(D, t)
            d, j = np.nonzero(x > np.nanquantile(x, 0.8, axis=1, keepdims=True))
            out.append(D.frame(d, j, t, np.ones(d.size)))
        return pl.concat(out)

    return fn


CLEAN = {
    "price": lambda D, t: D.price(t) if t else D.pre["pc"],
    "minute": lambda D, t: np.asarray(D.m.px[:, :, t - 1]) if t else D.pre["pc"],
    "open": lambda D, t: np.nan_to_num(D.opening("r_on", t)) if t else D.pre["beta"],
    "extended": lambda D, t: np.asarray(D.m.ext_close[:, :, 65]),
    "yesterday": lambda D, t: np.vstack([D.pre["pc"][:1], D.after["close"][:-1]]),
    "news": lambda D, t: (
        D.pre["pc"] + D.news_count(*np.indices((D.D, D.N)), None, t).reshape(D.D, D.N)
    ),
    "norm": lambda D, t: D.dv20[:, t // 5],
}
LEAKS = {
    "price": lambda D, t: D.px[:, t // 5],
    "minute": lambda D, t: np.asarray(D.m.px[:, :, t]),
    "open": lambda D, t: D.at_open["r_on"],
    "late open": lambda D, t: D.at_open["r_on"] if t else D.pre["beta"],
    "rank tomorrow": lambda D, t: np.vstack([D.pre["rank"][1:], D.pre["rank"][:1]]),
    "extended": lambda D, t: np.asarray(D.m.ext_close[:, :, 66]),
    "close": lambda D, t: D.after["close"],
    "tomorrow": lambda D, t: np.vstack([D.pre["sigma"][1:], D.pre["sigma"][:1]]),
    "news": lambda D, t: (
        D.pre["pc"] + 9 * D.news_count(*np.indices((D.D, D.N)), None, t + 1).reshape(D.D, D.N)
    ),
}


@pytest.mark.parametrize("name", CLEAN)
def test_a_clean_rule_passes(name):
    D = _data()
    assert RD.check_lookahead(_rule(CLEAN[name]), start=0, n=DAYS, whole=D) > 0


@pytest.mark.parametrize("name", LEAKS)
def test_a_rule_that_looks_ahead_fails(name):
    D = _data()
    with pytest.raises(AssertionError, match="changed when only later data did"):
        RD.check_lookahead(_rule(LEAKS[name]), start=0, n=DAYS, whole=D, cuts=9)


def test_a_rule_without_trades_is_not_called_checked():
    with pytest.raises(AssertionError, match="nothing was checked"):
        RD.check_lookahead(lambda D: D.frame([], [], 0, []), start=0, n=DAYS, whole=_data())


def test_a_rule_that_reads_minutes_must_say_so():
    with pytest.raises(AttributeError):
        RD.check_lookahead(_rule(CLEAN["minute"]), start=0, n=DAYS, whole=_data(), minutes=False)


def test_returns_volatility_and_news_counts():
    D = _data()
    r = D.ret(30, 60)
    assert r[3, 4] == pytest.approx(D.b.close[3, 11, 4] / D.b.close[3, 5, 4] - 1, abs=1e-6)
    r = D.ret(None, 60)
    div = D.pre["dps"][3, 4]
    want = (D.b.close[3, 11, 4] + div) / (D.pre["pc"][3, 4] + div) - 1
    assert r[3, 4] == pytest.approx(want, abs=1e-6)
    v = D.vol(45, 90)  # 3 buckets of the second half hour, 6 of the third
    assert v[3, 4] == pytest.approx(np.sqrt(3 * D.rv[3, 1, 4] + 6 * D.rv[3, 2, 4]))
    D.news_keys = {"story": np.sort(np.array([(3 * N + 4) * RD.T_MUL + RD.T_OFF + t
                                              for t in (-600, 10, 20)]))}  # fmt: skip
    q = [D.news_count([3], [4], a, b)[0] for a, b in ((None, 9), (None, 10), (10, 20), (20, 390))]
    assert q == [1, 2, 1, 0]
    assert D.news_count([3], [5], None, 390)[0] == 0 == D.news_count([2], [4], None, 390)[0]


def test_an_opening_price_is_missing_until_its_auction_prints():
    D = _data()
    late = D.at_open["open_t"] == 45
    assert late.any() and np.isnan(D.ret(0, 40)[late]).all() and np.isfinite(D.ret(0, 45)).all()
    assert not D.opening("open_ok", 40)[late].any()


def test_a_rule_may_not_read_the_engine_tables():
    with pytest.raises(AssertionError, match="only use Data"):
        RD.check_lookahead(lambda D: r3.days(2016), start=0, n=DAYS, whole=_data())
    assert r3.days is RD._days


def test_roll_uses_earlier_rows_only():
    x = np.array([1.0, 2, np.nan, 4, 5])[:, None]
    out = RD._roll(x, 2, 1)[:, 0]
    assert np.isnan(out[0]) and out[1:].tolist() == [1.0, 1.5, 2.0, 4.0]


def test_news_is_dated_by_when_it_is_public(monkeypatch):
    cal = pl.DataFrame({"date": [date(2016, 3, 10), date(2016, 3, 11), date(2016, 3, 14)]})
    monkeypatch.setattr(r3, "calendar", lambda: cal)
    ts = [
        datetime(2016, 3, 10, 14, 30, 5, tzinfo=UTC),  # 09:30:05 in winter time
        datetime(2016, 3, 10, 20, 58, 0, tzinfo=UTC),  # 15:58, public 15:59
        datetime(2016, 3, 10, 21, 0, 0, tzinfo=UTC),  # 16:00: the next session's
        datetime(2016, 3, 14, 13, 0, 0, tzinfo=UTC),  # 09:00 in summer time
    ]
    e = RD._on_session(pl.DataFrame({"ts": ts}, schema={"ts": pl.Datetime("us", "UTC")}))
    e = e.sort("ts")
    assert e["session"].to_list() == [date(2016, 3, 10)] * 2 + [
        date(2016, 3, 11),
        date(2016, 3, 14),
    ]
    assert e["t"].to_list() == [2, 389, -1049, -29]


def test_demean_and_extremes():
    x = np.array([[1.0, 2, 3, 4, 5, 9, np.nan]])
    g = np.array([[0, 0, 0, 0, 0, 1, 0]])
    out = demean(x, g)
    assert out[0, :5].tolist() == [-2, -1, 0, 1, 2] and np.isnan(out[0, 5:]).all()
    y = np.arange(20.0)[None, ::-1].copy()
    y = np.concatenate([y, [[np.nan]]], axis=1)
    e = extremes(y, 0.1)
    assert (
        e[0, :2].tolist() == [1, 1] and e[0, 18:].tolist() == [-1, -1, 0] and not e[0, 2:18].any()
    )


def test_sector_map():
    f = r3_ref.sector_etf
    assert [f(c) for c in ("2834", "2821", "1311", "3674", "6021", "4911", None, "")] == [
        "XLV", "XLB", "XLE", "XLK", "XLF", "XLU", None, None]  # fmt: skip


def test_trailing_daily_statistics_end_with_the_day_before(monkeypatch):
    D = _data()
    s = np.arange(DAYS)
    x = pl.DataFrame({
        "security_id": ["S4"] * DAYS, "s": s, "j": [4] * DAYS, "date": D.dates,
        "ret": s.astype(float),
    })  # fmt: skip
    monkeypatch.setattr(RD, "_days", lambda y: x if y == 2016 else x.head(0))
    monkeypatch.setattr(r3, "_first_s", lambda y: 0)
    monkeypatch.setattr(MP, "load_year", lambda y, f: D.m)
    RD._trailing.cache_clear()
    got = D.trailing("ret", 3, "mean", 2)[:, 4]
    RD._trailing.cache_clear()
    assert np.isnan(got[:2]).all() and got[2] == 0.5 and got[10] == 8.0


def _with_flow(seed=0):
    D = _data(seed)
    rng = np.random.default_rng(seed + 1)
    D.flow = {k: rng.uniform(1, 9, (DAYS, 78, N)).astype(np.float32)
              for k in ("buy", "sell", "rbuy", "rsell")}  # fmt: skip
    return D


def test_signed_flow_is_measured_against_the_sessions_before(monkeypatch):
    D = _with_flow()
    monkeypatch.setattr(RD, "_flow_tail", lambda y, f, a, z, k: np.full((k, N), np.nan))
    r, z = D.ofi_z(0, 30, w=20)
    b, s = (D.flow[k][:, :6].sum(axis=1) for k in ("buy", "sell"))
    want = (b - s) / (b + s)
    np.testing.assert_allclose(r, want, rtol=1e-5)
    assert np.isnan(z[:10]).all()  # under half the window
    past = want[5:25, 3]
    np.testing.assert_allclose(z[25, 3], (want[25, 3] - past.mean()) / past.std(), rtol=1e-4)


@pytest.mark.parametrize("late", [False, True])
def test_the_look_ahead_test_covers_signed_flow(monkeypatch, late):
    monkeypatch.setattr(RD, "_flow_tail", lambda y, f, a, z, k: np.zeros((k, N)))

    def rule(D):
        x = D.ofi(60, 95 if late else 90)[0]
        d, j = np.nonzero(x > np.nanquantile(x, 0.8, axis=1, keepdims=True))
        return D.frame(d, j, 90, np.ones(d.size))

    kw = {"whole": _with_flow(), "start": 2, "n": 20}
    if late:
        with pytest.raises(AssertionError, match="changed when only later data"):
            RD.check_lookahead(rule, **kw)
    else:
        assert RD.check_lookahead(rule, **kw) > 0


@pytest.mark.parametrize("late", [False, True])
def test_an_exit_time_may_depend_on_the_day_but_not_on_what_follows_it(late):
    def rule(D):
        d, j = np.nonzero(D.top(10))
        up = [D.price(t)[d, j] > D.price(60)[d, j] for t in (90, 120, 150)]
        x = np.select(up, [85 if late else 90, 120, 150], 390)
        a = D.frame(d, j, 60, np.ones(d.size), exit_t=x)
        b = D.frame(d, j, 85, np.ones(d.size), exit_t=np.full(d.size, 390))  # a moment to test
        return pl.concat([a, b])

    kw = {"whole": _data(), "start": 2, "n": 20}
    if late:
        with pytest.raises(AssertionError, match="changed when only later data"):
            RD.check_lookahead(rule, **kw)
    else:
        assert RD.check_lookahead(rule, **kw) > 0


def _events(D, rows):
    cols = ["d", "j", "t", "kind", "side", "flag", "tag"]
    x = pl.DataFrame(rows, schema=cols, orient="row")
    D.ev = x.with_columns(value=pl.lit(1.0), ref=pl.lit("")).sort("d", "t")
    return D


def test_event_helpers():
    D = _events(_data(), [
        (3, 1, 100, "story", 0, True, "other"), (3, 1, 40, "story", 0, True, "other"),
        (3, 2, -5, "release", 1, False, ""), (3, 4, -700, "release", 1, False, ""),
        (3, 5, 10, "list", 0, False, ""),
    ])  # fmt: skip
    e = E.session(E.once(D.events("story")), 5)
    assert e.select("t", "t0", "t1").rows() == [(40, 35, 45)]
    assert E.releases(D, "pre")["j"].to_list() == [2]
    assert E.releases(D, "post")["j"].to_list() == [4]
    d, j = np.full(4, 3), np.array([1, 1, 2, 5])
    assert E.own_news(D, d, j, np.array([39, 40, 0, 300])).tolist() == [False, True, True, False]
    m = E.mask(D, D.events("release"))
    assert E.lately(m, 2)[:, 2].nonzero()[0].tolist() == [4, 5]


def test_moves_around_an_event():
    D = _data()
    e, z, v = E.move(D, [3, 3], [1, 2], np.array([35, -1]), 45, "SPY")
    spy, b = N - 1, D.pre["beta"]
    r = D.price(45) / D.price(35) - 1
    np.testing.assert_allclose(e[0], r[3, 1] - b[3, 1] * r[3, spy])
    r = (D.price(45) + D.pre["dps"]) / D.pre["ref"] - 1
    np.testing.assert_allclose(e[1], r[3, 2] - b[3, 2] * r[3, spy])
    np.testing.assert_allclose(z[1], e[1] / D.vol(None, 45, resid=True)[3, 2])
    assert np.isfinite(v).all()


def test_the_premarket_price_ends_at_0925():
    D = _data()
    x = D.m.data["ext_close"]
    x[2, 1, 60:65], x[2, 1, 59], x[2, 1, 65] = np.nan, 42.0, 77.0
    assert E.premarket(D)[2, 1] == 42.0


def test_extended_hours_buckets():
    assert MP.ext_bucket("04:00") == 0
    assert MP.ext_bucket("09:25") == 65
    assert MP.ext_bucket("16:00") == MP.NPRE


def test_orders_out_of_reach_are_left_out_but_never_in_the_test():
    D = _data()
    lo = float(D.b.low[2, 6:12, 3].min())
    args = ([2, 2], [3, 3], 30, 59, np.ones(2), np.array([lo * 1.01, lo * 0.99]))
    assert D.touched(*args).tolist() == [True, False]
    D.testing = True
    assert D.touched(*args).tolist() == [True, True]


def test_retail_marks_lost_in_the_tick_pilot_are_flagged():
    from veyra.research.intraday import r3_retail

    n = 900
    days = pl.date_range(date(2015, 1, 1), date(2019, 1, 1), eager=True)[:n]
    lost = np.where(np.arange(n) < 400, 100.0, 45.0)
    lost[400:] = 25.0  # the share falls from 10% to 2.5% for good
    x = pl.concat([
        pl.DataFrame({"security_id": k, "session_date": days, "retail": r, "n_trades": [1000.0] * n})
        for k, r in (("KEPT", np.full(n, 100.0)), ("LOST", lost), ("FEW", np.full(n, 10.0)))
    ])  # fmt: skip
    ok = {k[0]: g["ok"].to_numpy() for k, g in
          r3_retail.flags(x).group_by("security_id", maintain_order=True)}  # fmt: skip
    assert ok["KEPT"][60:].all() and not ok["FEW"].any()
    assert ok["LOST"][60:401].all()  # known only from the session after
    assert not ok["LOST"][420:].any()  # also once the 250-session average has forgotten
