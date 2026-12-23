import bz2
import gzip
import json
from datetime import date

import httpx
import polars as pl
import pytest

from veyra.alt import wikipedia as w


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(w.Http, "_sleep", staticmethod(lambda *a, **k: None))


# --------------------------------------------------------------------------- titles and names


def test_norm_title():
    assert w.norm_title("Apple Inc.") == "Apple_Inc."
    assert w.norm_title("AT%26T") == "AT&T"
    assert w.norm_title("apple_inc#History") == "Apple_inc"
    assert w.norm_title(" Procter  &  Gamble ") == "Procter_&_Gamble"
    assert w.rest_title("AC/DC") == "AC%2FDC"


def test_name_score():
    assert w.name_score("ALCOA INC", "Alcoa") == 1.0
    assert w.name_score("INTL BUSINESS MACHINES CORP", "IBM") >= 0.85
    assert w.name_score("Alphabet Inc. Class A", "Alphabet Inc.") == 1.0
    assert w.name_score("Facebook, Inc.", "Meta Platforms") < 0.5
    # A shared first word alone is not a name match.
    assert w.name_score("First Solar", "First Financial Corp") < w.MIN_SCORE["name"]
    assert w.name_score("AT&T INC.", "AT&T") == 1.0
    assert w.best_name_score(["XYZ"], ["Apple Inc.", "Apple"])[0] < 0.5


def test_cusip_isins():
    assert w.cusip_isins("037833100")[0] == "US0378331005"  # Apple
    assert w.cusip_isins("594918104")[0] == "US5949181045"  # Microsoft


# --------------------------------------------------------------------------- map resolution


def _row(sid, qid, how, s, e, score=1.0, ok=True):
    return {
        "security_id": sid,
        "qid": qid,
        "enwiki": qid + "_title",
        "how": how,
        "start": s,
        "end": e,
        "name_score": score,
        "our_name": "x",
        "wd_name": "x",
        "ok": ok,
    }


def test_resolve_priority_and_gaps():
    v = pl.DataFrame(
        [
            _row("A@1", "Q1", "ticker", date(2010, 1, 1), date(2020, 12, 31)),
            _row("A@1", "Q2", "cik", date(2015, 1, 1), date(2020, 12, 31)),
            _row("A@1", "Q3", "cik", date(2012, 1, 1), date(2013, 1, 1), ok=False),
        ]
    )
    r = w.resolve(v)
    got = [(x["qid"], x["valid_from"], x["valid_to"]) for x in r.iter_rows(named=True)]
    assert got == [
        ("Q1", date(2010, 1, 1), date(2014, 12, 31)),
        ("Q2", date(2015, 1, 1), date(2020, 12, 31)),
    ]


def test_subtract():
    assert w._subtract(
        (date(2020, 1, 1), date(2020, 1, 31)), [(date(2020, 1, 10), date(2020, 1, 12))]
    ) == [(date(2020, 1, 1), date(2020, 1, 9)), (date(2020, 1, 13), date(2020, 1, 31))]


# --------------------------------------------------------------------------- title history


def _rev(ts, size, comment=""):
    return {"timestamp": ts, "size": size, "comment": comment, "user": "u"}


def test_title_history_follows_moves():
    revs = [
        _rev("2005-03-01T00:00:00Z", 100),
        _rev("2009-06-01T10:00:00Z", 100, "moved [[Foo Corp]] to [[Foo Corporation]]"),
        _rev("2010-01-01T00:00:00Z", 150),
        _rev("2016-02-03T12:00:00Z", 150, "Bob moved page [[Foo Corporation]] to [[Foo Inc.]]"),
        # A user quoting a move in an edit that changes the size is not a move.
        _rev("2017-01-01T00:00:00Z", 160, "moved page [[Foo Inc.]] to [[Bar]]"),
    ]
    h = w.title_history("Foo Inc.", revs)
    assert h == [
        ("Foo_Corp", date(2005, 3, 1), date(2009, 5, 31)),
        ("Foo_Corporation", date(2009, 6, 1), date(2016, 2, 2)),
        ("Foo_Inc.", date(2016, 2, 3), w.FAR),
    ]


def test_parse_move_formats():
    assert w.parse_move("X moved page [[A b]] to [[C]] over redirect") == ("A_b", "C")
    assert w.parse_move("[[A]] moved to [[B]]") == ("A", "B")
    assert w.parse_move("copyedit") is None


# --------------------------------------------------------------------------- HTTP mocks


def _http(handler) -> w.Http:
    return w.Http(max_rps=1000, transport=httpx.MockTransport(handler))


def test_rest_views_and_404():
    def handler(req: httpx.Request) -> httpx.Response:
        assert req.headers["user-agent"] == w.USER_AGENT
        assert "@" not in req.headers["user-agent"]
        if "Nothing" in req.url.path:
            return httpx.Response(404, json={"type": "not found"})
        assert "/AT%26T/daily/2015070100/2015070300" in str(req.url)
        items = [{"timestamp": "2015070100", "views": 5}, {"timestamp": "2015070200", "views": 7}]
        return httpx.Response(200, json={"items": items})

    with _http(handler) as http:
        assert w.rest_views(http, "AT&T", date(2015, 7, 1), date(2015, 7, 3)) == [
            ("20150701", 5),
            ("20150702", 7),
        ]
        assert w.rest_views(http, "Nothing", date(2015, 7, 1), date(2015, 7, 3)) == []


def test_retry_on_429():
    calls = []

    def handler(req):
        calls.append(1)
        if len(calls) < 3:
            return httpx.Response(429, headers={"retry-after": "0"})
        return httpx.Response(200, json={"ok": 1})

    with _http(handler) as http:
        assert http.get_json("https://example.org/x") == {"ok": 1}
    assert len(calls) == 3


def test_redirect_since_stops_at_other_content():
    revs = [
        {
            "timestamp": "2020-05-01T00:00:00Z",
            "slots": {"main": {"content": "#REDIRECT [[Foo Inc.]]"}},
        },
        {
            "timestamp": "2018-01-01T00:00:00Z",
            "slots": {"main": {"content": "#redirect [[Foo Corporation#History]]"}},
        },
        {
            "timestamp": "2017-01-01T00:00:00Z",
            "slots": {"main": {"content": "'''Bar''' was a company acquired by Foo."}},
        },
    ]

    def handler(req):
        return httpx.Response(200, json={"query": {"pages": [{"pageid": 9, "revisions": revs}]}})

    with _http(handler) as http:
        got = w.redirect_since(http, "Bar", {"Foo_Inc.", "Foo_Corporation"})
    assert got["since"] == "2018-01-01T00:00:00Z" and got["status"] == "since"


def test_page_info_resolves_redirects_and_continues():
    pages = [
        {
            "query": {
                "redirects": [{"from": "Old Co", "to": "New Co"}],
                "pages": [{"pageid": 1, "title": "New Co", "redirects": [{"title": "NCO"}]}],
            },
            "continue": {"rdcontinue": "x", "continue": "||"},
        },
        {"query": {"pages": [{"pageid": 1, "title": "New Co", "redirects": [{"title": "N.C."}]}]}},
    ]

    def handler(req):
        return httpx.Response(200, json=pages[1 if "rdcontinue" in str(req.url) else 0])

    with _http(handler) as http:
        info = w.page_info(http, ["Old Co"])
    assert info["Old Co"]["page_id"] == 1
    assert info["Old Co"]["redirects"] == ["NCO", "N.C."]


# --------------------------------------------------------------------------- dumps


def _dump_lines() -> list[str]:
    """Sorted (wiki, title) lines like a monthly file's."""
    lines = []
    for wiki in ["de.wikipedia", "en.wikibooks", "en.wikipedia", "fr.wikipedia"]:
        titles = [f"T{i:05d}_filler_title_{wiki}" for i in range(6000)]
        if wiki == "en.wikipedia":
            titles += ["Apple_Inc.", "AT%26T", "Zeta_Corp"]
        if wiki == "fr.wikipedia":
            titles.append("Apple_Inc.")
        lines += [f"{wiki} {t} null desktop 7 A3B4" for t in sorted(titles)]
    return lines


def _dump_bytes() -> bytes:
    """A synthetic monthly file in several bzip2 blocks (level 1 = 100k)."""
    return bz2.compress(("\n".join(_dump_lines()) + "\n").encode(), compresslevel=1)


def _range_handler(blob: bytes):
    def handler(req: httpx.Request) -> httpx.Response:
        if req.method == "HEAD":
            return httpx.Response(200, headers={"content-length": str(len(blob))})
        rng = req.headers.get("range", "")
        a, _, b = rng.removeprefix("bytes=").partition("-")
        a = int(a)
        b = int(b) if b else len(blob) - 1
        return httpx.Response(206, content=blob[a : b + 1])

    return handler


def test_find_blocks_and_first_wiki():
    blob = _dump_bytes()
    blocks = w.find_blocks(blob)
    assert blocks[0] == 32  # right after "BZh1"
    assert len(blocks) >= 4
    wikis = [w.first_wiki_after(blob, b) for b in blocks[1:-1]]
    assert wikis == sorted(wikis)


def test_bitshifter_matches_one_shot():
    data = bytes(range(256)) * 3
    for k in range(8):
        sh = w.BitShifter(k)
        out = sh.feed(data[:100]) + sh.feed(data[100:])
        assert out == w.BitShifter(k).feed(data)


def test_scan_month_reads_only_en_and_decodes(monkeypatch, tmp_path):
    blob = _dump_bytes()
    monkeypatch.setattr(w, "PROBE", 20_000)
    with _http(_range_handler(blob)) as http:
        df = w.scan_month(2013, 2, {"Apple_Inc.", "AT&T"}, http=http, tmp=tmp_path)
    assert set(df["title"]) == {"Apple_Inc.", "AT&T"}
    a = df.filter(pl.col("title") == "Apple_Inc.").sort("date")
    assert a["date"].to_list() == [date(2013, 2, 1), date(2013, 2, 2)]
    assert a["views"].to_list() == [3, 4]  # the fr.wikipedia line is not counted
    assert df.filter(pl.col("title") == "AT&T")["raw_title"][0] == "AT%26T"
    assert not list(tmp_path.iterdir())  # the temporary download is deleted


def test_sparse_scan_matches_full_decode(tmp_path):
    """Every wanted line is found, including lines split across blocks, while most blocks
    are never decoded."""
    blob = _dump_bytes()
    path = tmp_path / "x.bz2part"
    path.write_bytes(blob[4:])  # a raw stream without its header, as downloaded
    bf = w.BlockFile(path)
    lines = _dump_lines()
    en = [ln.split(" ")[1] for ln in lines if ln.startswith("en.wikipedia ")]
    wanted = set(en[::400]) | {"Zeta_Corp"}
    rows, decoded = w.sparse_scan(bf, wanted, 2013, 3)
    found = {r[0] for r in rows}
    assert found == wanted
    assert len(rows) == 2 * len(wanted)  # two days each, no line counted twice
    assert decoded < len(bf)
    # Wanted titles at every block boundary: rebuild split lines.
    rows_all, _ = w.sparse_scan(bf, set(en), 2013, 3)
    assert len(rows_all) == 2 * len(set(en))
    assert len(bf.text(len(bf) - 1)) > 0  # the last block decodes despite the stream CRC
    bf.close()


def test_decode_days():
    assert w.decode_days("A3B4[1", 2013, 1) == [
        (date(2013, 1, 1), 3),
        (date(2013, 1, 2), 4),
        (date(2013, 1, 27), 1),
    ]
    assert w.decode_days("^2", 2013, 2) == []  # day 30 does not exist in February


# --------------------------------------------------------------------------- build


def test_article_views_and_known():
    titles = pl.DataFrame(
        [
            {
                "page_id": 1,
                "title": "Foo_Corp",
                "role": "article",
                "valid_from": date(2005, 1, 1),
                "valid_to": date(2016, 2, 2),
            },
            {
                "page_id": 1,
                "title": "Foo_Inc.",
                "role": "article",
                "valid_from": date(2016, 2, 3),
                "valid_to": w.FAR,
            },
            {
                "page_id": 1,
                "title": "Foo_Corp",
                "role": "redirect",
                "valid_from": date(2016, 2, 4),
                "valid_to": w.FAR,
            },
        ],
        schema=w.TITLE_SCHEMA,
    )
    views = pl.DataFrame(
        [
            (1, "Foo_Corp", date(2016, 2, 2), 10, "pageviews"),
            (1, "Foo_Inc.", date(2016, 2, 2), 99, "pageviews"),  # before it was the title
            (1, "Foo_Corp", date(2016, 2, 5), 3, "pageviews"),
            (1, "Foo_Inc.", date(2016, 2, 5), 20, "pageviews"),
        ],
        schema=["page_id", "title", "date", "views", "source"],
        orient="row",
    )
    av = w.article_views(views, titles)
    r = {x["date"]: x for x in av.iter_rows(named=True)}
    assert r[date(2016, 2, 2)]["views"] == 10
    assert r[date(2016, 2, 5)]["views"] == 23
    assert r[date(2016, 2, 5)]["views_redirects"] == 3
    assert r[date(2016, 2, 5)]["titles"] == "Foo_Corp|Foo_Inc."

    amap = pl.DataFrame(
        {
            "security_id": ["F@1"],
            "page_id": [1],
            "valid_from": [date(2016, 1, 1)],
            "valid_to": [date(2016, 12, 31)],
        }
    )
    sv = w.security_views(av, amap)
    known = dict(zip(sv["date"], sv["known"], strict=True))
    # Tuesday 2016-02-02 -> Wednesday; Friday 2016-02-05 -> Monday 2016-02-08.
    assert known[date(2016, 2, 2)] == date(2016, 2, 3)
    assert known[date(2016, 2, 5)] == date(2016, 2, 8)


def test_article_views_desktop_split():
    titles = pl.DataFrame(
        [
            {
                "page_id": 1,
                "title": "Foo",
                "role": "article",
                "valid_from": date(2000, 1, 1),
                "valid_to": w.FAR,
            },
            {
                "page_id": 2,
                "title": "Bar",
                "role": "article",
                "valid_from": date(2000, 1, 1),
                "valid_to": w.FAR,
            },
        ],
        schema=w.TITLE_SCHEMA,
    )
    views = pl.DataFrame(
        [
            (1, "Foo", date(2014, 1, 1), 10, 10, "pagecounts"),
            (2, "Bar", date(2014, 1, 2), 5, 5, "pagecounts"),  # Foo missing: a zero day
            (1, "Foo", date(2020, 1, 1), 30, 12, "pageviews"),  # dump: desktop of all access
            (1, "Foo", date(2020, 2, 1), 40, None, "pageviews"),  # REST: no split
        ],
        schema=["page_id", "title", "date", "views", "views_desktop", "source"],
        orient="row",
    )
    av = w.article_views(views, titles).filter(pl.col("page_id") == 1)
    r = {x["date"]: x["views_desktop"] for x in av.iter_rows(named=True)}
    assert r == {
        date(2014, 1, 1): 10,
        date(2014, 1, 2): 0,
        date(2020, 1, 1): 12,
        date(2020, 2, 1): None,
    }


def test_known_skips_holidays():
    df = pl.DataFrame({"date": [date(2019, 12, 24), date(2019, 7, 3)]})
    out = w.with_known(df, 1)
    assert out["known"].to_list() == [date(2019, 12, 26), date(2019, 7, 5)]


def test_edit_counts(tmp_path, monkeypatch):
    monkeypatch.setattr(w, "RAW", tmp_path)
    revs = [
        {"timestamp": "2014-01-01T10:00:00Z", "size": 100, "user": "a", "comment": "new"},
        {
            "timestamp": "2014-01-01T11:00:00Z",
            "size": 80,
            "user": "1.2.3.4",
            "anon": True,
            "comment": "vandal",
        },
        {
            "timestamp": "2014-01-01T12:00:00Z",
            "size": 100,
            "user": "b",
            "comment": "Reverted edits by 1.2.3.4",
        },
        {
            "timestamp": "2014-01-02T00:00:00Z",
            "size": 100,
            "user": "c",
            "comment": "c moved page [[A]] to [[B]]",
        },
    ]
    (tmp_path / "revisions").mkdir()
    (tmp_path / "revisions" / "5.json.gz").write_bytes(gzip.compress(json.dumps(revs).encode()))
    ec = w.edit_counts([5])
    assert ec.height == 1
    r = ec.row(0, named=True)
    assert (r["edits"], r["editors"], r["anon_edits"], r["reverts"]) == (3, 3, 1, 1)
    assert (r["bytes_added"], r["bytes_removed"]) == (120, 20)


def test_suspicious_redirects():
    views = pl.DataFrame(
        [
            (1, "Foo_Inc.", date(2016, 1, 1), 10_000),
            (1, "FOO", date(2016, 1, 1), 100),  # an ordinary redirect
            (1, "Old_Foo", date(2016, 1, 1), 5_000),  # article-like traffic
            (1, "Tiny", date(2016, 1, 1), 900),
        ],
        schema=["page_id", "title", "date", "views"],
        orient="row",
    )
    cur = pl.DataFrame({"page_id": [1], "title": ["Foo_Inc."]})
    assert w.suspicious_redirects(views, cur)["title"].to_list() == ["Old_Foo"]


def test_title_table_rules(tmp_path, monkeypatch):
    monkeypatch.setattr(w, "RAW", tmp_path / "raw")
    monkeypatch.setattr(w, "CLEAN", tmp_path / "clean")
    info = {
        "Foo Inc.": {
            "page_id": 1,
            "title": "Foo Inc.",
            "redirects": ["FOO", "Old Foo", "Bar Corp", "Unchecked"],
        }
    }
    w.write_json_gz(w.RAW / "pages" / "info.json.gz", info)
    w.write_json_gz(
        w.RAW / "pages" / "redirect_since.json.gz",
        {
            "1|Old_Foo": {"status": "always", "since": "2016-02-03T00:00:00Z"},
            "1|Bar_Corp": {"status": "since", "since": "2018-05-01T10:00:00Z"},
        },
    )
    sus = pl.DataFrame({"page_id": [1, 1, 1], "title": ["Old_Foo", "Bar_Corp", "Unchecked"]})
    w.write_parquet_atomic(sus, w.CLEAN / "suspicious_redirects.parquet")
    tt = w.title_table()
    got = {r["title"]: (r["role"], r["valid_from"]) for r in tt.iter_rows(named=True)}
    assert got == {
        "Foo_Inc.": ("article", date(2001, 1, 1)),
        "FOO": ("redirect", date(2001, 1, 1)),
        "Old_Foo": ("redirect", date(2001, 1, 1)),  # a former title: counts throughout
        "Bar_Corp": ("redirect", date(2018, 5, 2)),  # a merged article: only once redirected
    }


def test_dump_months():
    assert w.dump_months(date(2014, 11, 1), date(2015, 2, 1)) == [
        (2014, 11),
        (2014, 12),
        (2015, 1),
        (2015, 2),
    ]
    assert w._months("2012-01:2012-03") == [(2012, 1), (2012, 2), (2012, 3)]
    assert w.dump_months()[0] == (2012, 1)


def test_filter_lines_daily_file_uses_total():
    text = (
        "en.wikipedia Apple_Inc. 856 desktop 120 A50B70\n"
        "en.wikipedia Apple_Inc. 856 mobile-web 30 C30\n"
        "en.wiktionary Apple_Inc. null desktop 9 A9\n"
    )
    rows = w.filter_lines(text, {"Apple_Inc."}, 2026, 12, day=9)
    assert rows == [
        ("Apple_Inc.", "Apple_Inc.", "desktop", date(2026, 12, 9), 120),
        ("Apple_Inc.", "Apple_Inc.", "mobile-web", date(2026, 12, 9), 30),
    ]


def test_missing_month_falls_back_to_daily_files(tmp_path, monkeypatch):
    calls = []

    def fake_scan(year, month, wanted, http=None, tmp=None, day=None, host=""):
        calls.append(day)
        if day is None or day == 5:
            raise FileNotFoundError("no file")
        return pl.DataFrame(
            {
                "title": ["Foo"],
                "raw_title": ["Foo"],
                "access": ["desktop"],
                "date": [date(year, month, day)],
                "views": [day],
            }
        )

    monkeypatch.setattr(w, "scan_month", fake_scan)
    tset = tmp_path / "titles_abc.json.gz"
    w.write_json_gz(tset, ["Foo"])
    out = tmp_path / "2014-02.parquet"
    n = w._scan_month_to_file(2014, 2, str(tset), str(out), "https://example.org")
    assert n == 27 and calls[0] is None and calls[1:] == list(range(1, 29))
    assert pl.read_parquet(out)["views"].sum() == sum(range(1, 29)) - 5
    side = json.loads((tmp_path / "2014-02.json").read_text())
    assert side["from"] == "daily" and side["titles"] == "abc"
    assert side["missing_days"] == ["2014-02-05"]
    # Days are kept, so a rerun of the month does not download them again.
    out.unlink()
    calls.clear()
    w._scan_month_to_file(2014, 2, str(tset), str(out), "https://example.org")
    assert calls == [None, 5]  # only the missing day is tried again


def test_a_month_whose_last_days_are_not_published_yet_is_not_done(tmp_path, monkeypatch):
    class Now(w.datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 2, tzinfo=tz)

    def fake_scan(year, month, wanted, http=None, tmp=None, day=None, host=""):
        if day is None or day == 30:
            raise FileNotFoundError("no file")
        return pl.DataFrame({"title": ["Foo"], "date": [date(year, month, day)], "views": [1]})

    monkeypatch.setattr(w, "datetime", Now)
    monkeypatch.setattr(w, "scan_month", fake_scan)
    tset = tmp_path / "titles_abc.json.gz"
    w.write_json_gz(tset, ["Foo"])
    out = tmp_path / "2026-11.parquet"
    with pytest.raises(RuntimeError, match="2026-11-30: no file yet"):
        w._scan_month_to_file(2026, 11, str(tset), str(out), "https://example.org")
    assert not w._month_done(tmp_path, "2026-11", {"Foo"})


def test_daily_files_of_a_month_with_a_monthly_file_are_not_added_twice(tmp_path, monkeypatch):
    monkeypatch.setattr(w, "RAW", tmp_path)
    w.write_json_gz(
        tmp_path / "pages" / "info.json.gz",
        {"Foo": {"page_id": 1, "title": "Foo", "redirects": []}},
    )

    def dump(path, day, views):
        path.parent.mkdir(parents=True, exist_ok=True)
        pl.DataFrame({"title": ["Foo"], "raw_title": ["Foo"], "access": ["desktop"],
                      "date": [day], "views": [views]}).write_parquet(path)  # fmt: skip

    d = tmp_path / "pagecounts"
    dump(d / "2020-01.parquet", date(2020, 1, 31), 10)
    dump(d / "daily" / "2020-01-31.parquet", date(2020, 1, 31), 10)  # fetched before the month
    dump(d / "daily" / "2020-02-01.parquet", date(2020, 2, 1), 7)
    v = w.raw_title_views().sort("date")
    assert v["views"].to_list() == [10, 7]
