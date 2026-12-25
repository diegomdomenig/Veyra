"""EV daily-idea builders (src/veyra/research/alphas/dx/_ev_*.py): holding operators, the
15:30 placement rule and the point-in-time dating of the insider, filing and earnings event
tables, on synthetic data (plus one check against the insider table on disk)."""

from __future__ import annotations

from datetime import date, datetime

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research.panel import Panel


def _panel(T: int = 60, N: int = 3, start: str = "2015-01-01") -> Panel:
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


# --------------------------------------------------------------------------- operators


def test_decay_box_hold():
    from veyra.research.alphas.dx import _ev_common as E

    e = np.zeros((10, 2))
    e[2, 0] = 1.0
    e[3, 0] = 2.0
    d = E.decay(e, 4)
    want = np.zeros(10)
    for t in range(10):
        for a in range(4):
            if t - a >= 0:
                want[t] += e[t - a, 0] * (1 - a / 4)
    np.testing.assert_allclose(d[:, 0], want, atol=1e-12)
    assert (d[:2] == 0).all() and (d[:, 1] == 0).all()
    b = E.box(e, 3)
    np.testing.assert_allclose(b[:, 0], [0, 0, 1, 3, 3, 2, 0, 0, 0, 0])
    v = np.full((10, 1), np.nan)
    v[1, 0], v[5, 0] = 1.0, -2.0
    h = E.hold(v, 3)[:, 0]
    np.testing.assert_allclose(h, [0, 1, 1, 1, 0, -2, -2, -2, 0, 0])


def test_ny_session_cutoff():
    from veyra.research.alphas.dx import _ev_common as E

    p = _panel(start="2015-01-05")  # Monday
    ts = np.array(["2015-01-05T15:29", "2015-01-05T15:30", "2015-01-09T17:00",
                   "2015-01-10T10:00"], dtype="datetime64[m]")  # fmt: skip
    r = E.ny_session(p, ts)
    d = p.dates[r]
    assert list(d.astype(str)) == ["2015-01-05", "2015-01-06", "2015-01-12", "2015-01-12"]


def test_ny_session_early_close():
    from veyra.research.alphas.dx import _ev_common as E

    p = _panel(start="2019-11-25")  # Monday; Friday 2019-11-29 closes at 13:00
    ts = np.array(["2019-11-29T12:29", "2019-11-29T12:30", "2019-11-29T15:00",
                   "2019-11-27T15:00"], dtype="datetime64[m]")  # fmt: skip
    d = p.dates[E.ny_session(p, ts)]
    # the panel's business days include Thanksgiving; only the cutoff matters here
    assert list(d.astype(str)) == ["2019-11-29", "2019-12-02", "2019-12-02", "2019-11-27"]
    d = p.dates[E.ny_session(p, ts, cutoff_min=15 * 60 + 30)]  # a fixed cutoff is still allowed
    assert list(d.astype(str))[:3] == ["2019-11-29", "2019-11-29", "2019-11-29"]


# --------------------------------------------------------------------------- AN4


def _an4_setup(monkeypatch, T=30):
    """Two names, flat price 100 before row 10: a 2-for-1 split (col 0, price 50 after) and
    a 1-for-4 reverse split (col 1, price 400 after). A broker's target of 120 set at row 5
    on both; on col 1 a second broker sets 480 (post-split units) at row 15."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_news as N

    p = _panel(T=T, N=2)
    close = np.full((T, 2), 100.0)
    close[10:, 0], close[10:, 1] = 50.0, 400.0
    split = np.ones((T, 2))
    split[10, 0], split[10, 1] = 2.0, 0.25
    p.close, p.split = close.astype(np.float32), split.astype(np.float32)
    p.ret = np.zeros((T, 2))
    a = pl.DataFrame({"r": [5, 5, 15], "r_pub": [5, 5, 15], "c": [0, 1, 1],
                      "broker": ["A", "A", "B"], "pt_new": [120.0, 120.0, 480.0]})  # fmt: skip
    monkeypatch.setattr(N, "_analyst", lambda p: a)
    monkeypatch.setattr(E, "cached", lambda p, name, fn, *a, **k: np.asarray(fn(), np.float64))
    return p


def test_an4_target_units_follow_splits(monkeypatch):
    from veyra.research.alphas.dx import _ev_news as N

    p = _an4_setup(monkeypatch)
    tp = N.target_panels(p, p.split.astype(np.float64), 252)
    # in first-row units: 120 on col 0 throughout; on col 1 120 and 480 x 0.25 = 120
    np.testing.assert_allclose(tp[0][5:, 0], 120.0)
    np.testing.assert_allclose(tp[0][5:15, 1], 120.0)
    np.testing.assert_allclose(tp[0][15:, 1], 240.0)
    np.testing.assert_allclose(tp[1][15:, 1], 2.0)
    np.testing.assert_allclose(N.split_cum(p.split)[[9, 10], 0], [1.0, 2.0])


def test_an4_implied_return_unchanged_by_splits(monkeypatch):
    from veyra.research.alphas.dx import ev_analyst as A

    p = _an4_setup(monkeypatch)
    imp = A._an4(p, None, 252)
    assert np.isnan(imp[:5]).all()
    # flat price, target 120: +20% before and after the split and the reverse split
    np.testing.assert_allclose(imp[5:], 0.2, rtol=1e-6)


def test_analyst_rows_floor_at_article_known(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import _ev_news as N

    p = _panel(start="2015-01-05")
    path = tmp_path / "news.parquet"
    pl.DataFrame({"id": [1, 2], "known": [date(2015, 1, 5), date(2015, 1, 9)]}).write_parquet(path)
    monkeypatch.setattr(N, "NEWS_PATH", path)
    a = pl.DataFrame({"id": [1, 2, 3], "ny": [datetime(2015, 1, 5, 10)] * 3})
    r = N.analyst_rows(p, a)
    # article 2 was inserted late (known Friday); article 3 is not in the index
    assert list(p.dates[r].astype(str)) == ["2015-01-05", "2015-01-09", "2015-01-05"]


# --------------------------------------------------------------------------- insiders


@pytest.mark.skipif(not (config.DATA_DIR / "clean" / "sec" / "insider_trades.parquet").exists(),
                    reason="no insider table")  # fmt: skip
def test_insider_known_is_after_acceptance_on_disk():
    """Every Form 4 line's ``known`` session is on/after the acceptance date (New York) and
    after it when accepted at or after 15:30, so IN1/IN3/IN5 start only once it is public."""
    from veyra.research.alphas.dx import _ev_insider as I

    x = (
        pl.scan_parquet(I._path())
        .filter(
            pl.col("accepted").is_not_null()
            & (pl.col("form") == "4")
            & pl.col("known").dt.year().is_between(2012, 2013)
        )  # fmt: skip
        .with_columns(pl.col("accepted").dt.convert_time_zone("America/New_York").alias("et"))
        .select(
            (pl.col("known") < pl.col("et").dt.date()).sum().alias("early"),
            (
                (pl.col("known") == pl.col("et").dt.date())
                & (pl.col("et").dt.time() >= pl.time(15, 30))
            )
            .sum()
            .alias("late"),
            pl.len().alias("n"),
        )  # fmt: skip
        .collect()
    )
    assert x["n"][0] > 0
    assert x["early"][0] == 0 and x["late"][0] == 0


def _lines(rows: list[tuple]) -> pl.DataFrame:
    return pl.DataFrame(
        rows, orient="row",
        schema={"issuer_cik": pl.String, "owner_cik": pl.String, "code": pl.String,
                "trans_date": pl.Date, "known": pl.Date},
    )  # fmt: skip


def test_silence_events(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import _ev_insider as I

    rows = []
    # owner A sells every March 2012-2014, not in March 2015 -> silent (still active: grant)
    for y in (2012, 2013, 2014):
        rows.append(("1", "A", "S", date(y, 3, 10), date(y, 3, 12)))
    # owner B sells every March 2012-2015, but the 2015 sale is filed late (known 2015-04-30)
    for y in (2012, 2013, 2014):
        rows.append(("1", "B", "S", date(y, 3, 10), date(y, 3, 12)))
    rows.append(("1", "B", "S", date(2015, 3, 10), date(2015, 4, 30)))
    # owner C sells every March 2012-2015 on time -> not silent
    for y in (2012, 2013, 2014, 2015):
        rows.append(("1", "C", "S", date(y, 3, 10), date(y, 3, 12)))
    t = _lines(rows)
    act = pl.concat([t.select("issuer_cik", "owner_cik", "known"),
                     _lines([("1", "A", "A", date(2015, 2, 1), date(2015, 2, 2))])
                     .select("issuer_cik", "owner_cik", "known")])  # fmt: skip
    act = act.with_columns(pl.lit("4").alias("form"), pl.lit(False).alias("amendment"))
    path = tmp_path / "act.parquet"
    act.write_parquet(path)
    monkeypatch.setattr(I, "lines", lambda codes, since_year=2005: t)
    monkeypatch.setattr(I, "_path", lambda: path)
    p = _panel(T=1200, start="2011-01-03")
    ev = I.silence_events(p, active_days=400)
    ev = ev.filter(pl.col("known").dt.year() == 2015)
    # check date: the 5th session of April 2015
    apr = [d for d in p.dates.astype("datetime64[D]").astype(object)
           if d.year == 2015 and d.month == 4]  # fmt: skip
    assert ev.height == 1
    assert ev["known"][0] == apr[4]
    # A and B are silent at the check date (B's sale is not public yet), C is not: 2 / 3
    assert ev["w"][0] == pytest.approx(2 / 3)


def test_exercise_hold_counts_only_sales_in_the_window(monkeypatch, tmp_path):
    """IN8: shares still held 30 days after a long-dated exercise. A sale by the same owner
    outside the window must not matter (it used to drop the exercise altogether)."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_insider as I

    def line(accn, owner, code, der, ad, td, shares, exp=None):
        return {"accn": accn, "owner_cik": owner, "issuer_cik": "1", "form": "4",
                "amendment": False, "known": td, "derivative": der, "code": code,
                "acq_disp": ad, "trans_date": td, "expiration_date": exp, "shares": shares,
                "price": 10.0}  # fmt: skip

    d0, exp = date(2015, 3, 2), date(2020, 1, 1)
    rows = []
    for accn, owner in (("a", "A"), ("b", "B"), ("c", "C")):  # an exercise each
        rows += [line(accn, owner, "M", True, "D", d0, 100.0, exp),
                 line(accn, owner, "M", False, "A", d0, 100.0)]  # fmt: skip
    rows.append(line("b2", "B", "S", False, "D", date(2014, 6, 2), 50.0))  # B: earlier sale
    rows.append(line("c2", "C", "S", False, "D", date(2015, 3, 10), 40.0))  # C: in window
    rows.append(line("c3", "C", "S", False, "D", date(2016, 3, 10), 40.0))  # C: after it
    path = tmp_path / "trades.parquet"
    pl.DataFrame(rows).write_parquet(path)
    monkeypatch.setattr(I, "_path", lambda: path)
    monkeypatch.setattr(E, "with_security", lambda df, cik_col="cik": df)
    ev = I.exercise_hold_events(30, 365).sort("held_value")
    assert ev["held_value"].to_list() == [600.0, 1000.0, 1000.0]  # C sold 40; A and B none
    assert (ev["known"] == date(2015, 4, 4)).all()  # trans_date + 30 + 3


def test_trait_panel_uses_only_past_outcomes(monkeypatch):
    from veyra.research.alphas.dx import _ev_insider as I

    p = _panel(T=80, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    ea = np.zeros((p.T, 1))
    ea[20, 0] = 1  # announcement at row 20
    ar = np.zeros((p.T, 1))
    ar[20, 0], ar[21, 0] = 0.03, 0.02  # +5% reaction
    tr = pl.DataFrame({
        "owner_cik": ["O", "O", "O"],
        # a buy before the announcement, known at row 12; a sale known at row 21 (before
        # the outcome is usable) and a buy known at row 40 (after)
        "known": [ds[12], ds[21], ds[40]], "trans_date": [ds[10], ds[19], ds[38]],
        "sign": [1.0, -1.0, 1.0], "security_id": [p.ids[0]] * 3,
    })  # fmt: skip
    monkeypatch.setattr(I, "trait_trades", lambda: tr)
    w = I.trait_panel(p, ea, ar)[:, 0]
    assert w[12] == 0.0  # no history yet
    # the second trade (row 21) was also made before the announcement; its own and the
    # first trade's outcomes are not usable at row 21 (outcome usable from row 22)
    assert w[21] == 0.0
    # at row 40: first trade +5% (buy), second -(+5%) (sale): (0.05 - 0.05) / (2 + 3) = 0
    assert w[40] == pytest.approx(0.0)
    # drop the sale: the later buy carries the first trade's skill 0.05 / (1 + 3)
    monkeypatch.setattr(I, "trait_trades", lambda: tr.filter(pl.col("sign") > 0))
    w = I.trait_panel(p, ea, ar)[:, 0]
    assert w[40] == pytest.approx(0.05 / 4)


# --------------------------------------------------------------------------- filings


def test_lag_events_habit_and_known(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import _ev_filing as F

    rows = []
    for k, (rep, lag) in enumerate([("2013-03-31", 40), ("2013-06-30", 40), ("2013-09-30", 41),
                                    ("2014-03-31", 40), ("2014-06-30", 45)]):  # fmt: skip
        d = np.datetime64(rep) + np.timedelta64(lag, "D")
        acc = datetime.fromisoformat(f"{d}T20:00:00+00:00")  # 15:00 or 16:00 New York
        rows.append(("9", f"a{k}", date.fromisoformat(str(d)), date.fromisoformat(rep), acc,
                     "10-Q", None))  # fmt: skip
    f = pl.DataFrame(
        rows,
        orient="row",
        schema={
            "cik": pl.String,
            "accn": pl.String,
            "filed": pl.Date,
            "report": pl.Date,
            "accepted": pl.Datetime("us", "UTC"),
            "form": pl.String,
            "items": pl.String,
        },
    )
    path = tmp_path / "filings.parquet"
    f.write_parquet(path)
    monkeypatch.setattr(F, "FILINGS_PATH", path)
    ev = F.lag_events(n_hist=8, min_hist=3)
    assert ev.height == 2  # the first three have too little history
    z = dict(zip(ev["report"].to_list(), ev["z"].to_list(), strict=True))
    # mean 40.33, std 0.58 -> floored at 2
    assert z[date(2014, 3, 31)] == pytest.approx((40 - 121 / 3) / 2)
    # 2014-06-30 + 45 = 2014-08-14 (EDT): 20:00 UTC = 16:00 ET -> known the next day
    k = dict(zip(ev["report"].to_list(), ev["known"].to_list(), strict=True))
    assert k[date(2014, 6, 30)] == date(2014, 8, 15)


def test_revision_events(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import _ev_filing as F

    rows = [
        # Q1 2015 net income first reported 100, revised to 80 in the 10-K a year later
        ("9", "net_income", 0, "NetIncomeLoss", date(2015, 1, 1), date(2015, 3, 31), 100.0,
         "10-Q", "q1", date(2015, 5, 1)),
        ("9", "net_income", 0, "NetIncomeLoss", date(2015, 1, 1), date(2015, 3, 31), 80.0,
         "10-Q", "q1b", date(2016, 5, 1)),
        # a tag switch is not a revision
        ("9", "equity", 1, "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
         None, date(2015, 3, 31), 900.0, "10-Q", "q1", date(2015, 5, 1)),
        ("9", "equity", 0, "StockholdersEquity", None, date(2015, 3, 31), 850.0, "10-Q",
         "q2", date(2015, 8, 1)),
        ("9", "assets", 0, "Assets", None, date(2015, 3, 31), 10_000.0, "10-Q", "q1",
         date(2015, 5, 1)),
        # a period typed a year ahead, "revised" by the 10-Q that really has it: no revision
        ("9", "net_income", 0, "NetIncomeLoss", date(2015, 4, 1), date(2016, 6, 30), 100.0,
         "10-Q", "q2", date(2015, 8, 1)),
        ("9", "net_income", 0, "NetIncomeLoss", date(2015, 4, 1), date(2016, 6, 30), 10.0,
         "10-Q", "q3", date(2016, 8, 1)),
    ]  # fmt: skip
    fa = pl.DataFrame(
        rows,
        orient="row",
        schema={
            "cik": pl.String,
            "item": pl.String,
            "prio": pl.Int8,
            "tag": pl.String,
            "start": pl.Date,
            "end": pl.Date,
            "val": pl.Float64,
            "form": pl.String,
            "accn": pl.String,
            "filed": pl.Date,
        },
    )
    fp = tmp_path / "facts.parquet"
    fa.write_parquet(fp)
    fl = pl.DataFrame(
        {"accn": ["q1", "q1b", "q2"], "accepted": [None, None, None]},
        schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")},
    )
    flp = tmp_path / "filings.parquet"
    fl.write_parquet(flp)
    monkeypatch.setattr(F, "FACTS_PATH", fp)
    monkeypatch.setattr(F, "FILINGS_PATH", flp)
    ev = F.revision_events()
    assert ev.height == 1
    assert ev["accn"][0] == "q1b"
    assert ev["known"][0] == date(2016, 5, 2)  # the day after the later filing
    d = -20 / 10_000
    assert ev["s"][0] == pytest.approx(d - 0.25 * abs(d))
    # two balance sheets first filed together, and two revisions of one size: any row order
    more = [("9", "assets", 0, "Assets", None, date(2015, 3, 31), 10_000.0, "10-Q", "q0", date(2016, 4, 1)),
            ("9", "assets", 0, "Assets", None, date(2015, 12, 31), 5_000.0, "10-Q", "q0", date(2016, 4, 1)),
            ("9", "net_income", 0, "NetIncomeLoss", date(2015, 7, 1), date(2015, 9, 30), 50.0,
             "10-Q", "q0", date(2016, 4, 1)),
            ("9", "net_income", 0, "NetIncomeLoss", date(2015, 7, 1), date(2015, 9, 30), 70.0,
             "10-Q", "q1b", date(2016, 5, 1))]  # fmt: skip
    fa = pl.concat([fa, pl.DataFrame(more, orient="row", schema=fa.schema)])
    got = []
    for seed in range(12):
        fa.sample(fraction=1.0, shuffle=True, seed=seed).write_parquet(fp)
        got.append(F.revision_events().sort("accn").select("accn", "s").rows())
    assert all(g == got[0] for g in got)
    # over the assets of the latest period known, and of the two the latest period's
    assert dict(got[0])["q1b"] == pytest.approx(-0.25 * 20 / 5_000)

    # two revisions at the cap: the later period counts, whatever the order of the rows
    more = [("9", "net_income", 0, "NetIncomeLoss", date(y, 1, 1), date(y, 3, 31), v, "10-Q",
             a, day)
            for y, v1, v2 in ((2014, 9e3, 100.0), (2015, 100.0, 9e3))
            for a, day, v in (("q1", date(2015, 5, 1), v1), ("q1b", date(2015, 6, 1), v2))]  # fmt: skip
    capped = pl.concat([fa.filter(pl.col("item") == "assets"),
                        pl.DataFrame(more, orient="row", schema=fa.schema)])  # fmt: skip
    for t in (capped, capped.reverse()):
        t.write_parquet(fp)
        assert F.revision_events()["s"].to_list() == [pytest.approx(-0.025)]


# --------------------------------------------------------------------------- earnings


def test_seasonality_uses_only_known_quarters(monkeypatch):
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=1700, N=1, start="2010-01-04")
    rows = []
    for y in range(2010, 2016):
        for q, m in enumerate((3, 6, 9, 12)):
            end = date(y, m, 28)
            avail = date(y + (m == 12), (m % 12) + 1, 25)
            val = 10.0 if m == 12 else 1.0 + q  # Q4 is the big quarter
            rows.append(("9", end, val, avail, avail))
    ni = pl.DataFrame(
        rows,
        orient="row",
        schema={
            "cik": pl.String,
            "end": pl.Date,
            "value": pl.Float64,
            "filed": pl.Date,
            "avail": pl.Date,
        },
    )
    monkeypatch.setattr(R, "fund", lambda item: ni)
    monkeypatch.setattr(E, "with_security",
                        lambda df, cik_col="cik": df.with_columns(pl.lit(p.ids[0]).alias("security_id")))  # fmt: skip
    s = R.seasonality_events(p, w=10, n_hist=20, min_hist=12)[:, 0]
    ds = p.dates.astype("datetime64[D]")
    # windows before the expected Q4 releases (late January) are positive, Q1 ones negative
    jan = [(ds >= np.datetime64(f"{y}-01-01")) & (ds < np.datetime64(f"{y}-02-01"))
           for y in (2014, 2015)]  # fmt: skip
    assert all((s[m] > 0).any() and (s[m] >= 0).all() for m in jan)
    apr = (ds >= np.datetime64("2015-04-01")) & (ds < np.datetime64("2015-05-01"))
    assert (s[apr] < 0).any()
    # nothing before 12 quarters are known (2013)
    assert (s[ds < np.datetime64("2012-12-01")] == 0).all()


def test_nongaap_dated_at_later_of_release_and_gaap(monkeypatch):
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=80, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    bz = pl.DataFrame({
        "benzinga_id": ["a", "b"], "security_id": [p.ids[0]] * 2, "cik": ["9", "9"],
        "date": [ds[10], ds[70]], "known_best": [ds[10], ds[70]],
        "actual_eps_raw": [1.10, 1.20],
    })  # fmt: skip
    fund = pl.DataFrame({
        "cik": ["9", "9"], "end": [date(2014, 12, 31), date(2015, 3, 31)],
        "value": [1.00, 1.20], "filed": [ds[30], ds[72]], "avail": [ds[31], ds[73]],
    })  # fmt: skip
    monkeypatch.setattr(R, "bz", lambda: bz)
    monkeypatch.setattr(R, "fund", lambda item: fund)
    ev = R.nongaap_events(p).sort("row")
    # the first release's GAAP figure is public only with the 10-K at row 31
    assert ev["row"].to_list() == [31, 73]
    close = p.close.astype(np.float64)
    assert ev["gap"][0] == pytest.approx(0.10 / close[9, 0])
    assert ev["gap"][1] == pytest.approx(0.0)


def test_directions_that_cancel_out_sum_to_zero_in_any_order(monkeypatch):
    from veyra.research.alphas.dx import _ev_news as N

    p = _panel(T=80, N=1, start="2015-01-05")
    day = p.dates[10].astype("datetime64[D]").astype(object)
    d = pl.DataFrame({"security_id": [p.ids[0]] * 4, "known": [day] * 4, "mat": [2.0] * 4,
                      "dir": [0.1, 0.7, -0.6, -0.2]})  # fmt: skip
    assert sum(d["dir"]) != 0  # a residue of 1e-17 or so
    for seed in range(8):
        rows = d.sample(fraction=1.0, shuffle=True, seed=seed)
        monkeypatch.setattr(N, "jev", lambda rows=rows: rows)
        assert N.materiality_panels(p)[1][10, 0] == 0


def test_accel_places_the_latest_of_the_quarters_known_at_once(monkeypatch):
    """Late 10-Qs filed together: the last quarter's figure is the one placed, every time."""
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=80, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    ends = [date(2013 + i // 4, *[(3, 31), (6, 30), (9, 30), (12, 31)][i % 4]) for i in range(8)]
    fund = pl.DataFrame({"cik": ["9"] * 8, "end": ends, "avail": [ds[20]] * 8,
                         "value": [1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0]})  # fmt: skip
    monkeypatch.setattr(R, "fund", lambda item: fund)
    monkeypatch.setattr(R.E, "with_security",
                        lambda d, _: d.with_columns(pl.lit(p.ids[0]).alias("security_id")))  # fmt: skip
    mcap = np.full((p.T, p.N), 1000.0)
    got = [R.accel_panel(p, mcap)[20, 0] for _ in range(12)]
    assert got == [pytest.approx(((128 - 8) - (64 - 4)) / 1000)] * 12


def test_nongaap_mean_does_not_depend_on_the_order_of_the_releases(monkeypatch):
    """Two releases of one day, both known with the 10-Q: the same one is placed every time."""
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=80, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    bz = pl.DataFrame({
        "benzinga_id": list("abcd"), "security_id": [p.ids[0]] * 4, "cik": ["9"] * 4,
        "date": [ds[10]] * 4, "known_best": [ds[10]] * 4, "actual_eps_raw": [1.1, 1.2, 1.3, 1.4],
    })  # fmt: skip
    fund = pl.DataFrame({"cik": ["9"], "end": [date(2014, 12, 31)], "value": [1.0],
                         "filed": [ds[30]], "avail": [ds[31]]})  # fmt: skip
    monkeypatch.setattr(R, "fund", lambda item: fund)
    got = []
    for seed in range(8):
        rows = bz.sample(fraction=1.0, shuffle=True, seed=seed)
        monkeypatch.setattr(R, "bz", lambda rows=rows: rows)
        got.append(R.nongaap_panel(p, 1)[31, 0])
    assert got == [pytest.approx(0.4 / p.close[9, 0])] * 8


def _ni_history(years, skip=(), seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for y in years:
        for m in (3, 6, 9, 12):
            if (y, m) in skip:
                continue
            avail = date(y + (m == 12), (m % 12) + 1, 25)
            rows.append(("9", date(y, m, 28), float(rng.normal(5, 2)), avail, avail))
    return pl.DataFrame(rows, orient="row", schema={
        "cik": pl.String, "end": pl.Date, "value": pl.Float64, "filed": pl.Date,
        "avail": pl.Date,
    })  # fmt: skip


def test_seasonality_reads_sixteen_quarters_at_most(monkeypatch):
    """EA4 under decision 12: the history is the 16 fiscal quarters before the expected one.
    Changing every quarter older than that leaves the score unchanged; with 20 quarters (the
    old default) it changes. A gap in the filings does not reach further back."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=2600, N=1, start="2007-01-02")
    monkeypatch.setattr(E, "with_security",
                        lambda df, cik_col="cik": df.with_columns(pl.lit(p.ids[0]).alias("security_id")))  # fmt: skip
    ds = p.dates.astype("datetime64[D]")
    late = ds >= np.datetime64("2013-04-01")  # windows of expected quarters from 2013-03 on
    base = _ni_history(range(2006, 2017))
    old = base.with_columns(  # quarters ending before 2009 (more than 16 before 2012-12)
        pl.when(pl.col("end") < date(2009, 1, 1)).then(pl.col("value") * -7.0 + 100)
        .otherwise(pl.col("value")).alias("value"))  # fmt: skip
    runs = {}
    for name, ni in (("base", base), ("old", old)):
        monkeypatch.setattr(R, "fund", lambda item, ni=ni: ni)
        runs[name] = (R.seasonality_events(p, w=10)[:, 0],
                      R.seasonality_events(p, w=10, n_hist=20, min_hist=12)[:, 0])  # fmt: skip
    assert (runs["base"][0][late] != 0).any()
    np.testing.assert_array_equal(runs["base"][0][late], runs["old"][0][late])
    assert not np.array_equal(runs["base"][1][late], runs["old"][1][late])
    # a two-year gap: the last 16 known quarters would reach back to 2009; the window does not
    gap = {(y, m) for y in (2011, 2012) for m in (3, 6, 9, 12)}
    for name, ni in (("base", base), ("old", old)):
        sel = _ni_history(range(2006, 2017), skip=gap)
        sel = sel.join(ni.select("end", pl.col("value").alias("v")), on="end").with_columns(
            pl.col("v").alias("value")).drop("v")  # fmt: skip
        monkeypatch.setattr(R, "fund", lambda item, ni=sel: ni)
        runs[name] = R.seasonality_events(p, w=10, min_hist=6)[:, 0]
    assert (runs["base"][late] != 0).any()
    np.testing.assert_array_equal(runs["base"][late], runs["old"][late])


def test_nongaap_mean_follows_the_known_row(monkeypatch):
    """EA13: release a (row 10) has its GAAP figure only at row 60; release b (row 30) at row
    31. The mean of the last 2 placed on b's row 31 must not include a, which is not known
    until row 60 (it did when the mean was ordered by release date)."""
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=80, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    bz = pl.DataFrame({
        "benzinga_id": ["a", "b"], "security_id": [p.ids[0]] * 2, "cik": ["9", "9"],
        "date": [ds[10], ds[30]], "known_best": [ds[10], ds[30]],
        "actual_eps_raw": [1.30, 1.10],
    })  # fmt: skip
    fund = pl.DataFrame({
        "cik": ["9", "9"], "end": [date(2014, 12, 31), date(2015, 1, 31)],
        "value": [1.00, 1.00], "filed": [ds[59], ds[30]], "avail": [ds[60], ds[31]],
    })  # fmt: skip
    monkeypatch.setattr(R, "bz", lambda: bz)
    monkeypatch.setattr(R, "fund", lambda item: fund)
    ev = R.nongaap_events(p).sort("row")
    assert ev["row"].to_list() == [31, 60]
    gb, ga = ev["gap"][0], ev["gap"][1]
    out = R.nongaap_panel(p, 2)[:, 0]
    assert out[31] == pytest.approx(gb)  # b alone: a is not known yet
    assert out[60] == pytest.approx((ga + gb) / 2)
    assert np.isfinite(out).sum() == 2


def test_cfo_surprise_waits_for_the_assets_figure(monkeypatch):
    """EA15 scales the CFO surprise by the quarter's assets, so it is known only once both
    are public (it used to take the assets figure at the CFO's date)."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=500, N=1, start="2014-01-02")
    ds = p.dates.astype("datetime64[D]").astype(object)
    ends = [date(y, m, 30 if m in (6, 9) else 31) for y in (2014, 2015) for m in (3, 6, 9, 12)]
    avail = [ds[40 + 60 * i] for i in range(8)]
    rng = np.random.default_rng(3)
    cfo = pl.DataFrame({"cik": ["9"] * 8, "end": ends, "value": rng.normal(10, 3, 8),
                        "filed": avail, "avail": avail})  # fmt: skip
    at_avail = avail[:7] + [ds[40 + 60 * 7 + 20]]  # the last quarter's assets come 20 later
    at = cfo.with_columns(pl.lit(1000.0).alias("value"), pl.Series("avail", at_avail))
    monkeypatch.setattr(R, "fund", lambda item: {"cfo_q": cfo, "assets": at}[item])
    monkeypatch.setattr(E, "with_security",
                        lambda df, cik_col="cik": df.with_columns(pl.lit(p.ids[0]).alias("security_id")))  # fmt: skip
    s = R.cfo_surprise_panel(p, n_std=4, min_std=2)[:, 0]
    assert np.flatnonzero(np.isfinite(s)).tolist() == [40 + 60 * 6, 40 + 60 * 7 + 20]


def test_expected_overdue_premium():
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=400, N=1, start="2015-01-05")
    ea = np.zeros((p.T, 1))
    ea[10, 0] = 1  # a release; expected again ~ row 10 + 252
    ds = p.dates.astype("datetime64[D]")
    x = int(np.searchsorted(ds, ds[10] + np.timedelta64(364, "D")))
    ea[x + 6, 0] = 1  # actual release 6 sessions late
    exp = R.expected_rows(ea, p)
    assert np.nonzero(exp[:, 0])[0].tolist() == [x]
    od = R.overdue_panel(p, ea, k=4)[:, 0]
    assert np.nonzero(od)[0].tolist() == [x + 4, x + 5]
    pr = R.premium_panel(p, ea, w=5)[:, 0]
    assert np.nonzero(pr)[0].tolist() == list(range(x - 5, x + 2))


def test_premium_and_runup_ignore_releases_after_t():
    """EA8 / EA9 hold a name before its expected date; an early release cancels that date
    only from the session it is known (it used to cancel the whole window in advance)."""
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=400, N=1, start="2015-01-05")
    ea = np.zeros((p.T, 1))
    ea[10, 0] = 1
    ds = p.dates.astype("datetime64[D]")
    x = int(np.searchsorted(ds, ds[10] + np.timedelta64(364, "D")))
    ea[x - 3, 0] = 1  # released 3 sessions early
    assert not R.expected_rows(ea, p)[x, 0]  # the expected date itself is cancelled
    pr = R.premium_panel(p, ea, w=5)[:, 0]
    assert np.nonzero(pr)[0].tolist() == [x - 5, x - 4]
    pre = R.expected_ahead(ea, p, 1, 5)[:, 0]
    assert np.nonzero(pre)[0].tolist() == [x - 5, x - 4]


def test_require_through_refuses_a_table_that_stops_early():
    """Tables from other rounds (earnings paths, analyst headlines, typed 8-Ks) carry no
    range: one that ends before the panel must be refused, not read as "no events"."""
    from veyra.research.alphas.dx import _ev_common as E

    p = _panel(T=60)  # 2015-01-01 .. 2015-03-25
    ok = pl.DataFrame({"d": [date(2015, 1, 5), date(2015, 3, 20)]})
    assert E.require_through(ok, "d", p, "t") is ok
    with pytest.raises(RuntimeError, match="rebuild"):
        E.require_through(pl.DataFrame({"d": [date(2015, 2, 2)]}), "d", p, "t")
    ts = pl.DataFrame({"ts": [datetime(2015, 3, 24, 21)]}).with_columns(
        pl.col("ts").dt.replace_time_zone("UTC"))  # fmt: skip
    assert E.require_through(ts, "ts", p, "t").height == 1


def test_resid_events_only_touches_event_names():
    from veyra.research.alphas.dx import _ev_common as E

    rng = np.random.default_rng(0)
    T, N = 3, 40
    mask = np.ones((T, N), bool)
    mask[:, -1] = False
    reg = rng.normal(size=(T, N))
    x = np.zeros((T, N))
    x[0, :10] = -1.0 - 0.5 * reg[0, :10]  # events whose size loads on reg
    x[1, :3] = -1.0  # too few events: kept as is
    out = E.resid_events(x, reg, mask)
    assert np.isnan(out[:, -1]).all()  # outside the mask
    assert (out[0, 10:-1] == 0).all() and (out[2, :-1] == 0).all()  # non-events stay 0
    assert (out[1, :3] == -1.0).all()
    rc = reg[0, :-1] - reg[0, :-1].mean()
    assert abs(rc[:10] @ out[0, :10]) < 1e-9  # orthogonal to the centred regressor
    assert (out[0, :10] < 0).all()  # the events keep their sign


# --------------------------------------------------------------------------- look-back cap
# (decision 12: no score reads data more than 1,008 sessions back)


def _one_security(monkeypatch, sid: str) -> None:
    from veyra.research.alphas.dx import _ev_common as E

    monkeypatch.setattr(E, "with_security",
                        lambda df, cik_col="cik": df.with_columns(pl.lit(sid).alias("security_id")))  # fmt: skip


def test_trait_panel_drops_bad_dates_and_old_outcomes(monkeypatch):
    from veyra.research.alphas.dx import _ev_insider as I

    p = _panel(T=120, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    ea = np.zeros((p.T, 1))
    ea[20, 0] = 1
    ar = np.zeros((p.T, 1))
    ar[20, 0], ar[21, 0] = 0.03, 0.02
    tr = pl.DataFrame({
        "owner_cik": ["O"] * 5,
        "known": [ds[2], ds[3], ds[12], ds[40], ds[90]],
        # a trade dated before the panel (it would read the announcement at row 20 from
        # row 0), an absurd year-14 date, a buy before the announcement, two later buys
        "trans_date": [date(2014, 12, 15), date(14, 8, 15), ds[10], ds[38], ds[88]],
        "sign": [1.0] * 5, "security_id": [p.ids[0]] * 5,
    })  # fmt: skip
    monkeypatch.setattr(I, "trait_trades", lambda: tr)
    w = I.trait_panel(p, ea, ar)[:, 0]
    assert w[2] == 0.0 and w[3] == 0.0  # dropped, no event placed
    assert w[40] == pytest.approx(0.05 / 4)  # the row-10 trade only (the bad ones dropped)
    assert w[90] == pytest.approx(0.05 / 4)
    # with a 60-session history the row-10 trade is too old at row 90 (80 sessions)
    w = I.trait_panel(p, ea, ar, max_lookback=60)[:, 0]
    assert w[40] == pytest.approx(0.05 / 4) and w[90] == 0.0


def _trait_case(monkeypatch, max_lookback):
    from veyra.research import leak
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_insider as I

    p, snap, fd = leak.synthetic(T=1300, N=20, seed=1)
    rng = np.random.default_rng(3)
    ds = p.dates.astype("datetime64[D]")
    rows = []
    for j in range(p.N):
        for o in range(3):
            for t in range(5, p.T - 5, int(rng.integers(15, 30))):
                rows.append((f"O{j}_{o}", ds[t + 2], ds[t], float(rng.choice([-1, 1])), p.ids[j]))
    tr = pl.DataFrame(rows, orient="row",
                      schema={"owner_cik": pl.String, "known": pl.Date, "trans_date": pl.Date,
                              "sign": pl.Float64, "security_id": pl.String})  # fmt: skip
    monkeypatch.setattr(I, "trait_trades", lambda: tr)
    ea = np.zeros((p.T, p.N))
    for j in range(p.N):
        ea[(j * 7) % 63 :: 63, j] = 1.0

    def fn(p_, c):  # as dx_insider_trait__w42: the event weights summed over 42 sessions
        return E.box(I.trait_panel(p_, ea, p_.ret, max_lookback=max_lookback), I.MAX_BOX)

    return leak, fn, p, snap, fd


def test_trait_alpha_keeps_the_lookback_cap(monkeypatch):
    from veyra.research.alphas.dx import _ev_insider as I

    leak, fn, p, snap, fd = _trait_case(monkeypatch, I.HIST)
    leak.assert_lookback_cap(fn, p, snap, fd, cuts=[100, 150])
    # the full 1,008 sessions inside plus the 42-session sum would read past the cap
    leak, fn, p, snap, fd = _trait_case(monkeypatch, 1008)
    with pytest.raises(AssertionError):
        leak.assert_lookback_cap(fn, p, snap, fd, cuts=[100, 150])


def test_horizon_panel_counts_four_years_of_filings_from_the_panel_start(monkeypatch):
    from veyra.research.alphas.dx import _ev_insider as I

    p = _panel(T=100, N=1, start="2015-01-05")
    ds = p.dates.astype("datetime64[D]").astype(object)
    rows = [  # (known, code, value): a pre-panel buy, then trades known at rows 5..60
        (date(2014, 12, 1), "P", 1000.0), (ds[5], "P", 100.0), (ds[10], "P", 100.0),
        (ds[15], "S", 50.0), (ds[20], "P", 100.0), (ds[60], "S", 100.0),
    ]  # fmt: skip
    t = pl.DataFrame({
        "accn": [f"a{i}" for i in range(len(rows))], "issuer_cik": ["1"] * len(rows),
        "owner_cik": ["O"] * len(rows), "known": [r[0] for r in rows],
        "code": [r[1] for r in rows], "value": [r[2] for r in rows],
        "plan_fn": [False] * len(rows),
    })  # fmt: skip
    monkeypatch.setattr(I, "lines", lambda codes, since_year=2005: t)
    _one_security(monkeypatch, p.ids[0])
    w = I.horizon_panel(p)[:, 0]
    # row 20: past +100, +100, -50 (the pre-panel buy is not used): 1 - 150 / 250
    assert w[20] == pytest.approx(0.4)
    assert w[60] == pytest.approx(-(1 - 250 / 350))
    assert np.count_nonzero(w) == 2
    # a 45-session history: at row 60 only rows 15 and 20 are recent enough (< 3 filings)
    w = I.horizon_panel(p, max_lookback=45)[:, 0]
    assert w[20] == pytest.approx(0.4) and w[60] == 0.0


def test_lag_events_use_four_years_of_history_and_prefer_an_acceptance(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import _ev_filing as F

    rows = []
    for y, lag in [(2009, 90), (2010, 90), (2011, 60), (2012, 61), (2013, 62), (2014, 70)]:
        rep = date(y, 12, 31)
        d = np.datetime64(str(rep)) + np.timedelta64(lag, "D")
        acc = datetime.fromisoformat(f"{d}T14:00:00+00:00")
        rows.append(("9", f"a{y}", date.fromisoformat(str(d)), rep, acc, "10-K"))
    # the 2014 period filed twice: a copy without an acceptance time (lag 30) must not win
    rows.append(("9", "dup", date(2015, 1, 30), date(2014, 12, 31), None, "10-K"))
    f = pl.DataFrame(rows, orient="row",
                     schema={"cik": pl.String, "accn": pl.String, "filed": pl.Date,
                             "report": pl.Date, "accepted": pl.Datetime("us", "UTC"),
                             "form": pl.String})  # fmt: skip
    path = tmp_path / "filings.parquet"
    f.write_parquet(path)
    monkeypatch.setattr(F, "FILINGS_PATH", path)
    ev = F.lag_events()
    z = dict(zip(ev["report"].to_list(), ev["z"].to_list(), strict=True))
    lag = dict(zip(ev["report"].to_list(), ev["lag"].to_list(), strict=True))
    assert lag[date(2014, 12, 31)] == 70
    # the 2014 10-K against 2011-2013 only (60, 61, 62; std 1 -> floor 2): the 2009 and
    # 2010 reports are more than 1,270 days back
    assert z[date(2014, 12, 31)] == pytest.approx((70 - 61) / 2)
    # 2012 has two previous annual reports only: no z
    assert date(2011, 12, 31) not in z and date(2012, 12, 31) in z


def test_ewsum_cap_cuts_the_kernel():
    from veyra.research.alphas.dx import _ev_common as E

    rng = np.random.default_rng(0)
    x = rng.normal(size=(60, 3))
    x[rng.random(x.shape) < 0.5] = np.nan
    a = 0.5 ** (1 / 7.0)
    out = E.ewsum(x, 7.0, cap=10)
    xn = np.nan_to_num(x)
    want = np.array([[sum(a**k * xn[t - k, j] for k in range(min(10, t + 1))) for j in range(3)]
                     for t in range(60)])  # fmt: skip
    np.testing.assert_allclose(out, want, atol=1e-12)
    np.testing.assert_allclose(E.ewsum(x, 7.0)[:10], want[:10], atol=1e-12)


def test_gov_distress_keeps_the_lookback_cap(monkeypatch):
    from veyra.research import leak
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import ev_events as V

    def fake_cached(p, name, fn, *a, **k):  # warning filings from the panel's returns
        r = np.nan_to_num(p.ret)
        return np.stack([(r > 0.035 + 0.002 * i).astype(float) for i in range(len(V.SEVERITY))])

    monkeypatch.setattr(E, "cached", fake_cached)
    p, snap, fd = leak.synthetic(T=1300, N=20, seed=1)
    for w in (126, 504):
        leak.assert_lookback_cap(lambda p_, c, w=w: V._ev1(p_, c, w), p, snap, fd, cuts=[100])


def test_llm_units_must_cover_the_panel(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import tx_llm as X

    p = _panel(T=60)  # 2015-01-01 .. 2015-03-25
    u = pl.DataFrame({"uid": ["a", "b"], "known": [date(2015, 1, 5), date(2015, 3, 2)],
                      "security_id": [p.ids[0]] * 2, "text": ["", ""]})  # fmt: skip
    path = tmp_path / "plans.parquet"
    u.write_parquet(path)
    monkeypatch.setattr(X.T, "units_path", lambda name: path)
    X.require_units(p, X.T.PLANS, {"a": {}, "b": {}})
    with pytest.raises(RuntimeError, match="replies"):  # units cover it, replies stop early
        X.require_units(p, X.T.PLANS, {"a": {}})
    u.head(1).write_parquet(path)
    with pytest.raises(RuntimeError, match="units plans"):
        X.require_units(p, X.T.PLANS, {"a": {}})
    monkeypatch.setattr(X.llm, "done", lambda task: {"a": {"parsed": None}})
    with pytest.raises(RuntimeError, match="rebuild"):
        X.capex_plan(p, None, 63)
