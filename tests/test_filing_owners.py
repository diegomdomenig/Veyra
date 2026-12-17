"""filings: one row per accession under a deterministic owner CIK, every (accession, CIK)
pair kept beside it (2026-12-17)."""

from datetime import date, datetime

import polars as pl

from veyra.sec import filings as F

SO, APC, GPC, AGENT = "0000092122", "0000003153", "0000041091", "0000950123"


def _pairs() -> pl.DataFrame:
    utc = "UTC"
    rows = [
        # Southern's earnings 8-K, filed jointly with two subsidiaries, under Southern's account
        (SO, "0000092122-15-000010", "8-K", "2.02,9.01", datetime(2015, 4, 29, 11, 0)),
        (APC, "0000092122-15-000010", "8-K", "2.02,9.01", datetime(2015, 4, 29, 11, 0)),
        (GPC, "0000092122-15-000010", "8-K", "2.02,9.01", datetime(2015, 4, 29, 11, 0)),
        # an Alabama Power-only filing through a filing agent
        (APC, "0000950123-15-000001", "8-K", "8.01", datetime(2015, 5, 1, 12, 0)),
        # two subsidiaries, none ours as master: the accession prefix wins
        (GPC, "0000041091-15-000002", "10-Q", None, datetime(2015, 5, 2, 12, 0)),
        (APC, "0000041091-15-000002", "10-Q", None, datetime(2015, 5, 2, 12, 0)),
        # neither prefix nor master: the lowest CIK
        (GPC, "0000950123-15-000003", "8-K", "8.01", datetime(2015, 5, 3, 12, 0)),
        (APC, "0000950123-15-000003", "8-K", "8.01", datetime(2015, 5, 3, 12, 0)),
    ]
    return pl.DataFrame(
        rows, schema=["cik", "accn", "form", "items", "accepted"], orient="row"
    ).with_columns(
        pl.col("accepted").dt.replace_time_zone(utc), pl.lit(date(2015, 5, 1)).alias("filed")
    )


def test_owner_is_master_then_prefix_then_lowest():
    p = _pairs()
    for order in (p, p.reverse(), p.sample(fraction=1.0, shuffle=True, seed=3)):
        o = F.owners(order, master={SO}, ours={SO, APC, GPC})
        got = dict(o.select("accn", "cik").iter_rows())
        assert got == {
            "0000092122-15-000010": SO,  # Southern's own, not Alabama Power's
            "0000950123-15-000001": APC,
            "0000041091-15-000002": GPC,  # accession prefix
            "0000950123-15-000003": APC,  # lowest CIK
        }
        n = dict(o.select("accn", "n_ciks").iter_rows())
        assert n["0000092122-15-000010"] == 3 and n["0000950123-15-000001"] == 1


def test_owner_prefers_our_master_over_prefix():
    # a filing agent's own CIK as prefix never beats the issuer of our security
    p = pl.DataFrame({"accn": ["0000950123-15-000009"] * 2, "cik": [AGENT, APC]})
    assert F.owners(p, master={APC}, ours={APC})["cik"].to_list() == [APC]
    assert F.owners(p, master=set(), ours=set())["cik"].to_list() == [AGENT]


def test_expand_and_announcements_per_cik(tmp_path, monkeypatch):
    p = _pairs()
    own = F.owners(p, master={SO}, ours={SO, APC, GPC})
    monkeypatch.setattr(F, "FILINGS_PATH", tmp_path / "filings.parquet")
    monkeypatch.setattr(F, "FILING_CIKS_PATH", tmp_path / "filing_ciks.parquet")
    own.write_parquet(F.FILINGS_PATH)
    # without the pairs table, the owners only
    ann = F.announcements()
    assert ann["cik"].to_list() == [SO]
    p.select("accn", "cik").write_parquet(F.FILING_CIKS_PATH)
    per = F.load(per_cik=True)
    assert per.height == p.height
    assert (
        per.select("accn", "cik")
        .sort("accn", "cik")
        .equals(p.select("accn", "cik").sort("accn", "cik"))
    )
    # Southern's earnings release counts for Southern (and its co-registrants), once each
    ann = F.announcements()
    assert sorted(ann["cik"].to_list()) == sorted([SO, APC, GPC])
    assert F.load().height == 4  # one row per accession


def test_expand_keeps_filings_without_pairs():
    f = pl.DataFrame({"accn": ["a", "b"], "cik": ["1", "2"]})
    pairs = pl.DataFrame({"accn": ["a", "a"], "cik": ["1", "3"]})
    out = F.expand(f, pairs).sort("accn", "cik")
    assert out.rows() == [("a", "1"), ("a", "3"), ("b", "2")]
