"""Patent technology classes (CPC, WIPO fields) and the full US citation graph from
PatentsView, joined to the firm patents of ``veyra.alt.patents``.

**Sources.** The same PatentsView final release (data through 2024-12-31) on the USPTO's
Zenodo deposit as ``veyra.alt.patents`` (record 15783125, CC BY 4.0, no account):
``g_cpc_current`` (CPC as currently assigned, reclassifications applied: one taxonomy across
all years), ``g_cpc_at_issue`` (CPC printed on the grant, from 2013 when the USPTO adopted
CPC), ``g_cpc_title``, ``g_wipo_technology`` (35 WIPO technology fields, derived from current
IPC/CPC) and ``g_us_patent_citation`` (every US patent a granted patent cites, with the
citation's category: cited by examiner, applicant, other). The zips stay compressed in
``data/raw/alt/patents/patentsview/``; tables are converted in line chunks so a 10 GB TSV
never sits in memory.

**Tables** (``data/clean/alt/patents/``):

- ``cpc_current/part-*.parquet``: patent_id, cpc_sequence, cpc_section, cpc_class,
  cpc_subclass, cpc_group, cpc_type (inventive or additional).
- ``cpc_at_issue/part-*.parquet``: the same as printed at grant (plus ``cpc_action_date``
  where given).
- ``cpc_titles.parquet``: subclass and group titles; ``wipo_fields.parquet``: patent_id,
  sequence, field id; ``wipo_field_titles.parquet``.
- ``us_citations/part-*.parquet``: citing_id, cited_id, citation_date (of the cited
  document), citation_category.
- ``firm_cpc.parquet``: CPC subclasses of every firm patent in ``patent_firms.parquet`` with
  a ``security_id``: patent_id, security_id, company, patent_date, known, share,
  cpc_subclass, cpc_group, cpc_type, source ('current' or 'at_issue').
- ``firm_citation_links.parquet``: firm-to-firm citations: citing and cited security, the
  citing patent's grant date and ``known``, ``cites`` (the product of the two patents'
  assignee shares, summed), self-citations (same security) kept and flagged.

**Point in time.** Classes at issue are printed on the grant (known with it). Current CPC
applies later reclassifications (mild hindsight in the taxonomy, not in dates); prefer
``at_issue`` from 2013 and use ``current`` for consistent long histories. A citation is
known when the *citing* patent is granted (its ``known``), never before.
"""

from __future__ import annotations

import io
import json
import logging
import zipfile
from collections.abc import Callable
from pathlib import Path

import polars as pl

from veyra.alt.patents import CLEAN, RAW, ZENODO
from veyra.alt.sponsors import client, download_file
from veyra.ingest.atomic import write_bytes_atomic
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

PV = RAW / "patentsview"
FILES = [
    "g_cpc_current.tsv.zip",
    "g_cpc_at_issue.tsv.zip",
    "g_cpc_title.tsv.zip",
    "g_wipo_technology.tsv.zip",
    "g_us_patent_citation.tsv.zip",
]
CHUNK_LINES = 2_000_000
CONVERTED = CLEAN / "patent_classes_converted.json"  # written when every table is converted


def download() -> None:
    with client(900.0) as http:
        for name in FILES:
            download_file(ZENODO.format(name=name), PV / name, http)


def iter_chunks(zip_path: Path, chunk_lines: int = CHUNK_LINES):
    """Yield (header, list of data lines) from the single TSV inside ``zip_path``."""
    with zipfile.ZipFile(zip_path) as z, z.open(z.namelist()[0]) as raw:
        text = io.TextIOWrapper(raw, encoding="utf-8", errors="replace", newline="")
        header = text.readline()
        buf: list[str] = []
        for line in text:
            buf.append(line)
            if len(buf) >= chunk_lines:
                yield header, buf
                buf = []
        if buf:
            yield header, buf


def parse_chunk(header: str, lines: list[str], columns: list[str]) -> pl.DataFrame:
    """Selected columns of a chunk of a quoted, tab-separated PatentsView table, as strings."""
    body = (header + "".join(lines)).encode("utf-8")
    have = [c.strip().strip('"') for c in header.rstrip("\r\n").split("\t")]
    cols = [c for c in columns if c in have]
    df = pl.read_csv(
        body,
        separator="\t",
        quote_char='"',
        columns=cols,
        infer_schema=False,
        truncate_ragged_lines=True,
    )
    for c in columns:
        if c not in df.columns:
            df = df.with_columns(pl.lit(None, pl.String).alias(c))
    return df.select(columns)


def convert(
    name: str,
    columns: list[str],
    out: Path,
    transform: Callable[[pl.DataFrame], pl.DataFrame] | None = None,
    parts: bool = True,
) -> int:
    """Stream one zipped table into parquet (``out/part-NNNN.parquet``, or one file)."""
    if parts:
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("part-*.parquet"):
            old.unlink()
    n, frames = 0, []
    for i, (header, lines) in enumerate(iter_chunks(PV / name)):
        df = parse_chunk(header, lines, columns)
        if transform is not None:
            df = transform(df)
        n += df.height
        if parts:
            write_parquet_atomic(df, out / f"part-{i:04d}.parquet")
        else:
            frames.append(df)
    if not parts:
        write_parquet_atomic(pl.concat(frames) if frames else pl.DataFrame(), out)
    log.info("%s: %d rows -> %s", name, n, out)
    return n


CPC_COLS = ["patent_id", "cpc_sequence", "cpc_section", "cpc_class", "cpc_subclass",
            "cpc_group", "cpc_type"]  # fmt: skip


def _cpc(df: pl.DataFrame) -> pl.DataFrame:
    return df.with_columns(pl.col("cpc_sequence").cast(pl.Int16, strict=False))


def _cites(df: pl.DataFrame) -> pl.DataFrame:
    return df.select(
        pl.col("patent_id").alias("citing_id"),
        pl.col("citation_patent_id").str.strip_chars().replace("", None).alias("cited_id"),
        pl.col("citation_date").str.to_date(strict=False),
        pl.col("citation_category").str.strip_chars().replace("", None),
    ).filter(pl.col("cited_id").is_not_null())


def converted() -> bool:
    """Whether the tables that do not depend on our securities are complete on disk."""
    return CONVERTED.exists()


def convert_all() -> dict[str, int]:
    CONVERTED.unlink(missing_ok=True)
    out = {}
    out["cpc_current"] = convert("g_cpc_current.tsv.zip", CPC_COLS, CLEAN / "cpc_current", _cpc)
    out["cpc_at_issue"] = convert(
        "g_cpc_at_issue.tsv.zip", [*CPC_COLS, "cpc_action_date"], CLEAN / "cpc_at_issue",
        lambda d: _cpc(d).with_columns(pl.col("cpc_action_date").str.to_date(strict=False)),
    )  # fmt: skip
    out["cpc_titles"] = convert(
        "g_cpc_title.tsv.zip",
        [
            "cpc_class",
            "cpc_class_title",
            "cpc_subclass",
            "cpc_subclass_title",
            "cpc_group",
            "cpc_group_title",
        ],  # fmt: skip
        CLEAN / "cpc_titles.parquet",
        lambda d: d.with_columns(pl.col(pl.String).str.strip_chars()),
        parts=False,
    )
    wipo_titles: list[pl.DataFrame] = []

    def _wipo(d: pl.DataFrame) -> pl.DataFrame:
        wipo_titles.append(
            d.select("wipo_field_id", "wipo_sector_title", "wipo_field_title").unique()
        )
        return d.select(
            "patent_id",
            pl.col("wipo_field_sequence").cast(pl.Int16, strict=False),
            pl.col("wipo_field_id").cast(pl.Int16, strict=False),
        )

    out["wipo_fields"] = convert(
        "g_wipo_technology.tsv.zip",
        [
            "patent_id",
            "wipo_field_sequence",
            "wipo_field_id",
            "wipo_sector_title",
            "wipo_field_title",
        ],  # fmt: skip
        CLEAN / "wipo_fields.parquet",
        _wipo,
        parts=False,
    )
    write_parquet_atomic(
        pl.concat(wipo_titles).unique().with_columns(pl.col("wipo_field_id").cast(pl.Int16)),
        CLEAN / "wipo_field_titles.parquet",
    )
    out["us_citations"] = convert(
        "g_us_patent_citation.tsv.zip",
        ["patent_id", "citation_patent_id", "citation_date", "citation_category"],
        CLEAN / "us_citations",
        _cites,
    )
    write_bytes_atomic(CONVERTED, json.dumps(out, indent=1).encode())
    return out


def firm_patents() -> pl.DataFrame:
    """Mapped firm patents (one row per patent x security) from ``patent_firms``."""
    return (
        pl.scan_parquet(CLEAN / "patent_firms.parquet")
        .filter(pl.col("security_id").is_not_null())
        .select("patent_id", "security_id", "company", "patent_date", "known", "share")
        .unique(["patent_id", "security_id"])
        .collect()
    )


def build_firm_cpc(fp: pl.DataFrame | None = None) -> pl.DataFrame:
    fp = firm_patents() if fp is None else fp
    ids = fp.select("patent_id").unique()
    parts = []
    for src, d in (("current", "cpc_current"), ("at_issue", "cpc_at_issue")):
        x = (
            pl.scan_parquet(CLEAN / d / "*.parquet")
            .select("patent_id", "cpc_sequence", "cpc_subclass", "cpc_group", "cpc_type")
            .join(ids.lazy(), on="patent_id", how="semi")
            .collect()
        )
        parts.append(x.with_columns(pl.lit(src).alias("source")))
    cpc = pl.concat(parts)
    out = fp.join(cpc, on="patent_id", how="inner").sort("security_id", "patent_date")
    write_parquet_atomic(out, CLEAN / "firm_cpc.parquet")
    return out


def build_firm_links(fp: pl.DataFrame | None = None) -> pl.DataFrame:
    """Firm-to-firm citation counts, one citation part at a time (bounded memory)."""
    fp = firm_patents() if fp is None else fp
    citing = fp.select(
        pl.col("patent_id").alias("citing_id"), pl.col("security_id").alias("citing_sid"),
        "patent_date", "known", pl.col("share").alias("s1"),
    )  # fmt: skip
    cited = fp.select(
        pl.col("patent_id").alias("cited_id"), pl.col("security_id").alias("cited_sid"),
        pl.col("share").alias("s2"),
    )  # fmt: skip
    acc = []
    for p in sorted((CLEAN / "us_citations").glob("part-*.parquet")):
        c = pl.read_parquet(p, columns=["citing_id", "cited_id"])
        x = c.join(citing, on="citing_id").join(cited, on="cited_id")
        acc.append(
            x.group_by("citing_sid", "cited_sid", "patent_date", "known").agg(
                (pl.col("s1") * pl.col("s2")).sum().alias("cites")
            )
        )
    links = (
        pl.concat(acc)
        .group_by("citing_sid", "cited_sid", "patent_date", "known")
        .agg(pl.col("cites").sum())
        .with_columns((pl.col("citing_sid") == pl.col("cited_sid")).alias("self_cite"))
        .sort("citing_sid", "patent_date", "cited_sid")
    )
    write_parquet_atomic(links, CLEAN / "firm_citation_links.parquet")
    return links


def build(convert: bool = True) -> dict[str, int]:
    """All tables, or without ``convert`` only the two that join them to ``patent_firms``:
    these follow our name matches, so they are rebuilt whenever ``patents`` is."""
    out = convert_all() if convert else {}
    fp = firm_patents()
    out["firm_cpc"] = build_firm_cpc(fp).height
    out["firm_citation_links"] = build_firm_links(fp).height
    return out
