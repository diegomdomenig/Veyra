from veyra.sec import eightk as E8


def test_item_text_drops_cover_signature_and_exhibit_list():
    body = (
        "<html>ACME CORP (Exact name of registrant) 123 Main St, Springfield "
        "<p>Item 8.01 Other Events.</p><p>The Company sold its widget unit.</p>"
        "<p>Item 9.01 Financial Statements and Exhibits. 99.1 Press release</p>"
        "<p>SIGNATURES Pursuant to the requirements of the Securities Exchange Act</p></html>"
    )
    t = E8.item_text(body)
    assert t.startswith("Item 8.01")
    assert "widget" in t
    assert "Springfield" not in t and "9.01" not in t and "SIGNATURE" not in t


def test_tidy_removes_boilerplate_phones_and_emails():
    t = E8.tidy(
        "Revenue rose 12%. The information shall not be deemed filed for purposes of Section 18. "
        "Contact: Jane at (812) 491-4128 or jane@example.com. Guidance raised."
    )
    assert "Revenue rose 12%." in t and "Guidance raised." in t
    assert "Section 18" not in t and "491-4128" not in t and "@" not in t


def test_text_of_combines_items_and_first_ex99():
    raw = {"docs": [
        {"type": "8-K", "body": "Cover Item 2.02 Results of Operations. See exhibit."},
        {"type": "EX-99.2", "body": "Slides"},
        {"type": "EX-99.1", "body": "<p>Q3 sales up 20%.</p>"},
    ]}  # fmt: skip
    t = E8.text_of(raw, "2.02,9.01")
    assert t.startswith("Form 8-K current report. Items: 2.02,9.01.")
    assert "Item 2.02" in t and "Q3 sales up 20%." in t and "Slides" not in t
    assert len(t) <= E8.TEXT_CHARS


_SUB = (
    b"<SEC-DOCUMENT>\n<ACCEPTANCE-DATETIME>20150302101500\n"
    b"<DOCUMENT>\n<TYPE>8-K\n<SEQUENCE>1\n<TEXT>\nItem 8.01 Other events. Main text.\n</TEXT>\n"
    b"</DOCUMENT>\n<DOCUMENT>\n<TYPE>EX-99.1\n<SEQUENCE>2\n<TEXT>\nPress release start"
)


def test_split_submission_keeps_a_cut_last_document():
    acc, docs, cut = E8.split_submission(_SUB)
    assert acc == "20150302101500" and cut is True
    assert [d["type"] for d in docs] == ["8-K", "EX-99.1"]
    assert "Press release start" in docs[1]["body"]
    whole = _SUB + b" and end.\n</TEXT>\n</DOCUMENT>\n</SEC-DOCUMENT>\n"
    acc2, docs2, cut2 = E8.split_submission(whole)
    assert cut2 is False and "and end." in docs2[1]["body"]
    from veyra.sec import text as T

    assert T.split_submission(whole) == (acc2, docs2)  # unchanged on complete bodies


def test_fetch_one_and_manifest_take_their_own_folder(tmp_path):
    from datetime import date

    class Client:
        def get_bytes(self, url):
            return _SUB

    rec = E8.fetch_one(Client(), {"accn": "0001-15-000001", "cik": "123",
                                  "filed": date(2015, 3, 2)}, raw_dir=tmp_path)  # fmt: skip
    assert rec["status"] == "ok" and rec["cut"] is True and rec["n_docs"] == 2
    assert E8.raw_path("0001-15-000001", 2015, tmp_path).exists()
    m = tmp_path / "m.jsonl"
    m.write_text('{"accn": "a"}\n{"bad json\n{"accn": "b"}\n', encoding="utf-8")
    assert E8.manifest(m) == {"a", "b"} and E8.manifest(tmp_path / "none.jsonl") == set()
