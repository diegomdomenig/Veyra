"""Delisting returns for universe members whose bars stop for good (decision 10, 2026-12-16).

A held stock whose bars stop used to earn 0 forever. Here every security that was a top-N
member on its last bar, and has no bar after it through ``end`` (``config.SEALED_END``), gets
a delisting return on its first missing session, which ``research.panel`` puts in ``ret`` so
the backtest books it for whoever held the stock at the last close. A security that only left
the universe keeps its bars and is not a stop; one whose company traded on at once under
another security id (same CIK, first bar within ``CONTINUE_DAYS``: a ticker change the
identity layer did not link) is class ``continued`` and gets 0.

Each stop is classified from the SEC filings of its CIKs (``sec.ciks``, ``security_ciks``
over the stop, and the master's CIK), filed by ``end``, in this order:

1. ``performance``, bankruptcy: an 8-K item 1.03 from ``BANKRUPTCY_BEFORE`` days before the
   last bar to ``AFTER`` days after, with the price in ``distress`` (a close under $5, or
   down more than 30% over the last 5 bars or 50% over the last 60).
2. ``merger``: an 8-K item 2.01 (completed acquisition or disposition) within ``AROUND``
   days of the last bar; or a merger proxy, S-4, tender offer or 425 on the CIK from
   ``DEAL_BEFORE`` days before to ``AFTER`` after; or a merger agreement naming the security
   as target in ``merger_terms`` in the ``DEAL_BEFORE`` days before. Return 0: the last close
   is close to the deal value.
3. ``performance``, exchange delisting: Form 25 / 25-NSE or an 8-K item 3.01 from
   ``DELIST_BEFORE`` days before to ``AFTER`` after, no merger evidence, and ``distress``.
4. ``performance``, collapse: the last close is more than ``COLLAPSE`` below the close five
   bars earlier (Signature Bank, seized over a weekend, files nothing first).
5. ``unclassified``: none of these. Return 0, listed for review. ``by_name`` then looks for
   the same evidence (merger forms; Form 25 with distress) under filers whose name matches,
   in the SEC full-index, because the CIK we map an old name to is sometimes another
   company's.

Distress is required for the filings in 1 and 3 (a departure from the plain rule of decision
10): Form 25 is also filed at every completed merger, and in the first build 60 of 64
"exchange delistings" were foreign-company mergers and schemes (Agrium, Goldcorp, SodaStream,
Yamana), voluntary delistings of ADRs (Daimler, TDK) or SPAC liquidations (PSTH) at a stable
price, and a few 1.03 tags sat on merger-closing 8-Ks (ClubCorp, Ping Identity). Without
distress such stops are ``unclassified`` (0) with reason "delisting filing, no distress".

Performance stops get the standard academic estimates (Shumway 1997; Shumway and Warther
1999): ``PERF_NYSE`` for NYSE, NYSE American and NYSE Arca listings, ``PERF_NASDAQ`` for
Nasdaq, by the master's ``primary_exchange`` (unknown, names delisted before about 2007: a
plain ticker of four or five letters is taken as Nasdaq, else ``PERF_NYSE``).

Built on top-2000 members through 2023-12-31 (2026-12-16, after the clean rebuild of the same
night): 1,725 stops (2005-2023; 1,036 from 2012); 1,620 merger (169 of them found by name),
11 performance (4 bankruptcy: LEH, GTAT, REV, SIVB; 2 exchange delisting: NWACQ, RINO;
5 collapse: LFG, PUDA, YNDX, SBNY, FRC), 11 continued, 83 unclassified (50 with a delisting
filing but no distress, 33 with no evidence). SIVB and SBNY are performance (Nasdaq, -55%).
See ``build`` for the counts of a run.

Point in time: only bars and filings dated by ``end`` are read; a stock whose bars stop in
the last weeks before ``end`` may be classified on filings made before its stop only. The
classification itself uses filings after the last bar (up to ``AFTER`` days): it sets the
return booked on the first missing session, which no strategy can trade on.

Table: ``data/clean/delistings.parquet``, one row per stop: security_id, ticker, cik,
exchange, last_date, first_missing, last_close, ret_5, class, reason, evidence, dlret.
"""

from __future__ import annotations

import logging
from datetime import date

import polars as pl

from veyra import config, universe
from veyra.clean import identity, prices
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

PATH = identity.CLEAN_DIR / "delistings.parquet"
FILINGS_PATH = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
CIKS_PATH = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
MERGER_TERMS_PATH = config.DATA_DIR / "clean" / "sec" / "merger_terms.parquet"
INDEX_DIR = config.RAW_DIR / "sec" / "full-index"  # sec.events.INDEX_DIR

PERF_NYSE = -0.30
PERF_NASDAQ = -0.55
NYSE_GROUP = frozenset({"XNYS", "XASE", "ARCX"})
COLLAPSE = 0.30  # last close this far below the close five bars before
DISTRESS_PRICE = 5.0  # a delisting or bankruptcy filing counts only with distress: a close
DISTRESS_60 = 0.50  # under $5, a COLLAPSE, or this fall over the last 60 bars
CONTINUE_DAYS = 15  # calendar days to a same-CIK security's first bar
AROUND = 15  # days either side of the last bar for an 8-K item 2.01
BANKRUPTCY_BEFORE = 400
DEAL_BEFORE = 450
DELIST_BEFORE = 200
AFTER = 60
MERGER_FORMS = frozenset(
    {
        "DEFM14A", "DEFM14C", "PREM14A", "PREM14C", "S-4", "S-4/A", "F-4", "F-4/A", "425",
        "SC TO-T", "SC TO-T/A", "SC 14D9", "SC 14D9/A", "SC 13E3", "SC 13E3/A",
    }
)  # fmt: skip
DELIST_FORMS = frozenset({"25", "25-NSE", "25/A", "25-NSE/A"})
CLASSES = ("merger", "performance", "continued", "unclassified")


def stops(bars: pl.DataFrame, cal: pl.DataFrame, members: pl.DataFrame) -> pl.DataFrame:
    """Securities whose bars stop before the last calendar session, member on their last bar.

    ``bars``: (security_id, date, ticker, close_clean, tr_index); ``cal``: (date) sessions through the
    end; ``members``: (date, security_id) member sessions. Returns one row per stop with
    last_date, first_missing (the next session), last_close, ret_5 and ret_60 (total return
    over the last 5 and 60 bars, from ``tr_index``, so splits, dividends and unvalued actions
    do not count as falls)."""
    end = cal["date"].max()
    if "tr_index" not in bars.columns:
        bars = bars.with_columns(pl.col("close_clean").alias("tr_index"))
    last = (
        bars.sort("security_id", "date")
        .group_by("security_id", maintain_order=True)
        .agg(
            pl.col("date").last().alias("last_date"),
            pl.col("ticker").last().alias("ticker"),
            pl.col("close_clean").last().alias("last_close"),
            (pl.col("tr_index").last() / pl.col("tr_index").tail(6).first() - 1).alias("ret_5"),
            (pl.col("tr_index").last() / pl.col("tr_index").tail(61).first() - 1).alias("ret_60"),
        )
        .filter(pl.col("last_date") < end)
    )
    nxt = cal.sort("date").select(
        pl.col("date").alias("last_date"), pl.col("date").shift(-1).alias("first_missing")
    )
    return (
        last.join(nxt, on="last_date", how="left")
        .join(
            members.select(pl.col("date").alias("last_date"), "security_id").unique(),
            on=["security_id", "last_date"],
            how="semi",
        )
        .sort("security_id")
    )


def classify(
    st: pl.DataFrame,
    ciks: pl.DataFrame,
    filings: pl.DataFrame,
    master: pl.DataFrame,
    deals: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Add cik, exchange, class, reason, evidence and dlret to ``stops``.

    ``ciks``: (security_id, cik) every CIK a security had around its stop; ``filings``:
    (cik, filed, form, items); ``master``: (security_id, cik, primary_exchange, first_date);
    ``deals``: (security_id, known) merger agreements naming the security as target."""
    st = st.join(
        master.select("security_id", "cik", pl.col("primary_exchange").alias("exchange")),
        on="security_id",
        how="left",
    )
    sec_ciks = (
        pl.concat(
            [
                ciks.select("security_id", "cik"),
                st.select("security_id", "cik").drop_nulls(),
            ]
        )
        .unique()
        .join(st.select("security_id", "last_date"), on="security_id")
    )
    days = (pl.col("filed") - pl.col("last_date")).dt.total_days()
    f = sec_ciks.join(filings, on="cik").with_columns(days.alias("_d"))
    items = pl.col("items").fill_null("")
    is_8k = pl.col("form").is_in(["8-K", "8-K/A"])
    flags = f.with_columns(
        (is_8k & items.str.contains(r"\b1\.03\b") & pl.col("_d").is_between(-BANKRUPTCY_BEFORE, AFTER)).alias("bk"),
        (is_8k & items.str.contains(r"\b2\.01\b") & pl.col("_d").is_between(-AROUND, AROUND)).alias("m201"),
        (pl.col("form").is_in(list(MERGER_FORMS)) & pl.col("_d").is_between(-DEAL_BEFORE, AFTER)).alias("mform"),
        (pl.col("form").is_in(list(DELIST_FORMS)) & pl.col("_d").is_between(-DELIST_BEFORE, AFTER)).alias("f25"),
        (is_8k & items.str.contains(r"\b3\.01\b") & pl.col("_d").is_between(-DELIST_BEFORE, AFTER)).alias("i301"),
    )  # fmt: skip

    def ev(flag: str, label: str) -> pl.Expr:
        txt = pl.lit(label) + " " + pl.col("form") + " " + pl.col("filed").cast(pl.String)
        return txt.filter(pl.col(flag)).sort().first().alias(flag)

    agg = flags.group_by("security_id").agg(
        *[ev(c, lbl) for c, lbl in (("bk", "1.03"), ("m201", "2.01"), ("mform", "deal"),
                                    ("f25", "delist"), ("i301", "3.01"))]
    )  # fmt: skip
    st = st.join(agg, on="security_id", how="left")
    if deals is not None and deals.height:
        d = (
            deals.join(st.select("security_id", "last_date"), on="security_id")
            .filter((pl.col("last_date") - pl.col("known")).dt.total_days().is_between(0, DEAL_BEFORE))
            .group_by("security_id")
            .agg(("merger agreement " + pl.col("known").cast(pl.String)).sort().last().alias("deal"))
        )  # fmt: skip
        st = st.join(d, on="security_id", how="left")
    else:
        st = st.with_columns(pl.lit(None, dtype=pl.String).alias("deal"))
    succ = (
        st.select("security_id", "cik", "last_date")
        .drop_nulls("cik")
        .join(
            master.select(pl.col("security_id").alias("succ"), "cik", "first_date"),
            on="cik",
        )
        .filter(
            (pl.col("succ") != pl.col("security_id"))
            & (pl.col("first_date") > pl.col("last_date"))
            & ((pl.col("first_date") - pl.col("last_date")).dt.total_days() <= CONTINUE_DAYS)
        )
        .group_by("security_id")
        .agg(("successor " + pl.col("succ")).sort().first().alias("cont"))
    )
    st = st.join(succ, on="security_id", how="left")
    merger_ev = pl.coalesce("m201", "mform", "deal")
    delist_ev = pl.coalesce("f25", "i301")
    collapse = (pl.col("ret_5") < -COLLAPSE).fill_null(False)
    bk = pl.col("bk").is_not_null() & distress()
    dl = delist_ev.is_not_null() & distress()
    cls = (
        pl.when(pl.col("cont").is_not_null())
        .then(pl.lit("continued"))
        .when(bk)
        .then(pl.lit("performance"))
        .when(merger_ev.is_not_null())
        .then(pl.lit("merger"))
        .when(dl | collapse)
        .then(pl.lit("performance"))
        .otherwise(pl.lit("unclassified"))
    )
    reason = (
        pl.when(pl.col("cont").is_not_null())
        .then(pl.lit("same CIK trades on"))
        .when(bk)
        .then(pl.lit("bankruptcy"))
        .when(merger_ev.is_not_null())
        .then(pl.lit("merger"))
        .when(dl)
        .then(pl.lit("exchange delisting"))
        .when(collapse)
        .then(pl.lit("collapse"))
        .when(delist_ev.is_not_null() | pl.col("bk").is_not_null())
        .then(pl.lit("delisting filing, no distress"))
        .otherwise(pl.lit("no evidence"))
    )
    evidence = pl.concat_str(
        [pl.col(c) for c in ("cont", "bk", "m201", "mform", "deal", "f25", "i301")]
        + [
            pl.format("ret_5 {}", pl.col("ret_5").round(3)),
            pl.format("ret_60 {}", pl.col("ret_60").round(3)),
            pl.format("close {}", pl.col("last_close").round(2)),
        ],
        separator="; ",
        ignore_nulls=True,
    )
    perf = _perf_return()
    return (
        st.with_columns(cls.alias("class"), reason.alias("reason"), evidence.alias("evidence"))
        .with_columns(
            pl.when(pl.col("class") == "performance").then(perf).otherwise(0.0).alias("dlret")
        )
        .select(
            "security_id",
            "ticker",
            "cik",
            "exchange",
            "last_date",
            "first_missing",
            "last_close",
            "ret_5",
            "ret_60",
            "class",
            "reason",
            "evidence",
            "dlret",
        )  # fmt: skip
        .sort("last_date", "security_id")
    )


def by_name(out: pl.DataFrame, index: pl.DataFrame, names: pl.DataFrame) -> pl.DataFrame:
    """Second pass for ``unclassified`` stops: the CIK we map a security to is sometimes wrong
    for names delisted long ago (Aetna's points at an Aetna of the 1990s), so look in the SEC
    full-index (``index``: cik, company, form, filed; merger and delisting forms only) for
    filers whose company name is similar (``names.names_similar``) to one of the security's
    names (``names``: security_id, name). Merger forms from ``DEAL_BEFORE`` days before to
    ``AFTER`` after make it a merger; otherwise a Form 25 from ``DELIST_BEFORE`` days before
    to ``AFTER`` after makes it a performance delisting (the full-index has no 8-K items)."""
    from veyra.clean.names import name_tokens

    todo = out.filter(pl.col("class") == "unclassified").with_columns(distress().alias("_dis"))
    if todo.height == 0 or index.height == 0:
        return out
    tok = {c: name_tokens(c) for c in index["company"].unique().to_list()}
    sec_names: dict[str, set[frozenset[str]]] = {}
    for s, n in names.drop_nulls().unique().iter_rows():
        t = name_tokens(n)
        if t:
            sec_names.setdefault(s, set()).add(t)
    rows = []
    for s, last, dis in todo.select("security_id", "last_date", "_dis").iter_rows():
        mine = sec_names.get(s)
        if not mine:
            continue
        lo = last.toordinal() - DEAL_BEFORE
        hi = last.toordinal() + AFTER
        win = index.filter(pl.col("filed").is_between(date.fromordinal(lo), date.fromordinal(hi)))
        hits = [
            c
            for c in win["company"].unique().to_list()
            if tok[c] and any(len(tok[c] & t) / len(tok[c] | t) >= 0.5 for t in mine)
        ]
        if not hits:
            continue
        h = win.filter(pl.col("company").is_in(hits)).with_columns(
            (pl.col("filed") - pl.lit(last)).dt.total_days().alias("_d")
        )
        m = h.filter(pl.col("form").is_in(list(MERGER_FORMS))).sort("filed")
        d = h.filter(
            pl.col("form").is_in(list(DELIST_FORMS)) & (pl.col("_d") >= -DELIST_BEFORE)
        ).sort("filed")
        if m.height:
            r = m.row(-1, named=True)
            rows.append(
                (s, "merger", "merger (by name)", f"{r['company']}: {r['form']} {r['filed']}")
            )
        elif d.height and dis:
            r = d.row(0, named=True)
            rows.append((s, "performance", "exchange delisting (by name)",
                         f"{r['company']}: {r['form']} {r['filed']}"))  # fmt: skip
    if not rows:
        return out
    upd = pl.DataFrame(rows, schema=["security_id", "_class", "_reason", "_ev"], orient="row")
    perf = _perf_return()
    return (
        out.join(upd, on="security_id", how="left")
        .with_columns(
            pl.coalesce("_class", "class").alias("class"),
            pl.coalesce("_reason", "reason").alias("reason"),
            pl.when(pl.col("_ev").is_not_null())
            .then(pl.col("_ev") + "; " + pl.col("evidence"))
            .otherwise(pl.col("evidence"))
            .alias("evidence"),
        )
        .with_columns(
            pl.when(pl.col("class") == "performance").then(perf).otherwise(0.0).alias("dlret")
        )
        .drop("_class", "_reason", "_ev")
    )


def distress() -> pl.Expr:
    """The price looks like a failing company: last close under DISTRESS_PRICE, or down more
    than COLLAPSE over the last 5 bars or more than DISTRESS_60 over the last 60."""
    return (
        (pl.col("last_close") < DISTRESS_PRICE)
        | (pl.col("ret_5") < -COLLAPSE)
        | (pl.col("ret_60") < -DISTRESS_60)
    ).fill_null(False)


def _perf_return() -> pl.Expr:
    """PERF_NASDAQ for Nasdaq listings, else PERF_NYSE. Where the master has no exchange (names
    delisted before about 2007), a plain ticker of four or more letters is taken as Nasdaq."""
    nasdaq = (pl.col("exchange") == "XNAS") | (
        pl.col("exchange").is_null() & pl.col("ticker").str.contains(r"^[A-Z]{4,5}$")
    )
    return pl.when(nasdaq).then(PERF_NASDAQ).otherwise(PERF_NYSE)


def build(end: date = config.SEALED_END, size: int = universe.SIZE) -> dict:
    """Classify the stops of top-``size`` members through ``end`` and write ``PATH``."""
    cal = identity.load_calendar().filter(pl.col("date") <= end).select("date")
    members = universe.daily(size).filter(pl.col("date") <= end).select("date", "security_id")
    ids = members["security_id"].unique().implode()
    bars = (
        prices.scan()
        .filter((pl.col("date") <= end) & pl.col("security_id").is_in(ids))
        .select("security_id", "date", "ticker", "close_clean", "tr_index")
        .collect()
    )
    st = stops(bars, cal, members)
    del bars
    ciks = pl.read_parquet(CIKS_PATH, columns=["security_id", "cik", "first", "last"])
    ciks = (
        ciks.join(st.select("security_id", "last_date"), on="security_id")
        .filter(
            (pl.col("first") <= pl.col("last_date") + pl.duration(days=62))
            & (pl.col("last") >= pl.col("last_date") - pl.duration(days=62))
        )
        .select("security_id", "cik")
    )
    master = identity.load_master().select("security_id", "cik", "primary_exchange", "first_date")
    want = pl.concat([ciks["cik"], st.join(master, on="security_id")["cik"].drop_nulls()])
    filings = (
        pl.scan_parquet(FILINGS_PATH)
        .filter(pl.col("cik").is_in(want.unique().implode()) & (pl.col("filed") <= end))
        .select("cik", "filed", "form", "items")
        .collect()
    )
    deals = None
    if MERGER_TERMS_PATH.exists():
        deals = (
            pl.read_parquet(
                MERGER_TERMS_PATH,
                columns=["security_id", "known", "is_merger_agreement", "filer_role"],
            )
            .filter(
                pl.col("is_merger_agreement").fill_null(False)
                & (pl.col("filer_role") == "target")
                & (pl.col("known") <= end)
            )
            .select("security_id", "known")
        )
    out = classify(st, ciks, filings, master, deals)
    forms = sorted(MERGER_FORMS | DELIST_FORMS)
    index = (
        pl.scan_parquet(INDEX_DIR / "*Q*.parquet")
        .filter(pl.col("form").is_in(forms) & (pl.col("filed") <= end))
        .select("cik", "company", "form", "filed")
        .collect()
    )
    names = pl.concat(
        [
            master.join(
                identity.load_master().select("security_id", "name"), on="security_id"
            ).select("security_id", "name"),
            identity.load_ticker_map().select("security_id", "name"),
            pl.read_parquet(CIKS_PATH, columns=["security_id", "names"])
            .explode("names")
            .rename({"names": "name"}),
        ]
    ).join(st.select("security_id"), on="security_id")
    out = by_name(out, index, names)
    write_parquet_atomic(out, PATH)
    counts = dict(out.group_by("class").len().iter_rows())
    stats = {"stops": out.height, **{c: counts.get(c, 0) for c in CLASSES}}
    stats |= {
        f"performance_{r}": n
        for r, n in out.filter(pl.col("class") == "performance")
        .group_by("reason")
        .len()
        .iter_rows()
    }
    log.info("delistings: %s", stats)
    return stats


def load(path=None) -> pl.DataFrame | None:
    """The delisting table, or None before it is built."""
    p = PATH if path is None else path
    return pl.read_parquet(p) if p.exists() else None
