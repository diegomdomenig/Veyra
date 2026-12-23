"""Tests for the 10-K peer lists (veyra.links.tenk), on synthetic filings only."""

from __future__ import annotations

from datetime import date

import polars as pl
import pytest

from veyra.links import common, graph, tenk

FORMED = [date(2015, 3, 31), date(2015, 4, 30), date(2015, 5, 29)]
FIRMS = list("ABCDEFGH")  # G has two lines, H never files
IDS = [*(f"{x}@1" for x in FIRMS), "GG@1"]
CIK = {f"{x}@1": f"{i + 1:010d}" for i, x in enumerate(FIRMS)}
CIK["GG@1"] = CIK["G@1"]
TRADE = {
    "oil": "drilling rigs wells crude barrels pipeline acreage reservoir fracturing hydrocarbon",
    "bank": "deposits loans mortgage branches borrowers lending interest checking thrift tellers",
    "drug": "clinical trials molecule therapy patients dosing oncology antibody biologics placebo",
}


def text(trade: str, extra: str = "") -> str:
    body = " ".join(f"The {w} and the {w}s." for w in TRADE[trade].split())
    return (f"Item 1. Business\n{body} {extra}\n" + "We sell products to customers. " * 60
            + "\nCopies are free of charge at www.sec.gov and mention the flamingo.")  # fmt: skip


def filing(firm: str, known: date, body: str, n: int = 0) -> dict:
    return {"cik": CIK[f"{firm}@1"], "accn": f"{firm}-{known}-{n}", "known": known,
            "period": date(known.year - 1, 12, 31), "filed": known, "section": "1",
            "n_words": len(body.split()), "text": body}  # fmt: skip


def first_filings() -> list[dict]:
    d = date(2015, 2, 27)
    trades = {
        "A": "oil",
        "B": "oil",
        "C": "bank",
        "D": "bank",
        "E": "drug",
        "F": "drug",
        "G": "oil",
    }
    return [filing(f, d, text(t, f"Our name is firm{'x' * i}.")) for i, (f, t) in
            enumerate(trades.items())]  # fmt: skip


@pytest.fixture
def world(tmp_path, monkeypatch):
    """Writes filings to disk; returns the function that does it."""
    monkeypatch.setattr(tenk, "SECTIONS", tmp_path / "sections")
    monkeypatch.setattr(tenk, "WORDS", tmp_path / "words")
    monkeypatch.setattr(tenk, "FIRST_YEAR", 2015)
    monkeypatch.setattr(tenk, "MIN_DOCS", 2)
    monkeypatch.setattr(tenk, "MAX_SHARE", 0.5)
    monkeypatch.setattr(common, "CLEAN", tmp_path)
    members = pl.DataFrame({"formation_date": FORMED}).join(
        pl.DataFrame({"security_id": IDS}), how="cross"
    )
    monkeypatch.setattr(common, "members", lambda: members)
    sc = pl.DataFrame({"security_id": IDS, "cik": [CIK[i] for i in IDS]})
    monkeypatch.setattr(common, "security_ciks", lambda: sc)
    monkeypatch.setattr(tenk, "for_ids", lambda ids: [[(CIK[i], None, None)] for i in ids])
    graph.clear_cache()

    def write(rows: list[dict]) -> None:
        d = pl.DataFrame(rows)
        for (y,), g in d.group_by(pl.col("known").dt.year()):
            f = tmp_path / "sections" / f"year={y}" / "10-K.parquet"
            f.parent.mkdir(parents=True, exist_ok=True)
            g.write_parquet(f)

    yield write
    graph.clear_cache()


def peers(e: pl.DataFrame, src: str, period: date) -> list[str]:
    e = e.filter((pl.col("src_id") == src) & (pl.col("period") == period)).sort("rank")
    return e["dst_id"].to_list()


def test_same_business_ranks_first_and_lines_of_a_company(world):
    world(first_filings())
    e = tenk.build(FORMED[-1])
    assert peers(e, "C@1", FORMED[0])[0] == "D@1"
    assert set(peers(e, "A@1", FORMED[0])[:3]) == {"B@1", "G@1", "GG@1"}
    for a, b in (("G@1", "GG@1"), ("GG@1", "G@1")):  # both lines have the list, not each other
        assert set(peers(e, a, FORMED[0])[:2]) == {"A@1", "B@1"}
        assert b not in peers(e, a, FORMED[0])
    assert not peers(e, "H@1", FORMED[0])  # never filed: no list, and in no list
    assert "H@1" not in e["dst_id"].to_list()
    assert (e["known"] > e["period"]).all()
    assert e.filter(pl.col("period") == FORMED[0])["known"].unique().to_list() == [date(2015, 4, 1)]


def test_later_filing_changes_no_earlier_list(world):
    world(first_filings())
    old = tenk.build(FORMED[-1], rebuild=True)
    # A turns into a drug company on 15 April; a new bank text appears on the same day
    new = [
        filing("A", date(2015, 4, 15), text("drug")),
        filing("C", date(2015, 4, 15), text("oil")),
    ]
    world(first_filings() + new)
    e = tenk.build(FORMED[-1], rebuild=True)
    cut = pl.col("period") == FORMED[0]
    assert e.filter(cut).equals(old.filter(cut))
    assert peers(old, "A@1", FORMED[1])[0] in ("B@1", "G@1", "GG@1")
    assert set(peers(e, "A@1", FORMED[1])[:2]) == {"E@1", "F@1"}
    # and any day before it was known, whatever is on disk
    a = tenk.peers_on(date(2015, 4, 14))
    assert peers(a, "A@1", date(2015, 4, 14))[0] in ("B@1", "G@1", "GG@1")
    b = tenk.peers_on(date(2015, 4, 15))
    assert peers(b, "A@1", date(2015, 4, 15))[0] in ("E@1", "F@1")


def test_adding_months_equals_building_at_once(world):
    rows = [*first_filings(), filing("A", date(2015, 4, 15), text("drug"))]
    world(rows)
    tenk.build(FORMED[0])
    assert common.load_edges("tenk")["period"].unique().to_list() == [FORMED[0]]
    step = tenk.build(FORMED[-1])
    assert step.equals(tenk.build(FORMED[-1], rebuild=True))


def test_old_filings_and_blank_checks_are_left_out(world, monkeypatch):
    rows = first_filings()
    rows[4] = filing("E", date(2015, 2, 27), text("drug", "We are a blank check company. " * 6))
    world(rows)
    e = tenk.build(FORMED[-1])
    assert "E@1" not in e["src_id"].to_list() + e["dst_id"].to_list()
    monkeypatch.setattr(tenk, "MAX_AGE", 60)
    e = tenk.build(FORMED[-1], rebuild=True)
    assert e["period"].unique().to_list() == [FORMED[0]]


def test_top_k_counts_companies(world, monkeypatch):
    monkeypatch.setattr(tenk, "TOP_K", 2)
    world(first_filings())
    e = tenk.build(FORMED[0])
    assert set(peers(e, "A@1", FORMED[0])) == {"B@1", "G@1", "GG@1"}


def test_words_leave_out_boilerplate_places_and_stopwords(world):
    w = tenk.words_of(text("oil", "Our Texas and French wells are the best."))["words"]
    assert "drilling" in w and "flamingo" not in w and "the" not in w
    assert "texas" not in w and "french" not in w


def test_sealed_years_are_not_read(world):
    world([*first_filings(), filing("A", date(2024, 2, 20), text("drug"))])
    with pytest.raises(PermissionError):
        tenk.build(date(2024, 3, 28))
    with pytest.raises(PermissionError):
        tenk.peers_on(date(2024, 3, 28))
    tenk.build()
    assert not (tenk.WORDS / "year=2024.parquet").exists()


def test_graph_reads_the_file(world):
    world(first_filings())
    tenk.build(FORMED[-1])
    e = graph.neighbors(date(2015, 5, 4), "tenk", 1)
    assert set(e["period"]) == {FORMED[1]}
    assert peers(e, "C@1", FORMED[1]) == ["D@1"]
