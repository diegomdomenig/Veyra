"""Common-ownership edges from Form 13F ("connected stocks", research idea B12).

For each report quarter q, stocks are linked by the institutions holding both, after Antón
and Polk (2014):

    fcap_ij = sum over filers f holding both i and j of (V_fi + V_fj) / (MC_i + MC_j)

where V_fi is filer f's dollar holding of i at the quarter end and MC_i is i's market cap
on that day (``veyra.sec.fundamentals.market_cap``: company figure, shares times close;
estimated from 13F holdings where we have none, flagged ``mcap_proxy``: see ``with_mcap``).
Antón and Polk use active mutual funds only; 13F filers include index funds and banks
holding thousands of stocks, which would connect every pair about equally. Filers with
more than ``MAX_POSITIONS`` mapped positions in the quarter are therefore left out of
``weight`` (the giant passive and quasi-index complexes; also some large active ones). The
extra column ``cos`` is the cosine similarity of the two stocks' ownership vectors (each
filer's fraction of the company, V_fi / MC_i) over the same filers, and ``n_common`` the
number of those filers holding both.

**Rows used.** Share positions only (no options: ``put_call`` null), not ``suspect``
(implausible price or filing total), summed per filer, security and report.

**Point in time.** A report is public from its ``known`` session (the session after its
filing date). Filings are due 45 days after the quarter end; the quarter's graph is taken
as of ``snapshot_date(q)``, the second session after the deadline (moved to a business
day), using what was public then: each filer's latest full report for q plus NEW HOLDINGS
amendments filed after it (the logic of ``veyra.sec.holdings13f.effective_filings``,
applied to the holding rows themselves so another era's table can be stacked on). Edges are
``known`` on the snapshot date. Late filers and later amendments are not added afterwards.

**Pre-2013 text-era filings.** ``holdings_sources`` stacks every holding table it finds
with the columns in ``HOLDING_COLS``; the text-era table being built at
``data/clean/sec/13f_text/holdings_13f_text.parquet`` is picked up when it exists. Each
report period comes from one table, the one with the most rows for it (the XML table holds a
few dozen late-filed rows for text-era periods; those must not replace the text era).
"""

from __future__ import annotations

import logging
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.links import common

log = logging.getLogger(__name__)

XML_PATH = config.DATA_DIR / "clean" / "sec" / "holdings_13f.parquet"
TEXT_PATH = config.DATA_DIR / "clean" / "sec" / "13f_text" / "holdings_13f_text.parquet"
MCAP_PATH = common.CLEAN / "mcap_quarter_end.parquet"

HOLDING_COLS = ("filer_cik", "period", "known", "accession", "amendment_type", "security_id",
                "shares", "value", "put_call", "suspect")  # fmt: skip
MAX_POSITIONS = 500
FILING_DAYS = 45
TOP_K = 100
INST_SHARE = 0.7  # 13F value / market cap assumed when no quarter ratio exists
CAPS_FROM = 2012  # from here most companies have an XBRL share count
MAX_PROXY = 0.5  # share of a quarter's edges with an estimated market cap (0.19-0.26 since 2012)


# --------------------------------------------------------------------------------------------
# Inputs
# --------------------------------------------------------------------------------------------


def holdings_sources(paths: list[Path] | None = None) -> pl.LazyFrame:
    """Holding rows of every era, stacked. Each period is taken from the one table with the
    most rows for it (ties: the earlier path, XML by default), so a handful of late-filed
    rows in one table never displaces another table's full quarter. Missing columns are
    filled with nulls (e.g. ``amendment_type``)."""
    paths = [XML_PATH, TEXT_PATH] if paths is None else paths
    frames, counts = [], []
    for p in paths:
        if not Path(p).exists():
            continue
        lf = pl.scan_parquet(p)
        have = lf.collect_schema().names()
        lf = lf.select(
            [pl.col(c) if c in have else pl.lit(None).alias(c) for c in HOLDING_COLS]
        ).with_columns(
            pl.col("filer_cik").cast(pl.Int64), pl.col("shares").cast(pl.Float64),
            pl.col("value").cast(pl.Float64), pl.col("amendment_type").cast(pl.String),
            pl.col("put_call").cast(pl.String), pl.col("suspect").cast(pl.Boolean),
            pl.col("accession").cast(pl.String),
        )  # fmt: skip
        n = lf.group_by("period").agg(pl.len().alias("n")).collect()
        counts.append(n.with_columns(pl.lit(len(frames)).alias("src")))
        frames.append(lf)
    if not frames:
        raise FileNotFoundError("no 13F holding table found")
    owner = (
        pl.concat(counts)
        .sort(["period", "n", "src"], descending=[False, True, False])
        .unique("period", keep="first")
    )
    return pl.concat([
        lf.filter(pl.col("period").is_in(owner.filter(pl.col("src") == i)["period"].implode()))
        for i, lf in enumerate(frames)
    ])  # fmt: skip


def snapshot_date(period: date) -> date:
    """Second session after the 13F deadline (``FILING_DAYS`` after the quarter end, moved
    to the next session if it is not one): reports filed on the deadline are known the
    session after it, plus one session for deadlines that fall on SEC-only holidays."""
    deadline = common.on_or_after(period + timedelta(days=FILING_DAYS))
    return common.session_after(common.session_after(deadline))


def effective_rows(rows: pl.LazyFrame, asof: date) -> pl.LazyFrame:
    """The holding rows of each filer's report for its periods as public on ``asof``: the
    latest full report (original or restatement) plus NEW HOLDINGS amendments known on or
    after it. Same rule as ``holdings13f.effective_filings``, on the rows themselves."""
    r = rows.filter(pl.col("known") <= asof)
    subs = r.select("filer_cik", "period", "accession", "known", "amendment_type").unique()
    full = ~pl.col("amendment_type").fill_null("").eq("NEW HOLDINGS")
    base = (
        subs.filter(full)
        .sort("known", "accession")
        .group_by("filer_cik", "period")
        .agg(pl.col("accession").last().alias("base"), pl.col("known").last().alias("bk"))
    )
    adds = (
        subs.filter(~full)
        .join(base, on=["filer_cik", "period"], how="left")
        .filter(pl.col("bk").is_null() | (pl.col("known") >= pl.col("bk")))
        .select("accession")
    )
    keep = pl.concat([base.select(pl.col("base").alias("accession")), adds])
    return r.join(keep, on="accession", how="semi")


def positions(rows: pl.LazyFrame, period: date, asof: date) -> pl.DataFrame:
    """Dollar value per (filer, security) of share positions for ``period`` public on
    ``asof``; options and suspect rows out."""
    r = rows.filter(pl.col("period") == period)
    r = effective_rows(r, asof).filter(
        pl.col("put_call").is_null() & ~pl.col("suspect").fill_null(False)
        & (pl.col("value") > 0)
    )  # fmt: skip
    return (
        r.group_by("filer_cik", "security_id")
        .agg(pl.col("value").sum(), pl.col("shares").sum())
        .collect()
    )


# --------------------------------------------------------------------------------------------
# Market caps
# --------------------------------------------------------------------------------------------


MCAP_SCHEMA = {"security_id": pl.String, "period": pl.Date, "mcap": pl.Float64}


def _panel_mcaps(quarters: list[date] | None = None) -> pl.DataFrame:
    """``quarter_mcaps`` computed from a panel through ``panel.DEV_END``; only ``quarters`` if
    given."""
    from veyra.research import panel as panel_mod
    from veyra.sec import fundamentals

    log.info("ownership: building quarter-end market caps from a panel through %s",
             panel_mod.DEV_END)  # fmt: skip
    p = panel_mod.load(end=panel_mod.DEV_END)
    mc = fundamentals.panel_arrays(p, ["mcap"])["mcap"]
    dates = p.dates.astype("datetime64[D]").astype(object)
    qe = sorted({common.month_end(d) for d in dates if d.month in (3, 6, 9, 12)})
    rows = [pl.DataFrame(schema=MCAP_SCHEMA)]
    for q in qe:
        t = int(np.searchsorted(p.dates, np.datetime64(q, "D"), side="right")) - 1
        if t < 0 or (q - dates[t]).days > 7 or (quarters is not None and q not in quarters):
            continue
        v = mc[t]
        ok = np.isfinite(v) & (v > 0)
        rows.append(pl.DataFrame({
            "security_id": [p.ids[j] for j in np.flatnonzero(ok)],
            "period": [q] * int(ok.sum()),
            "mcap": v[ok],
        }, schema=MCAP_SCHEMA))  # fmt: skip
    return pl.concat(rows)


def _rules() -> str:
    """Hash of the code that works out the market caps."""
    from veyra.research import sources

    return sources.own_code(sources.CAPS)


def _rules_path() -> Path:
    """What ``MCAP_PATH`` was made from (``_made_from``), beside it."""
    return MCAP_PATH.with_suffix(".rules")


def _made_from() -> str:
    """The rules of the market caps, and name, size and time of every file they are made from (the
    share counts, the security's company numbers, the universe and the prices). Compared for
    equality: a table exchanged by renaming can be older than ``MCAP_PATH``."""
    from veyra.clean import delistings, prices
    from veyra.research import panel as panel_mod
    from veyra.sec import ciks, fsds, fundamentals

    files = [fundamentals.FUND_PATH, fsds.CLASS_SHARES_PATH, fsds.CLASS_MAP_PATH, ciks.PATH,
             config.universe_path(), delistings.PATH]  # fmt: skip
    for d in prices.BARS_DIR.glob("*"):
        if d.name.isdigit() and int(d.name) <= panel_mod.DEV_END.year:
            files += d.glob("*.parquet")
    out = [_rules()]
    for f in files:
        if f.exists():
            st = f.stat()
            out.append(f"{f.parent.name}/{f.name}|{st.st_size}|{st.st_mtime_ns}")
    return "\n".join(sorted(out))


def _inputs_changed() -> bool:
    """Whether the market caps were made with other rules or from other files. Prices of years that
    only one of the two saw do not count: with the holdout open the panel is longer."""
    try:
        made = _rules_path().read_text(encoding="utf-8")
    except OSError:
        return True

    def years(lines: list[str]) -> list[int]:
        return [int(x[:4]) for x in lines if x[:5].rstrip("/").isdigit() and x[4] == "/"]

    a, b = made.split("\n"), _made_from().split("\n")
    last = min(max(years(x), default=0) for x in (a, b))
    drop = lambda x: [f for f in x if not (y := years([f])) or y[0] <= last]  # noqa: E731
    return drop(a) != drop(b)


def quarter_mcaps(refresh: bool = False) -> pl.DataFrame:
    """(security_id, period, mcap) on every quarter end from 2004 through the panel's end
    (``panel.DEV_END``: never a holdout session unless the holdout is open) for every
    ever-member: company market cap on the last session on or before the quarter end. Built
    from a panel (a few minutes, several GB of memory) and cached in ``MCAP_PATH``, until one
    of its inputs changes; quarters past ``DEV_END`` in the cache are neither returned nor
    computed again: they stay as they are."""
    from veyra.research import fund
    from veyra.research import panel as panel_mod

    old = pl.read_parquet(MCAP_PATH) if MCAP_PATH.exists() else pl.DataFrame(schema=MCAP_SCHEMA)
    sealed = pl.col("period") > panel_mod.DEV_END
    if MCAP_PATH.exists() and not refresh and not _inputs_changed():
        return old.filter(~sealed)
    made = _made_from()
    out = _panel_mcaps()
    _rules_path().unlink(missing_ok=True)  # (stopped here: made again)
    write_parquet_atomic(pl.concat([out, old.filter(sealed)]), MCAP_PATH)
    fund.write_text(_rules_path(), made)
    return out


def edge_mcaps(periods: list[date]) -> pl.DataFrame:
    """The market caps for the edges of ``periods``, those past the seal included: the edges
    made from them lie past it too. A quarter from ``CAPS_FROM`` on that the table on disk lacks
    is added to it, and the quarters it has stay as they are. For one past
    ``panel.DEV_END`` that needs an open holdout: without it the build stops."""
    from veyra.research import panel as panel_mod

    if MCAP_PATH.exists():
        quarter_mcaps()  # up to date
    have = set(pl.read_parquet(MCAP_PATH)["period"].to_list()) if MCAP_PATH.exists() else set()
    lack = [q for q in periods if q.year >= CAPS_FROM and q not in have]
    sealed = [q for q in lack if q > panel_mod.DEV_END]
    if sealed:
        raise PermissionError(
            f"own13f: {MCAP_PATH} has no market caps for {', '.join(map(str, sealed))}, and a "
            f"panel through {panel_mod.DEV_END} cannot give them: build with VEYRA_HOLDOUT=open "
            "on its own data root"
        )
    if not have:
        quarter_mcaps()
    elif lack:
        old = pl.read_parquet(MCAP_PATH)
        write_parquet_atomic(pl.concat([old, _panel_mcaps(lack)]).sort("period"), MCAP_PATH)
    return pl.read_parquet(MCAP_PATH)


# --------------------------------------------------------------------------------------------
# Edges
# --------------------------------------------------------------------------------------------


def member_since() -> pl.DataFrame:
    """(security_id, since): the formation date each security was first a universe member at."""
    m = common.members()
    return m.group_by("security_id").agg(pl.col("formation_date").min().alias("since"))


def members_by(asof: date, since: pl.DataFrame | None = None) -> set[str]:
    """The securities that had been universe members by session ``asof`` (formed before it)."""
    s = member_since() if since is None else since
    return set(s.filter(pl.col("since") < asof)["security_id"].to_list())


def with_mcap(pos: pl.DataFrame, mcap: pl.DataFrame, seen: set[str] | None = None
              ) -> pl.DataFrame:  # fmt: skip
    """Add each position's company market cap. Where ours is missing (no XBRL share count:
    before 2009-2011, foreign filers, some multi-class companies) it is estimated as the
    security's total 13F value (all filers) over the quarter's median ratio of 13F value to
    market cap among securities that have both (``mcap_proxy``). Where fewer than 20 have
    both (before XBRL share counts, ~2009-2011) the ratio is ``INST_SHARE``. ``seen``: the
    securities the median is taken over (``members_by`` the quarter's snapshot); without it a
    security that joins the universe years later would count."""
    inst = pos.group_by("security_id").agg(pl.col("value").sum().alias("inst"))
    m = inst.join(mcap.select("security_id", "mcap"), on="security_id", how="left")
    both = m.filter(pl.col("mcap").is_not_null() & (pl.col("mcap") > 0))
    if seen is not None:
        both = both.filter(pl.col("security_id").is_in(list(seen)))
    ratio = float((both["inst"] / both["mcap"]).median()) if both.height >= 20 else INST_SHARE
    est = pl.col("inst") / ratio
    m = m.with_columns(
        pl.col("mcap").is_null().alias("mcap_proxy"), pl.coalesce("mcap", est).alias("mcap")
    ).filter(pl.col("mcap").is_not_null() & (pl.col("mcap") > 0))
    return pos.join(m.select("security_id", "mcap", "mcap_proxy"), on="security_id")


def quarter_edges(pos: pl.DataFrame, mcap: pl.DataFrame, nodes: set[str] | None = None,
                  max_positions: int | None = MAX_POSITIONS,
                  seen: set[str] | None = None) -> pl.DataFrame:  # fmt: skip
    """Directed edges (both ways) of one quarter: weight (fcap), cos, n_common and
    ``mcap_proxy`` (either end's market cap estimated, see ``with_mcap``, also ``seen``)."""
    p = pos
    if nodes is not None:
        p = p.filter(pl.col("security_id").is_in(nodes))
    p = with_mcap(p, mcap, seen)
    if max_positions is not None:
        cnt = p.group_by("filer_cik").agg(pl.len().alias("npos"))
        p = p.join(cnt.filter(pl.col("npos") <= max_positions), on="filer_cik", how="semi")
    if p.is_empty():
        return pl.DataFrame()
    ids = sorted(p["security_id"].unique().to_list())
    filers = sorted(p["filer_cik"].unique().to_list())
    col = {s: i for i, s in enumerate(ids)}
    row = {f: i for i, f in enumerate(filers)}
    ri = np.array([row[f] for f in p["filer_cik"].to_list()])
    ci = np.array([col[s] for s in p["security_id"].to_list()])
    mc = np.zeros(len(ids))
    mc[ci] = p["mcap"].to_numpy()
    proxy = np.zeros(len(ids), dtype=bool)
    proxy[ci] = p["mcap_proxy"].to_numpy()
    val = np.zeros((len(filers), len(ids)), dtype=np.float64)
    np.add.at(val, (ri, ci), p["value"].to_numpy())
    held = (val > 0).astype(np.float64)
    a = val.T @ held  # a_ij = sum_f V_fi 1[f holds j]
    num = a + a.T
    fcap = num / (mc[:, None] + mc[None, :])
    own = val / mc[None, :]  # fraction of each company held by each filer
    g = own.T @ own
    nrm = np.sqrt(np.diag(g))
    with np.errstate(invalid="ignore", divide="ignore"):
        cos = g / np.outer(nrm, nrm)
    ncom = held.T @ held
    np.fill_diagonal(fcap, 0.0)
    ii, jj = np.nonzero(fcap > 0)
    ids_arr = np.array(ids)
    return pl.DataFrame({
        "src_id": ids_arr[ii], "dst_id": ids_arr[jj], "weight": fcap[ii, jj],
        "cos": cos[ii, jj].astype(np.float32), "n_common": ncom[ii, jj].astype(np.int32),
        "mcap_proxy": proxy[ii] | proxy[jj],
    })  # fmt: skip


def build(k: int | None = TOP_K, max_positions: int | None = MAX_POSITIONS,
          periods: list[date] | None = None, sources: list[Path] | None = None
          ) -> pl.DataFrame:  # fmt: skip
    """Write ``edges_own13f.parquet``: one graph per report quarter. Stops, and leaves the file
    as it is, if a quarter from ``CAPS_FROM`` on has hardly any real market caps."""
    rows = holdings_sources(sources)
    nodes = set(common.ever_members())
    all_periods = sorted(rows.select(pl.col("period").unique()).collect()["period"].to_list())
    all_periods = [q for q in all_periods if q.month in (3, 6, 9, 12) and q.day >= 30]
    if periods is None:  # a quarter whose snapshot is still ahead has only its early filers
        periods = [q for q in all_periods if snapshot_date(q) <= date.today()]
    mcaps, since = edge_mcaps(periods), member_since()
    out = []
    for q in periods:
        asof = snapshot_date(q)
        pos = positions(rows, q, asof)
        e = quarter_edges(pos, mcaps.filter(pl.col("period") == q), nodes, max_positions,
                          members_by(asof, since))  # fmt: skip
        if e.is_empty():
            continue
        proxy = float(e["mcap_proxy"].mean())
        if q.year >= CAPS_FROM and proxy > MAX_PROXY:
            raise RuntimeError(f"own13f {q}: {proxy:.0%} of the edges have an estimated market cap; "
                               f"are the caps of this quarter in {MCAP_PATH}?")  # fmt: skip
        log.info("own13f %s: %d positions, %d edges", q, pos.height, e.height)
        e = e.with_columns(pl.lit(q).alias("period"), pl.lit(asof).alias("known"))
        out.append(common.finish(e, k=k))  # cut each quarter to top k: ~2.5M -> ~150k rows
    edges = pl.concat(out)
    common.write_edges("own13f", edges)
    return edges
