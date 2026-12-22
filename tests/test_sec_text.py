import gzip
import json
from collections import Counter
from datetime import UTC, date, datetime

import httpx
import polars as pl
import pytest

from veyra.sec import text
from veyra.sec import text_parse as tp
from veyra.sec.client import SecClient

# ----------------------------------------------------------------------------- fixtures

SGML_8K = b"""<SEC-DOCUMENT>0000000001-15-000001.txt : 20150428
<SEC-HEADER>0000000001-15-000001.hdr.sgml : 20150428
<ACCEPTANCE-DATETIME>20150428161502
CONFORMED SUBMISSION TYPE:\t8-K
</SEC-HEADER>
<DOCUMENT>
<TYPE>8-K
<SEQUENCE>1
<FILENAME>f8k.htm
<TEXT>
<html><body><p>Item 2.02 Results of Operations</p></body></html>
</TEXT>
</DOCUMENT>
<DOCUMENT>
<TYPE>EX-99.1
<SEQUENCE>2
<FILENAME>ex991.htm
<DESCRIPTION>PRESS RELEASE
<TEXT>
<html><body><p><b>Acme Reports Record First Quarter</b></p>
<p>Revenue rose 12% to $1.2 billion. Net income was strong.</p></body></html>
</TEXT>
</DOCUMENT>
<DOCUMENT>
<TYPE>GRAPHIC
<SEQUENCE>3
<FILENAME>logo.jpg
<TEXT>
begin 644 logo.jpg
</TEXT>
</DOCUMENT>
</SEC-DOCUMENT>
"""

FILLER = " ".join(["The company sells products to customers in many markets."] * 30)
RISKS = "".join(
    f"<p><b>Our business could suffer if risk number {i} were to happen to us.</b></p>"
    f"<p>{FILLER}</p>"
    for i in range(4)
)
TENK_HTML = f"""<html><head><title>10-K</title><style>p {{color:red}}</style></head><body>
<ix:header><ix:hidden>dei:Secret 123</ix:hidden></ix:header>
<p>TABLE OF CONTENTS</p>
<table>
<tr><td>Item 1.</td><td>Business</td><td>3</td></tr>
<tr><td>Item 1A.</td><td>Risk Factors</td><td>5</td></tr>
<tr><td>Item 3.</td><td>Legal Proceedings</td><td>9</td></tr>
<tr><td>Item 7.</td><td>Management&#8217;s Discussion and Analysis</td><td>12</td></tr>
<tr><td>Item 7A.</td><td>Quantitative and Qualitative Disclosures About Market Risk</td></tr>
<tr><td>Item 8.</td><td>Financial Statements and Supplementary Data</td></tr>
</table>
<p style="font-weight:bold">PART I</p>
<p><b>Item 1. Business</b></p>
<p>{FILLER}</p>
<p>Sales to Wal-Mart Stores, Inc. accounted for 21% of our net sales in 2015.</p>
<p>Customers in Taiwan accounted for 30% of our net sales.</p>
<p><b>Item&nbsp;1A. Risk Factors</b></p>
{RISKS}
<p><b>Item 3. Legal Proceedings</b></p>
<p>None.</p>
<p>3</p>
<p><b>Item 7. Management&#8217;s Discussion and Analysis of Financial Condition</b></p>
<p>{FILLER} Revenue increased because demand was strong.</p>
<div><span style="font-weight: 700">Item 7A. Quantitative and Qualitative Disclosures
About Market Risk</span></div>
<p>{FILLER} We are exposed to interest rate risk.</p>
<p><b>Item 8. Financial Statements and Supplementary Data</b></p>
<p>Note 12. Major customers. Apple Inc. and Dell Inc. represented 14% and 11%,
respectively, of revenue.</p>
<p>SIGNATURES</p>
</body></html>"""

TENQ_HTML = f"""<html><body>
<p>PART I. FINANCIAL INFORMATION</p>
<p>Item 1. Financial Statements</p><p>{FILLER}</p>
<p>Item 2. Management's Discussion and Analysis of Financial Condition and Results</p>
<p>{FILLER} Quarterly revenue grew.</p>
<p>Item 3. Quantitative and Qualitative Disclosures About Market Risk</p><p>{FILLER}</p>
<p>Item 4. Controls and Procedures</p><p>{FILLER}</p>
<p>PART II. OTHER INFORMATION</p>
<p>Item 1. Legal Proceedings</p><p>None.</p>
<p>Item 1A. Risk Factors</p><p>{FILLER} New tariff risks.</p>
<p>Item 2. Unregistered Sales of Equity Securities and Use of Proceeds</p><p>None.</p>
<p>Item 6. Exhibits</p>
</body></html>"""


# ----------------------------------------------------------------------------- fetching


def test_split_submission_and_keep_docs():
    accepted, docs = text.split_submission(SGML_8K)
    assert accepted == "20150428161502"
    assert [d["type"] for d in docs] == ["8-K", "EX-99.1", "GRAPHIC"]
    assert docs[1]["filename"] == "ex991.htm" and "Record First Quarter" in docs[1]["body"]
    assert [d["type"] for d in text.keep_docs("8-K", docs)] == ["EX-99.1"]
    tenk = [{"type": "10-K"}, {"type": "EX-13.1"}, {"type": "EX-21"}]
    assert [d["type"] for d in text.keep_docs("10-K", tenk)] == ["10-K", "EX-13.1"]
    assert [d["type"] for d in text.keep_docs("10-Q", [{"type": "10-Q"}, {"type": "EX-31"}])] == [
        "10-Q"
    ]


def test_submission_rows_filters_forms_items_and_dates():
    page = {
        "accessionNumber": ["a1", "a2", "a3", "a4", "a5"],
        "filingDate": ["2015-02-01", "2015-04-28", "2015-05-01", "2003-03-01", "2015-06-01"],
        "reportDate": ["2014-12-31", "2015-04-28", "2015-03-31", "2002-12-31", ""],
        "acceptanceDateTime": ["2015-02-01T21:00:00.000Z"] * 5,
        "form": ["10-K", "8-K", "8-K", "10-K", "4"],
        "items": ["", "2.02,9.01", "5.02", "", ""],
        "primaryDocument": ["k.htm", "e.htm", "x.htm", "old.txt", "f4.xml"],
        "size": [100, 200, 300, 400, 500],
    }
    rows = text.submission_rows([page], "0000000001")
    assert [r["accessionNumber"] for r in rows] == ["a1", "a2"]


def _mock_client(routes: dict[str, bytes]) -> SecClient:
    def handler(req: httpx.Request) -> httpx.Response:
        body = routes.get(str(req.url))
        return httpx.Response(200, content=body) if body is not None else httpx.Response(404)

    return SecClient(user_agent="test test@example.com", max_rps=1000,
                     transport=httpx.MockTransport(handler))  # fmt: skip


def test_fetch_one_txt_and_primary(tmp_path, monkeypatch):
    monkeypatch.setattr(text, "FILINGS_DIR", tmp_path)
    base = "https://www.sec.gov/Archives/edgar/data/1/000000000115000001/"
    client = _mock_client(
        {
            base + "0000000001-15-000001.txt": SGML_8K,
            base + "k.htm": TENK_HTML.encode(),
        }
    )
    r8 = {"accn": "0000000001-15-000001", "cik": "0000000001", "form": "8-K",
          "filed": date(2015, 4, 28), "primary_doc": "f8k.htm", "size": len(SGML_8K)}  # fmt: skip
    rec = text.fetch_one(client, r8)
    assert rec["status"] == "ok" and rec["source"] == "txt" and rec["n_docs"] == 1
    raw = text.load_raw(text.raw_path(r8["accn"], r8["filed"]))
    assert raw["accepted_hdr"] == "20150428161502" and raw["docs"][0]["type"] == "EX-99.1"

    rk = r8 | {"form": "10-K", "primary_doc": "k.htm", "size": 50_000_000}
    rec = text.fetch_one(client, rk)
    assert rec["source"] == "primary"
    rm = r8 | {"accn": "0000000001-15-000009", "form": "10-K", "primary_doc": "nope.htm",
               "size": 50_000_000}  # fmt: skip
    assert text.fetch_one(client, rm)["status"] == "missing"
    client.close()


# ----------------------------------------------------------------------------- text


def test_doc_lines_html_hides_xbrl_header_and_flags_emphasis():
    lines, emph = tp.doc_lines(TENK_HTML)
    joined = "\n".join(lines)
    assert "Secret" not in joined and "color:red" not in joined
    assert "3" not in lines  # page number dropped
    i = lines.index("Item 1. Business")
    assert emph[i]
    assert not emph[i + 1]
    # table cells of one row stay on one line
    assert any(x.startswith("Item 7.") and "Discussion" in x for x in lines[:10])
    # a styled span counts as emphasis
    k = max(j for j, x in enumerate(lines) if x.startswith("Item 7A."))
    assert emph[k]


def test_unwrap_and_plain_text():
    doc = (
        "<DOCUMENT>\n<TYPE>10-K\n<TEXT>\nITEM 1. BUSINESS\nWe make\nwidgets.\n\nNext para.\n</TEXT>"
    )
    body = tp.unwrap(doc)
    assert "<TYPE>" not in body
    lines, emph = tp.doc_lines(doc)
    assert lines == ["ITEM 1. BUSINESS", "We make widgets.", "Next para."]
    assert emph == [False] * 3


def test_split_10k_picks_body_over_table_of_contents():
    lines, emph = tp.doc_lines(TENK_HTML)
    spans = tp.split_10k(lines)
    a, b = spans["7"]
    assert lines[a].startswith("Item 7.") and "Revenue increased" in "\n".join(lines[a:b])
    assert "interest rate risk" not in "\n".join(lines[a:b])
    a, b = spans["1A"]
    assert tp.risk_headings(lines[a:b], emph[a:b]) == 4


def test_tag_10k_rejects_cross_references():
    assert tp.tag_10k("Item 7. Management's Discussion and Analysis") == "7"
    assert tp.tag_10k("ITEM 1A - RISK FACTORS") == "1A"
    assert tp.tag_10k("Items 1 and 2. Business and Properties") == "1"
    assert tp.tag_10k("Item 10. Directors, Executive Officers") == "10"
    assert tp.tag_10k("RISK FACTORS") == "1A"
    long = "Item 7 of this report discusses " + "many things " * 30
    assert tp.tag_10k(long) is None


def test_split_10q():
    lines, _ = tp.doc_lines(TENQ_HTML)
    spans = tp.split_10q(lines)
    a, b = spans["I-2"]
    body = "\n".join(lines[a:b])
    assert "Quarterly revenue grew" in body and "Quantitative" not in body
    a, b = spans["II-1A"]
    body = "\n".join(lines[a:b])
    assert "tariff" in body and "Unregistered" not in body


def test_parse_filing_10k_and_8k():
    res = tp.parse_filing("10-K", [{"type": "10-K", "body": TENK_HTML}])
    st = res["status"]
    assert st["1"] == st["1A"] == st["7"] == st["7A"] == "found"
    assert st["3"] == "short"  # 'None.'
    secs = {s["section"]: s for s in res["sections"]}
    assert secs["1A"]["n_headings"] == 4 and secs["7"]["n_headings"] is None
    names = {(c["customer"], c["pct"]) for c in res["customers"]}
    assert ("Wal-Mart Stores, Inc", 21.0) in names
    assert ("Apple Inc", 14.0) in names and ("Dell Inc", 11.0) in names
    assert not any("Taiwan" in n for n, _ in names)

    _, docs = text.split_submission(SGML_8K)
    res = tp.parse_filing("8-K", text.keep_docs("8-K", docs))
    assert res["sections"][0]["section"] == "EX-99"
    assert "Record First Quarter" in res["sections"][0]["text"]


def test_compact_doc_round_trip():
    d = {"type": "10-K", "body": TENK_HTML}
    c = tp.compact_doc(d)
    assert "body" not in c
    assert tp.lines_of(c) == tp.lines_of(d)
    assert tp.parse_filing("10-K", [c])["status"] == tp.parse_filing("10-K", [d])["status"]


# ----------------------------------------------------------------------------- customers


@pytest.mark.parametrize(
    "sentence,expected",
    [
        ("Our largest customer, Walmart Inc., accounted for approximately 18% of our "
         "consolidated net sales in 2018.", [("Walmart Inc", 18.0)]),
        ("In 2004, sales to McKesson, Cardinal and AmerisourceBergen accounted for "
         "approximately 19%, 17% and 10%, respectively, of the Company's total net sales.",
         [("McKesson", 19.0), ("Cardinal", 17.0), ("AmerisourceBergen", 10.0)]),
        ("Approximately 94.5 percent of our revenue came from U.S. government contracts.",
         [("U.S. Government", 94.5)]),
        ("Sales to the Company's largest customer, Southern Wine and Spirits, represented "
         "15.7% of the Company's sales.", [("Southern Wine and Spirits", 15.7)]),
        ("No customer accounted for more than 10% of net sales.", []),
        ("Customers in Taiwan accounted for 24 percent of total net sales.", []),
        ("Drives represented approximately 13.7% of our net sales in 2006.", []),
        ("Customer A accounted for 12% of our revenues.", []),
    ],
)  # fmt: skip
def test_customers(sentence, expected):
    got = [(c["customer"], c["pct"]) for c in tp.customers([sentence])]
    assert got == expected


def test_sentences_keep_abbreviations():
    s = tp.sentences("Sales to Acme Corp. were 12% of sales. Another sentence follows.")
    assert s == ["Sales to Acme Corp. were 12% of sales.", "Another sentence follows."]


# ----------------------------------------------------------------------------- features


def test_similarity_and_lm():
    a = Counter(tp.tokens("loss loss gain risk"))
    b = Counter(tp.tokens("loss gain gain"))
    assert tp.cosine(a, a) == pytest.approx(1.0)
    assert tp.cosine(a, b) == pytest.approx(4 / (6**0.5 * 5**0.5))
    assert tp.jaccard(a, b) == pytest.approx(2 / 3)
    assert tp.cosine(a, Counter()) is None
    lm = {c: frozenset() for c in tp.LM_CATEGORIES} | {"negative": frozenset({"loss"})}
    assert tp.lm_counts(a, lm)["negative"] == 2


def test_with_known_rules():
    df = pl.DataFrame(
        {
            "accn": ["a", "b", "c", "d", "e"],
            "filed": [date(2015, 4, 28), date(2015, 4, 24), date(2015, 4, 24),
                      date(2015, 12, 24), date(2015, 4, 28)],
            "accepted": [datetime(2015, 4, 28, 14, 0, tzinfo=UTC),  # 10:00 ET
                         datetime(2015, 4, 24, 20, 15, tzinfo=UTC),  # Fri 16:15 ET
                         None, None, None],
            "accepted_hdr": [None, None, "20150424152900", None, "20150428153000"],
        },
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    out = text.with_known(df)
    assert out["known"].to_list() == [
        date(2015, 4, 28),  # same day before 15:30
        date(2015, 4, 27),  # Friday after 15:30 -> Monday
        date(2015, 4, 24),  # header time 15:29 ET
        date(2015, 12, 28),  # no time: next day (25th holiday) -> Monday 28th
        date(2015, 4, 29),  # header 15:30 ET exactly -> next day
    ]
    assert out["accepted"][2] == datetime(2015, 4, 24, 19, 29, tzinfo=UTC)


def test_fiscal_year_convention():
    df = pl.DataFrame({"p": [date(2015, 1, 31), date(2015, 6, 30), date(2015, 12, 31)]})
    assert df.select(text.fiscal_year(pl.col("p")))["p"].to_list() == [2014, 2015, 2015]


def test_raw_file_is_gzipped_json(tmp_path, monkeypatch):
    monkeypatch.setattr(text, "FILINGS_DIR", tmp_path)
    p = text.raw_path("x", date(2010, 1, 2))
    assert p.parent.name == "2010"
    p.parent.mkdir(parents=True)
    p.write_bytes(gzip.compress(json.dumps({"a": 1}).encode()))
    assert text.load_raw(p) == {"a": 1}


def test_feature_rows_compare_with_previous_same_type(tmp_path, monkeypatch):
    monkeypatch.setattr(text, "CLEAN", tmp_path)
    lm = {c: frozenset() for c in tp.LM_CATEGORIES} | {"negative": frozenset({"loss"})}
    monkeypatch.setattr(text, "lm_dictionary", lambda: lm)

    def row(accn, filed, sec, body, ft="10-K", heads=None):
        return {
            "cik": "0000000001", "accn": accn, "form": ft, "form_type": ft, "filed": filed,
            "accepted": datetime(filed.year, filed.month, filed.day, 21, tzinfo=UTC),
            "known": filed, "period": filed, "section": sec, "source": ft,
            "n_words": len(body.split()), "n_headings": heads, "text": body,
        }  # fmt: skip

    rows = [
        row("k1", date(2015, 2, 1), "1A", "loss risk demand", heads=3),
        row("q1", date(2015, 5, 1), "II-1A", "other words", ft="10-Q"),
        row("k2", date(2016, 2, 1), "1A", "loss risk demand tariff", heads=5),
    ]
    df = pl.DataFrame(rows, schema=text.SECTION_SCHEMA)
    for y in (2015, 2016):
        part = df.filter(pl.col("filed").dt.year() == y)
        for ft in ("10-K", "10-Q"):
            p = part.filter(pl.col("form_type") == ft)
            if p.height:
                text._write(p, tmp_path / "sections" / f"year={y}" / f"{ft}.parquet")
    out = {r["accn"]: r for r in text._feature_rows(["0000000001"])}
    assert "prev_accn" not in out["k1"] and "prev_accn" not in out["q1"]
    k2 = out["k2"]
    assert k2["prev_accn"] == "k1" and k2["d_headings"] == 2
    assert k2["jac_prev"] == pytest.approx(3 / 4) and k2["lm_negative"] == 1
    assert k2["cos_prev"] == pytest.approx(3 / (3**0.5 * 2))


def test_submissions_page_is_fetched_once_and_cached(tmp_path, monkeypatch):
    import json as _json

    from veyra.sec import ciks, filings

    monkeypatch.setattr(ciks, "SUBMISSIONS_DIR", tmp_path)
    urls = []

    class Client:
        def get_bytes(self, url):
            urls.append(url)
            if url.endswith("CIK0000000001.json"):
                recent = {"accessionNumber": ["a"], "filingDate": ["2015-01-02"],
                          "reportDate": [""], "acceptanceDateTime": ["2015-01-02T21:00:00.000Z"],
                          "form": ["8-K"], "items": ["2.02"]}  # fmt: skip
                return _json.dumps({"name": "X", "filings": {"recent": recent}}).encode()
            from veyra.sec.client import NotFound

            raise NotFound(404, url)

    rows = filings._rows(Client(), "0000000001")
    assert [r["accessionNumber"] for r in rows] == ["a"]
    assert ciks._fetch_names(Client(), "0000000001") == ["X"]  # from the cache
    assert ciks.submissions_page(Client(), "CIK0000000002.json") == {}  # 404 cached as {}
    assert ciks.submissions_page(Client(), "CIK0000000002.json.gz") == {}
    assert len(urls) == 2 and urls[0].endswith("/submissions/CIK0000000001.json")


class _InProcess:
    """Stands in for the process pool of ``build``."""

    def map(self, fn, *its, chunksize=1):
        return map(fn, *its)


def test_build_part_resumes_after_a_stop_between_its_files(tmp_path, monkeypatch):
    monkeypatch.setattr(text, "CLEAN", tmp_path)

    def parsed(path, compact):
        return {
            "accn": path, "accepted_hdr": None, "n_words_doc": 5, "status": {"1": "found"},
            "sections": [{"section": "1", "source": "10-K", "n_words": 1, "n_headings": 0,
                          "text": path}],
            "customers": [{"customer": "Acme", "pct": 12.0, "combined": False, "sentence": "s",
                           "section": "1"}],
        }  # fmt: skip

    monkeypatch.setattr(text, "parse_path", parsed)
    accns = ["a1", "a2"]
    tgy = pl.DataFrame(
        {
            "cik": ["1", "1"], "accn": accns, "form": ["10-K"] * 2, "form_type": ["10-K"] * 2,
            "filed": [date(2015, 2, 2), date(2015, 2, 3)], "accepted": [None, None],
            "period": [date(2014, 12, 31)] * 2,
        },
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    paths = {a: a for a in accns}

    def part(new):
        return text._build_part(_InProcess(), 2015, "10-K", new, paths, tgy, False, False)

    def tables():
        return {
            k: pl.read_parquet(text._part_path(k, 2015, "10-K"))
            for k in ("sections", "split_status", "customers_stage")
        }

    assert part(["a1"]) == 1
    real = text._write
    for stop in ("split_status", "customers_stage"):  # stopped before writing this file

        def write(df, path, stop=stop):
            if stop in str(path):
                raise KeyboardInterrupt
            real(df, path)

        monkeypatch.setattr(text, "_write", write)
        with pytest.raises(KeyboardInterrupt):
            part(accns)
    monkeypatch.setattr(text, "_write", real)
    assert part(accns) == 1
    for name, t in tables().items():
        assert t["accn"].to_list() == accns, name  # nothing repeated, nothing lost
    assert part(accns) == 0


def test_ex13_years_stay_pending_until_rebuilt(tmp_path, monkeypatch):
    for name in ("EX13_MANIFEST", "EX13_PENDING"):
        monkeypatch.setattr(text, name, tmp_path / name)
    monkeypatch.setattr(text, "FILINGS_DIR", tmp_path / "filings")
    path = text.raw_path("0000000001-15-000001", date(2015, 2, 2))
    path.parent.mkdir(parents=True)
    path.write_bytes(gzip.compress(json.dumps({"docs": []}).encode()))
    cand = pl.DataFrame({"accn": ["0000000001-15-000001"], "cik": ["1"], "filed": ["2015-02-02"]})
    monkeypatch.setattr(text, "ex13_candidates", lambda: cand)

    class Client:
        def __init__(self, **k):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return None

        def get_bytes(self, url):
            if url.endswith("index.json"):
                return b'{"directory": {"item": [{"name": "dex13.htm"}]}}'
            return b"<html>MD&A</html>"

    monkeypatch.setattr("veyra.sec.client.SecClient", Client)
    assert text.fetch_ex13(workers=1) == [2015]
    # stopped before the rebuild: the filing is in the manifest, so it is no longer a candidate
    monkeypatch.setattr(text, "ex13_candidates", lambda: cand.head(0))
    assert text.fetch_ex13(workers=1) == [2015]
    rebuilt = []

    def build(years=None, rebuild=False, workers=8):
        rebuilt.append((years, rebuild))
        return {}

    monkeypatch.setattr(text, "build", build)
    monkeypatch.setattr(text, "download", lambda *a, **k: 0)
    monkeypatch.setattr(text, "build_features", lambda **k: cand)
    monkeypatch.setattr(text, "build_customers", lambda: cand)
    text.update()
    assert rebuilt == [(None, False), ([2015], True)]
    assert text.fetch_ex13(workers=1) == []
