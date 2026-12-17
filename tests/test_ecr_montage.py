"""Eclipse Resources (ECR) renamed Montage Resources (MR) on 2019-03-01 with a 1-for-15
reverse split: a manual link over the BNCL->MR identity break, and the split factor."""

from datetime import date

import polars as pl

from veyra.clean import identity, prices


def _seg() -> pl.DataFrame:
    return pl.DataFrame(
        [
            (0, "ECR", date(2014, 6, 20), date(2019, 2, 28)),
            (1, "BNCL", date(2007, 7, 16), date(2019, 2, 28)),
            (2, "MR", date(2019, 3, 1), date(2020, 11, 12)),
        ],
        schema={"seg_id": pl.UInt32, "ticker": pl.String, "start_date": pl.Date,
                "end_date": pl.Date},
        orient="row",
    )  # fmt: skip


def test_manual_link_ecr_to_mr():
    m = identity.manual_links(_seg())
    assert (0, 2, "manual") in m.rows()
    # MR's first bar is also an identity break of the BNCL line: the cut keeps BNCL out
    b = identity.breaks_table().filter(pl.col("ticker") == "MR")
    assert b.rows() == [("BNCL@2007-07-16", date(2019, 3, 1), "MR", "BNCL")]


def test_split_override_on_the_linked_line():
    s = prices.split_overrides().filter(pl.col("security_id") == "ECR@2014-06-20")
    assert s.rows() == [("ECR@2014-06-20", date(2019, 3, 1), 1 / 15)]
    # the bars: ECR closed 1.17, MR closed 16.02 on the split day
    assert abs(16.02 / (1.17 / (1 / 15)) - 1 - (-0.087)) < 0.001


def test_hand_rows_of_the_bncl_line_follow_the_bar_to_ecr():
    tmap = pl.DataFrame(
        [
            ("BNCL@2007-07-16", "BNCL", date(2007, 7, 16), date(2019, 2, 28)),
            ("ECR@2014-06-20", "ECR", date(2014, 6, 20), date(2019, 2, 28)),
            ("ECR@2014-06-20", "MR", date(2019, 3, 1), date(2020, 11, 12)),
        ],
        schema=["security_id", "ticker", "start_date", "end_date"],
        orient="row",
    )
    df = pl.DataFrame({"security_id": ["BNCL@2007-07-16"] * 2,
                       "date": [date(2018, 1, 2), date(2019, 3, 1)]})  # fmt: skip
    assert identity.resolve_ids(df, tmap)["security_id"].to_list() == [
        "BNCL@2007-07-16",
        "ECR@2014-06-20",
    ]
