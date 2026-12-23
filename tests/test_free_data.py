"""Parsers of the free data batch: Reg SHO threshold lists, Form ADV, congressional votes and
committees, BEA input-output tables, FINRA margin statistics, PatentsView classes. Small
fixtures, no network."""

import io
import zipfile
from datetime import date, datetime
from pathlib import Path

import polars as pl
import pytest

from veyra.alt import bea_io, congress_votes
from veyra.finra import threshold
from veyra.macro import margin
from veyra.sec import adv

# --------------------------------------------------------------------------- xlsx helper


def _col(i: int) -> str:
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def write_xlsx(path: Path, sheets: dict[str, list[list]]) -> Path:
    """A minimal .xlsx with inline strings and numbers (what veyra.macro.xlsx reads)."""
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    rns = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    with zipfile.ZipFile(path, "w") as z:
        entries, rels = [], []
        for i, (name, rows) in enumerate(sheets.items(), 1):
            entries.append(f'<sheet name="{name}" sheetId="{i}" r:id="rId{i}"/>')
            rels.append(
                f'<Relationship Id="rId{i}" Target="worksheets/sheet{i}.xml" '
                'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
                'worksheet"/>'
            )
            xml_rows = []
            for r, row in enumerate(rows, 1):
                cells = []
                for c, v in enumerate(row):
                    ref = f"{_col(c)}{r}"
                    if v is None:
                        continue
                    if isinstance(v, (int, float)):
                        cells.append(f'<c r="{ref}"><v>{v}</v></c>')
                    else:
                        cells.append(f'<c r="{ref}" t="inlineStr"><is><t>{v}</t></is></c>')
                xml_rows.append(f'<row r="{r}">{"".join(cells)}</row>')
            z.writestr(
                f"xl/worksheets/sheet{i}.xml",
                f"<worksheet {ns}><sheetData>{''.join(xml_rows)}</sheetData></worksheet>",
            )
        z.writestr(
            "xl/workbook.xml",
            f"<workbook {ns} {rns}><sheets>{''.join(entries)}</sheets></workbook>",
        )
        z.writestr(
            "xl/_rels/workbook.xml.rels",
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f"{''.join(rels)}</Relationships>",
        )
    return path


# --------------------------------------------------------------------------- Reg SHO

NASDAQ = (
    b"Symbol|Security Name|Market Category|Reg SHO Threshold Flag|Rule 3210|Filler\r\n"
    b"ACWX|ISHARES MSCI ACWI EX US ETF|G|Y|N|\r\n"
    b"AREX|APPROACH RES INC COM STK (DE)|Q|Y|N|\r\n"
    b"20150105230002\r\n"
)
NYSE = b"Symbol|Security Name|Market Category|Reg SHO Threshold Flag|Filler|Filler\nFIF|Financial Federal Corp|NYSE|Y||\n20100104210500"
NYSE_EMPTY = (
    b"Symbol|Security Name|Market Category|Reg SHO Threshold Flag|Filler|Filler\n20150101210500\n"
)


def test_threshold_parse_nasdaq_trailer_and_rows():
    df = threshold.parse(NASDAQ, "nasdaq", date(2015, 1, 5))
    assert df["symbol"].to_list() == ["ACWX", "AREX"]
    assert df["generated"][0] == datetime(2015, 1, 5, 23, 0, 2)
    assert df["market_category"].to_list() == ["G", "Q"]


def test_threshold_parse_nyse_and_empty_list():
    df = threshold.parse(NYSE, "nyse", date(2010, 1, 4))
    assert df.row(0, named=True)["name"] == "Financial Federal Corp"
    assert threshold.parse(NYSE_EMPTY, "nyse", date(2015, 1, 1)).height == 0


def test_threshold_runs_count_consecutive_published_lists():
    days = [date(2015, 1, d) for d in (2, 5, 6, 7, 8)]
    rows = [("nasdaq", d, "AAA") for d in days] + [
        ("nasdaq", days[0], "BBB"),
        ("nasdaq", days[2], "BBB"),
    ]
    df = pl.DataFrame(rows, schema=["market", "date", "symbol"], orient="row")
    out = threshold.runs(df, {"nasdaq": days}).sort("symbol", "date")
    assert out.filter(pl.col("symbol") == "AAA")["run_days"].to_list() == [1, 2, 3, 4, 5]
    # BBB is missing from the 2015-01-05 list, so its run restarts
    assert out.filter(pl.col("symbol") == "BBB")["run_days"].to_list() == [1, 1]


def test_threshold_fetch_rejects_error_pages(monkeypatch):
    """An error page is not "no list that day": it raises, so the next run asks again."""

    class H:
        body = b"<html>Just a moment...</html>"

        def get(self, url, params=None):
            return self.body

    for market in ("nasdaq", "nyse"):
        with pytest.raises(RuntimeError):
            threshold.fetch(H(), market, date(2015, 1, 2))
    H.body = None  # Nasdaq redirects on a date without a list; nyse.com never does
    assert threshold.fetch(H(), "nasdaq", date(2015, 1, 1)) is None
    with pytest.raises(RuntimeError):
        threshold.fetch(H(), "nyse", date(2015, 1, 1))


# --------------------------------------------------------------------------- Form ADV

CSV = (
    b'"FilingID","1A","5F2c","Fund Type"\r\n'
    b'"1","ALPHA CAPITAL, LLC","1,000","Hedge Fund"\r\n'
    b'"2","multi\nline","2000",""\r\n'
    b'"3","short"\r\n'
)


def test_adv_csv_reader_handles_quoted_newlines_and_ragged_rows(caplog):
    frames = list(adv.read_csv_columns(io.BytesIO(CSV), {"FilingID": "id", "1A": "name", "X": "x"}))
    df = pl.concat(frames)
    assert df["id"].to_list() == ["1", "2"]  # the short row is skipped
    assert "1 rows with a wrong field count" in caplog.text
    assert df["name"].to_list() == ["ALPHA CAPITAL, LLC", "multi\nline"]
    assert df["x"].is_null().all()


def test_adv_bands_and_numbers():
    s = pl.DataFrame({"b": ["None", "Up to 10%", ">75%", "100%", "Up to 50%", None],
                      "n": ["1,000", " 630,665,806.00", "$5", "", None, "x"]})  # fmt: skip
    out = s.select(adv.band(pl.col("b")).alias("b"), adv.num(pl.col("n")).alias("n"))
    assert out["b"].to_list() == [0.0, 0.05, 0.875, 1.0, 0.375, None]
    assert out["n"].to_list()[:3] == [1000.0, 630665806.0, 5.0]


def test_adv_norm_name_order_and_legal_forms():
    assert adv.norm_name("PRICE T ROWE ASSOCIATES INC /MD/") == adv.norm_name(
        "T. Rowe Price Associates, Inc."
    )
    assert adv.norm_name("Bridgewater Associates, LP") == adv.norm_name(
        "BRIDGEWATER ASSOCIATES L.P."
    )
    assert adv.norm_name("Smith & Co") == adv.norm_name("SMITH AND COMPANY") == "SMITH"


def _filings(**cols):
    base = {
        "filer_kind": ["ria"], "raum": [100.0], "raum_ic": [None], "raum_bdc": [None],
        "raum_pooled": [None], "v_ic": [None], "v_bdc": [None], "v_pooled": [None],
        "old_ic": [None], "old_pooled": [None], "hf_gav": [None], "pf_gav": [None],
        "n_private_funds": [None], "n_hedge_funds": [None],
    }  # fmt: skip
    base.update({k: [v] for k, v in cols.items()})
    return pl.DataFrame(base, schema_overrides={k: pl.Float64 for k in base if k != "filer_kind"})


def test_adv_classify_rules():
    hf = adv.classify(_filings(raum_pooled=90.0, raum_ic=0.0, hf_gav=80.0, pf_gav=90.0,
                               n_private_funds=3.0, n_hedge_funds=2.0))  # fmt: skip
    assert hf["adviser_type"][0] == "hedge_fund" and hf["share_basis"][0] == "aum"
    pe = adv.classify(_filings(raum_pooled=90.0, raum_ic=0.0, hf_gav=0.0, pf_gav=90.0,
                               n_private_funds=2.0, n_hedge_funds=0.0))  # fmt: skip
    assert pe["adviser_type"][0] == "private_fund" and pe["hf_share"][0] == 0.0
    mf = adv.classify(_filings(raum_ic=70.0, raum_bdc=5.0, raum_pooled=0.0))
    assert mf["adviser_type"][0] == "mutual_fund"
    assert mf["share_ic"][0] == pytest.approx(0.75)
    old = adv.classify(_filings(old_pooled=0.875, old_ic=0.0))
    assert old["share_basis"][0] == "clients" and old["adviser_type"][0] == "private_fund"
    other = adv.classify(_filings(v_ic=0.05, v_pooled=0.125))
    assert other["share_basis"][0] == "aum_band" and other["adviser_type"][0] == "other"
    era = adv.classify(
        _filings(
            filer_kind="era",
            raum=None,
            hf_gav=60.0,
            pf_gav=100.0,
            n_private_funds=2.0,
            n_hedge_funds=1.0,
        )  # fmt: skip
    )
    assert era["hf_share"][0] == pytest.approx(0.6) and era["adviser_type"][0] == "hedge_fund"


def test_adv_roster_links_parse_three_name_styles():
    html = (
        '<a href="/files/x/ia120126.zip">a</a><a href="/files/x/ia120126-exempt.zip">b</a>'
        '<a href="/files/x/ia09012026-registered.zip">c</a><a href="/files/x/ia122025.zip">d</a>'
        '<a href="/files/x/ia120122.zip">old</a>'
    )
    got = adv.roster_links(html)
    assert [d for _, d in got] == [date(2025, 12, 1), date(2026, 9, 1), date(2026, 12, 1)]
    assert got[0][0].startswith("https://www.sec.gov/files/")


def test_adv_build_map_prefers_cik_and_checks_size():
    filings = pl.DataFrame({
        "filing_id": ["f1", "f2", "f3"], "crd": [10, 20, 30], "filed": [date(2018, 1, 1)] * 3,
        "legal_name": ["ALPHA CAPITAL LLC", "BETA PARTNERS LP", "TINY ADVISORS INC"],
        "business_name": [None, None, None], "raum": [1e9, 5e8, 1e6],
        "source": ["filing_data"] * 3,
    })  # fmt: skip
    ciks = pl.DataFrame({"filing_id": ["f1"], "cik": [111]})
    f13 = pl.DataFrame({
        "filer_cik": [111, 222, 333], "filer_name": ["Alpha Capital", "Beta Partners, L.P.",
                                                     "Tiny Advisors"],
        "value_total": [5e8, 4e8, 5e8],
    })  # fmt: skip
    m = adv.build_map(filings, ciks, f13).sort("filer_cik")
    assert m["crd"].to_list() == [10, 20, None]  # Tiny's 13F is 500x its RAUM
    assert m["match_how"].to_list() == ["cik", "name", None]


def test_adv_classify_13f_uses_latest_known_filing():
    filings = pl.DataFrame({
        "crd": [10, 10], "known": [date(2015, 1, 5), date(2016, 1, 5)],
        "filing_id": ["a", "b"], "filed": [date(2015, 1, 2), date(2016, 1, 4)],
        "filer_kind": ["ria", "ria"], "raum": [1.0, 1.0], "share_basis": ["aum", "aum"],
        "share_ic": [0.0, 0.0], "share_pooled": [1.0, 1.0], "private_funds": [True, True],
        "hf_share": [0.2, 0.9], "hf_any": [True, True],
        "adviser_type": ["private_fund", "hedge_fund"],
    })  # fmt: skip
    f13 = pl.DataFrame({"accession": ["x", "y"], "filer_cik": [1, 1],
                        "known": [date(2015, 6, 1), date(2016, 1, 5)]})  # fmt: skip
    fmap = pl.DataFrame({"filer_cik": [1], "crd": [10], "match_how": ["cik"]})
    out = adv.classify_13f(f13, fmap, filings).sort("known")
    assert out["adviser_type"].to_list() == ["private_fund", "hedge_fund"]
    assert out["adv_age_days"].to_list() == [150, 1]


# --------------------------------------------------------------------------- Congress

YAML = """HSAG:
- name: Glenn Thompson
  party: majority
  rank: 1
  title: Chair
  bioguide: T000467
- name: "Frank D. Lucas"
  party: majority
  rank: 2
  bioguide: L000491
SSAF:
  - name: John Boozman
    party: majority
    rank: 1
    bioguide: B001236
"""


def test_membership_yaml_subset_parser():
    rows = congress_votes.parse_membership_yaml(YAML)
    assert [r["bioguide"] for r in rows] == ["T000467", "L000491", "B001236"]
    assert rows[0]["title"] == "Chair" and rows[1]["name"] == "Frank D. Lucas"
    assert rows[2]["committee"] == "SSAF"


def test_committee_spells_open_and_close():
    snaps = [datetime(2015, 1, 1), datetime(2015, 6, 1), datetime(2016, 1, 1)]
    rows = [
        (snaps[0], "HSAG", "A1", "x", None, "majority", 1),
        (snaps[1], "HSAG", "A1", "x", None, "majority", 1),
        (snaps[0], "HSAG", "B2", "y", "Chair", "majority", 2),
        (snaps[2], "HSAG", "B2", "y", "Chair", "majority", 2),
    ]
    mem = pl.DataFrame(rows, schema=["snapshot", "committee", "bioguide", "name", "title",
                                     "party", "rank"], orient="row")  # fmt: skip
    sp = congress_votes.spells(mem).sort("bioguide", "start")
    a = sp.filter(pl.col("bioguide") == "A1").row(0, named=True)
    assert (a["start"], a["end"]) == (date(2015, 1, 1), date(2016, 1, 1))
    b = sp.filter(pl.col("bioguide") == "B2")
    assert b["start"].to_list() == [date(2015, 1, 1), date(2016, 1, 1)]
    assert b["end"].to_list() == [date(2015, 6, 1), None]


def test_congress_of_and_votes_parser():
    assert congress_votes.congress_of(date(2019, 1, 3)) == 116
    assert congress_votes.congress_of(date(2019, 1, 2)) == 115
    body = b"congress,chamber,rollnumber,icpsr,cast_code,prob\n118,Senate,1,10713.0,1,73.6\n118,Senate,1,14435,6,N/A\n"
    v = congress_votes.parse_votes(body)
    assert v["icpsr"].to_list() == [10713, 14435]
    assert v["vote"].to_list() == ["yea", "nay"]


def test_link_members_house_district_and_shared_surname():
    lg = pl.DataFrame({"bioguide": ["D1", "D2", "O1", "S1"],
                       "first": ["John", "Debbie", "Tom", "Rand"],
                       "last": ["Dingell", "Dingell", "O'Halleran", "Paul"],
                       "nickname": [None, None, None, None], "icpsr": [1, 2, 3, 4]})  # fmt: skip
    terms = pl.DataFrame({
        "bioguide": ["D1", "D2", "O1", "S1"], "type": ["rep", "rep", "rep", "sen"],
        "start": [date(2013, 1, 3), date(2015, 1, 3), date(2017, 1, 3), date(2011, 1, 3)],
        "end": [date(2015, 1, 3), date(2023, 1, 3), date(2023, 1, 3), date(2029, 1, 3)],
        "state": ["MI", "MI", "AZ", "KY"], "district": [12, 12, 1, None],
    })  # fmt: skip
    filings = pl.DataFrame({
        "chamber": ["house", "house", "senate"],
        "member": ["Debbie Dingell", "Tom O’Halleran", "Rand Paul"],
        "office": ["MI12", "AZ01", "Paul, Rand (Senator)"],
        "filing_date": [date(2016, 5, 1), date(2018, 5, 1), date(2018, 5, 1)],
    })  # fmt: skip
    out = congress_votes.link_members(filings, lg, terms).sort("member")
    assert dict(zip(out["member"], out["bioguide"], strict=True)) == {
        "Debbie Dingell": "D2", "Rand Paul": "S1", "Tom O’Halleran": "O1",
    }  # fmt: skip


# --------------------------------------------------------------------------- BEA

SUMMARY_USE = [
    ["The Use of Commodities by Industries"], ["(Millions of dollars)"], ["BEA"], ["2015"],
    [None, "Commodities/Industries", "111CA", "211", "F010", "T001"],
    ["IOCode", "Name", "Farms", "Oil and gas", "PCE", "Total Intermediate"],
    ["111CA", "Farms", 50.0, "...", 30.0, 50.0],
    ["211", "Oil and gas", 10.0, 40.0, 0.0, 50.0],
    ["V001", "Compensation", 5.0, 5.0, None, None],
]  # fmt: skip
DETAIL_USE = [
    ["Use Table"], [None], ["Commodity / Industry", None, "Oilseed", "Vegetables"],
    ["Code", "Commodity Description", "1111A0", 111200.0],
    ["1111A0", "Oilseed farming", 7.0, 1.0],
    [111200.0, "Vegetable farming", None, 3.0],
]  # fmt: skip


def test_bea_parse_summary_and_detail_matrices():
    s = bea_io.parse_matrix(SUMMARY_USE, "commodity", "industry")
    r = s.filter((pl.col("commodity") == "211") & (pl.col("industry") == "211")).row(0, named=True)
    assert r["value"] == 40.0 and r["industry_name"] == "Oil and gas"
    assert s.filter((pl.col("commodity") == "111CA") & (pl.col("industry") == "211"))[
        "value"
    ].to_list() == [None]  # '...' is suppressed
    d = bea_io.parse_matrix(DETAIL_USE, "commodity", "industry")
    assert set(d["industry"]) == {"1111A0", "111200"}
    assert d.filter(pl.col("commodity") == "111200")["industry_name"].to_list() == [
        "Oilseed", "Vegetables"]  # fmt: skip


def test_bea_links_shares():
    use = bea_io.parse_matrix(SUMMARY_USE, "commodity", "industry").with_columns(
        pl.lit("summary").alias("level"), pl.lit(2015).alias("year")
    )
    lk = bea_io.links(use)
    r = lk.filter((pl.col("supplier") == "211") & (pl.col("customer") == "111CA")).row(
        0, named=True
    )
    assert r["supplier_share"] == pytest.approx(10 / 60)  # farms buy 50 + 10
    assert r["customer_share"] == pytest.approx(10 / 50)  # oil: 10 + 40 + 0 used
    assert r["known_est"] == date(2017, 1, 1)


def test_bea_naics_prefixes_and_concordance():
    assert bea_io.naics_prefixes("11111-2") == ["11111", "11112"]
    assert bea_io.naics_prefixes("11113-6, 11119") == ["11113", "11114", "11115", "11116", "11119"]
    assert bea_io.naics_prefixes("3361MV") == ["3361"]
    rows = [
        ["Sector", "Summary", "U.Summary", "Detail", None, "Notes", "Related 2017 NAICS Codes"],
        [11.0, "AGRICULTURE", None, None, None, None, None],
        [None, "111CA", "Farms", None, None, None, None],
        [None, None, 111.0, "Crop production", None, None, None],
        [None, None, None, "1111A0", "Oilseed farming", None, "11111-2"],
        [None, None, None, 111200.0, "Vegetable farming", None, 1112.0],
    ]
    c = bea_io.concordance(rows)
    assert c["detail"].to_list() == ["1111A0", "111200"]
    assert c.row(1, named=True)["naics_prefixes"] == ["1112"]
    assert c.row(0, named=True)["summary"] == "111CA" and c.row(0, named=True)["sector"] == "11"


# --------------------------------------------------------------------------- FINRA margin


def test_margin_parse_and_release_rule(tmp_path):
    p = write_xlsx(tmp_path / "m.xlsx", {"Customer Margin Balances": [
        ["Year-Month", "Debit Balances in Customers' Securities Margin Accounts",
         "Free Credit Balances in Customers' Cash Accounts"],
        ["2015-02", 504923.0, 120000.0],
        ["2009-12", 300000.0, 100000.0],
        ["notes", None, None],
    ]})  # fmt: skip
    df = margin.parse(p)
    assert df.height == 4
    assert set(df["series_id"]) == {"FINRA_MARGIN_DEBIT", "FINRA_FREE_CREDIT_CASH"}
    assert margin.release_estimate(date(2015, 2, 1)) == date(2015, 3, 21)
    assert margin.release_estimate(date(2015, 12, 1)) == date(2016, 1, 21)
    assert margin.release_estimate(date(2009, 12, 1)) == date(2010, 2, 1)


# --------------------------------------------------------------------------- PatentsView

CITES_TSV = (
    '"patent_id"\t"citation_sequence"\t"citation_patent_id"\t"citation_date"\t"record_name"\t'
    '"wipo_kind"\t"citation_category"\n'
    '"10000000"\t0\t"5000000"\t"1991-03-19"\t""\t"A"\t"cited by examiner"\n'
    '"10000000"\t1\t"6000000"\t"1999-12-07"\t""\t"B1"\t"cited by applicant"\n'
    '"10000001"\t0\t""\t"2001-01-01"\t""\t"A"\t""\n'
)


def test_patent_tables_stream_in_chunks(tmp_path, monkeypatch):
    from veyra.alt import patent_classes as pc

    z = tmp_path / "g_us_patent_citation.tsv.zip"
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("g_us_patent_citation.tsv", CITES_TSV)
    chunks = list(pc.iter_chunks(z, chunk_lines=2))
    assert [len(lines) for _, lines in chunks] == [2, 1]
    monkeypatch.setattr(pc, "PV", tmp_path)
    n = pc.convert(
        "g_us_patent_citation.tsv.zip",
        ["patent_id", "citation_patent_id", "citation_date", "citation_category"],
        tmp_path / "out",
        pc._cites,
    )
    df = pl.read_parquet(tmp_path / "out" / "*.parquet").sort("cited_id")
    assert n == 2  # the row without a cited patent is dropped
    assert df["cited_id"].to_list() == ["5000000", "6000000"]
    assert df["citation_date"].to_list() == [date(1991, 3, 19), date(1999, 12, 7)]
    assert df["citation_category"].to_list() == ["cited by examiner", "cited by applicant"]


def test_patent_parse_chunk_missing_column_is_null():
    from veyra.alt import patent_classes as pc

    header = '"patent_id"\t"cpc_sequence"\t"cpc_subclass"\n'
    df = pc.parse_chunk(header, ['"1"\t0\t"G06F"\n'], ["patent_id", "cpc_subclass", "cpc_type"])
    assert df.row(0) == ("1", "G06F", None)


# --------------------------------------------------------------------------- merger terms


def test_merger_item_section_and_candidate():
    from veyra.sec import merger_terms as mt

    body = (
        "Item 1.01 Entry into a Material Definitive Agreement. On May 1, Acme entered into an "
        "Agreement and Plan of Merger with Beta. Each share will be converted into the right to "
        "receive $25.00 in cash. " + "x " * 800 + "Item 8.01 Other Events. Press release."
    )
    sec = mt.item_section(body)
    assert sec.startswith("Item 1.01") and "Item 8.01" not in sec
    assert mt.is_candidate(sec)
    assert not mt.is_candidate("Item 1.01 Credit Agreement with a bank, $500 million revolver.")
    assert mt.item_section("Item 2.02 Results.") == "Item 2.02 Results."  # no 1.01: unchanged


def test_merger_parse_reply_coerces_types():
    from veyra.sec import merger_terms as mt

    reply = (
        'Here: {"is_merger_agreement": "true", "filer_role": "target", "cash_per_share": "$1,031.50",'
        ' "exchange_ratio": 0.5, "premium_pct": "27%", "deal_value_usd_m": "n/a", "target": ""}'
    )
    d = mt.parse_reply(reply)
    assert set(d) == set(mt.FIELDS)
    assert d["is_merger_agreement"] is True and d["filer_role"] == "target"
    assert d["cash_per_share"] == 1031.5 and d["exchange_ratio"] == 0.5
    assert d["premium_pct"] == 27.0
    assert d["deal_value_usd_m"] is None and d["target"] is None and d["acquirer"] is None
    assert mt.parse_reply("no json")["is_merger_agreement"] is None


def test_vote_refresh_also_asks_for_the_congress_that_ended(tmp_path, monkeypatch):
    votes = tmp_path / "votes"
    votes.mkdir()
    for n in range(congress_votes.FIRST_CONGRESS, 121):
        for ch in ("H", "S"):
            (votes / f"{ch}{n}_votes.csv.gz").write_bytes(b"old")
    asked = []

    class Answer:
        content = b"new"

    def get(c, url, pause=0.0):
        asked.append(url.rsplit("/", 1)[-1])
        return Answer

    for name in ("VV_DIR", "LEG_DIR", "HIST_DIR"):
        monkeypatch.setattr(congress_votes, name, tmp_path)
    monkeypatch.setattr(congress_votes.nm, "get", get)
    monkeypatch.setattr(congress_votes, "membership_commits", lambda c: [])
    monkeypatch.setattr(congress_votes, "write_manifest", lambda: None)
    congress_votes.download(refresh=True, last_congress=120)
    got = [x for x in asked if x.endswith("_votes.csv")]
    assert got == ["H119_votes.csv", "S119_votes.csv", "H120_votes.csv", "S120_votes.csv"]


def test_append_logs_tolerate_a_line_cut_by_a_crash(tmp_path, monkeypatch):
    from veyra.sec import holdings13f, holdings13f_text, merger_terms

    p = tmp_path / "log.jsonl"
    p.write_text('{"cusip": "1", "answer": {}, "accession": "a", "accn": "b"}\n{"cusip": "2", "an')
    monkeypatch.setattr(holdings13f, "OPENFIGI_CACHE", p)
    monkeypatch.setattr(holdings13f_text, "MISSING_LOG", p)
    assert holdings13f._figi_cache() == {"1": {}}
    assert holdings13f_text._missing() == {"a"}
    assert list(merger_terms.responses(p)) == ["b"]
