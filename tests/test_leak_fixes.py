"""Leaks the real-data check found (2026-12-24), each on small tables: what a day's score reads
may not depend on what becomes known, or who joins the universe, after it."""

import re
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest
from test_dx_ev import _lines, _ni_history, _panel

from veyra.links import common, ownership


def test_a_routine_known_too_late_is_no_routine_yet(monkeypatch, tmp_path):
    """IN3: the form on the sale of March 2013 is filed two years late. In April 2015 the owner
    is not a routine seller to anyone who can only read what is filed."""
    from veyra.research.alphas.dx import _ev_insider as I

    def events(filed_2013):
        rows = [("1", "A", "S", date(y, 3, 10), date(y, 3, 12)) for y in (2012, 2014)]
        rows.append(("1", "A", "S", date(2013, 3, 10), filed_2013))
        t = _lines(rows)
        act = t.select("issuer_cik", "owner_cik", "known").with_columns(
            pl.lit("4").alias("form"), pl.lit(False).alias("amendment"))  # fmt: skip
        act.write_parquet(tmp_path / "act.parquet")
        monkeypatch.setattr(I, "lines", lambda codes, since_year=2005: t)
        monkeypatch.setattr(I, "_path", lambda: tmp_path / "act.parquet")
        return I.silence_events(_panel(T=1200, start="2011-01-03"), active_days=400)

    assert events(date(2013, 3, 12))["known"].dt.year().to_list() == [2015]
    assert events(date(2015, 6, 1)).is_empty()


def test_a_quarter_reported_twice_counts_as_first_published(monkeypatch):
    """EA4: a second value of the same fiscal quarter (another end date), published years later
    and stored first, changes nothing before it is published."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=2600, N=1, start="2007-01-02")
    monkeypatch.setattr(E, "with_security",
                        lambda df, cik_col="cik": df.with_columns(pl.lit(p.ids[0]).alias("security_id")))  # fmt: skip
    ni = _ni_history(range(2006, 2017))
    late = ni.filter(pl.col("end").dt.year() == 2010).with_columns(
        pl.col("end") - timedelta(days=3), pl.col("value") * -50,
        pl.col("avail").dt.offset_by("5y"), pl.col("filed").dt.offset_by("5y"))  # fmt: skip
    out = []
    for t in (ni, pl.concat([late, ni])):
        monkeypatch.setattr(R, "fund", lambda item, t=t: t)
        out.append(R.seasonality_events(p, w=10)[:, 0])
    before = p.dates.astype("datetime64[D]") < np.datetime64("2015-01-01")
    assert (out[0][before] != 0).any()
    np.testing.assert_array_equal(out[0][before], out[1][before])


@pytest.fixture
def universe(monkeypatch):
    """30 members from 2015 on, 30 more securities that join in 2020."""
    old, new = [f"O{i}@1" for i in range(30)], [f"N{i}@1" for i in range(30)]
    m = pl.DataFrame({"security_id": old + old + new,
                      "formation_date": [date(2015, 1, 30)] * 30 + [date(2020, 1, 31)] * 60})  # fmt: skip
    monkeypatch.setattr(common, "members", lambda: m)
    monkeypatch.setattr(ownership, "snapshot_date", lambda q: q + timedelta(days=47))
    return old, new


def test_the_ratio_of_a_quarter_is_that_of_its_members(universe):
    """The 13F share of the securities that join in 2020 (90%) is not in a 2016 estimate."""
    from veyra.research.alphas.dx import _fl_own as O

    old, new = universe
    q = date(2016, 3, 31)
    ids = [*old, *new, "X@1"]
    inst = [50.0] * 30 + [90.0] * 30 + [70.0]
    mc = pl.DataFrame({"security_id": ids[:-1], "period": [q] * 60, "mcap": [100.0] * 60})
    agg = pl.DataFrame({"security_id": ids, "period": [q] * 61, "inst": inst})
    got = O.with_mcap_q(agg, mc).filter(pl.col("security_id") == "X@1")
    assert got["mcap"][0] == pytest.approx(70 / 0.5)
    assert set(O.with_mcap_q(agg, mc).columns) == {"security_id", "period", "inst", "mcap"}
    pos = agg.select("security_id", pl.col("inst").alias("value"))
    seen = ownership.members_by(ownership.snapshot_date(q))
    assert seen == set(old)
    x = ownership.with_mcap(pos, mc, seen).filter(pl.col("security_id") == "X@1")
    assert x["mcap"][0] == pytest.approx(70 / 0.5) and x["mcap_proxy"][0]


def test_a_filers_class_is_the_one_public_at_the_snapshot(universe, monkeypatch, tmp_path):
    """F7, O1: an amendment two years later, under an adviser since reclassified."""
    from veyra.research.alphas.dx import _fl_own as O

    q = date(2016, 3, 31)
    pl.DataFrame({
        "filer_cik": [1, 1, 2], "period": [q] * 3,
        "known": [date(2016, 5, 10), date(2018, 5, 10), date(2016, 9, 1)],
        "adviser_type": ["hedge_fund", "mutual_fund", "hedge_fund"],
        "adv_known": [date(2016, 3, 1)] * 3,
    }).write_parquet(tmp_path / "adv.parquet")  # fmt: skip
    monkeypatch.setattr(O, "ADV_CLASS", tmp_path / "adv.parquet")
    assert O.hf_filers().rows() == [(1, q, True)]
    assert O.adviser_classes()["adviser_type"].to_list() == ["hedge_fund"]


def test_the_quarters_fit_is_that_of_its_members(universe, monkeypatch):
    """O11: returns and flows of later members change neither the fit nor the cut-offs."""
    from veyra.research.alphas.dx import _fl_own as O
    from veyra.research.alphas.rx import _own_build as b

    old = [f"O{i}@1" for i in range(150)]
    new = [f"N{i}@1" for i in range(150)]
    p = SimpleNamespace(ids=old + new, member=np.zeros((3, 300), bool),
                        dates=np.array(["2015-02-02", "2016-06-01", "2020-02-03"], "datetime64[D]"))  # fmt: skip
    p.member[:, :150] = p.member[2] = True
    qs = [date(2016, 3, 31), date(2016, 6, 30)]
    rng = np.random.default_rng(0)
    base = {s: rng.normal(size=3) for s in old + new}

    def split(k):
        rows, px = [], []
        for s in old + new:
            a, b1, r = base[s] * (k if s in new else 1.0)
            for j, q in enumerate(qs):
                rows.append((s, q, 100.0 + j * (5 * a + b1)))
                px.append((s, q, 0.1 * j * (a + r)))
        pos = pl.DataFrame(rows, orient="row", schema=["security_id", "period", "value"])
        monkeypatch.setattr(b, "load", lambda: (pos, None))
        mc = pos.select("security_id", "period", pl.lit(1000.0).alias("mcap"))
        monkeypatch.setattr(ownership, "quarter_mcaps", lambda: mc)
        monkeypatch.setattr(O, "quarter_prices", lambda p: pl.DataFrame(
            px, orient="row", schema=["security_id", "period", "lpx"]))  # fmt: skip
        return O.flow_split(p).filter(pl.col("security_id").is_in(old))

    a, c = split(1.0), split(7.0)
    assert a.height == 150 and a["F"].std() > 0
    assert a.equals(c)


def test_a_release_with_an_unsure_date_waits_for_its_filing(monkeypatch, tmp_path):
    """EA1: without a time of the release (``known`` is the session after Benzinga's date) and
    without an 8-K within a day, the row is ``known_best``, which waits for the later 8-K."""
    from veyra.research.alphas.r2 import earnings as EA

    p = _panel(T=80, N=1, start="2013-01-02")
    ds = p.dates.astype("datetime64[D]").astype(object)
    pl.DataFrame({
        "benzinga_id": ["a", "b"], "security_id": [p.ids[0]] * 2, "date": [ds[10], ds[40]],
        "time_known": [False, False], "known": [ds[11], ds[41]], "known_best": [ds[12], ds[41]],
        "fiscal_year": [2012, 2013], "fiscal_period": ["Q4", "Q1"],
        "actual_eps_raw": [1.0, 1.1], "estimated_eps_raw": [0.9, 1.0],
        "actual_revenue": [None, None], "estimated_revenue": [None, None],
        "updated_after_days": [0, 0],
    }, schema_overrides={"actual_revenue": pl.Float64, "estimated_revenue": pl.Float64}
    ).write_parquet(tmp_path / "bz.parquet")  # fmt: skip
    monkeypatch.setattr(EA, "_BZ", tmp_path / "bz.parquet")
    none = pl.DataFrame(schema={"security_id": pl.String, "acc_date": pl.Date, "known8": pl.Date})
    monkeypatch.setattr(EA, "_eight_k", lambda sids: none)
    monkeypatch.setattr(EA, "_EV", {})
    assert EA.releases(p)["row"].to_list() == [12, 41]


def test_the_pooled_scale_of_surprises_is_that_of_members():
    from veyra.research.alphas.r2 import earnings as EA

    r = np.arange(1, 81)
    v, mem = np.where(r % 2, 1.0, 9.0) + r / 1000, r % 2 == 1
    assert EA._trailing_median(r, v, mem)[-1] == pytest.approx(1.04)
    v2 = np.where(mem, v, 500.0)
    for f in (EA._trailing_median, EA._trailing_z):
        np.testing.assert_array_equal(f(r, v, mem)[mem], f(r, v2, mem)[mem])


def test_no_daily_alpha_dates_a_release_by_benzingas_date_alone():
    root = Path(ownership.__file__).parents[1] / "research" / "alphas"
    bad = [f.name for f in root.rglob("*.py")
           if re.search(r'coalesce\("known8", "known"\)', f.read_text(encoding="utf-8"))]  # fmt: skip
    assert bad == []


def test_equal_moves_at_the_clip_have_one_answer(monkeypatch):
    """LC11: two co-named movers at +6 and -6; whichever row comes first in the table."""
    from veyra.research import panel
    from veyra.research.alphas.r2 import links_comovement as L

    Z = np.array([[0.5, 6.0, -6.0]] * 3)
    links = pl.DataFrame({"id": [1, 1, 1], "row": [1, 1, 1], "col": [0, 1, 2], "n": [3, 3, 3]})
    monkeypatch.setattr(L, "_z_full_raw", lambda c: Z)
    monkeypatch.setattr(L, "_nc1", lambda c: np.zeros((3, 3)))
    monkeypatch.setattr(panel, "company_at", lambda p, r, k: k)
    member = np.ones((3, 3), dtype=bool)
    out = []
    for t in (links, links[::-1]):
        monkeypatch.setattr(L, "_links11", lambda c, t=t: t)
        c = SimpleNamespace(
            p=SimpleNamespace(T=3, N=3, member=member), sic=np.zeros((3, 3)), _cache={}
        )
        ev = L._passengers(c, "D").filter(pl.col("col") == 0)
        out.append(ev["zj"].to_list())
    assert out == [[5.0], [5.0]]  # clipped at 5; the lower column
    # a mover that joins the universe later does not count yet
    member[:, 1:] = False
    c = SimpleNamespace(p=SimpleNamespace(T=3, N=3, member=member), sic=np.zeros((3, 3)), _cache={})
    assert L._passengers(c, "D").is_empty()


def test_a_session_has_enough_live_names_by_the_members_alone():
    """EA1, EA24, XS11, XS18, XS23: 20 live members and 20 live stocks that join later are
    too few for a score (30), and the later joiners must not make them enough."""
    from veyra.research.alphas.r2 import cross_source as X
    from veyra.research.alphas.r2 import earnings as EA

    ev = np.full((4, 40), np.nan, dtype=np.float32)
    ev[1] = 1.0
    none = np.full_like(ev, np.nan)
    few, all_ = np.zeros((4, 40), dtype=bool), np.ones((4, 40), dtype=bool)
    few[:, :20] = True
    for univ, live in ((few, 0), (all_, 40)):
        got = [
            EA._carry(ev, ev, 2, False, univ),
            X._paint(ev, 2, univ=univ),
            X._paint18(ev, np.isfinite(none), 2, univ=univ),
            X._carry23(ev, ev, 2, 0, univ=univ)[0],
        ]
        assert [int(np.isfinite(g[1]).sum()) for g in got] == [live] * 4


def test_a_filers_book_holds_only_stocks_that_are_members_by_then(monkeypatch):
    """OW1's skill, OW23's flows and OW46's book returns: nothing changes when the prices of
    two stocks that join only later are taken away."""
    import dataclasses

    from veyra.research import leak
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.r2 import institutional_holdings as H

    p, snap, fund = leak.synthetic(T=500, N=40, seed=1)
    member = p.member.copy()
    member[:480, :2] = False
    p = dataclasses.replace(p, member=member, primary=member.copy())

    def rows(q, last):
        rng = np.random.default_rng(q.toordinal())
        t = pl.DataFrame({"filer": np.repeat(np.arange(30), 40), "sid": p.ids * 30,
                          "shares": rng.uniform(1e3, 1e5, 1200), "value": np.ones(1200)})  # fmt: skip
        t = t.filter(pl.Series(rng.random(1200) < 0.6) | pl.col("sid").is_in(p.ids[:2]))
        return t.with_columns(known=pl.lit(H._ow1_snapshot(q)), accession=pl.lit("a"))

    adv = pl.DataFrame({"accession": ["a"], "hf": [True], "mf": [False], "raum": [1e9],
                        "hf_share": [1.0], "era": [False]})  # fmt: skip
    monkeypatch.setattr(H, "_ow1_rows", rows)
    monkeypatch.setattr(H, "_ow23_rows", rows)
    monkeypatch.setattr(H, "_ow46_rows", lambda q, last: (rows(q, last), rows(q, last).group_by(
        "filer", "known", "accession").agg(npos=pl.len(), aum13=pl.lit(1e8))))  # fmt: skip
    monkeypatch.setattr(H, "_ow23_adv", lambda last: adv.select("accession", "hf", "mf"))
    monkeypatch.setattr(H, "_ow46_adv", lambda last: adv)
    out = []
    for gone in (False, True):
        x = {}
        for k in ("close", "ret", "logp", "dv"):
            x[k] = np.array(getattr(p, k))
            if gone:
                x[k][:, :2] = np.nan
        q = dataclasses.replace(p, **x)
        cap = fund["mcap"].copy()
        cap[:, :2] = np.nan if gone else cap[:, :2]
        c = Ctx(q, fund={**fund, "mcap": cap}, snapshot=snap)
        for memo in (H._OW1_MEMO, H._OW23_MEMO, H._OW46_MEMO):
            memo.clear()
        fil = [f for f in H._ow23_base(q, c).fil if f is not None]
        out.append((
            H._ow1_base(q, c).rt.sort("filer", "j"),
            pl.concat(fil).sort("filer", "j"),
            H._ow46_hp(q, c, g="one")[:, 2:],
        ))  # fmt: skip
    (rt, fil, hp), (rt2, fil2, hp2) = out
    for a, b, cols in ((rt, rt2, ("rt", "rb")), (fil, fil2, ("fl", "aum0", "sellfrac"))):
        assert a.height == b.height > 0 and a[cols[0]].is_finite().any()
        for k in cols:
            np.testing.assert_allclose(a[k].to_numpy(), b[k].to_numpy(), rtol=1e-9)
    assert np.isfinite(hp).sum() > 1000
    np.testing.assert_allclose(hp, hp2, rtol=1e-9)
    for memo in (H._OW1_MEMO, H._OW23_MEMO, H._OW46_MEMO):
        memo.clear()


ITEMS_OF = {
    "def_rev": ("deferred_rev_cur", "deferred_rev_noncur", "deferred_rev", "revenue_ttm"),
    "tax": ("tax_expense_q", "assets"),
    "ca1": ("cfo_q", "buyback_q"),
    "ca14": ("cfo_q", "option_proceeds_q"),
    "fn5": ("dta_valuation_allowance", "assets"),
    "fn6": ("inv_raw", "inv_wip", "inv_fg", "cogs_ttm"),
    "fn7": ("receivables", "revenue_q"),
    "fn8": ("allowance_doubtful", "receivables", "warranty", "revenue_ttm"),
    "fn9": ("sga_q", "revenue_q"),
    "fn13": ("op_income_ttm", "assets", "current_liabilities", "cash"),
    "fn14": ("gross_profit_q", "revenue_q"),
    "org": ("sga_q", "assets"),
}


@pytest.mark.parametrize("name", ITEMS_OF)
def test_a_quarter_waits_for_no_part_that_is_still_to_come(name, monkeypatch):
    """The accounting ideas on small random firms, some values of which are first published a
    quarter or years late: what a day shows is the same whether or not the table holds what was
    published after it."""
    from veyra.research.alphas.dx import _fn_data as D
    from veyra.research.alphas.dx import fn_fund as A
    from veyra.research.alphas.dx import fn_fund2 as B
    from veyra.sec import fundamentals as F

    frame = {
        "def_rev": lambda: A._def_rev_frame(4), "tax": A._tax_frame,
        "ca1": lambda: B._ca1_frame(12), "ca14": lambda: B._ca14_frame(12), "fn5": B._fn5_frame,
        "fn6": lambda: B._fn6_frame(4), "fn7": B._fn7_frame, "fn8": lambda: B._fn8_frame(4),
        "fn9": lambda: B._fn9_frame(4), "fn13": lambda: B._fn13_frame(8).rename({"roic": "x"}),
        "fn14": lambda: B._gm_vol_frame(12), "org": lambda: B._org_frame(15),
    }[name]  # fmt: skip
    rng = np.random.default_rng(5)
    ends = pl.date_range(date(2010, 1, 31), date(2017, 10, 31), "3mo", eager=True).to_list()
    rows = []
    for firm in range(60):
        for item in ITEMS_OF[name]:
            for e in ends:
                if rng.random() < 0.15:
                    continue
                late = int(rng.choice([0, 0, 0, 0, 0, 0, 0, 0, 70, 365, 800]))
                rows.append((f"{firm:010d}", item, e, float(rng.uniform(1, 9)),
                             e + timedelta(days=40 + late)))  # fmt: skip
    t = pl.DataFrame(rows, schema=["cik", "item", "end", "value", "avail"], orient="row")

    def shown(rows, days):
        monkeypatch.setattr(D, "long_items", lambda items: rows.filter(pl.col("item").is_in(items)))
        f = frame().filter(pl.col("avail").is_not_null()).with_columns(
            pl.col("x").cast(pl.Float64).fill_null(float("nan")).alias("value"),
            pl.lit("x").alias("item"))  # fmt: skip
        return F.asof(f, "x", days, [[f"{k:010d}"] for k in range(60)])[0]

    days = np.arange(np.datetime64("2013-01-01"), np.datetime64("2016-01-01"), 15)
    full, seen = shown(t, days), 0
    for k in range(4, days.size, 8):
        cut = shown(t.filter(pl.col("avail") <= days[k].astype(object)), days[: k + 1])
        np.testing.assert_allclose(full[: k + 1], cut, rtol=1e-9, atol=1e-12)
        seen += int((np.isfinite(cut) & (cut != 0)).sum())
    assert seen > 300


def test_a_quarters_surprise_reads_no_quarter_published_later(monkeypatch):
    """EA15, EA17: one old quarter's figures are first published years later; until then the
    surprises are the same with and without them."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_earn as R

    p = _panel(T=2600, N=1, start="2007-01-02")
    monkeypatch.setattr(E, "with_security",
                        lambda df, cik_col="cik": df.with_columns(pl.lit(p.ids[0]).alias("security_id")))  # fmt: skip
    rng = np.random.default_rng(1)
    base = _ni_history(range(2005, 2017)).select("cik", "end", "avail")
    base = base.with_columns(
        pl.when(pl.col("end").is_between(date(2011, 6, 1), date(2011, 7, 31)))
        .then(pl.col("avail").dt.offset_by("3y")).otherwise(pl.col("avail")).alias("avail"))  # fmt: skip
    t = {k: base.with_columns(pl.Series("value", rng.uniform(1, 2, base.height)))
         for k in ("cfo_q", "assets", "gross_profit_q", "revenue_q")}  # fmt: skip
    cut = date(2014, 6, 1)
    k = int(np.searchsorted(p.dates, np.datetime64(cut)))
    for fn in (R.cfo_surprise_panel, R.gm_surprise_panel):
        monkeypatch.setattr(R, "fund", lambda item: t[item])
        full = fn(p)
        monkeypatch.setattr(R, "fund", lambda item: t[item].filter(pl.col("avail") <= cut))
        np.testing.assert_array_equal(full[:k], fn(p)[:k])
        assert np.isfinite(full[:k]).sum() > 8


def test_an_owners_class_counts_the_forms_public_by_then(monkeypatch):
    """IN2: a sale of 2013 reported in 2016 makes nobody an active or a routine trader before."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_insider as I

    def events(late):
        rows = [("1", "A", "S", date(y, 3 + y % 3, 10), date(y, 3 + y % 3, 12))
                for y in (2011, 2012, 2014, 2015, 2017)]  # fmt: skip
        rows.append(("1", "A", "S", date(2013, 9, 10), late))
        t = _lines(rows).with_row_index("accn").with_columns(
            pl.lit(1.0).alias("value"), pl.lit(False).alias("plan_fn"),
            pl.lit("D").alias("ownership"))  # fmt: skip
        monkeypatch.setattr(I, "lines", lambda codes, since_year=2005: t)
        monkeypatch.setattr(E, "with_security", lambda df, cik_col="cik": df)
        return sorted(I.opportunistic_trades()["trans_date"].dt.year().to_list())

    assert events(date(2013, 9, 12)) == [2014, 2015]
    assert events(date(2016, 6, 1)) == []

    # the third sale in the same month, reported late, does not take the class away before
    rows = [("1", "A", "S", date(y, m, 10), date(y, m, 12))
            for y in (2011, 2012, 2013) for m in (3, 8 + y - 2010)]  # fmt: skip
    rows += [("1", "A", "S", date(2014, 5, 10), date(2014, 5, 12))]
    for known, years in ((date(2013, 3, 12), []), (date(2015, 1, 5), [2014])):
        rows[4] = ("1", "A", "S", date(2013, 3, 10), known)
        t = _lines(rows).with_row_index("accn").with_columns(
            pl.lit(1.0).alias("value"), pl.lit(False).alias("plan_fn"),
            pl.lit("D").alias("ownership"))  # fmt: skip
        monkeypatch.setattr(I, "lines", lambda codes, since_year=2005, t=t: t)
        assert I.opportunistic_trades()["trans_date"].dt.year().to_list() == years


def test_a_quarters_holders_and_books_read_no_later_member(monkeypatch, tmp_path):
    """O5, O6, O7, O9: taking away the positions in stocks that join the universe only later
    changes no score of the others, not even where a filer holds nothing else."""
    from veyra.links import ownership
    from veyra.research.alphas.dx import _fl_own as O
    from veyra.research.alphas.rx import _own_build as b

    p = _panel(T=400, N=40)
    p.member[:, :10] = False
    p.member[390:, :10] = True
    quarters = [date(2015, 6, 30), date(2015, 9, 30), date(2015, 12, 31)]
    monkeypatch.setattr(ownership, "snapshot_date", lambda q: q + timedelta(days=47))
    monkeypatch.setattr(b, "LAST_PERIOD", quarters[-1])
    rng = np.random.default_rng(2)
    pos = pl.DataFrame({"filer_cik": np.repeat(np.arange(25), 120),
                        "security_id": np.tile(np.repeat(p.ids, 3), 25),
                        "period": quarters * 1000, "value": rng.uniform(1, 9, 3000)})  # fmt: skip
    pos = pos.filter(pl.Series(rng.random(3000) < 0.5))
    early = pl.col("security_id").is_in(p.ids[:10])
    pos = pos.filter(early | (pl.col("filer_cik") > 2) | (pl.col("period") != quarters[1]))
    fil = pos.group_by("filer_cik", "period").agg(
        pl.len().alias("npos"), pl.col("value").sum().alias("aum"))  # fmt: skip
    mc = pos.select("security_id", "period").unique().with_columns(pl.lit(100.0).alias("mcap"))
    monkeypatch.setattr(ownership, "quarter_mcaps", lambda: mc)
    monkeypatch.setattr(O.D, "_key", lambda p: "k")
    out = []
    for i, table in enumerate((pos, pos.filter(~early))):
        monkeypatch.setattr(b, "load", lambda t=table: (t, fil))
        monkeypatch.setattr(O.D, "ROOT", tmp_path / str(i))
        late = pl.col("security_id").is_in(p.ids[:10])
        got = [O.breadth_change(p), O.best_ideas(p, 3)]
        got = [x.filter(~late).sort("security_id", "period") for x in got]
        got.append(O.filer_quarter_returns(p, p.ret).sort("filer_cik", "period"))
        out.append(got)
    for x, y in zip(*out, strict=True):
        assert x.height >= 40
        assert x.select("period").equals(y.select("period"))
        v = [c for c, d in x.schema.items() if d.is_float()]
        np.testing.assert_allclose(x.select(v).to_numpy(), y.select(v).to_numpy(), rtol=1e-12)


def test_a_percentile_is_that_among_members():
    from veyra.research.alphas.dx.ev2_filing import pct_rank

    x = np.array([[1.0, 2.0, 3.0, 2.5, 9.0]])
    m = np.array([[True, True, True, False, False]])
    assert pct_rank(x, m)[0].tolist() == [0.0, 0.5, 1.0, 0.75, 1.0]
    assert pct_rank(x[:, :3], m[:, :3])[0].tolist() == [0.0, 0.5, 1.0]


def test_two_headlines_of_a_day_are_read_in_the_order_they_came(monkeypatch, tmp_path):
    """CA2: the amount is that of the first headline, in whatever order the table holds them."""
    from datetime import datetime

    from veyra.research.alphas.dx import fn_events as V

    n = pl.DataFrame({"id": [7, 3], "known": [date(2014, 12, 17)] * 2,
                      "published": [datetime(2014, 12, 17, 12, 1), datetime(2014, 12, 17, 12, 8)],
                      "channels": [["buybacks"]] * 2,
                      "title": ["Approves $10M Buyback Plan", "Announces $100M Buyback Plan"]})  # fmt: skip
    t = pl.DataFrame({"id": [3, 7], "security_id": ["A@1"] * 2, "n_tickers": [1, 1]})
    t.write_parquet(tmp_path / "t.parquet")
    monkeypatch.setattr(V, "NEWS", tmp_path / "n.parquet")
    monkeypatch.setattr(V, "NEWS_TICKERS", tmp_path / "t.parquet")
    for x in (n, n.reverse()):
        x.write_parquet(tmp_path / "n.parquet")
        assert V.buyback_events()["amount"].to_list() == [1e7]


def test_two_years_filed_on_one_day_stay_in_order(monkeypatch):
    """TX13: annual reports of 2004 and 2005 filed together (United Rentals, March 2006)."""
    from veyra.research.alphas.dx import fn_text as X

    t = pl.DataFrame({"cik": ["1"] * 3, "accn": ["c", "a", "b"], "n": ["12,000", "10,000", "11,000"],
                      "period": [date(2006, 12, 31), date(2005, 12, 31), date(2004, 12, 31)],
                      "known": [date(2007, 2, 27), date(2006, 3, 31), date(2006, 3, 31)]})  # fmt: skip
    for x in (t, t.reverse()):
        monkeypatch.setattr(X, "_scan_text", lambda *a, x=x: x)
        e = X._employees(2007).filter(pl.col("x").is_not_null()).sort("known", "period")
        assert e["period"].dt.year().to_list() == [2005, 2006]
        np.testing.assert_allclose(e["x"].to_numpy(), -np.log([10 / 11, 12 / 10]))


def test_two_filings_of_a_day_are_laid_in_a_fixed_order(monkeypatch, tmp_path):
    """TX11: LILAK's two annual reports of 15 February 2018, in whatever order the units lie."""
    from veyra.research.alphas.dx import tx_llm as X

    n = 12
    u = pl.DataFrame({"uid": [f"a{i:02d}:1:0" for i in range(n)], "security_id": ["A@1"] * n,
                      "known": [date(2018, 2, 15)] * n, "text": [""] * n})  # fmt: skip
    item = {"specific": True, "happened": True}
    monkeypatch.setattr(X.T, "units_path", lambda name: tmp_path / "u.parquet")
    monkeypatch.setattr(X.llm, "done", lambda task: {
        f"a{i:02d}:1:0": {"parsed": {"items": [item] * i}} for i in range(n)})  # fmt: skip
    for x in (u, u.reverse(), u.sample(fraction=1.0, shuffle=True, seed=1)):
        x.write_parquet(tmp_path / "u.parquet")
        got = X.events(SimpleNamespace(name="risk_new"), X._specific_happened)["x"].to_list()
        assert got == [-float(np.log1p(i)) for i in range(n)]


def test_a_release_is_matched_with_the_quarter_public_first(monkeypatch):
    """EA13: a late filer reports its year on 14 April; the March quarter's report comes in
    May and says nothing about that release."""
    from veyra.research.alphas.dx import _ev_earn as R

    q = pl.DataFrame({"cik": ["1"] * 2, "end": [date(2019, 12, 31), date(2020, 3, 31)],
                      "value": [-0.04, 0.0], "filed": [date(2020, 4, 14), date(2020, 5, 15)],
                      "avail": [date(2020, 4, 15), date(2020, 5, 16)]})  # fmt: skip
    e = pl.DataFrame({"benzinga_id": ["x"], "cik": ["1"], "date": [date(2020, 4, 13)]})
    for t in (q, q.reverse(), q.head(1)):
        monkeypatch.setattr(R, "fund", lambda item, t=t: t)
        assert R.gaap_match(e)["gaap"].to_list() == [-0.04]


def test_a_filing_of_the_evening_belongs_to_the_next_session(monkeypatch, tmp_path):
    """F9: Spirit's convertible of 6 May 2020, filed at 21:52, is unknown at that day's close."""
    from datetime import datetime

    from veyra.research.alphas.dx import fl_events as V

    p = _panel(T=30, N=3, start="2020-05-01")
    ts = [datetime(2020, 5, 7, 1, 52), datetime(2020, 5, 7, 11, 30), datetime(2020, 5, 11, 21, 0)]
    e = pl.DataFrame({"security_id": p.ids, "security": ["convertible"] * 3, "ts": ts})
    e.with_columns(pl.col("ts").dt.replace_time_zone("UTC")).write_parquet(tmp_path / "e.parquet")
    monkeypatch.setattr(V, "f9_cache", lambda: tmp_path / "e.parquet")
    monkeypatch.setattr(V.E, "require_through", lambda *a, **k: None)
    monkeypatch.setattr(V.D, "cached", lambda p, name, fn: fn())
    r, c = np.nonzero(V.convertible_events(p))
    days = dict(zip(c.tolist(), p.dates[r].astype(str), strict=True))
    assert days == {0: "2020-05-07", 1: "2020-05-07", 2: "2020-05-12"}


def test_no_alpha_multiplies_an_hour_of_8_bits():
    """``dt.hour() * 60`` wraps around at 127."""
    src = Path(__file__).parents[1] / "src" / "veyra"
    bad = re.compile(r"dt\.(hour|minute|second|month|day)\(\)\s*\*")
    assert [f.name for f in src.rglob("*.py") if bad.search(f.read_text(encoding="utf-8"))] == []


def test_a_broker_is_not_judged_on_stocks_that_join_later():
    """AN57: the panel holds a stock's column because it joins the universe one day."""
    from veyra.research.alphas.r2 import analyst_actions as A

    p = _panel(T=120, N=2)
    p.member[:60, 1] = False
    k = np.arange(5, 95)
    it = pl.DataFrame({"broker": ["b"] * 90, "k": k, "col": k % 2, "cc": k % 2, "a": [1] * 90},
                      schema_overrides={"k": pl.Int64, "a": pl.Int8})  # fmt: skip
    c = SimpleNamespace(p=p, _cache={"r2an_it": it, "r2an_ar": None})
    c.get = lambda name, f: np.full((120, 2), 0.01, np.float32)
    y = A._g8_rc_events(c, h=5)["y"].to_numpy()
    counted = p.member[k, k % 2]
    assert np.isfinite(y).tolist() == counted.tolist() and not counted.all()
    n = np.array([(counted & (k < t)).sum() for t in range(120)])
    np.testing.assert_array_equal(A._g8_elig(c, W=200)[:, 0], n >= 30)


def test_a_declared_dividend_belongs_to_the_holder_of_the_day_it_was_declared(
    monkeypatch, tmp_path
):
    """FL91: that the company is gone by the ex-date is not known when it declares."""
    from veyra.clean import identity
    from veyra.research.alphas.r2 import filings_events as V

    p = _panel(T=250, N=3)
    day = p.dates.astype("datetime64[D]").astype(object)
    pl.DataFrame({
        "ticker": ["A", "B", "C"], "ex_dividend_date": [str(day[120])] * 3,
        "declaration_date": [str(day[50]), str(day[50]), str(day[119])],
        "cash_amount": [1.0] * 3, "currency": ["USD"] * 3,
    }).write_parquet(tmp_path / "d.parquet")  # fmt: skip
    monkeypatch.setattr(V, "_FL91_DIVS", tmp_path / "d.parquet")
    spans = pl.DataFrame({
        "security_id": p.ids, "ticker": ["A", "B", "C"], "start_date": [day[0], day[0], day[120]],
        "end_date": [day[249], day[60], day[249]],
    })  # fmt: skip
    monkeypatch.setattr(identity, "load_ticker_map", lambda *a, **k: spans)
    r = V._fl91_records(p)
    assert dict(r.select("col", "known").iter_rows()) == {0: 51, 1: 51, 2: 120}


def test_silence_is_ranked_among_members(monkeypatch):
    """FL31: a stock that joins the universe later takes no place in today's ranks."""
    from veyra.research.alphas.r2 import filings_events as V

    p = _panel(T=1200, N=3)
    p.member[:, 2] = False
    x = np.zeros((1200, 3), np.float32)
    x[::40] = 1.0
    c = SimpleNamespace(p=p)
    monkeypatch.setattr(V, "_fl31_x", lambda p, c, kind="vol": x)
    monkeypatch.setattr(V, "_fl31_hist", lambda p, c: np.ones((1200, 3), bool))
    monkeypatch.setattr(V, "_fl31_silence", lambda p, c, **k: -np.ones((1200, 3), np.float32))
    s = V._fl31_sil_g(p, c)
    assert np.isfinite(s[-1]).tolist() == [True, True, False]


def test_no_rank_over_every_column_of_the_panel():
    """Ranks are taken among members: the panel's other columns joined the universe later.
    (``_pa27_blend`` ranks scores of members only.)"""
    src = Path(__file__).parents[1] / "src" / "veyra" / "research" / "alphas"
    bare = re.compile(r"ops\.cs_rank\(\w+\)")
    found = [f"{f.name}: {m.group()}" for f in sorted(src.rglob("*.py"))
             for m in bare.finditer(f.read_text(encoding="utf-8"))]  # fmt: skip
    assert found == ["px_stat_arb.py: ops.cs_rank(a)", "px_stat_arb.py: ops.cs_rank(b)"]


def test_an_activist_is_not_judged_on_stocks_that_join_later(monkeypatch, tmp_path):
    """OW73: a filer's record counts campaigns on stocks of the universe at that time."""
    from veyra.research.alphas.r2 import institutional_holdings as H

    p = _panel(T=300, N=2)
    p.member[:100, 1] = False
    day = p.dates.astype("datetime64[D]").astype(object)
    at = [(0, 10), (1, 20), (1, 110)]
    n = len(at)
    pl.DataFrame({
        "security_id": [p.ids[j] for j, _ in at], "accn": [f"a{i}" for i in range(n)],
        "schedule": ["13D"] * n, "amendment": [False] * n, "known": [day[k] for _, k in at],
        "subject_cik": [str(j) for j, _ in at], "filer_cik": ["f"] * n, "percent": [6.0] * n,
        "percent_last": [6.0] * n, "below5": [False] * n, "flag_deal": [False] * n,
        **{x: [False] * n for x in H._OW67_ACTFLAGS},
    }).write_parquet(tmp_path / "s.parquet")  # fmt: skip
    monkeypatch.setattr(H, "_OW67_STAKES", tmp_path / "s.parquet")
    monkeypatch.setattr(H, "_OW73_MEMO", {})
    monkeypatch.setattr(H, "_ow73_ar", lambda p, c: np.full((300, 2), 0.01, np.float32))
    out = H._ow73_camps(p, None)
    assert out["k"].tolist() == [10, 110] and out["subj"].tolist() == ["0", "1"]


def test_the_median_staleness_is_that_of_members(monkeypatch):
    """NW73 ``cen``: a stock that joins the universe later does not move the median."""
    from veyra.research.alphas.r2 import news as W

    sv = np.tile(np.float32([0.2, 0.4, 0.9]), (6, 1))
    univ = np.ones((6, 3), bool)
    univ[:, 2] = False
    monkeypatch.setattr(W, "_z", lambda c: np.ones((6, 3), np.float32))
    monkeypatch.setattr(W, "_nw73_day", lambda c, st: sv)
    monkeypatch.setattr(W, "_ernx", lambda c: np.zeros((6, 3), bool))
    monkeypatch.setattr(W, "_events", lambda v, m, H, start, shape: v)
    monkeypatch.setattr(W, "_min_live", lambda c, s: s)
    s = W._nw73(SimpleNamespace(univ=univ), form="cen")
    np.testing.assert_allclose(s[0, :2], [0.1, -0.1], atol=1e-6)
