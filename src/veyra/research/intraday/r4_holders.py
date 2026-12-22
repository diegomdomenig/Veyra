"""What large holders do with their shares, from Forms 4 and 13D/G (``r4/holder_events.parquet``), 2011-2021.

One row per event and security, ``ts`` the acceptance. No footnote text is kept. Kinds:

- ``+inkind``: shares disposed of under code J ("other") by a filing whose footnotes speak of a distribution
  pro rata, in kind or to partners or members (``tag`` ``dist``), or say nothing of the sort (``other``).
  ``x``: shares; ``flag``: the filer owns 10%. Reports of related funds with the same date and
  number of shares count once.
- ``+hsale``: open-market or underwritten sales (code S) by an owner of 10% who is no officer. ``value``: dollars,
  ``x``: shares this owner sold in the year to it, ``y``: shares left; ``flag``: another report of over $20m by
  the owner in the 14 days before; ``tag``: on how many dates it sold in the last 85 days.
- ``+hexit``: a 13D/A or 13G/A under 5% by a filer that last showed 10% or more. ``y``: the percentage.
- ``+lock``: three sessions before the 60th day after a prospectus (424B4, B5, B7) with which holders
  sold over $20m (their Forms 4 within ten days of it). ``x``: shares sold, ``y``: left, ``value``: price. The
  60 days are the usual length, not read from the deal.
"""

from __future__ import annotations

import io
import logging
import zipfile
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3, r4_calls
from veyra.sec import insider as INS

log = logging.getLogger(__name__)

OUT = r4_calls.ROOT / "holder_events.parquet"
SEC = config.DATA_DIR / "clean" / "sec"
LO, HI = date(2010, 12, 25), date(2021, 12, 31)
WORDS = r"(?i)pro[\s-]?rata|in[\s-]kind|distribut"


def _footnotes() -> pl.DataFrame:
    out = []
    for y in range(2010, 2023):
        for q in range(1, 5):
            p = config.DATA_DIR / "raw" / "sec" / "insider" / f"{y}q{q}_form345.zip"
            if not p.exists():
                continue
            with zipfile.ZipFile(p) as z:
                f = pl.read_csv(io.BytesIO(z.read("FOOTNOTES.tsv")), separator="\t", quote_char=None,
                                infer_schema=False, truncate_ragged_lines=True)  # fmt: skip
            f = f.group_by(accn="ACCESSION_NUMBER").agg(dist=pl.col("FOOTNOTE_TXT").str.contains(WORDS).any())
            out.append(f.filter("dist"))
    return pl.concat(out).unique("accn")


def _trades() -> pl.DataFrame:
    return pl.scan_parquet(INS.TRADES_PATH).filter(
        pl.col("code").is_in(["S", "J"]) & (pl.col("acq_disp") == "D") & ~pl.col("derivative")
        & (pl.col("form") == "4") & ~pl.col("amendment") & pl.col("accepted").is_not_null()
        & pl.col("filed").is_between(date(2009, 12, 1), HI)).select(
        "accn", "issuer_cik", "owner_cik", "accepted", "known", "line_sk", "code", "trans_date", "shares", "price",
        "shares_after", "ownership", "nature", "security_title", "is_officer", "is_ten_pct").collect()  # fmt: skip


def inkind(t: pl.DataFrame) -> pl.DataFrame:
    j = t.filter((pl.col("code") == "J") & (pl.col("price").fill_null(0) == 0) & (pl.col("shares") > 0))
    j = j.sort("accepted", "accn", "line_sk").unique(
        ["issuer_cik", "trans_date", "shares"], keep="first", maintain_order=True)  # fmt: skip
    g = j.group_by("accn", "issuer_cik").agg(pl.col("accepted").first(), pl.col("known").first(),
                                             x=pl.col("shares").sum(), flag=pl.col("is_ten_pct").any())  # fmt: skip
    g = g.join(_footnotes(), on="accn", how="left")
    tag = pl.when(pl.col("dist").fill_null(False)).then(pl.lit("dist")).otherwise(pl.lit("other"))
    return INS.with_security(g).with_columns(kind=pl.lit("+inkind"), tag=tag, side=pl.lit(-1))


def sales(t: pl.DataFrame) -> pl.DataFrame:
    s = t.filter((pl.col("code") == "S") & pl.col("is_ten_pct") & ~pl.col("is_officer") & (pl.col("shares") > 0))
    line = ["accn", "issuer_cik", "ownership", "nature", "security_title"]
    left = s.sort("line_sk").group_by(line).agg(pl.col("shares_after").last()).group_by("accn").agg(
        y=pl.col("shares_after").sum())  # fmt: skip
    g = s.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("accepted").first(), pl.col("known").first(), sold=pl.col("shares").sum(),
        value=(pl.col("shares") * pl.col("price")).sum(), days=pl.col("trans_date").unique())  # fmt: skip
    g = g.join(left, on="accn").sort("accepted")
    year, flag, n = [], [], []
    past: dict[tuple, list] = {}
    for c, o, a, sold, v, days in g.select(
        "issuer_cik", "owner_cik", "accepted", "sold", "value", "days"
    ).iter_rows():
        q = past.setdefault((c, o), [])
        q.append((a, sold, v, days))
        year.append(sum(k[1] for k in q if (a - k[0]).days <= 365))
        flag.append(any(k[2] >= 2e7 and (a - k[0]).days <= 14 for k in q[:-1]))
        n.append(len({d for k in q if (a - k[0]).days <= 85 for d in k[3]}))
    g = g.with_columns(x=pl.Series(year), flag=pl.Series(flag), tag=pl.Series([str(k) for k in n]))
    # related owners file the same sale separately
    g = g.unique(["issuer_cik", "sold", "value", "days"], keep="first", maintain_order=True)
    return INS.with_security(g).with_columns(kind=pl.lit("+hsale"), side=pl.lit(-1))


def exits() -> pl.DataFrame:
    s = pl.read_parquet(SEC / "stakes_filings.parquet", columns=[
        "security_id", "accn", "form", "filed", "accepted", "subject_cik", "filer_cik", "percent"]).filter(
        pl.col("accepted").is_not_null() & pl.col("percent").is_not_null() & (pl.col("filed") <= HI))  # fmt: skip
    s = s.sort("accepted").with_columns(old=pl.col("percent").shift(1).over("subject_cik", "filer_cik"))
    s = s.filter((pl.col("old") >= 10) & (pl.col("percent") < 5) & pl.col("form").str.ends_with("/A"))
    return s.with_columns(kind=pl.lit("+hexit"), side=pl.lit(1), x=pl.col("old"), y=pl.col("percent"),
                          tag=pl.col("form"))  # fmt: skip


def locks(s: pl.DataFrame) -> pl.DataFrame:
    o = pl.read_parquet(SEC / "events.parquet").filter(
        pl.col("event_type").is_in(["offering", "resale_offering"]) & pl.col("form").is_in(["424B4", "424B5", "424B7"])
        & ~pl.col("note_program").fill_null(False) & pl.col("accepted").is_not_null()
        & pl.col("security_id").is_not_null() & (pl.col("filed") <= HI)).select(
        "security_id", "form", deal="accepted", day="filed")  # fmt: skip
    k = o.join(s.select("security_id", "accepted", "sold", "value", "y"), on="security_id").filter(
        (pl.col("accepted") > pl.col("deal")) & (pl.col("accepted") < pl.col("deal").dt.offset_by("10d")))  # fmt: skip
    k = k.group_by("security_id", "day", "form").agg(
        x=pl.col("sold").sum(), usd=pl.col("value").sum(), y=pl.col("y").sum())  # fmt: skip
    k = k.filter(pl.col("usd") >= 2e7).sort("day").unique(["security_id", "day"], maintain_order=True)
    gap = (pl.col("day") - pl.col("day").shift(1).over("security_id")).dt.total_days()
    k = k.filter((gap > 10).fill_null(True))
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    end = k["day"].to_numpy().astype("datetime64[D]") + np.timedelta64(60, "D")
    at = np.searchsorted(cal, end) - 3
    ok = (end <= np.datetime64(HI)) & (at >= 0)
    k = k.with_columns(value=pl.col("usd") / pl.col("x"), tag=pl.col("form")).filter(pl.Series(ok))
    ts = pl.Series(cal[at[ok]]).cast(pl.Datetime("us")).dt.replace_time_zone("America/New_York")
    return k.with_columns(kind=pl.lit("+lock"), side=pl.lit(-1),
                          ts=ts.dt.convert_time_zone("UTC").cast(pl.Datetime("us", "UTC")))  # fmt: skip


COLS = {"security_id": pl.String, "ts": pl.Datetime("us", "UTC"), "kind": pl.String, "side": pl.Int8,
        "value": pl.Float64, "flag": pl.Boolean, "tag": pl.String, "ref": pl.String, "x": pl.Float64,
        "y": pl.Float64}  # fmt: skip


def build() -> None:
    t = _trades()
    s = sales(t)
    out = []
    for x in (inkind(t), s, exits(), locks(s)):
        x = x if "ts" in x.columns else x.with_columns(ts=pl.col("accepted"))
        x = x.with_columns(ref=pl.col("accn") if "accn" in x.columns else pl.lit(""))
        x = x.with_columns(*[pl.lit(None).alias(c) for c in COLS if c not in x.columns])
        out.append(x.select([pl.col(c).cast(v) for c, v in COLS.items()]))
    x = pl.concat(out).drop_nulls("security_id").filter(pl.col("ts").dt.date().is_between(LO, HI))
    x = x.with_columns(pl.col("flag").fill_null(False), pl.col("tag").fill_null("")).sort("ts", "security_id")
    write_parquet_atomic(x, OUT)
    for r in x.group_by("kind", y=pl.col("ts").dt.year()).len().sort("kind", "y").rows():
        log.info("%s", r)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
