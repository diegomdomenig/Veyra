"""The Intraday tab (``veyra.dashboard.intraday``) and the server's answers, on small synthetic files."""

from __future__ import annotations

import json
import math
import threading
import urllib.error
import urllib.request
from datetime import date, timedelta
from http.server import ThreadingHTTPServer

import numpy as np
import polars as pl
import pytest

from veyra.dashboard import intraday, server

SINCE = date(2024, 12, 24)
FIRST, LAST = date(2021, 6, 1), date(2025, 1, 31)
NAMES = ("L-04", "ZZ 3d")


@pytest.fixture
def reg(tmp_path):
    a = [{"name": k, "title": f"title {k}", "kind": "K", "side": "Long", "data": [], "created": "2024-12-20", "added": "2024-12-23"} for k in NAMES]
    a[1]["tracked_since"] = "2025-01-15"  # joined later
    d = {"tracked_since": str(SINCE), "alphas": a, "strategies": [
        {"key": "both", "title": "Both", "about": "", "alphas": list(NAMES), "created": "2024-12-23", "tracked_since": str(SINCE)}]}  # fmt: skip
    (tmp_path / "tracked.json").write_text(json.dumps(d), encoding="utf-8")
    return intraday.register(tmp_path / "tracked.json")


@pytest.fixture
def root(tmp_path):
    """Two alphas, one trade each on every third session, long and short in turn; the book holds the same."""
    rng = np.random.default_rng(0)
    dates = [d for i in range((LAST - FIRST).days + 1) if (d := FIRST + timedelta(days=i)).weekday() < 5]
    n, rows, days = len(dates), [], []
    for j, k in enumerate(NAMES):
        g, side = rng.normal(2e-3, 1e-2, n), np.where(np.arange(n) % 2, 1, -1)
        on = np.arange(n) % 3 == j
        usd, cost = np.where(on, 20_000.0, 0.0), 4e-4
        days.append(pl.DataFrame({"date": dates, "trade": k, "gross": g * usd, "gross_long": g * usd * (side > 0), "gross_short": g * usd * (side < 0),
                                  "cost": cost * usd, "cost_long": cost * usd * (side > 0), "usd": usd, "n": on.astype(int), "n_long": (on & (side > 0)).astype(int),
                                  "net": (g - cost) * usd}))  # fmt: skip
        rows.append(pl.DataFrame({"trade": k, "session": dates, "x_session": dates, "security_id": "ABC@2004-01-02", "side": side, "t": -5, "x_t": 390,
                                  "hedge": "XLK", "usd": usd, "gross": g, "cost": cost, "w": 0.8}).filter(pl.Series(on)))  # fmt: skip
    d = pl.concat(days)
    d.write_parquet(tmp_path / "alone_daily.parquet")
    pl.concat(rows).write_parquet(tmp_path / "alone_trades.parquet")
    b = d.group_by("date", maintain_order=True).agg(pl.col("gross", "net", "cost").sum() / intraday.CAPITAL).sort("date")
    x = {c: np.full(n, 0.5) for c in intraday.MEANS} | {c: b[c] for c in b.columns} | {c: np.full(n, 40) for c in intraday.COUNTS}
    x |= {"auction": np.full(n, 0.3), "spy": rng.normal(0, 0.01, n), "pnl_long": b["gross"], "pnl_short": np.zeros(n)}
    pl.DataFrame(x).write_parquet(tmp_path / "daily_tilt.parquet")
    d.select("date", "trade", gross=pl.col("gross") / intraday.CAPITAL, net=pl.col("net") / intraday.CAPITAL).write_parquet(tmp_path / "alphas_tilt.parquet")
    t = [{"trade": k, "days": 0, "weights": [1.0, 1.5], "ho": {"size": 1.0, "ret": 0.01, "sharpe": 1.0, "a_year": 5}} for k in NAMES]
    (tmp_path / "table_tilt.json").write_text(json.dumps(t), encoding="utf-8")
    return tmp_path


@pytest.fixture
def tracked(tmp_path):
    """The evening job's folder: nothing in it yet."""
    return tmp_path / "tracked"


def evenings(root, tracked, days, trades=(), **status):
    """What ``veyra_live.track`` leaves: ``days`` (date, trade, net) and ``trades`` (columns that differ from the first one of the backtest)."""
    d, z = pl.read_parquet(root / "alone_daily.parquet"), pl.read_parquet(root / "alone_trades.parquet")
    tracked.mkdir(exist_ok=True)
    one = {k: 0 for k in d.columns}
    pl.DataFrame([one | {"date": a, "trade": t, "gross": x, "net": x} for a, t, x in days], schema=d.schema, strict=False).write_parquet(tracked / "daily.parquet")
    first = z.row(0, named=True) | {"open": False, "sigma": 0.02}  # the job writes more columns than the page reads
    pl.DataFrame([first | t for t in trades], schema=dict(z.schema) | {"open": pl.Boolean, "sigma": pl.Float64}).write_parquet(tracked / "trades.parquet")
    (tracked / "status.json").write_text(json.dumps({"missing": [], "sessions": {}} | status), encoding="utf-8")


def test_the_register_and_the_periods(reg):
    assert [a["tracked_since"] for a in reg["alphas"]] == [str(SINCE), "2025-01-15"]
    p = intraday.periods(SINCE, LAST)
    # the backtest's three periods and the tracked one follow each other without a gap
    order = [p[k] for k in ("is", "cf", "ho", "tracked")]
    assert all(b[0] - a[1] == timedelta(days=1) for a, b in zip(order, order[1:], strict=False))
    assert p["before"] == (p["is"][0], p["ho"][1])


def test_the_real_register_is_whole():
    r = intraday.register()
    names = [a["name"] for a in r["alphas"]]
    from veyra.research.intraday.alone import NAMES as TRADED

    assert len(set(names)) == len(names) and set(TRADED) <= set(names)
    for a in r["alphas"]:
        assert {"title", "kind", "idea", "signal", "stocks", "side", "entry", "exit", "hedge", "data", "limits", "created", "added"} <= set(a)
        assert date.fromisoformat(a["created"]) <= date.fromisoformat(a["added"]) <= date.fromisoformat(a["tracked_since"])
    for s in r["strategies"]:
        assert set(s["alphas"]) <= set(names) and date.fromisoformat(s["tracked_since"])


def test_statistics_of_an_alpha(root, reg, tracked):
    a = intraday.Alphas(root, reg, tracked)
    s = a.stats["L-04"]
    d = a.daily.filter((pl.col("trade") == "L-04") & (pl.col("date") >= SINCE))
    z = a.trades.filter((pl.col("trade") == "L-04") & (pl.col("session") >= SINCE))
    t = s["tracked"]
    assert t["days"] == d.height and t["n"] == z.height > 3
    assert t["net_usd"] == pytest.approx(d["net"].sum(), abs=1e-3) and t["gross"] == pytest.approx(z["gross"].mean() * 1e4, abs=1e-3)
    assert t["net"] == pytest.approx(t["gross"] - 4, abs=1e-3) and t["hit"] == pytest.approx((z["gross"] > 0).mean(), abs=1e-4)
    n = d["net"].to_numpy()
    assert t["sr_net"] == pytest.approx(n.mean() / n.std(ddof=1) * math.sqrt(252), abs=1e-3)
    # the parts add up to the whole
    for k in ("n", "days", "net_usd"):
        assert sum(s[p][k] for p in ("is", "cf", "ho", "tracked")) == pytest.approx(s["all"][k], abs=0.01)
    assert s["all"]["long_usd"] + s["all"]["short_usd"] == pytest.approx(s["all"]["net_usd"], abs=0.01)
    # the one that joined later has its own start
    assert a.stats["ZZ 3d"]["tracked"]["days"] < t["days"]


def test_t_statistic_equals_the_reports(root):
    from veyra.research.intraday import r5_run

    z = pl.read_parquet(root / "alone_trades.parquet").filter(pl.col("trade") == "L-04")
    cal = pl.read_parquet(root / "alone_daily.parquet")["date"].unique().sort().to_numpy().astype("datetime64[D]")
    want = r5_run.tstat(z.with_columns(weight=pl.col("w"), frac=1.0), cal, 6)
    got = intraday.tstat(z["session"].to_numpy().astype("datetime64[D]"), z["w"].to_numpy(), z["gross"].to_numpy(), cal, 6)
    assert round(got, 1) == want


def test_an_alphas_page(root, reg, tracked):
    a = intraday.Alphas(root, reg, tracked)
    p = a.page("L-04")
    json.dumps(p, allow_nan=False)
    assert len(p["daily"]["date"]) == len(p["daily"]["net"]) == p["stats"]["all"]["days"]
    for k in ("all", "tracked", "is"):
        assert sum(p["hist"]["counts"][k]) == p["stats"][k]["n"]
    assert p["recent"][0]["session"] >= p["recent"][-1]["session"] and p["recent"][0]["symbol"] == "ABC"
    assert p["best"][0]["net_usd"] >= p["best"][1]["net_usd"] > p["worst"][0]["net_usd"]
    assert [c["name"] for c in p["corr"]] == ["ZZ 3d"] and p["strategies"] == [{"key": "both", "title": "Both"}] and p["book"]["weight"] == 1.5


NEXT = [LAST + timedelta(days=i) for i in (3, 4, 5)]  # Monday to Wednesday after the backtest's end


def test_the_evenings_go_on_where_the_backtest_ends(root, reg, tracked):
    old = intraday.Alphas(root, reg, tracked)
    assert old.last == LAST and old.seam["L-04"] == {"backtest_to": str(LAST), "missing": [], "incomplete": []}
    # the overlap is the backtest's; the last evening could not be calculated for one alpha
    days = [(LAST, "L-04", 999.0), (LAST, "ZZ 3d", 999.0), (NEXT[0], "L-04", 100.0), (NEXT[0], "ZZ 3d", -10.0), (NEXT[2], "L-04", 50.0)]
    evenings(root, tracked, days, [{"trade": "L-04", "session": NEXT[0], "x_session": NEXT[0]}], missing=[str(NEXT[1])],
             sessions={str(NEXT[2]): {"incomplete": {"ZZ 3d": "no news"}}, str(LAST): {"incomplete": {"L-04": "before the seam"}}})  # fmt: skip
    a = intraday.Alphas(root, reg, tracked)
    for k, more, n in (("L-04", 150.0, 1), ("ZZ 3d", -10.0, 0)):
        for p in ("all", "tracked"):
            assert a.stats[k][p]["net_usd"] == pytest.approx(old.stats[k][p]["net_usd"] + more, abs=1e-3)
            assert a.stats[k][p]["n"] == old.stats[k][p]["n"] + n
        assert a.stats[k]["before"] == old.stats[k]["before"]
    gap = {"from": str(NEXT[1]), "to": str(NEXT[1]), "n": 1}
    assert a.seam["L-04"] == {"backtest_to": str(LAST), "missing": [gap], "incomplete": []} and a.seam["ZZ 3d"]["missing"] == [gap]
    assert a.seam["ZZ 3d"]["incomplete"] == [{"date": str(NEXT[2]), "why": "no news"}]
    # a session without a result is a gap, not a zero
    p, q = a.page("L-04"), a.page("ZZ 3d")
    assert p["daily"]["date"][-2:] == [str(NEXT[0]), str(NEXT[2])] and p["last"] == str(NEXT[2]) and p["last_trade"] == str(NEXT[0])
    assert q["last"] == str(NEXT[0]) == a.row(reg["alphas"][1])["last"] and all(c["v"] is not None for c in p["corr"])
    json.dumps([p, q], allow_nan=False)


def test_a_trade_the_backtest_could_not_finish_moves_the_seam(root, reg, tracked):
    d = pl.read_parquet(root / "alone_daily.parquet").filter(pl.col("trade") == "ZZ 3d").sort("date")
    before, entry = d["date"][-3], d["date"][-2]
    days = [(x, "ZZ 3d", v) for x, v in ((entry, 7.0), (LAST, 8.0), (NEXT[0], 9.0))]
    late = {"trade": "ZZ 3d", "session": entry, "security_id": "LATE@2010-01-01", "x_session": NEXT[0]}
    evenings(root, tracked, days, [late])
    a = intraday.Alphas(root, reg, tracked)
    assert a.seam["ZZ 3d"]["backtest_to"] == str(before) and a.seam["L-04"]["backtest_to"] == str(LAST)
    assert a.page("ZZ 3d")["daily"]["net"][-3:] == [7.0, 8.0, 9.0]
    assert a.stats["ZZ 3d"]["all"]["net_usd"] == pytest.approx(d["net"][:-2].sum() + 24, abs=1e-3)
    assert a.page("ZZ 3d")["recent"][0]["symbol"] == "LATE"
    # one that the backtest has too moves nothing
    p = root / "alone_trades.parquet"
    z = pl.read_parquet(p)
    twin = z.row(0, named=True) | late
    pl.concat([z, pl.DataFrame([twin], schema=z.schema)]).write_parquet(p)
    assert intraday.Alphas(root, reg, tracked).seam["ZZ 3d"]["backtest_to"] == str(LAST)


def test_an_open_trade_is_in_the_profit_and_in_no_edge(root, reg, tracked):
    old = intraday.Alphas(root, reg, tracked).stats["L-04"]["tracked"]
    evenings(root, tracked, [(NEXT[0], "L-04", 25.0)], [{"trade": "L-04", "session": NEXT[0], "x_session": None, "open": True, "gross": 0.5}])
    a = intraday.Alphas(root, reg, tracked)
    t = a.stats["L-04"]["tracked"]
    assert (t["open"], t["n"], t["gross"]) == (1, old["n"], old["gross"]) and t["net_usd"] == pytest.approx(old["net_usd"] + 25)
    r = a.page("L-04")["recent"][0]
    assert r["open"] and r["exit"] is None and a.page("L-04")["last_trade"] == str(NEXT[0])


def test_data_that_come_late_end_the_backtest_early(root, reg, tracked):
    until = LAST - timedelta(days=9)
    reg["alphas"][0]["data_until"] = str(until)
    p = root / "alone_trades.parquet"
    pl.read_parquet(p).filter((pl.col("trade") != "L-04") | (pl.col("session") <= until)).write_parquet(p)
    a = intraday.Alphas(root, reg, tracked)
    assert a.seam["L-04"]["backtest_to"] == a.page("L-04")["last"] <= str(until) and a.last == LAST
    evenings(root, tracked, [(LAST, "L-04", 5.0)])
    b = intraday.Alphas(root, reg, tracked)
    assert b.page("L-04")["daily"]["net"][-1] == 5.0
    (gap,) = b.seam["L-04"]["missing"]  # the evenings began later: a gap that is told
    assert gap["from"] > a.seam["L-04"]["backtest_to"] and gap["to"] < str(LAST) and gap["n"] > 1


def test_a_trade_held_over_the_end_of_late_data_counts_once(root, reg, tracked):
    p, q = root / "alone_trades.parquet", root / "alone_daily.parquet"
    d, z = pl.read_parquet(q), pl.read_parquet(p)
    x = d.filter(pl.col("trade") == "ZZ 3d")["date"].sort()[-8:].to_list()
    reg["alphas"][1]["data_until"] = str(x[3])
    one = z.filter(pl.col("trade") == "ZZ 3d").row(0, named=True)
    over = one | {"session": x[3], "x_session": x[5], "security_id": "OVER@2010-01-01"}  # the backtest has its days to the exit
    part = one | {"session": x[4], "x_session": x[4], "security_id": "PART@2010-01-01"}  # and a bit of the day after its data ended
    mine = pl.col("trade") == "ZZ 3d"
    z = pl.concat([z.filter(~mine | (pl.col("x_session") <= x[3])), pl.DataFrame([over, part], schema=z.schema)])
    z.write_parquet(p)
    late = mine & (pl.col("date") > x[3])
    d.with_columns(pl.when(late & (pl.col("date") <= x[5])).then(40.0).when(late).then(0.0).otherwise("net").alias("net")).write_parquet(q)
    base = d.filter(mine, pl.col("date") <= x[3])["net"].sum()
    # without evenings: to the exit of the last trade
    a = intraday.Alphas(root, reg, tracked)
    assert a.seam["ZZ 3d"]["backtest_to"] == str(x[5]) and a.stats["ZZ 3d"]["all"]["net_usd"] == pytest.approx(base + 80, abs=1e-3)
    # the evenings began early enough to know the trade: their days from the day after the data's end
    days = [(k, "ZZ 3d", 50.0) for k in x]
    evenings(root, tracked, days, [over, part, part | {"security_id": "MORE@2010-01-01"}])
    a = intraday.Alphas(root, reg, tracked)
    assert a.seam["ZZ 3d"] == {"backtest_to": str(x[3]), "missing": [], "incomplete": []}
    assert a.stats["ZZ 3d"]["all"]["net_usd"] == pytest.approx(base + 200, abs=1e-3)
    assert {"PART", "MORE", "OVER"} <= {r["symbol"] for r in a.page("ZZ 3d")["recent"]}
    # they do not know it: the seam moves before its entry, where both hold the same
    evenings(root, tracked, days, [part])
    a = intraday.Alphas(root, reg, tracked)
    assert a.seam["ZZ 3d"]["backtest_to"] < str(x[3]) and "OVER" not in {r["symbol"] for r in a.page("ZZ 3d")["recent"]}


def test_half_an_evening_leaves_the_backtest_alone(root, reg, tracked):
    old = intraday.Alphas(root, reg, tracked)
    evenings(root, tracked, [(NEXT[0], "L-04", 25.0)])
    (tracked / "status.json").write_text("{", encoding="utf-8")
    assert intraday.Alphas(root, reg, tracked).stats == old.stats


def test_a_file_that_changes_while_it_is_read_is_read_again(root, tracked, monkeypatch):
    monkeypatch.setattr(intraday, "ROOT", root)
    monkeypatch.setattr(intraday, "TRACKED", tracked)
    intraday._cache.clear()

    def slow():
        tracked.mkdir(exist_ok=True)
        (tracked / "status.json").write_text("{}", encoding="utf-8")
        return "old"

    assert intraday._kept("x", slow) == "old" and intraday._kept("x", lambda: "new") == "new" and intraday._kept("x", slow) == "new"
    intraday._cache.clear()


@pytest.mark.parametrize("n", [1, 2, 19, 20])
def test_few_sessions_have_sums_and_no_ratios(root, reg, tracked, n):
    days = pl.read_parquet(root / "daily_tilt.parquet")["date"].sort()
    since = days[-n]
    for x in (*reg["alphas"], *reg["strategies"], reg):
        x["tracked_since"] = str(since)
    a = intraday.Alphas(root, reg, tracked).stats["L-04"]["tracked"]
    (b,) = intraday.strategy("both", root, reg)["sizings"]
    s = b["stats"]["tracked"]
    assert a["days"] == s["days"] == n and a["net_usd"] is not None and s["sum_net"] is not None and s["trades"] == 40
    assert ("sr_net" in a, "net_year" in a, "a_year" in a, "sr_net" in s, "ret_net" in s, "plus5" in s) == (n >= 20,) * 6
    if n < 20:
        assert a.get("t") is None and a.get("factor") is None


def test_2024_26_ends_before_the_tracking(root, reg, tracked):
    a = pl.read_parquet(root / "alphas_tilt.parquet")
    q = a.filter((pl.col("trade") == "L-04") & (pl.col("date") >= date(2024, 1, 1)) & (pl.col("date") < SINCE))["net"]
    r = intraday.strategy_table(root, "tilt", SINCE)[0]["ho"]
    assert r["ret"] == pytest.approx(q.mean() * 252) and "size" not in r  # an older build does not say how many trades there were
    a.with_columns(n=pl.lit(2), usd=pl.lit(30_000.0)).write_parquet(root / "alphas_tilt.parquet")
    r = intraday.strategy_table(root, "tilt", SINCE)[0]["ho"]
    assert r["size"] == 15_000 and r["a_year"] == pytest.approx(504)
    # nothing is tracked yet: as the builder wrote it
    assert intraday.strategy_table(root, "tilt", date(2025, 6, 1))[0]["ho"]["ret"] == 0.01


def test_a_trade_carried_into_the_tracking(root, reg, tracked):
    p = root / "alone_trades.parquet"
    z = pl.read_parquet(p)
    last = z.filter((pl.col("trade") == "L-04") & (pl.col("session") < SINCE))["session"].max()
    z.with_columns(x_session=pl.when(pl.col("session") == last).then(SINCE).otherwise("x_session")).write_parquet(p)
    s = intraday.Alphas(root, reg, tracked).stats
    assert s["L-04"]["tracked"]["carried"] == 1 and s["ZZ 3d"]["tracked"]["carried"] == 0


def test_shared_trades(root, reg, tracked):
    reg["alphas"][0]["gives_way_to"] = "ZZ 3d"
    p = root / "alone_trades.parquet"
    z = pl.read_parquet(p)
    twin = z.filter(pl.col("trade") == "L-04").head(7).with_columns(trade=pl.lit("ZZ 3d"))
    pl.concat([z, twin]).write_parquet(p)
    w = intraday.Alphas(root, reg, tracked).page("L-04")["without"]
    assert w["to"] == "ZZ 3d" and w["shared"] == 7 and w["before_with"]["n"] - w["before_without"]["n"] == 7
    assert w["ho_with"] == w["ho_without"]


def test_an_alpha_in_no_strategy(root, reg, tracked):
    a = intraday.Alphas(root, reg, tracked)
    with_ = a.page("L-04")
    reg["strategies"][0]["alphas"].remove("L-04")
    table = json.loads((root / "table_tilt.json").read_text(encoding="utf-8"))
    (root / "table_tilt.json").write_text(json.dumps([r for r in table if r["trade"] != "L-04"]), encoding="utf-8")
    p = intraday.Alphas(root, reg, tracked).page("L-04")
    assert p["strategies"] == [] and p["book"] is None and p["stats"]["all"]["t"] is None  # it is not known how long a trade is held
    reg["alphas"][0]["days"] = 0
    assert intraday.Alphas(root, reg, tracked).page("L-04")["stats"] == with_["stats"]


def test_an_alpha_without_results_is_listed(root, reg, tracked):
    reg["alphas"].append(reg["alphas"][0] | {"name": "NEW"})
    a = intraday.Alphas(root, reg, tracked)
    assert a.row(reg["alphas"][-1])["missing"] and a.page("NEW")["missing"] and a.page("nope") is None and a.names == list(NAMES)


def test_the_builders_periods_follow_the_data(monkeypatch):
    from veyra.research.intraday import r3, strategy

    assert strategy.SPANS["ho"] == (2024, 2025, 2026)
    monkeypatch.setattr(r3, "calendar", lambda: pl.DataFrame({"date": [date(2012, 1, 3), date(2027, 3, 1)]}))
    s = strategy.spans()
    assert s["all"][-1] == 2027 and s["ho"] == (2024, 2025, 2026)


def test_the_strategys_page(root, reg, tracked):
    s = intraday.strategy("both", root, reg)
    json.dumps(s, allow_nan=False)
    (b,) = s["sizings"]  # the sizings without files are left out
    st = b["stats"]
    net = np.array(b["daily"]["net"])
    on = np.array([d >= str(SINCE) for d in b["daily"]["date"]])
    assert st["tracked"]["days"] == on.sum() and st["tracked"]["sum_net"] == pytest.approx(net[on].sum(), abs=1e-5)
    assert st["before"]["days"] + st["tracked"]["days"] == st["all"]["days"]
    assert sum(r["tracked"] for r in b["alphas"]) == pytest.approx(st["tracked"]["sum_net"], abs=1e-5)
    assert st["all"]["plus5"]["ret_net"] == pytest.approx(st["all"]["ret_net"] - 0.5 * 5e-4 * 252, abs=1e-5)
    assert [r["title"] for r in b["alphas"]] == ["title L-04", "title ZZ 3d"]
    assert intraday.strategy("nothing", root, reg) is None


def test_trades_must_add_up_to_the_strategy(root, reg, tracked):
    a = pl.read_parquet(root / "alphas_tilt.parquet")
    a.with_columns(pl.col("net") * 1.1).write_parquet(root / "alphas_tilt.parquet")
    with pytest.raises(ValueError, match="add up"):
        intraday.strategy("both", root, reg)


def test_nothing_tracked_yet(root, reg, tracked):
    for a in reg["alphas"]:
        a["tracked_since"] = "2025-06-01"
    a = intraday.Alphas(root, reg, tracked)
    row = a.row(reg["alphas"][0])
    assert row["stats"]["tracked"] == {"days": 0, "n": 0, "carried": 0, "open": 0} and row["spark"]["from"] == len(row["spark"]["v"])
    json.dumps(a.page("L-04"), allow_nan=False)


def test_spark_marks_the_first_tracked_point():
    d = [SINCE + timedelta(days=i) for i in range(-300, 3)]
    s = intraday.spark(d, np.ones(len(d)), SINCE)
    assert len(s["v"]) == intraday.SPARK and s["v"][-1] == 303 and s["v"][s["from"] - 1] <= 300 < s["v"][s["from"]]


@pytest.fixture
def site(root, reg, tracked, tmp_path, monkeypatch):
    monkeypatch.setattr(intraday, "ROOT", root)
    monkeypatch.setattr(intraday, "TRACKED", tracked)
    monkeypatch.setattr(intraday, "REGISTER", tmp_path / "tracked.json")
    monkeypatch.setattr(intraday, "_cache", {})
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    def get(path):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{httpd.server_port}{path}", timeout=30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    yield get
    httpd.shutdown()
    httpd.server_close()


def test_the_server_answers(site, root, tracked):
    code, body = site("/api/intraday")
    d = json.loads(body)
    assert code == 200 and [a["name"] for a in d["alphas"]] == list(NAMES) and [s["key"] for s in d["strategies"]] == ["both"]
    assert json.loads(site("/api/intraday/alpha?name=ZZ%203d")[1])["name"] == "ZZ 3d"
    assert json.loads(site("/api/intraday/strategy?key=both")[1])["key"] == "both"
    assert site("/api/intraday/alpha?name=nope")[0] == site("/api/intraday/strategy?key=nope")[0] == 404
    assert site("/")[0] == site("/intraday.js")[0] == 200 and site("/../server.py")[0] == 404
    # a changed file is read again
    p = root / "alone_daily.parquet"
    pl.read_parquet(p).with_columns(pl.col("net") * 2).write_parquet(p)
    again = json.loads(site("/api/intraday")[1])
    assert again["alphas"][0]["stats"]["all"]["net_usd"] == pytest.approx(2 * d["alphas"][0]["stats"]["all"]["net_usd"], rel=1e-6)
    evenings(root, tracked, [(NEXT[0], "L-04", 5.0)])
    assert json.loads(site("/api/intraday")[1])["last"] == str(NEXT[0])


def test_missing_files_give_a_message(site, root):
    (root / "alone_daily.parquet").unlink()
    code, body = site("/api/intraday")
    assert code == 500 and "intraday.alone" in json.loads(body)["error"]


def test_a_broken_strategy_leaves_the_alphas(site, root):
    p = root / "alphas_tilt.parquet"
    p.write_bytes(p.read_bytes()[:200])  # half a file
    code, body = site("/api/intraday")
    d = json.loads(body)
    assert code == 200 and len(d["alphas"]) == 2 and d["strategies"][0]["error"] and d["strategies"][0]["stats"] == {}
    s = d["alphas"][0]["stats"]["all"]
    assert s["sr_net"] is not None and s["t"] is None  # how long a trade is held stands in the strategy's table
    assert site("/api/intraday/strategy?key=both")[0] == 500


def test_half_a_file_gives_a_message(site, root):
    p = root / "alone_daily.parquet"
    whole = p.read_bytes()
    p.write_bytes(whole[: len(whole) // 2])
    code, body = site("/api/intraday")
    assert code == 500 and json.loads(body)["error"]
    p.write_bytes(whole)
    assert site("/api/intraday")[0] == 200  # and it recovers
