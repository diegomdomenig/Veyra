"""Tests for veyra.alt.{sponsors,fda,trials,patents}: synthetic fixtures, no network."""

from __future__ import annotations

import json
import zipfile
from datetime import date

import httpx
import polars as pl
import pytest

from veyra.alt import fda, patents, sponsors, trials
from veyra.alt.sponsors import Matcher, core, distinctive, norm
from veyra.ingest.atomic import write_json_gz

D = date


# ------------------------------------------------------------------------------ sponsors


def test_norm_and_distinctive():
    assert norm("Eli Lilly and Company") == "ELI LILLY"
    assert norm("Merck Sharp & Dohme LLC") == "MERCK SHARP DOHME"
    assert norm("AMAZON.COM, INC.") == "AMAZON"
    assert norm("Novo Nordisk A/S") == "NOVO NORDISK A S" or norm("Novo Nordisk A/S").startswith(
        "NOVO NORDISK"
    )
    assert distinctive("GENERAL ELECTRIC")  # two words, both stop-words
    assert not distinctive("GENERAL")
    assert not distinctive("ABC")
    assert core("CISCO SYSTEMS") == "CISCO"
    assert core("UNITED TECHNOLOGIES") == ""  # "UNITED" alone is a stop-word


def _matcher() -> Matcher:
    spans = pl.DataFrame(
        {
            "key": ["PFIZER", "WYETH", "COOPER", "ACME WIDGETS", "ACME WIDGETS", "MERCK"],
            "security_id": ["PFE@1", "WYE@1", "COO@1", "AW@1", "AW@2", "MRK@1"],
            "valid_from": [D(2004, 1, 2)] * 6,
            "valid_to": [D(2026, 1, 1), D(2009, 10, 30), D(2026, 1, 1)] + [D(2026, 1, 1)] * 3,
            "source": ["universe"] * 6,
        }
    )
    tickers = pl.DataFrame(
        {
            "ticker": ["PFE", "WYE", "COO", "AW", "AW2", "MRK"],
            "security_id": ["PFE@1", "WYE@1", "COO@1", "AW@1", "AW@2", "MRK@1"],
            "start_date": [D(2004, 1, 2)] * 6,
            "end_date": [D(2026, 1, 1), D(2009, 10, 30)] + [D(2026, 1, 1)] * 4,
        }
    )
    lines = {s: [s] for s in tickers["security_id"]}
    return Matcher(spans, tickers, lines)


def _map(m: Matcher, name: str, d: date) -> list[str | None]:
    df = pl.DataFrame({"n": [name], "d": [d]})
    return m.map_events(df, "n", "d")["security_id"].to_list()


def test_matcher_alias_windows_and_rules():
    m = _matcher()
    # Wyeth: its own security before the Pfizer deal closed, Pfizer after
    assert _map(m, "Wyeth Pharmaceuticals Inc", D(2008, 1, 1)) == ["WYE@1"]
    assert _map(m, "Wyeth Pharmaceuticals Inc", D(2012, 1, 1)) == ["PFE@1"]
    assert _map(m, "Wyeth is now a wholly owned subsidiary of Pfizer", D(2012, 1, 1)) == ["PFE@1"]
    # generic suffixes allowed, other words not
    assert _map(m, "Pfizer Laboratories Div Pfizer Inc", D(2012, 1, 1)) == ["PFE@1"]
    assert _map(m, "Merck Sharp & Dohme LLC", D(2012, 1, 1)) == ["MRK@1"]
    assert _map(m, "Merck KGaA, Darmstadt, Germany", D(2012, 1, 1)) == [None]
    assert _map(m, "Cooper Tire & Rubber", D(2012, 1, 1)) == [None]
    # known non-universe parent stays unmapped
    assert _map(m, "Genentech, Inc.", D(2015, 1, 1)) == [None]
    # FDA "X SUB Y": the parent
    assert _map(m, "KING SUB PFIZER", D(2015, 1, 1)) == ["PFE@1"]


def test_matcher_ambiguous_name_is_unmapped():
    m = _matcher()
    assert _map(m, "Acme Widgets Inc", D(2015, 1, 1)) == [None]


def test_matcher_company_lines_repeat_rows():
    m = _matcher()
    m.lines["PFE@1"] = ["PFE@1", "PFE@2"]
    m._cache.clear()
    out = m.map_events(pl.DataFrame({"n": ["Pfizer Inc"], "d": [D(2015, 1, 1)]}), "n", "d")
    assert sorted(out["security_id"]) == ["PFE@1", "PFE@2"]
    assert out["n_lines"].to_list() == [2, 2]
    # a line that stopped trading (SGP shares Merck's CIK) gets nothing after its end
    m.life["PFE@2"] = (D(2004, 1, 2), D(2009, 11, 3))
    out = m.map_events(pl.DataFrame({"n": ["Pfizer Inc"], "d": [D(2015, 1, 1)]}), "n", "d")
    assert out["security_id"].to_list() == ["PFE@1"]


def test_get_json_retries_429():
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        if calls["n"] == 1:
            return httpx.Response(429, headers={"Retry-After": "0.01"})
        return httpx.Response(200, json={"ok": True})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        assert sponsors.get_json(http, "https://x/y") == {"ok": True}
    assert calls["n"] == 2


def test_download_file_writes_and_skips(tmp_path):
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=b"abc")

    dest = tmp_path / "f.bin"
    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        sponsors.download_file("https://x/f", dest, http)
        assert dest.read_bytes() == b"abc"
        dest.write_bytes(b"kept")
        sponsors.download_file("https://x/f", dest, http)  # on disk: skipped
    assert dest.read_bytes() == b"kept"


def test_download_file_refresh_keeps_the_old_file_until_the_new_is_whole(tmp_path, monkeypatch):
    monkeypatch.setattr(sponsors.time, "sleep", lambda s: None)
    dest = tmp_path / "f.bin"
    dest.write_bytes(b"old")

    def down(request: httpx.Request) -> httpx.Response:
        return httpx.Response(503)

    def up(request: httpx.Request) -> httpx.Response:
        assert "range" not in request.headers  # no resuming of a part of the old version
        return httpx.Response(200, content=b"new")

    with (
        httpx.Client(transport=httpx.MockTransport(down)) as http,
        pytest.raises((httpx.HTTPError, RuntimeError)),
    ):
        sponsors.download_file("https://x/f", dest, http, retries=1, refresh=True)
    assert dest.read_bytes() == b"old"
    dest.with_name(dest.name + ".part").write_bytes(b"ol")
    with httpx.Client(transport=httpx.MockTransport(up)) as http:
        sponsors.download_file("https://x/f", dest, http, refresh=True)
    assert dest.read_bytes() == b"new"


@pytest.mark.parametrize("module", ["fda", "bea_io"])
def test_a_failed_refresh_deletes_nothing(module, tmp_path, monkeypatch):
    from veyra.alt import bea_io

    mod = {"fda": fda, "bea_io": bea_io}[module]
    monkeypatch.setattr(mod, "RAW", tmp_path)
    if module == "fda":
        files = [fda.bulk_path(ep) for ep in fda.ENDPOINTS]
    else:
        files = [tmp_path / n for n in bea_io.ZIPS]
    for p in files:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"old")

    def fail(url, dest, http=None, retries=5, refresh=False):
        assert refresh and dest.read_bytes() == b"old"
        raise RuntimeError("offline")

    monkeypatch.setattr(mod, "download_file", fail)
    monkeypatch.setattr(mod, "client", lambda *a: httpx.Client(
        transport=httpx.MockTransport(lambda r: httpx.Response(200))))  # fmt: skip
    with pytest.raises(RuntimeError, match="offline"):
        mod.download(refresh=True)
    assert all(p.read_bytes() == b"old" for p in files)


# ----------------------------------------------------------------------------------- FDA


def test_faers_quarters_are_asked_for_only_when_their_reports_are_in(tmp_path, monkeypatch):
    class Today(date):
        @classmethod
        def today(cls):
            return date(2026, 7, 20)  # the first quarter is 111 days old

    monkeypatch.setattr(fda, "date", Today)
    monkeypatch.setattr(fda, "RAW", tmp_path)
    monkeypatch.setattr(fda, "get_json", lambda *a, **k: None)
    fda.download_faers(start=date(2025, 7, 1))
    assert sorted({p.name[:6] for p in (tmp_path / "faers").iterdir()}) == ["2025q3", "2025q4"]


def _openfda_zip(path, records):
    body = json.dumps(
        {"meta": {"results": {"skip": 0, "total": len(records)}}, "results": records}, indent=2
    )
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("x.json", body)


def test_iter_results_streams_small_chunks(tmp_path):
    recs = [{"id": i, "text": "x" * (i * 7), "nested": {"results": [1, 2]}} for i in range(50)]
    p = tmp_path / "a.json.zip"
    _openfda_zip(p, recs)
    assert list(fda.iter_results(p, chunk=64)) == recs
    assert list(fda.iter_results(p)) == recs


def test_approvals_known_rules():
    df = pl.DataFrame(
        {
            "application_type": ["NDA", "ANDA", "ANDA", "NDA"],
            "submission_type": ["ORIG", "ORIG", "ORIG", "SUPPL"],
            "submission_class": ["TYPE 1", None, None, "LABELING"],
            # Friday 2019-03-01; Monday 2019-03-04
            "action_date": [D(2019, 3, 1), D(2019, 3, 1), D(2019, 3, 1), D(2019, 3, 1)],
            "first_doc_date": [None, D(2019, 3, 4), D(2019, 9, 1), None],
        }
    )
    out = fda.approvals_known(df)
    assert out["known"].to_list() == [
        D(2019, 3, 4),  # material: next session
        D(2019, 3, 5),  # posted letter within the lag: the session after it
        D(2019, 3, 11),  # letter years later says nothing: action + 7 days, next session
        D(2019, 3, 11),
    ]
    assert out["known_basis"].to_list()[:2] == ["action_date+1", "first_doc_date+1"]


def test_quarters():
    q = fda.quarters(D(2004, 1, 1), D(2004, 12, 31))
    assert q[0] == (D(2004, 1, 1), D(2004, 3, 31))
    assert q[-1] == (D(2004, 10, 1), D(2004, 12, 31))
    assert len(fda.quarters(D(2004, 1, 1), D(2004, 11, 30))) == 3  # unfinished quarter out


def test_brand_sponsors_drops_shared_and_generic_names():
    apps = pl.DataFrame(
        {
            "application_type": ["NDA", "NDA", "BLA", "NDA"],
            "application_number": ["NDA000001", "NDA000002", "BLA000003", "NDA000004"],
            "sponsor_name": ["PFIZER", "MERCK", "AMGEN", "MYLAN"],
            "brand_names": [["LIPITOR"], ["SHARED"], ["ENBREL"], ["SHARED", "ATORVASTATIN"]],
            "active_ingredients": [["ATORVASTATIN"], ["X"], ["ETANERCEPT"], ["ATORVASTATIN"]],
        }
    )
    b = fda.brand_sponsors(apps).sort("brand")
    assert b["brand"].to_list() == ["ENBREL", "LIPITOR"]
    assert b["application_number"].to_list() == ["BLA000003", "NDA000001"]


# -------------------------------------------------------------------------------- trials


def _study(nct, status="COMPLETED", lead="Pfizer", results=None, last="2020-05-01"):
    s = {
        "protocolSection": {
            "identificationModule": {"nctId": nct, "briefTitle": "t"},
            "statusModule": {
                "overallStatus": status,
                "startDateStruct": {"date": "2018-01"},
                "primaryCompletionDateStruct": {"date": "2019-06-30", "type": "ACTUAL"},
                "studyFirstPostDateStruct": {"date": "2018-02-02"},
                "lastUpdatePostDateStruct": {"date": last},
            },
            "sponsorCollaboratorsModule": {
                "leadSponsor": {"name": lead, "class": "INDUSTRY"},
                "collaborators": [
                    {"name": "NIH", "class": "NIH"},
                    {"name": "Merck", "class": "INDUSTRY"},
                ],
            },
            "designModule": {"studyType": "INTERVENTIONAL", "phases": ["PHASE2", "PHASE3"]},
        },
        "hasResults": results is not None,
    }
    if results:
        s["protocolSection"]["statusModule"]["resultsFirstPostDateStruct"] = {"date": results}
    return s


def test_parse_study_and_events():
    rows = [
        trials.parse_study(_study("NCT1", results="2020-03-03")),
        trials.parse_study(_study("NCT2", status="TERMINATED")),
    ]
    s = pl.DataFrame(rows, schema=trials.STUDY_SCHEMA, orient="row")
    assert s["phase"].to_list() == ["PHASE3", "PHASE3"]
    assert s["start_date"][0] == D(2018, 1, 1)
    sp = trials.sponsors_long(s)
    assert set(sp["sponsor"]) == {"Pfizer", "Merck"}  # NIH is not industry
    ev = trials.events(s).sort("nct_id", "event")
    got = {(r["nct_id"], r["event"]): r["event_date"] for r in ev.iter_rows(named=True)}
    assert got[("NCT1", "results_posted")] == D(2020, 3, 3)
    assert got[("NCT1", "registered")] == D(2018, 2, 2)
    assert got[("NCT2", "terminated")] == D(2020, 5, 1)  # bounded by last update


def test_snapshot_changes():
    def snap(status, has, last, day):
        r = trials.parse_study(_study("NCT1", status=status, last=last))
        r["has_results"] = has
        return pl.DataFrame([r], schema=trials.STUDY_SCHEMA, orient="row").with_columns(
            pl.lit(day).alias("snapshot")
        )

    old = snap("RECRUITING", False, "2026-01-01", D(2026, 6, 1))
    new = snap("TERMINATED", True, "2026-06-10", D(2026, 7, 1))
    ch = trials.snapshot_changes(old, new).sort("event")
    assert ch["event"].to_list() == ["results_posted", "status_terminated"]
    assert ch["event_date"].to_list() == [D(2026, 6, 10)] * 2


def test_trials_download_resumes(tmp_path, monkeypatch):
    monkeypatch.setattr(trials, "RAW", tmp_path)
    pages = {None: (["NCT1"], "t2"), "t2": (["NCT2"], None)}

    def handler(request: httpx.Request) -> httpx.Response:
        tok = request.url.params.get("pageToken")
        if request.url.params.get("countTotal"):
            return httpx.Response(200, json={"totalCount": 2, "studies": []})
        ids, nxt = pages[tok]
        body = {"studies": [_study(i) for i in ids]}
        if nxt:
            body["nextPageToken"] = nxt
        return httpx.Response(200, json=body)

    real = httpx.Client

    def fake_client(timeout=120.0):
        return real(transport=httpx.MockTransport(handler))

    monkeypatch.setattr(trials, "client", fake_client)
    d = trials.download(snapshot=D(2026, 12, 10), pause=0)
    assert sorted(p.name for p in d.glob("page_*")) == ["page_0001.json.gz", "page_0002.json.gz"]
    s = trials.read_snapshot(d)
    assert sorted(s["nct_id"]) == ["NCT1", "NCT2"]
    assert trials.snapshots() == [d]


# ------------------------------------------------------------------------------- patents


def test_bridge_links_pure_permnos_only():
    rows = []
    for i in range(30):  # permno 1: 29 of 30 matched patents on company A
        rows.append((f"p1_{i}", 1, "A@1" if i else "B@1", "A@1" if i else "B@1"))
    for i in range(30):  # permno 2: split between two companies
        rows.append((f"p2_{i}", 2, "A@1" if i % 2 else "B@1", "A@1" if i % 2 else "B@1"))
    pf = pl.DataFrame(
        rows, schema=["patent_id", "permno", "security_id", "company"], orient="row"
    ).with_columns(pl.lit(D(2010, 6, 1)).alias("patent_date"))
    br = patents.bridge(pf)
    assert br["permno"].to_list() == [1]
    assert br["security_id"].to_list() == ["A@1"]
    assert br["lo"][0] < D(2010, 6, 1) < br["hi"][0]


def test_weekly_counts_and_pit_citations():
    pf = pl.DataFrame(
        {
            "patent_id": ["1", "2", "3"],
            "security_id": ["A", "A", "B"],
            "patent_date": [D(2015, 1, 6), D(2015, 1, 6), D(2015, 1, 13)],
            "known": [D(2015, 1, 6), D(2015, 1, 6), D(2015, 1, 13)],
            "share": [1.0, 0.5, 1.0],
            "num_claims": [10, 20, 5],
            "xi_nominal": [1.0, None, 2.0],
            "xi_real": [0.5, None, 1.0],
            "xi_known": [D(2015, 1, 8), None, D(2015, 1, 15)],
        }
    )
    cites = pl.DataFrame({"citing_id": ["9", "3"], "cited_id": ["1", "1"]})
    grant_dates = pl.DataFrame(
        {
            "patent_id": ["1", "2", "3", "9"],
            "patent_date": [D(2015, 1, 6), D(2015, 1, 6), D(2015, 1, 13), D(2016, 3, 1)],
        }
    )
    wk = patents.weekly(pf, cites, grant_dates)
    a = wk.filter((pl.col("security_id") == "A") & (pl.col("grant_date") == D(2015, 1, 6))).row(
        0, named=True
    )
    assert a["patents"] == 2 and a["patents_frac"] == 1.5 and a["claims"] == 20.0
    # citations arrive when the citing patent is granted, never at the cited grant
    a2 = wk.filter((pl.col("security_id") == "A") & (pl.col("grant_date") == D(2016, 3, 1))).row(
        0, named=True
    )
    assert a2["cites_received"] == 1.0 and a2["patents"] == 0
    a3 = wk.filter((pl.col("security_id") == "A") & (pl.col("grant_date") == D(2015, 1, 13))).row(
        0, named=True
    )
    assert a3["cites_received"] == 1.0
    # nothing after the last trading day, however long the patents are cited
    life = pl.DataFrame({"security_id": ["A", "B"], "end_date": [D(2015, 1, 13), D(2020, 1, 1)]})
    cut = patents.weekly(pf, cites, grant_dates, life)
    assert cut.equals(wk.filter(pl.col("grant_date") != D(2016, 3, 1)))


def test_read_json_gz_reads_what_write_json_gz_wrote(tmp_path):
    p = tmp_path / "x" / "a.json.gz"
    write_json_gz(p, {"a": [1, 2]})
    assert sponsors.read_json_gz(p) == {"a": [1, 2]}


@pytest.mark.parametrize(
    "d,expected", [(D(2019, 7, 4), D(2019, 7, 5)), (D(2019, 7, 5), D(2019, 7, 5))]
)
def test_session_on_or_after(d, expected):
    assert sponsors.session_on_or_after(d) == expected


def test_known_after_keeps_nulls():
    df = pl.DataFrame({"d": [D(2020, 7, 2), None, D(2020, 7, 2)]})
    # Friday 2020-07-03 was a holiday
    assert df.select(sponsors.known_after("d"))["d"].to_list() == [
        D(2020, 7, 6),
        None,
        D(2020, 7, 6),
    ]
    empty = pl.DataFrame({"d": [None]}, schema={"d": pl.Date})
    out = empty.select(sponsors.known_after("d"))["d"]
    assert out.to_list() == [None] and out.dtype == pl.Date


def test_health_build_refreshes_the_patent_classes_after_the_patents(tmp_path, monkeypatch):
    """firm_cpc and firm_citation_links follow the name matches in patent_firms, so the
    default build makes them again; the big tables only once."""
    from veyra import cli
    from veyra.alt import patent_classes as pc

    done = []
    monkeypatch.setattr(sponsors.Matcher, "load", classmethod(lambda cls: None))
    for m in (fda, trials, patents):
        monkeypatch.setattr(m, "build", lambda matcher, n=m.__name__: done.append(n))
    monkeypatch.setattr(pc, "CONVERTED", tmp_path / "converted.json")
    monkeypatch.setattr(pc, "download", lambda: done.append("download"))

    def convert_all():
        done.append("convert")
        pc.CONVERTED.touch()
        return {}

    monkeypatch.setattr(pc, "convert_all", convert_all)
    monkeypatch.setattr(pc, "firm_patents", lambda: pl.DataFrame())
    for name in ("build_firm_cpc", "build_firm_links"):
        monkeypatch.setattr(pc, name, lambda fp, n=name: done.append(n) or pl.DataFrame())
    firm = ["build_firm_cpc", "build_firm_links"]
    cli.main(["health", "build"])
    assert done[:3] == ["veyra.alt.fda", "veyra.alt.trials", "veyra.alt.patents"]
    assert done[3:] == ["convert", *firm]
    done.clear()
    cli.main(["health", "build"])
    assert done[3:] == firm  # converted before
    done.clear()
    cli.main(["health", "build", "--only", "patents"])
    assert done == ["veyra.alt.patents"]
