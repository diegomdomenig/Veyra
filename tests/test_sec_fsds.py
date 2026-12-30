"""SEC Financial Statement and Notes data sets: extraction, share classes, segments, checks."""

from __future__ import annotations

import io
import zipfile
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace

import httpx
import numpy as np
import polars as pl
import pytest

from veyra.sec import fsds as F

CIK = "0000000042"
A1, A2, A3 = "0000000042-24-000001", "0000000042-24-000002", "0000000099-24-000003"
H0 = "0x00000000"
HA, HB, HSEG, HGEO, HLEG = "0xa", "0xb", "0xseg", "0xgeo", "0xleg"


def _tsv(rows: list[dict]) -> str:
    cols = list(rows[0])
    return "\n".join(["\t".join(cols)] + ["\t".join(r.get(c, "") for c in cols) for r in rows])


def _num(adsh, tag, ddate, qtrs, uom, dimh, value, version="us-gaap/2023", coreg="", iprx="0"):
    return {"adsh": adsh, "tag": tag, "version": version, "ddate": ddate, "qtrs": qtrs,
            "uom": uom, "dimh": dimh, "iprx": iprx, "value": value, "footnote": "",
            "footlen": "0", "dimn": "0" if dimh == H0 else "1", "coreg": coreg, "durp": "0",
            "datp": "0", "dcml": "-3"}  # fmt: skip


SUB = [
    {"adsh": A1, "cik": "42", "name": "ACME CORP", "sic": "1000", "countryinc": "US",
     "form": "10-Q", "period": "20240331", "fy": "2024", "fp": "Q1", "filed": "20240503",
     "accepted": "2024-05-03 16:05:00.0", "prevrpt": "0", "nciks": "1", "aciks": "",
     "fye": "1231", "afs": "1-LAF"},
    {"adsh": A2, "cik": "42", "name": "ACME CORP", "sic": "1000", "countryinc": "US",
     "form": "10-K", "period": "20231231", "fy": "2023", "fp": "FY", "filed": "20240216",
     "accepted": "2024-02-16 09:00:00.0", "prevrpt": "0", "nciks": "1", "aciks": "",
     "fye": "1231", "afs": "1-LAF"},
    {"adsh": A3, "cik": "99", "name": "OTHER", "sic": "1000", "countryinc": "US",
     "form": "10-Q", "period": "20240331", "fy": "2024", "fp": "Q1", "filed": "20240503",
     "accepted": "2024-05-03 10:00:00.0", "prevrpt": "0", "nciks": "1", "aciks": "",
     "fye": "1231", "afs": "1-LAF"},
]  # fmt: skip
DIM = [
    {"dimhash": H0, "segments": "", "segt": "0"},
    {"dimhash": HA, "segments": "ClassOfStock=CommonClassA;", "segt": "0"},
    {"dimhash": HB, "segments": "ClassOfStock=CommonClassB;", "segt": "0"},
    {"dimhash": HSEG, "segments": "ConsolidationItems=OperatingSegments;"
                                  "BusinessSegments=CloudSegment;", "segt": "0"},
    {"dimhash": HGEO, "segments": "Geographical=US;", "segt": "0"},
    {"dimhash": HLEG, "segments": "LegalEntity=SubCo;BusinessSegments=CloudSegment;",
     "segt": "0"},
]  # fmt: skip
DEI = "dei/2023"
NUM = [
    _num(A1, "EntityCommonStockSharesOutstanding", "20240430", "0", "shares", HA, "1000.0", DEI),
    _num(A1, "EntityCommonStockSharesOutstanding", "20240430", "0", "shares", HB, "250.0", DEI),
    _num(A1, "Revenues", "20240331", "1", "USD", H0, "500.0"),
    _num(A1, "Revenues", "20240331", "1", "USD", HSEG, "300.0"),
    _num(A1, "Revenues", "20240331", "1", "USD", HGEO, "450.0"),
    _num(A1, "Revenues", "20240331", "1", "USD", HLEG, "1.0"),  # legal entity: dropped
    _num(A1, "OperatingIncomeLoss", "20240331", "1", "USD", HSEG, "90.0"),
    _num(A1, "AccountsPayableCurrent", "20240331", "0", "USD", H0, "7.0"),  # not kept
    _num(A1, "Goodwill", "20240331", "0", "USD", HSEG, "70.0"),  # segment axis: kept raw
    _num(A2, "EntityCommonStockSharesOutstanding", "20240131", "0", "shares", H0, "1200.0",
         DEI),
    _num(A2, "Revenues", "20231231", "4", "USD", H0, "2000.0"),
    _num(A3, "Revenues", "20240331", "1", "USD", H0, "9.0"),  # other company: dropped
]  # fmt: skip
TXT = [
    {"adsh": A1, "tag": "TradingSymbol", "version": DEI, "ddate": "20240331", "qtrs": "1",
     "iprx": "0", "lang": "en-US", "dcml": "32767", "durp": "0", "datp": "0", "dimh": HA,
     "dimn": "1", "coreg": "", "escaped": "0", "srclen": "4", "txtlen": "4", "footnote": "",
     "footlen": "0", "context": "c1", "value": "acme"},
    {"adsh": A1, "tag": "EntityRegistrantName", "version": DEI, "ddate": "20240331",
     "qtrs": "1", "iprx": "0", "lang": "en-US", "dcml": "32767", "durp": "0", "datp": "0",
     "dimh": H0, "dimn": "0", "coreg": "", "escaped": "0", "srclen": "4", "txtlen": "4",
     "footnote": "", "footlen": "0", "context": "c1", "value": "ACME"},
]  # fmt: skip


def _zip(path):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("sub.tsv", _tsv(SUB))
        z.writestr("num.tsv", _tsv(NUM))
        z.writestr("dim.tsv", _tsv(DIM))
        z.writestr("txt.tsv", _tsv(TXT))
        z.writestr("readme.htm", "<html></html>")
    return path


@pytest.fixture
def extract(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "_fundamental_tags", lambda: {"Revenues", "Assets"})
    out = tmp_path / "x" / "2024q2_notes"
    stats = F.extract_zip(_zip(tmp_path / "2024q2_notes.zip"), out, [CIK])
    return out, stats


ACCEPTED = pl.DataFrame(
    {"accn": [A1], "accepted": [datetime(2024, 5, 3, 20, 5, tzinfo=UTC)]},  # 16:05 New York
    schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")},
)


def test_dataset_period():
    assert F.dataset_period("2015q1_notes") == (date(2015, 1, 1), date(2015, 3, 31))
    assert F.dataset_period("2010q4_notes") == (date(2010, 10, 1), date(2010, 12, 31))
    assert F.dataset_period("2010q1_notes_1") == (date(2010, 1, 1), date(2010, 3, 31))
    assert F.dataset_period("2025_12_notes") == (date(2025, 12, 1), date(2025, 12, 31))
    with pytest.raises(ValueError):
        F.dataset_period("readme")


def test_extract_keeps_universe_rows_and_resolves_dimensions(extract):
    out, stats = extract
    sub = pl.read_parquet(out / "sub.parquet")
    num = pl.read_parquet(out / "num.parquet")
    txt = pl.read_parquet(out / "txt.parquet")
    assert set(sub["adsh"]) == {A1, A2}
    assert A3 not in set(num["adsh"])
    assert "AccountsPayableCurrent" not in set(num["tag"])
    assert "Goodwill" in set(num["tag"])  # any tag on a segment axis is kept
    seg = dict(zip(num["dimh"], num["segments"], strict=False))
    assert seg[HA] == "ClassOfStock=CommonClassA;" and seg[H0] == ""
    assert txt.height == 1 and txt["value"][0] == "acme"
    assert stats["num"] == num.height


def _parsed(extract):
    out, _ = extract
    subs = F.submissions(F.load_extract("sub", [out]))
    num = pl.read_parquet(out / "num.parquet")
    return subs, num


def test_class_shares_and_known(extract):
    subs, num = _parsed(extract)
    cs = F.class_shares(num, subs, ACCEPTED)
    cover = cs.filter(pl.col("tag") == "EntityCommonStockSharesOutstanding")
    by = {(r["accn"], r["member"]): r for r in cover.to_dicts()}
    a = by[(A1, "CommonClassA")]
    assert a["shares"] == 1000.0 and a["letter"] == "A" and a["asof"] == date(2024, 4, 30)
    assert by[(A1, "CommonClassB")]["letter"] == "B"
    # accepted 16:05 New York on Friday 2024-05-03 -> after 15:30 -> Monday 2024-05-06
    assert a["known"] == date(2024, 5, 6)
    # no acceptance time: the session after the filing date (Fri 2024-02-16 -> Tue 02-20,
    # Monday 2024-02-19 being Presidents' Day)
    total = by[(A2, None)]
    assert total["shares"] == 1200.0 and total["known"] == date(2024, 2, 20)


def test_known_before_cutoff_same_session():
    df = pl.DataFrame({"accn": ["x"], "filed": [date(2024, 5, 3)]})
    acc = pl.DataFrame(
        {"accn": ["x"], "accepted": [datetime(2024, 5, 3, 19, 29, tzinfo=UTC)]},  # 15:29 NY
        schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")},
    )
    assert F.add_known(df, acc)["known"][0] == date(2024, 5, 3)
    # accepted on a Saturday -> Monday
    acc2 = acc.with_columns(pl.lit(datetime(2024, 5, 4, 14, 0, tzinfo=UTC)).alias("accepted"))
    df2 = df.with_columns(pl.lit(date(2024, 5, 6)).alias("filed"))
    assert F.add_known(df2, acc2)["known"][0] == date(2024, 5, 6)


def test_class_letters():
    m = pl.Series(["CommonClassA", "CapitalClassC", "ClassBCommonStockClassB1", "CommonStock",
                   "SeriesACommonStock", "ClassASpecialCommonStock", "SeriesAPreferredStock",
                   "TotalCommonStock", "NonvotingCommonStock", "Subsidiaries"])  # fmt: skip
    got = pl.select(F.class_letter(pl.lit(m))).to_series().to_list()
    assert got == ["A", "C", "B", None, "A", "SPECIAL", "PREF", "TOTAL", None, "OTHER"]
    n = pl.Series(["GOOGLE INC CLASS A", "NIKE INC CL-B", "ALPHABET INC CAP STK CL C",
                   "LIBERTY MEDIA CORP SER A", "COMCAST CORP CL A SPL", "APPLE INC", None])  # fmt: skip
    got = pl.select(F.name_letter(pl.lit(n))).to_series().to_list()
    assert got == ["A", "B", "C", "A", "SPECIAL", None, None]
    t = pl.Series(["BRK.B", "brk-b", "BRKB", "GOOGL"])
    assert pl.select(F.norm_ticker(pl.lit(t))).to_series().to_list() == [
        "BRKB", "BRKB", "BRKB", "GOOGL"]  # fmt: skip


def test_trading_symbols(extract):
    out, _ = extract
    txt = F.load_extract("txt", [out])
    sym = F.trading_symbols(txt)
    assert sym.to_dicts() == [{"accn": A1, "member": "CommonClassA", "symbol": "ACME"}]


def _cand(member, sid, letter=None, line_letter=None, has_total=False, **ev):
    return {"accn": "a", "member": member, "security_id": sid, "letter": letter,
            "line_letter": line_letter, "has_total": has_total,
            "sym": ev.get("sym", False), "sym_other": ev.get("sym_other", False),
            "snap": ev.get("snap", False)}  # fmt: skip


def _pairs(rows):
    return {(r["member"], r["security_id"], r["method"]) for r in F._assign(rows)}


def test_assign_symbol_then_letter_then_elimination():
    rows = [
        _cand("CommonClassA", "GOOGL", "A", None, sym=True),
        _cand("CommonClassA", "GOOG", "A", "C"),
        _cand("CapitalClassC", "GOOGL", "C", None),
        _cand("CapitalClassC", "GOOG", "C", "C"),
        _cand("CommonClassB", "GOOGL", "B", None),
        _cand("CommonClassB", "GOOG", "B", "C"),
    ]
    assert _pairs(rows) == {("CommonClassA", "GOOGL", "sym"), ("CapitalClassC", "GOOG", "letter")}
    # two listed classes, one identified by letter: the other by elimination
    rows = [_cand("CommonClassA", "LEN", "A", None), _cand("CommonClassA", "LEN.B", "A", "B"),
            _cand("CommonClassB", "LEN", "B", None), _cand("CommonClassB", "LEN.B", "B", "B")]  # fmt: skip
    assert _pairs(rows) == {("CommonClassB", "LEN.B", "letter"),
                            ("CommonClassA", "LEN", "elimination")}  # fmt: skip


def test_assign_never_guesses_unlisted_classes():
    # Visa-like: three classes, one line whose class is unknown -> nothing mapped
    rows = [_cand(m, "V", x, None) for m, x in
            (("CommonClassA", "A"), ("CommonClassB", "B"), ("CommonClassC", "C"))]  # fmt: skip
    assert _pairs(rows) == set()
    # one tagged class and an untagged count in the filing (Google 2009): not paired
    assert _pairs([_cand("CommonClassB", "GOOG", "B", None, has_total=True)]) == set()
    # only member, only line, but the line is known to be another class (NKE is class B)
    assert _pairs([_cand("CommonClassA", "NKE", "A", "B")]) == set()
    assert _pairs([_cand("CommonClassA", "X", "A", None)]) == {("CommonClassA", "X", "only")}
    # a snapshot count matching two members is no evidence
    rows = [_cand("CommonClassA", "X", "A", None, snap=True),
            _cand("CommonClassB", "X", "B", None, snap=True)]  # fmt: skip
    assert _pairs(rows) == set()


def test_segments(extract):
    subs, num = _parsed(extract)
    seg = F.segments(num, subs, ACCEPTED)
    assert set(seg["value"].to_list()) == {300.0, 450.0, 90.0}  # legal entity row dropped
    cloud = seg.filter((pl.col("item") == "revenue") & (pl.col("axis") == "BusinessSegments"))
    r = cloud.to_dicts()[0]
    assert (r["member"], r["consolidation"], r["qtrs"], r["end"]) == (
        "CloudSegment",
        "OperatingSegments",
        1,
        date(2024, 3, 31),
    )
    geo = seg.filter(pl.col("axis") == "Geographical").to_dicts()[0]
    assert geo["member"] == "US" and geo["axis2"] is None and geo["known"] == date(2024, 5, 6)


def test_first_reported_segments_keeps_earliest():
    base = {"cik": CIK, "item": "revenue", "end": date(2023, 3, 31), "qtrs": 1,
            "axis": "Geographical", "member": "US", "axis2": None, "member2": None,
            "consolidation": None, "tag": "Revenues"}  # fmt: skip
    seg = pl.DataFrame([
        {**base, "value": 10.0, "known": date(2023, 5, 1), "form": "10-Q"},
        {**base, "value": 12.0, "known": date(2024, 2, 1), "form": "10-K"},  # recast
    ])  # fmt: skip
    assert F.first_reported_segments(seg)["value"].to_list() == [10.0]


def test_month_end_rounding():
    d = pl.Series([date(2024, 2, 3), date(2024, 2, 20), date(2023, 12, 30), date(2024, 3, 16)])
    got = pl.select(F.month_end_nearest(pl.lit(d))).to_series().to_list()
    assert got == [date(2024, 1, 31), date(2024, 2, 29), date(2023, 12, 31), date(2024, 3, 31)]


def test_facts_check_matches_rounded_periods():
    facts = pl.DataFrame({
        "cik": [CIK, CIK, CIK], "item": ["revenue"] * 3, "prio": [0, 0, 0],
        "tag": ["Revenues", "Revenues", "Revenues"],
        "start": [date(2023, 1, 1), date(2023, 4, 2), date(2022, 1, 1)],
        "end": [date(2023, 4, 1), date(2023, 7, 1), date(2022, 12, 31)],
        "val": [100.0, 110.0, 400.0], "form": ["10-Q", "10-Q", "10-K"],
        "accn": ["q1", "q2", "k"], "filed": [date(2023, 5, 1), date(2023, 8, 1),
                                             date(2023, 2, 20)],
    })  # fmt: skip
    vals = pl.DataFrame({
        "cik": [CIK, CIK], "accn": ["q1", "q2"], "form": ["10-Q", "10-Q"],
        "tag": ["Revenues", "Revenues"], "version": ["us-gaap/2023"] * 2,
        "end": [date(2023, 3, 31), date(2023, 6, 30)], "qtrs": [1, 1], "uom": ["USD"] * 2,
        "value": [100.0, 120.0], "filed": [date(2023, 5, 1), date(2023, 8, 1)],
    }, schema_overrides={"qtrs": pl.Int16})  # fmt: skip
    r = F.facts_check(vals, facts, date(2023, 1, 1), date(2023, 12, 31)).to_dicts()[0]
    assert (r["n_facts"], r["both"], r["same_value"], r["n_fsds"]) == (3, 2, 1, 2)
    assert r["fr_both"] == 2 and r["fr_same_value"] == 1


def test_update_downloads_extracts_and_resumes(tmp_path, monkeypatch):
    body = io.BytesIO()
    _zip(body)
    zbytes = body.getvalue()
    page = ('<a href="/files/dera/data/financial-statement-notes-data-sets/2024q2_notes.zip">'
            'x</a> <a href="/files/dera/data/financial-statement-notes-data-sets/'
            '2009q1_notes.zip">y</a>')  # fmt: skip
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(req.url.path)
        if req.url.path.endswith(".zip"):
            return httpx.Response(200, content=zbytes)
        return httpx.Response(200, text=page)

    from veyra.sec import client as sec_client

    real = sec_client.SecClient
    monkeypatch.setattr(sec_client, "SecClient", lambda max_rps=1.0: real(
        user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler)))  # fmt: skip
    monkeypatch.setattr(F, "RAW_DIR", tmp_path)
    monkeypatch.setattr(F, "EXTRACT_DIR", tmp_path / "extract")
    monkeypatch.setattr(F, "MANIFEST", tmp_path / "manifest.json")
    monkeypatch.setattr(F, "universe_ciks", lambda: [CIK])
    monkeypatch.setattr(F, "_fundamental_tags", lambda: {"Revenues"})
    m = F.update(start="2024-01-01", workers=0)
    assert list(m) == ["2024q2_notes"] and m["2024q2_notes"]["sub"] == 2
    assert not (tmp_path / "2024q2_notes.zip").exists()  # zip deleted after extraction
    assert [d.name for d in F.extracted()] == ["2024q2_notes"]
    n = len(calls)
    F.update(start="2024-01-01", workers=0)  # resumes: only the listing page is fetched
    assert len(calls) == n + 1

    # A company that joins our list later is missing from the extract, whose zip is gone.
    ours = [CIK, "0000000099"]
    monkeypatch.setattr(F, "universe_ciks", lambda: ours)
    assert F.outgrown(F._manifest(), [CIK]) == []
    assert F.outgrown(F._manifest(), ours) == ["2024q2_notes"]
    F.update(start="2024-01-01", workers=0)  # downloads only when asked to
    assert len(calls) == n + 2
    m = F.update(start="2024-01-01", workers=0, grown=True)
    assert len(calls) == n + 4 and m["2024q2_notes"]["sub"] == 3
    assert F.outgrown(m, ours) == []
    F.update(start="2024-01-01", workers=0, grown=True)
    assert len(calls) == n + 5
    monkeypatch.setattr(F, "universe_ciks", lambda: ["0000000099"])
    assert F.wanted_ciks() == [CIK, "0000000099"]  # a company that left our list is kept
    m2 = F.update(start="2024-01-01", workers=0, refresh=True)
    assert m2["2024q2_notes"]["sub"] == 3
    for p in (tmp_path / "cik_lists").glob("*.json"):  # extracts from before lists were kept
        p.unlink()
    assert F.wanted_ciks() == [CIK, "0000000099"]
    del m["2024q2_notes"]["ciks"]  # an extract from before the list was recorded
    assert F.outgrown(m, ours) == ["2024q2_notes"]


def test_build_warns_of_companies_the_extracts_lack(tmp_path, monkeypatch, caplog):
    from veyra.sec import ciks, filings

    monkeypatch.setattr(F, "RAW_DIR", tmp_path)
    monkeypatch.setattr(F, "EXTRACT_DIR", tmp_path / "extract")
    monkeypatch.setattr(F, "MANIFEST", tmp_path / "manifest.json")
    monkeypatch.setattr(filings, "FILINGS_PATH", tmp_path / "filings.parquet")
    monkeypatch.setattr(ciks, "PATH", tmp_path / "ciks.parquet")
    new, etf, late = "0000000099", "0000000007", "0000000008"
    monkeypatch.setattr(F, "universe_ciks", lambda: [CIK, new, etf, late])
    monkeypatch.setattr(F, "_fundamental_tags", lambda: {"Revenues"})
    name = "2024q2_notes"
    _zip(tmp_path / f"{name}.zip")
    key = F.save_cik_list([CIK])
    stats = F._extract_job(str(tmp_path / f"{name}.zip"), str(tmp_path / "extract" / name),
                           [CIK], False)  # fmt: skip
    F._save_manifest({name: {"version": F.EXTRACT_VERSION, "url": "u", "ciks": key, **stats}})
    pl.DataFrame({"cik": [CIK]}).write_parquet(ciks.PATH)
    pl.DataFrame(
        {
            "cik": [CIK, new, etf, late, "0000000001"],
            "form": ["10-Q", "10-Q", "8-K", "10-K", "10-K"],  # 7: no statements to miss
            "filed": [date(2024, 5, 3)] * 3 + [date(2024, 8, 1), date(2024, 5, 3)],  # 8: later
        }
    ).write_parquet(filings.FILINGS_PATH)
    monkeypatch.setattr(F, "acceptance", lambda: None)
    monkeypatch.setattr(F, "sessions", lambda: None)

    class Stop(Exception):
        pass

    def stop(*a):
        raise Stop

    monkeypatch.setattr(F, "class_shares", stop)  # the warning comes before the parsing
    with pytest.raises(Stop):
        F.build(write=False)
    assert f"1 of our companies file 10-Ks or 10-Qs but have no row in the extracts: {new}" in (
        caplog.text
    )
    assert "1 data sets were extracted for an older CIK list" in caplog.text


def test_class_market_cap_sums_classes_at_their_prices():
    class P:  # a two-line company: A trades at 10, B at 20; an unlisted class C
        dates = np.array(["2024-05-03", "2024-05-06", "2024-05-07"], dtype="datetime64[D]")
        ids = ["A@1", "B@1"]
        cik = [CIK, CIK]
        close = np.array([[10.0, 20.0], [10.0, 20.0], [5.0, 20.0]])
        split = np.array([[1.0, 1.0], [1.0, 1.0], [2.0, 1.0]])  # A splits 2:1 on day 3
        dv = np.full((3, 2), 1e2)
        ret = np.zeros((3, 2))

    cf = pl.DataFrame({
        "cik": [CIK] * 3, "accn": ["a"] * 3, "member": ["CommonClassA", "CommonClassB", "C"],
        "shares": [1000.0, 100.0, 50.0], "asof": [date(2024, 4, 30)] * 3,
        "known": [date(2024, 5, 6)] * 3, "line": ["A@1", "B@1", None],
    })  # fmt: skip
    mc = F.class_market_cap(P, cf, ciks=[[CIK], [CIK]])
    assert np.isnan(mc[0]).all()  # not known yet
    # day 2: A 1000 x 10 + B 100 x 20 + C 50 at the line's own close; most liquid line
    # (equal dollar volume: the first) gives the company figure
    assert mc[1, 0] == pytest.approx(1000 * 10 + 100 * 20 + 50 * 10)
    assert mc[1, 1] == mc[1, 0]
    # day 3: A's count doubles with its split, its price halves
    assert mc[2, 0] == pytest.approx(2000 * 5 + 100 * 20 + 50 * 2 * 5)


def test_assign_only_plain_common_without_letter():
    # exchangeable shares name no class: never paired with the common line by elimination
    rows = [_cand("ExchangeableShares", "PWR", None, None)]
    assert _pairs(rows) == set()
    assert _pairs([_cand("CommonStock", "HSY", None, None)]) == {("CommonStock", "HSY", "letter")}


def test_assign_gray_class_b_tag_is_its_plain_common():
    # Gray Television (2011-13) tagged its plain common stock (GTN) CommonClassB and its
    # class A (GTN.A, never a member, so no candidate line) CommonClassA: the snapshot count
    # identifies GTN as the class B member; class A stays unmapped (valued at GTN's close)
    rows = [_cand("CommonClassA", "GTN", "A", None),
            _cand("CommonClassB", "GTN", "B", None, snap=True)]  # fmt: skip
    assert _pairs(rows) == {("CommonClassB", "GTN", "snap")}


def test_class_filings_leave_out_non_economic_classes():
    rum = "0001830081"
    cs = pl.DataFrame({
        "cik": [rum] * 3 + [CIK],
        "accn": ["r"] * 3 + ["o"],
        "tag": [F.SHARE_TAGS[0]] * 4,
        "member": ["CommonClassA", "CommonClassC", "ClassDCommonStock", "CommonClassD"],
        "letter": ["A", "C", "D", "D"],
        "shares": [276e6, 124e6, 95.8e6, 10.0],
        "asof": [date(2026, 10, 31)] * 4,
        "known": [date(2026, 11, 13)] * 4,
    })  # fmt: skip
    cmap = pl.DataFrame(
        {"accn": ["r"], "member": ["CommonClassA"], "valid": [True], "security_id": ["RUM@1"]}
    )
    got = F.class_filings(cs, cmap)
    assert sorted(got.filter(pl.col("cik") == rum)["member"].to_list()) == [
        "CommonClassA", "CommonClassC",
    ]  # fmt: skip
    # in 2023 the same name was that of the votes-only class
    early = F.class_filings(cs.with_columns(known=pl.lit(date(2023, 5, 16))), cmap)
    assert early.filter(pl.col("cik") == rum)["member"].to_list() == ["CommonClassA"]
    # another company's Class D stays
    assert got.filter(pl.col("cik") == CIK)["member"].to_list() == ["CommonClassD"]


D0 = date(2020, 1, 1)


def _cover(*rows, cik=CIK, form="10-Q"):
    """Cover-page counts from (accession, days after D0, member or None, letter, shares)."""
    return pl.DataFrame(
        [(cik, a, form, F.SHARE_TAGS[0], m, ltr, float(x), D0 + timedelta(days=d),
          D0 + timedelta(days=d)) for a, d, m, ltr, x in rows],
        schema={"cik": pl.String, "accn": pl.String, "form": pl.String, "tag": pl.String,
                "member": pl.String, "letter": pl.String, "shares": pl.Float64, "asof": pl.Date,
                "known": pl.Date}, orient="row")  # fmt: skip


def _map(*rows):
    return pl.DataFrame(rows, schema={"accn": pl.String, "member": pl.String, "valid": pl.Boolean,
                                      "security_id": pl.String}, orient="row")  # fmt: skip


def _line_panel(close, ids=("A@1",), day0=D0, split=None, turnover=0.01, shares=100e6):
    close = np.asarray(close, float).reshape(-1, len(ids))
    T = len(close)
    return SimpleNamespace(
        dates=np.datetime64(day0, "D") + np.arange(T), ids=list(ids), close=close, ret=close,
        dv=np.nan_to_num(close, nan=1.0) * shares * turnover, member=np.ones(close.shape, bool),
        split=np.ones(close.shape) if split is None else split,
        company=np.zeros(close.shape, np.int32), cik=[CIK] * len(ids),
    )  # fmt: skip


def _caps(p, cs, cmap, cik=CIK, **kw):
    return F.class_market_cap(p, F.class_filings(cs, cmap), [[cik]] * len(p.ids), **kw)


def test_an_untagged_count_beside_classes_is_one_more_class_unless_their_sum():
    """HEICO, Coca-Cola Consolidated: the first class of the cover without a member."""
    cs = _cover(
        ("a", 0, None, None, 27e6), ("a", 0, "CommonClassA", "A", 40e6),  # one more class
        ("b", 1, None, None, 67e6), ("b", 1, "CommonClassA", "A", 40e6),
        ("b", 1, "CommonStock", None, 27e6),  # the total
        ("c", 2, None, None, 40e6), ("c", 2, "CommonClassA", "A", 40e6),  # the same again
        ("d", 3, None, None, 67e6),  # the company's count, or one class's
    )  # fmt: skip
    got = F.class_filings(cs, _map())
    n = {k: g["shares"].sum() / 1e6 for (k,), g in got.partition_by("accn", as_dict=True).items()}
    assert n == {"a": 67.0, "b": 67.0, "c": 40.0, "d": 67.0}
    assert got.filter(pl.col("alone"))["accn"].to_list() == ["d"]


def test_a_class_as_large_as_the_others_together_is_no_total():
    """Google, April 2014: a share of class C for each of A and B. Zeta gives their sum too."""
    google = (
        ("CommonClassA", "A", 281e6),
        ("CommonClassB", "B", 56e6),
        ("CapitalClassC", "C", 337e6),
    )
    zeta = (("CommonClassA", "A", 232e6), ("CommonClassB", "B", 24e6),
            ("CommonClassAAndCommonClassB", "A", 256e6))  # fmt: skip
    for page, want in ((google, 674e6), (zeta, 256e6)):
        assert (
            F.class_filings(_cover(*(("a", 0, *r) for r in page)), _map())["shares"].sum() == want
        )


def test_no_shares_of_the_owners_are_no_class():
    cs = _cover(*((("a", 0, m, ltr, 1e6)) for m, ltr in (
        ("CommonClassA", "A"), ("SpecialVotingShares", None), ("Warrants", None),
        ("ClassOneSharesSeriesNine", None))))  # fmt: skip
    assert F.class_filings(cs, _map())["member"].to_list() == ["CommonClassA"]
    accenture = cs.with_columns(cik=pl.lit(F.NOT_BY_CLASS[0][0]))
    assert F.class_filings(accenture, _map()).is_empty()


def test_classes_a_page_leaves_out_are_kept_from_the_page_before():
    """KKR: the annual report counts Class A and C, the quarterly ones Class A alone."""
    p = _line_panel(np.full(300, 10.0))
    cs = _cover(
        ("a", 5, "CommonClassA", "A", 100e6), ("a", 5, "CommonClassC", "C", 50e6),
        ("b", 100, None, None, 104e6),
        ("c", 200, None, None, 150e6),  # Class C turned into Class A: the total
    )  # fmt: skip
    mc = _caps(p, cs, _map(("a", "CommonClassA", True, "A@1")))[:, 0] / 10
    assert mc[5:100] == pytest.approx(150e6) and mc[100:200] == pytest.approx(154e6)
    assert np.isnan(mc[200:]).all()  # one count: ``fundamentals.asof`` has it


def test_a_class_without_a_close_keeps_its_last_one_for_some_sessions():
    """Discovery: a hole of a day in one line took the cap from all."""
    close = np.column_stack([np.full(60, 10.0), np.full(60, 20.0)])
    close[20:50, 1] = np.nan
    p = _line_panel(close, ("A@1", "B@1"))
    cs = _cover(("a", 0, "CommonClassA", "A", 100e6), ("a", 0, "CommonClassB", "B", 50e6))
    mc = _caps(p, cs, _map(("a", "CommonClassA", True, "A@1"), ("a", "CommonClassB", True, "B@1")))
    assert mc[:20, 0] == pytest.approx(2e9)
    assert mc[20 : 19 + F.CLOSE_SESSIONS, 0] == pytest.approx(2e9)
    assert mc[35:50, 0] == pytest.approx(1.5e9)  # then at the other line's
    assert mc[50:, 0] == pytest.approx(2e9)


def test_annual_reports_of_foreign_filers_count_for_longer():
    """Shopify's first years: a 40-F or 20-F a year and no quarterly report."""
    p = _line_panel(np.full(450, 10.0))
    rows = (("a", 0, "CommonClassA", "A", 60e6), ("a", 0, "CommonClassB", "B", 40e6))
    m = _map(("a", "CommonClassA", True, "A@1"))
    for form, days in (("40-F", F.ANNUAL_STALE_DAYS), ("10-K", F.SHARES_STALE_DAYS)):
        mc = _caps(p, _cover(*rows, form=form), m)[:, 0]
        assert np.isfinite(mc[: days + 1]).all() and np.isnan(mc[days + 1 :]).all()


def test_units_of_a_class():
    """Youku Tudou: 18 ordinary shares in one ADS."""
    k = "0001442596"
    p = _line_panel(np.full(30, 18.0), shares=10e6)
    cs = _cover(("a", 0, "CommonClassA", "A", 120e6), ("a", 0, "CommonClassB", "B", 60e6), cik=k)
    for m in (_map(), _map(("a", "CommonClassA", True, "A@1"))):
        assert _caps(p, cs, m, k)[:, 0] == pytest.approx(180e6)


def test_a_tracking_stock_takes_the_classes_of_its_group():
    """Liberty Media, 2016-2017: SiriusXM, Braves and Formula One on one cover."""
    k, day0 = "0001570585", date(2016, 1, 4)
    ids = ("LBTYA@2004-06-08", "LILA@2015-07-02")
    p = _line_panel(np.column_stack([np.full(30, 30.0), np.full(30, 40.0)]), ids, day0)
    p.company = np.tile([0, 1], (30, 1))
    names = ("LibertyGlobalGroupClassA", "LibertyGlobalGroupClassC", "LilacGroupClassA")
    cs = _cover(*(("a", 0, m, m[-1], n) for m, n in zip(names, (250e6, 600e6, 12e6), strict=True)),
                cik=k).with_columns(known=pl.lit(day0), asof=pl.lit(day0))  # fmt: skip
    got = _caps(p, cs, _map(), k, with_since=True)
    assert got.mcap[:, 0] == pytest.approx(850e6 * 30) and got.mcap[:, 1] == pytest.approx(
        12e6 * 40
    )
    assert got.grouped.all()


def test_an_old_cover_filed_again_is_not_the_latest():
    p = _line_panel(np.full(60, 10.0))
    cs = _cover(("a", 0, "CommonClassA", "A", 80e6), ("a", 0, "CommonClassB", "B", 20e6),
                ("b", 30, "CommonClassA", "A", 70e6), ("b", 30, "CommonClassB", "B", 20e6))  # fmt: skip
    old = cs.with_columns(asof=pl.when(pl.col("accn") == "b").then(D0 - timedelta(days=300))
                          .otherwise("asof"))  # fmt: skip
    m = _map(("a", "CommonClassA", True, "A@1"), ("b", "CommonClassA", True, "A@1"))
    assert _caps(p, old, m)[40:, 0] == pytest.approx(1e9)
    assert _caps(p, cs, m)[40:, 0] == pytest.approx(0.9e9)


def test_counts_read_from_the_text_take_the_place_of_the_tagged_ones():
    t = F.cover_counts()
    assert (t["known"] == t["asof"] + timedelta(days=1)).all() and (t["shares"] > 0).all()
    assert t.select("accn", "member").is_unique().all()
    assert (t["cik"].str.len_chars() == 10).all()
    k, a = "0001802768", "0001802768-20-000005"
    got = F.class_filings(_cover((a, 0, None, None, 365_899_235.0), cik=k), _map())
    assert got["shares"].sum() == 365_899_235 + 241_207_425
