"""Tests for the firm graph (veyra.links), on synthetic data only."""

from __future__ import annotations

import lzma
import struct
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.links import common, customers, graph, hp, news, ownership, rdata, sic

# --------------------------------------------------------------------------------------------
# fixtures
# --------------------------------------------------------------------------------------------

SC = pl.DataFrame({
    "security_id": ["A@1", "B@1", "C@1", "GOOG@1", "GOOGL@1", "S@1"],
    "cik": ["0000000001", "0000000002", "0000000003", "0000000009", "0000000009", "0000000005"],
    "months": [100] * 6,
    "first": [date(2004, 1, 30)] * 6,
    "last": [date(2026, 11, 30)] * 6,
    "names": [["ALPHA CORP"], ["BETA INC"], ["GAMMA CO"], ["GOOGLE INC"], ["GOOGLE INC"],
              ["SUPPLIER INC"]],
    "master": [True] * 6,
}).with_columns(pl.col("cik").cast(pl.Int64).alias("cik_int"))  # fmt: skip


@pytest.fixture(autouse=True)
def _no_disk(monkeypatch):
    monkeypatch.setattr(common, "security_ciks", lambda: SC)
    monkeypatch.setattr(common, "ever_members", lambda: sorted(SC["security_id"].to_list()))
    graph.clear_cache()


# --------------------------------------------------------------------------------------------
# common
# --------------------------------------------------------------------------------------------


def test_dates():
    assert common.session_after(date(2015, 7, 2)) == date(2015, 7, 6)  # July 3 holiday
    assert common.on_or_after(date(2016, 7, 2)) == date(2016, 7, 5)
    assert common.add_months(date(2015, 1, 31), 1) == date(2015, 2, 28)
    assert common.add_months(date(2015, 1, 31), -12) == date(2014, 1, 31)


def test_finish_drops_same_company_and_ranks():
    e = pl.DataFrame({
        "src_id": ["GOOG@1", "GOOG@1", "GOOG@1", "A@1"],
        "dst_id": ["GOOGL@1", "A@1", "B@1", "A@1"],
        "weight": [5.0, 1.0, 2.0, 9.0],
        "period": [date(2015, 1, 31)] * 4,
        "known": [date(2015, 2, 2)] * 4,
    })  # fmt: skip
    out = common.finish(e, k=1)
    assert out.select("src_id", "dst_id", "rank").rows() == [("GOOG@1", "B@1", 1)]


# --------------------------------------------------------------------------------------------
# news co-mentions
# --------------------------------------------------------------------------------------------


def _tickers(rows):
    return pl.DataFrame(rows, schema=["id", "security_id", "known"], orient="row")


def test_article_pairs_weights_and_cap():
    d = date(2015, 3, 2)
    rows = [
        (1, "A@1", d),
        (1, "B@1", d),  # pair: weight 1
        (2, "A@1", d),
        (2, "B@1", d),
        (2, "C@1", d),
        (2, None, d),  # n=3 -> 1/2
        (3, "A@1", d),
    ]  # single ticker
    rows += [(4, f"X{i}@1", d) for i in range(6)]  # 6 tickers: a list, skipped
    rows += [(5, "A@1", d), (5, "A@1", d), (5, "C@1", d)]  # duplicate tag counts once
    p = news.article_pairs(_tickers(rows))
    w = {(r["id"], r["a"], r["b"]): r["w"] for r in p.iter_rows(named=True)}
    assert w[(1, "A@1", "B@1")] == 1.0
    assert w[(2, "A@1", "C@1")] == 0.5 and w[(2, "B@1", "C@1")] == 0.5
    assert w[(5, "A@1", "C@1")] == 1.0
    assert not any(i in (3, 4) for i, _, _ in w)


def test_window_edges_rolls_12_months():
    rows = [(1, "A@1", date(2014, 1, 15)), (1, "B@1", date(2014, 1, 15)),
            (2, "A@1", date(2015, 1, 15)), (2, "B@1", date(2015, 1, 15)),
            (3, "B@1", date(2015, 1, 20)), (3, "C@1", date(2015, 1, 20))]  # fmt: skip
    mon = news.monthly(news.article_pairs(_tickers(rows)))
    e14 = news.window_edges(mon, date(2014, 12, 31), None)
    assert e14.filter(pl.col("src_id") == "A@1")["weight"].to_list() == [1.0]
    e15 = news.window_edges(mon, date(2015, 1, 31), None)
    ab = e15.filter((pl.col("src_id") == "A@1") & (pl.col("dst_id") == "B@1"))
    assert ab["weight"].item() == 1.0  # the January 2014 article left the window
    b = e15.filter(pl.col("src_id") == "B@1").sort("dst_id")
    assert b["share"].to_list() == [0.5, 0.5]
    # pmi: w_ab * W / (w_a * w_b) = 1 * 4 / (1 * 2)
    assert ab["pmi"].item() == pytest.approx(np.log(2.0))


# --------------------------------------------------------------------------------------------
# 13F common ownership
# --------------------------------------------------------------------------------------------


def test_snapshot_date():
    # 2015-03-31 + 45 days = Friday 2015-05-15 -> known Monday 18th -> one more session
    assert ownership.snapshot_date(date(2015, 3, 31)) == date(2015, 5, 19)


def _hrows(rows):
    cols = ["filer_cik", "period", "known", "accession", "amendment_type", "security_id",
            "shares", "value", "put_call", "suspect"]  # fmt: skip
    return pl.DataFrame(rows, schema=cols, orient="row").lazy()


def test_effective_rows_restatement_and_new_holdings():
    q, k1, k2, k3 = date(2015, 3, 31), date(2015, 5, 1), date(2015, 5, 10), date(2015, 8, 1)
    rows = [
        (1, q, k1, "orig", None, "A@1", 10.0, 100.0, None, False),
        (1, q, k2, "rest", "RESTATEMENT", "B@1", 10.0, 50.0, None, False),
        (1, q, k3, "late", "NEW HOLDINGS", "C@1", 10.0, 70.0, None, False),
    ]
    got = ownership.effective_rows(_hrows(rows), date(2015, 5, 19)).collect()
    assert got["accession"].to_list() == ["rest"]  # restatement replaces, late add unseen
    got = ownership.effective_rows(_hrows(rows), date(2015, 9, 1)).collect()
    assert sorted(got["accession"].to_list()) == ["late", "rest"]


def test_positions_drop_options_and_suspect():
    q, k = date(2015, 3, 31), date(2015, 5, 1)
    rows = [
        (1, q, k, "a1", None, "A@1", 10.0, 100.0, None, False),
        (1, q, k, "a1", None, "A@1", 5.0, 50.0, None, False),  # second manager: summed
        (1, q, k, "a1", None, "B@1", 10.0, 999.0, "CALL", False),
        (1, q, k, "a1", None, "C@1", 10.0, 999.0, None, True),
    ]
    pos = ownership.positions(_hrows(rows), q, date(2015, 5, 19))
    assert pos.select("security_id", "value").rows() == [("A@1", 150.0)]


def test_quarter_edges_fcap():
    pos = pl.DataFrame({
        "filer_cik": [1, 1, 2, 2, 3],
        "security_id": ["A@1", "B@1", "A@1", "C@1", "B@1"],
        "value": [10.0, 20.0, 5.0, 5.0, 7.0],
        "shares": [1.0] * 5,
    })  # fmt: skip
    mc = pl.DataFrame({"security_id": ["A@1", "B@1", "C@1"], "mcap": [100.0, 200.0, 50.0]})
    e = ownership.quarter_edges(pos, mc, max_positions=None)
    w = {(r["src_id"], r["dst_id"]): r for r in e.iter_rows(named=True)}
    assert w[("A@1", "B@1")]["weight"] == pytest.approx((10 + 20) / 300)  # filer 1 only
    assert w[("B@1", "A@1")]["weight"] == pytest.approx(30 / 300)
    assert w[("A@1", "C@1")]["weight"] == pytest.approx(10 / 150)
    assert ("B@1", "C@1") not in w
    assert w[("A@1", "B@1")]["n_common"] == 1
    # cosine of ownership vectors: A = (.1, .05, 0), B = (.1, 0, .035)
    a, b = np.array([0.1, 0.05, 0]), np.array([0.1, 0, 0.035])
    assert w[("A@1", "B@1")]["cos"] == pytest.approx(a @ b / np.linalg.norm(a) / np.linalg.norm(b),
                                                     rel=1e-5)  # fmt: skip
    # a filer above the position cap is ignored
    e2 = ownership.quarter_edges(pos, mc, max_positions=1)
    assert e2.is_empty()


def test_mcap_proxy():
    ids = [f"S{i}@1" for i in range(21)]
    pos = pl.DataFrame({"filer_cik": [1] * 21, "security_id": ids,
                        "value": [10.0] * 20 + [30.0], "shares": [1.0] * 21})  # fmt: skip
    mc = pl.DataFrame({"security_id": ids[:20], "mcap": [100.0] * 20})
    out = ownership.with_mcap(pos, mc).filter(pl.col("security_id") == "S20@1")
    assert out["mcap"].item() == pytest.approx(300.0) and out["mcap_proxy"].item()


def test_the_ratio_of_a_quarter_is_that_of_its_members(monkeypatch):
    """The 13F share of the securities that join in 2020 (90%) is not in a 2016 estimate."""
    old, new = [f"O{i}@1" for i in range(30)], [f"N{i}@1" for i in range(30)]
    m = pl.DataFrame({"security_id": old + old + new,
                      "formation_date": [date(2015, 1, 30)] * 30 + [date(2020, 1, 31)] * 60})  # fmt: skip
    monkeypatch.setattr(common, "members", lambda: m)
    monkeypatch.setattr(ownership, "snapshot_date", lambda q: q + timedelta(days=47))
    pos = pl.DataFrame({"security_id": [*old, *new, "X@1"],
                        "value": [50.0] * 30 + [90.0] * 30 + [70.0]})  # fmt: skip
    mc = pl.DataFrame({"security_id": old + new, "mcap": [100.0] * 60})
    seen = ownership.members_by(ownership.snapshot_date(date(2016, 3, 31)))
    assert seen == set(old)
    x = ownership.with_mcap(pos, mc, seen).filter(pl.col("security_id") == "X@1")
    assert x["mcap"][0] == pytest.approx(70 / 0.5) and x["mcap_proxy"][0]


def test_holdings_sources_xml_wins(tmp_path):
    q1, q2 = date(2012, 12, 31), date(2013, 6, 30)
    base = {"filer_cik": [1], "known": [date(2013, 8, 20)], "accession": ["x"],
            "security_id": ["A@1"], "shares": [1], "value": [1.0], "put_call": [None],
            "suspect": [False]}  # fmt: skip
    xml = pl.DataFrame({**base, "period": [q2], "amendment_type": [None]})
    txt = pl.DataFrame({**base, "period": [q2]}).vstack(pl.DataFrame({**base, "period": [q1]}))
    xml.write_parquet(tmp_path / "x.parquet")
    txt.write_parquet(tmp_path / "t.parquet")
    got = ownership.holdings_sources([tmp_path / "x.parquet", tmp_path / "t.parquet"]).collect()
    assert sorted(got["period"].to_list()) == [q1, q2]


def test_holdings_sources_majority_table_wins(tmp_path):
    """A few late-filed XML rows for a text-era period must not displace the text quarter."""
    q1, q2 = date(2012, 12, 31), date(2013, 6, 30)
    base = {"filer_cik": [1], "known": [date(2013, 8, 20)], "accession": ["x"],
            "security_id": ["A@1"], "shares": [1], "value": [1.0], "put_call": [None],
            "suspect": [False]}  # fmt: skip
    xml = pl.concat([pl.DataFrame({**base, "period": [q], "amendment_type": [None]})
                     for q in (q1, q2, q2)])  # fmt: skip
    txt = pl.concat([pl.DataFrame({**base, "period": [q1], "value": [float(v)]}) for v in (2, 3)])
    xml.write_parquet(tmp_path / "x.parquet")
    txt.write_parquet(tmp_path / "t.parquet")
    got = ownership.holdings_sources([tmp_path / "x.parquet", tmp_path / "t.parquet"]).collect()
    assert got.filter(pl.col("period") == q1)["value"].sort().to_list() == [2.0, 3.0]
    assert got.filter(pl.col("period") == q2).height == 2


def test_mcap_proxy_without_xbrl_caps():
    """No security has a market cap (pre-XBRL): fall back to 13F value / INST_SHARE."""
    pos = pl.DataFrame({"filer_cik": [1, 1], "security_id": ["A@1", "B@1"],
                        "value": [7.0, 14.0], "shares": [1.0, 1.0]})  # fmt: skip
    mc = pl.DataFrame({"security_id": [], "mcap": []},
                      schema={"security_id": pl.String, "mcap": pl.Float64})  # fmt: skip
    out = ownership.with_mcap(pos, mc).sort("security_id")
    assert out["mcap"].to_list() == pytest.approx([10.0, 20.0])
    assert out["mcap_proxy"].all()


# --------------------------------------------------------------------------------------------
# SIC
# --------------------------------------------------------------------------------------------


def test_sic_levels():
    f, s = date(2015, 1, 30), date(2015, 2, 2)
    ms = pl.DataFrame({
        "formation_date": [f] * 4, "effective_start": [s] * 4,
        "security_id": ["A@1", "B@1", "C@1", "S@1"], "sic": ["2834", "2834", "2836", "7372"],
        "sic_source": ["pit"] * 4, "adv": [1.0, 2.0, 3.0, 4.0],
    })  # fmt: skip
    e = sic.edges_from_sics(ms)
    # equal weights rank by the peer's dollar volume
    ranked = common.top_k(e.filter(pl.col("src_id") == "B@1").with_columns(
        pl.lit(1.0).alias("weight")), None)  # fmt: skip
    assert ranked["dst_id"].to_list() == ["C@1", "A@1"]
    lv = {(r["src_id"], r["dst_id"]): r["level"] for r in e.iter_rows(named=True)}
    assert lv[("A@1", "B@1")] == 4 and lv[("A@1", "C@1")] == 3
    assert not any("S@1" in k for k in lv)
    assert e["known"].unique().to_list() == [s]


# --------------------------------------------------------------------------------------------
# Hoberg-Phillips
# --------------------------------------------------------------------------------------------


def test_hp_bridge_and_known():
    links = pl.DataFrame({"gvkey": [11, 22, 33], "cik_int": [1, 2, 3],
                          "first_date": [date(1995, 1, 1), date(1995, 1, 1), date(2018, 1, 1)],
                          "last_date": [date(2025, 1, 1), date(2010, 3, 1), date(2025, 1, 1)]})  # fmt: skip
    br = hp.bridge([2009, 2015], links, SC)
    got = set(br.select("year", "gvkey", "security_id").iter_rows())
    assert (2009, 22, "B@1") in got and (2015, 22, "B@1") not in got  # link ended 2010
    assert (2015, 33, "C@1") not in got  # link starts 2018
    tnic = pl.DataFrame({"year": [2015, 2015, 2015], "gvkey1": [11, 11, 11],
                         "gvkey2": [11, 22, 33], "score": [1.0, 0.2, 0.1]})  # fmt: skip
    e = hp.tnic_edges(tnic, hp.bridge([2015], links, SC), None)
    assert e.is_empty()  # no partner bridged in 2015
    assert hp.known_for_year(2015) == date(2016, 7, 1)
    assert hp.known_for_year(2016) == date(2017, 7, 3)  # July 1 2017 is a Saturday


# --------------------------------------------------------------------------------------------
# R data reader
# --------------------------------------------------------------------------------------------


def _xdr_frame() -> bytes:
    """A two-row data.frame(gvkey = c("001690", NA), cik = c(320193L, 5L),
    d = as.Date(c("2000-01-01", NA))) as R would serialise it in an .rda file."""

    def i(v):
        return struct.pack(">i", v)

    def chars(s):
        if s is None:
            return i(9) + i(-1)
        b = s.encode()
        return i(0x00040009) + i(len(b)) + b

    def sym(s):
        return i(1) + chars(s)

    def strs(vals):
        return i(16) + i(len(vals)) + b"".join(chars(v) for v in vals)

    def attr_list(pairs):  # pairlist with tags
        out = b""
        for k, v in pairs:
            out += i(2 | (1 << 10)) + sym(k) + v
        return out + i(254)

    gv = strs(["001690", None])
    ck = i(13) + i(2) + i(320193) + i(5)
    dd = (i(14 | (1 << 8) | (1 << 9)) + i(2) + struct.pack(">d", 10957.0)
          + struct.pack(">Q", 0x7FF00000000007A2) + attr_list([("class", strs(["Date"]))]))  # fmt: skip
    rown = i(13) + i(2) + i(-(2**31)) + i(-2)
    df = (i(19 | (1 << 8) | (1 << 9)) + i(3) + gv + ck + dd + attr_list(
        [("names", strs(["gvkey", "cik", "d"])), ("row.names", rown),
         ("class", strs(["data.frame"]))]))  # fmt: skip
    body = b"X\n" + i(3) + i(0x040402) + i(0x030500) + i(5) + b"UTF-8"
    body += attr_list([("gvkey_ciks", df)])
    return b"RDX3\n" + body


def test_rdata_reader(tmp_path):
    p = tmp_path / "x.rda"
    p.write_bytes(lzma.compress(_xdr_frame()))
    obj = rdata.read(p)["gvkey_ciks"]
    cols = rdata.to_columns(obj)
    assert cols["gvkey"] == ["001690", None]
    assert cols["cik"] == [320193, 5]
    assert cols["d"] == [date(2000, 1, 1), None]


# --------------------------------------------------------------------------------------------
# customers
# --------------------------------------------------------------------------------------------

CANDS = pl.DataFrame({
    "security_id": ["WMT@1", "HD@1", "T@1", "AAPL@1", "APLH@1", "B@1", "SO@1"],
    "name": ["WAL MART STORES INC", "HOME DEPOT INC", "AT&T INC.", "APPLE INC",
             "APPLIED HEALTH CORP", "BETA INC", "SOUTHERN CO"],
    "first_date": [date(2004, 1, 2)] * 5 + [date(2016, 1, 4), date(2004, 1, 2)],
    "last_date": [date(2026, 12, 1)] * 7,
    "company": ["10", "11", "12", "13", "14", "2", "15"],
})  # fmt: skip


def test_match_names():
    q = pl.DataFrame({
        "customer": ["Wal-Mart Stores, Inc.", "Walmart", "The Home Depot", "AT&T",
                     "Apple", "U.S. Government", "Customer A", "Beta Inc.", "Unknown Widgets",
                     "Southern Wine and Spirits"],
        "on": [date(2015, 12, 31)] * 10,
    })  # fmt: skip
    m = customers.match_names(q, CANDS)
    got = {r["customer"]: (r["status"], r["security_ids"]) for r in m.iter_rows(named=True)}
    assert got["Wal-Mart Stores, Inc."] == ("matched", ["WMT@1"])
    assert got["Walmart"] == ("matched", ["WMT@1"])
    assert got["The Home Depot"] == ("matched", ["HD@1"])
    assert got["AT&T"] == ("matched", ["T@1"])
    assert got["Apple"] == ("matched", ["AAPL@1"])
    assert got["U.S. Government"][0] == "not_company"
    assert got["Customer A"][0] == "not_company"
    assert got["Beta Inc."][0] == "no_match"  # BETA listed only from 2016
    assert got["Unknown Widgets"][0] == "no_match"
    assert got["Southern Wine and Spirits"][0] == "no_match"  # not Southern Co


def test_customer_edges():
    raw = pl.DataFrame({
        "cik": ["0000000005", "0000000005", "0000000005"],
        "fiscal_year": [2015, 2015, 2015],
        "customer_name": ["Wal-Mart Stores, Inc.", "Home Depot", "Customer B"],
        "percent": [22.0, None, 12.0],
        "accn": ["x", "x", "x"],
        "known": [date(2016, 2, 20), date(2016, 2, 20), date(2016, 2, 20)],
    })  # fmt: skip
    e, m = customers.edges_from(raw, CANDS)
    rows = {r["dst_id"]: r for r in e.iter_rows(named=True)}
    assert set(rows) == {"WMT@1", "HD@1"}
    assert rows["WMT@1"]["src_id"] == "S@1" and rows["WMT@1"]["weight"] == pytest.approx(0.22)
    assert rows["HD@1"]["pct_imputed"] and rows["HD@1"]["weight"] == pytest.approx(0.10)
    assert rows["WMT@1"]["period"] == date(2015, 12, 31)


# --------------------------------------------------------------------------------------------
# neighbour queries
# --------------------------------------------------------------------------------------------


def _fake_graph(monkeypatch):
    p1, p2 = date(2015, 1, 31), date(2015, 2, 28)
    e = pl.DataFrame({
        "src_id": ["A@1", "A@1", "A@1", "A@1"],
        "dst_id": ["B@1", "C@1", "S@1", "B@1"],
        "weight": [3.0, 2.0, 9.0, 1.0],
        "period": [p1, p1, p1, p2],
        "known": [date(2015, 2, 2), date(2015, 2, 2), date(2015, 2, 2), date(2015, 3, 2)],
        "rank": [2, 3, 1, 1],
    })  # fmt: skip
    monkeypatch.setattr(graph, "_edges", lambda kind: e)
    monkeypatch.setattr(graph, "_member_sets", lambda: {
        date(2015, 1, 30): frozenset({"A@1", "B@1", "C@1"}),
        date(2015, 2, 27): frozenset({"A@1", "B@1", "C@1", "S@1"}),
    })  # fmt: skip


def test_neighbors_point_in_time(monkeypatch):
    _fake_graph(monkeypatch)
    n = graph.neighbors(date(2015, 2, 27), "news_bz", k=5)
    # February 2015: January's window, S is not a member yet, ranks recomputed
    assert n.select("dst_id", "rank").rows() == [("B@1", 1), ("C@1", 2)]
    n = graph.neighbors(date(2015, 3, 2), "news_bz", k=5)
    assert n["dst_id"].to_list() == ["B@1"] and n["period"][0] == date(2015, 2, 28)
    assert graph.neighbors(date(2015, 1, 30), "news_bz").is_empty()
    assert graph.neighbors(date(2015, 6, 1), "news_bz").is_empty()  # stale


def test_combined_and_adjacency(monkeypatch):
    _fake_graph(monkeypatch)
    c = graph.combined(date(2015, 2, 27), kinds=("news_bz", "sic"), k=None)
    # same graph twice: each kind normalised per source then summed
    w = dict(zip(c["dst_id"].to_list(), c["weight"].to_list(), strict=True))
    assert w["B@1"] == pytest.approx(2 * 3 / 5) and w["C@1"] == pytest.approx(2 * 2 / 5)
    assert c["n_kinds"].to_list() == [2, 2]
    a = graph.adjacency(date(2015, 2, 27), "news_bz", ["A@1", "B@1", "C@1"])
    assert a[0].tolist() == pytest.approx([0, 0.6, 0.4]) and a[1].sum() == 0


def test_customer_neighbors_use_each_suppliers_own_fiscal_year(monkeypatch):
    e = pl.DataFrame({
        "src_id": ["A@1", "A@1", "B@1", "C@1"],
        "dst_id": ["X@1", "Y@1", "X@1", "X@1"],
        "weight": [0.2, 0.3, 0.4, 0.5],
        "period": [date(2013, 12, 31), date(2014, 12, 31), date(2014, 6, 30), date(2012, 6, 30)],
        "known": [date(2014, 3, 3), date(2015, 3, 2), date(2014, 9, 2), date(2012, 9, 4)],
        "rank": [1, 1, 1, 1],
    })  # fmt: skip
    rev = e.rename({"src_id": "dst_id", "dst_id": "src_id"})
    monkeypatch.setattr(graph, "_edges", lambda kind: rev if kind == "supplier" else e)
    mem = frozenset({"A@1", "B@1", "C@1", "X@1", "Y@1"})
    monkeypatch.setattr(graph, "_member_sets", lambda: {date(2014, 1, 31): mem})

    def edges(asof, kind):
        n = graph.neighbors(asof, kind, k=None)
        return sorted(n.select("src_id", "dst_id").rows())

    # C's last disclosure is stale; A still has its 2013 customer, B its June 2014 one
    assert edges(date(2015, 2, 27), "customer") == [("A@1", "X@1"), ("B@1", "X@1")]
    assert edges(date(2015, 3, 2), "customer") == [("A@1", "Y@1"), ("B@1", "X@1")]
    assert edges(date(2015, 3, 2), "supplier") == [("X@1", "B@1"), ("Y@1", "A@1")]


# market caps of the edges: a table on disk, past the seal too

Q23, Q24, Q26 = date(2023, 12, 31), date(2024, 3, 31), date(2026, 9, 30)


@pytest.fixture
def own13f(tmp_path, monkeypatch):
    """A 13F table of three quarters (one filer, 30 names) and an empty links folder."""
    ids = [f"N{i:02d}@1" for i in range(30)]
    rows = [(1, q, date(q.year + q.month // 12, q.month % 12 + 1, 20), f"a{q}", None, s, 1.0, 50.0,
             None, False) for q in (Q23, Q24, Q26) for s in ids]  # fmt: skip
    _hrows(rows).collect().write_parquet(tmp_path / "h.parquet")
    monkeypatch.setattr(ownership, "MCAP_PATH", tmp_path / "mcap.parquet")
    ownership._rules_path().write_text(ownership._made_from(), encoding="utf-8")
    monkeypatch.setattr(common, "CLEAN", tmp_path)
    monkeypatch.setattr(common, "ever_members", lambda: ids)
    monkeypatch.setattr(common, "security_ciks", lambda: SC)

    def caps(*quarters, n=30):
        return pl.DataFrame(
            {"security_id": ids[:n] * len(quarters), "period": [q for q in quarters for _ in range(n)],
             "mcap": [1000.0] * n * len(quarters)}, schema=ownership.MCAP_SCHEMA)  # fmt: skip

    def build(*quarters):
        return ownership.build(periods=list(quarters), sources=[tmp_path / "h.parquet"])

    return caps, build


def test_edges_past_the_seal_use_the_market_caps_on_disk(own13f):
    caps, build = own13f
    caps(Q23, Q24).write_parquet(ownership.MCAP_PATH)
    e = build(Q23, Q24)
    assert e["period"].unique().sort().to_list() == [Q23, Q24]
    assert not e["mcap_proxy"].any()
    assert e["weight"].to_list() == pytest.approx([100 / 2000] * e.height)
    assert ownership.quarter_mcaps()["period"].unique().to_list() == [Q23]  # research: sealed


def test_a_quarter_without_market_caps_is_added_only_with_the_holdout_open(own13f, monkeypatch):
    from veyra.research import panel

    caps, build = own13f
    caps(Q23, Q24).with_columns(mcap=pl.lit(1000.0)).write_parquet(ownership.MCAP_PATH)
    asked = []
    monkeypatch.setattr(ownership, "_panel_mcaps", lambda qs=None: asked.append(qs) or caps(*qs))
    with pytest.raises(PermissionError, match="2026-09-30.*VEYRA_HOLDOUT=open"):
        build(Q23, Q24, Q26)
    assert not asked and not common.edges_path("own13f").exists()
    monkeypatch.setattr(panel, "DEV_END", date(2026, 12, 31))
    assert not build(Q23, Q24, Q26)["mcap_proxy"].any()
    assert asked == [[Q26]]  # the quarters on disk are not computed again
    assert pl.read_parquet(ownership.MCAP_PATH)["period"].unique().sort().to_list() == [
        Q23,
        Q24,
        Q26,
    ]


def test_market_caps_are_made_again_when_a_table_they_come_from_was_exchanged(
    own13f, monkeypatch, tmp_path
):
    import os

    from veyra.sec import fundamentals

    caps, _ = own13f
    fund = tmp_path / "fundamentals.parquet"
    fund.touch()
    monkeypatch.setattr(fundamentals, "FUND_PATH", fund)
    caps(Q23, Q24).write_parquet(ownership.MCAP_PATH)
    ownership._rules_path().write_text(ownership._made_from(), encoding="utf-8")
    new = caps(Q23).with_columns(mcap=pl.lit(5.0))
    monkeypatch.setattr(ownership, "_panel_mcaps", lambda qs=None: new)
    assert set(ownership.quarter_mcaps()["mcap"]) == {1000.0}
    os.utime(fund, (1e9, 1e9))  # renamed into place: older than the market caps
    assert set(ownership.quarter_mcaps()["mcap"]) == {5.0}
    on_disk = pl.read_parquet(ownership.MCAP_PATH)  # the sealed quarter stays as it was
    assert dict(on_disk.group_by("period").agg(pl.col("mcap").first()).rows()) == {
        Q23: 5.0,
        Q24: 1000.0,
    }


def test_an_open_holdout_does_not_make_the_market_caps_again(own13f, monkeypatch, tmp_path):
    from veyra.clean import prices
    from veyra.research import panel

    caps, _ = own13f
    bars = [tmp_path / "bars" / str(y) / f"{y}-01.parquet" for y in (2022, 2023, 2024)]
    for f in bars:
        f.parent.mkdir(parents=True)
        f.write_bytes(b"x")
    monkeypatch.setattr(prices, "BARS_DIR", tmp_path / "bars")
    caps(Q23, Q24).write_parquet(ownership.MCAP_PATH)
    ownership._rules_path().write_text(ownership._made_from(), encoding="utf-8")
    monkeypatch.setattr(panel, "DEV_END", date(2026, 12, 31))
    assert "2024/2024-01.parquet" in ownership._made_from() and not ownership._inputs_changed()
    ownership._rules_path().write_text(ownership._made_from(), encoding="utf-8")
    monkeypatch.setattr(panel, "DEV_END", date(2023, 12, 31))
    assert not ownership._inputs_changed()
    bars[0].write_bytes(b"other")
    assert ownership._inputs_changed()


def test_market_caps_are_made_again_when_their_rules_changed(own13f, monkeypatch):
    caps, _ = own13f
    made = []
    monkeypatch.setattr(ownership, "_panel_mcaps", lambda qs=None: made.append(1) or caps(Q23))
    caps(Q23).write_parquet(ownership.MCAP_PATH)  # by rules that nobody wrote down
    ownership._rules_path().unlink()
    ownership.quarter_mcaps()
    assert made == [1]
    ownership.quarter_mcaps()
    assert made == [1]
    monkeypatch.setattr(ownership, "_rules", lambda: "others")
    ownership.quarter_mcaps()
    ownership.quarter_mcaps()
    assert made == [1, 1]


def test_a_quarter_with_hardly_any_market_caps_stops_the_build(own13f):
    caps, build = own13f
    pl.concat([caps(Q23), caps(Q24, n=3)]).write_parquet(ownership.MCAP_PATH)
    build(Q23)
    before = common.edges_path("own13f").read_bytes()
    with pytest.raises(RuntimeError, match="2024-03-31: .* estimated market cap"):
        build(Q23, Q24)
    assert common.edges_path("own13f").read_bytes() == before


def test_panel_mcaps_only_computes_the_quarters_asked_for(monkeypatch):
    from types import SimpleNamespace

    from veyra.research import panel
    from veyra.sec import fundamentals

    days = [date(2023, 9, 29), date(2023, 12, 29), date(2024, 1, 2)]
    p = SimpleNamespace(dates=np.array(days, dtype="datetime64[D]"), ids=["A@1", "B@1"])
    monkeypatch.setattr(panel, "load", lambda end=None: p)
    monkeypatch.setattr(fundamentals, "panel_arrays", lambda p, names: {
        "mcap": np.array([[1.0, 2.0], [3.0, np.nan], [5.0, 6.0]])})  # fmt: skip
    got = ownership._panel_mcaps().rows()
    assert got == [("A@1", date(2023, 9, 30), 1.0), ("B@1", date(2023, 9, 30), 2.0),
                   ("A@1", Q23, 3.0)]  # fmt: skip
    assert ownership._panel_mcaps([Q23]).rows() == [("A@1", Q23, 3.0)]
