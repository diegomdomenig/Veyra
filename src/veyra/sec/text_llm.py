"""Filing-text units for the LLM tasks of ``veyra.llm``, and the tasks themselves.

Units are masked excerpts of the filing text on disk (``veyra.sec.text`` sections), one per
(filing, security); ``uid`` = ``<accn>:<security_id>`` (``:<k>`` for a second batch of the same
filing). ``known`` is the filing's first usable session (15:30 New York rule of ``sec.text``).

- ``release_units``: the opening ``RELEASE_WORDS`` words of an earnings release (8-K
  item 2.02, EX-99) with the opening of the same security's release about a year earlier
  (filed 300-430 days before; the closest to 365). Task ``RELEASE``: the metrics the prior
  release highlighted that the current one drops (TX7, "moving targets"), the ones it adds, and
  what the current release leads with (L12).
- ``rf_units``: the risk-factor paragraphs of a 10-K (Item 1A) with no close match in the
  security's previous 10-K (word 3-gram Jaccard below ``RF_NEW_JACCARD`` against every
  previous paragraph), at most ``RF_BATCH`` per call. Task ``RISK_NEW``: is each one specific to
  the firm, has it already happened, and its topic (TX11, L15).
- ``plan_units``: the paragraphs of a 10-K Item 7 or 10-Q MD&A that talk about capital
  spending, hiring or buybacks (``_PLAN``), at most ``PLAN_WORDS`` words. Task ``PLANS``: the
  planned change in each over the next year, ``LEVELS`` (TX9, L9).
"""

from __future__ import annotations

import re

import polars as pl

from veyra import config, llm
from veyra.sec.text import SECTIONS_DIR

RELEASE_WORDS = 600
RF_MIN_WORDS = 25
RF_NEW_JACCARD = 0.5
RF_BATCH = 20
PLAN_WORDS = 1200
YEARS = range(2011, config.SEALED_END.year + 1)  # sections read (one year of lead-in)
UNIT_YEARS = range(2012, config.SEALED_END.year + 1)  # filing years of the units

_PLAN = re.compile(
    r"(?i)capital expenditure|capital spending|capex|capital investment|purchases of property|"
    r"headcount|hiring|employees|workforce|repurchase|buyback|buy back"
)


def _sections(form: str, section: str, years=YEARS) -> pl.LazyFrame:
    """The section's rows from the yearly files; never a sealed year (``ph.HARD_STOP``)."""
    from veyra.research import ph

    years = [y for y in years if y < ph.HARD_STOP.year]
    files = [SECTIONS_DIR / f"year={y}" / f"{form}.parquet" for y in years]
    files = [str(f) for f in files if f.exists()]
    return (
        pl.scan_parquet(files)
        .filter(pl.col("section") == section)
        .select("cik", "accn", "form", "filed", "accepted", "known", "period", "text", "n_words")
        .filter(pl.col("filed") < ph.HARD_STOP)
    )


def _words(t: str, n: int) -> str:
    w = t.split()
    return " ".join(w[:n])


def _with_securities(df: pl.DataFrame) -> pl.DataFrame:
    return llm.filing_securities(df).unique(["accn", "security_id"])


def _prior(df: pl.DataFrame, lo: int, hi: int) -> pl.DataFrame:
    """For each (accn, security), the same security's filing ``lo``..``hi`` days earlier
    closest to 365 days: columns ``prior_accn`` and ``prior_text``."""
    a = df.select("security_id", "accn", "filed")
    b = df.select("security_id", pl.col("accn").alias("prior_accn"),
                  pl.col("filed").alias("prior_filed"), pl.col("text").alias("prior_text"))  # fmt: skip
    j = a.join(b, on="security_id").with_columns(
        (pl.col("filed") - pl.col("prior_filed")).dt.total_days().alias("gap")
    )
    j = j.filter(pl.col("gap").is_between(lo, hi)).with_columns(
        (pl.col("gap") - 365).abs().alias("off")
    )
    j = j.sort("off").unique(["accn", "security_id"], keep="first")
    return df.join(j.select("accn", "security_id", "prior_accn", "prior_text"),
                   on=["accn", "security_id"], how="left")  # fmt: skip


# --------------------------------------------------------------------------- releases


def release_units(years=UNIT_YEARS) -> pl.DataFrame:
    """uid, accn, security_id, filed, known, text (masked: CURRENT and PRIOR openings)."""
    df = (
        _sections("8-K", "EX-99", range(min(years) - 2, max(years) + 1))
        .collect()
        .sort("accn", "n_words", descending=[False, True])
        .unique("accn", keep="first")  # one release per filing (the longest EX-99)
    )
    df = _with_securities(df).with_columns(
        pl.col("text").map_elements(lambda t: _words(t, RELEASE_WORDS), return_dtype=pl.String)
    )
    df = _prior(df, 300, 430).filter(pl.col("filed").dt.year().is_in(list(years)))
    texts = []
    for r in df.iter_rows(named=True):
        sid = r["security_id"]
        cur = llm.mask(r["text"], sid)
        pri = llm.mask(r["prior_text"], sid) if r["prior_text"] else "(no release a year earlier)"
        texts.append(f"PRIOR RELEASE (same quarter, a year earlier), opening:\n{pri}\n\n"
                     f"CURRENT RELEASE, opening:\n{cur}")  # fmt: skip
    return df.select(
        (pl.col("accn") + ":" + pl.col("security_id")).alias("uid"),
        "accn", "security_id", "filed", "known", "prior_accn",
    ).with_columns(pl.Series("text", texts))  # fmt: skip


RELEASE = llm.Task(
    name="release",
    version="v1",
    system=(
        "You get the openings (headline and highlights) of two earnings press releases of the "
        "Company: PRIOR, for the same quarter a year earlier, and CURRENT.\n"
        "- prior_metrics: the financial or operating metrics the PRIOR opening reports with a "
        "number, as short generic names (e.g. 'revenue', 'diluted EPS', 'adjusted EBITDA', "
        "'same-store sales', 'subscribers', 'backlog'); at most 12; empty if there is no PRIOR.\n"
        "- dropped: those prior_metrics that the CURRENT opening does not report with a number. "
        "A metric under a new name with the same meaning is not dropped.\n"
        "- added: metrics the CURRENT opening reports with a number that PRIOR did not; at most "
        "12; empty if there is no PRIOR.\n"
        "- lead: what the first sentence of the CURRENT release after its headline leads with: "
        "'gaap' (a GAAP result: revenue, net income, GAAP EPS), 'adjusted' (a non-GAAP or "
        "adjusted figure), 'nonfinancial' (a product, strategy or operating achievement), "
        "'other'."
    ),
    schema={
        "type": "object",
        "additionalProperties": False,
        "required": ["prior_metrics", "dropped", "added", "lead"],
        "properties": {
            "prior_metrics": {"type": "array", "items": {"type": "string"}},
            "dropped": {"type": "array", "items": {"type": "string"}},
            "added": {"type": "array", "items": {"type": "string"}},
            "lead": {"type": "string", "enum": ["gaap", "adjusted", "nonfinancial", "other"]},
        },
    },  # fmt: skip
    max_tokens=300,
    note="TX7 moving targets (L7) and L12 lead",
)


# --------------------------------------------------------------------------- risk factors


def _paragraphs(t: str) -> list[str]:
    return [p.strip() for p in (t or "").split("\n") if len(p.split()) >= RF_MIN_WORDS]


def _grams(p: str) -> set[tuple[str, ...]]:
    w = re.findall(r"[a-z0-9]+", p.lower())
    return {tuple(w[i : i + 3]) for i in range(max(len(w) - 2, 1))}


def new_paragraphs(cur: str, prev: str | None) -> list[str]:
    """Paragraphs of ``cur`` whose 3-gram Jaccard with every paragraph of ``prev`` is below
    ``RF_NEW_JACCARD`` (all of them when there is no previous filing)."""
    ps = _paragraphs(cur)
    if not prev:
        return []
    old = [_grams(p) for p in _paragraphs(prev)]
    out = []
    for p in ps:
        g = _grams(p)
        best = max((len(g & o) / max(len(g | o), 1) for o in old), default=0.0)
        if best < RF_NEW_JACCARD:
            out.append(p)
    return out


def rf_units(years=UNIT_YEARS) -> pl.DataFrame:
    """uid, accn, security_id, filed, known, n_new, n_paras, text (masked, numbered new
    paragraphs). Filings with no previous 10-K, or no new paragraph, have no unit."""
    df = _sections("10-K", "1A", range(min(years) - 2, max(years) + 1)).collect()
    df = _prior(_with_securities(df), 300, 430).filter(pl.col("filed").dt.year().is_in(list(years)))
    rows = []
    for r in df.iter_rows(named=True):
        if not r["prior_text"]:
            continue
        new = new_paragraphs(r["text"], r["prior_text"])
        n_paras = len(_paragraphs(r["text"]))
        for k in range(0, len(new), RF_BATCH):
            batch = new[k : k + RF_BATCH]
            body = "\n\n".join(f"[{i + 1}] {llm.mask(p, r['security_id'])}"
                               for i, p in enumerate(batch))  # fmt: skip
            uid = f"{r['accn']}:{r['security_id']}" + (f":{k // RF_BATCH}" if k else "")
            rows.append({"uid": uid, "accn": r["accn"], "security_id": r["security_id"],
                         "filed": r["filed"], "known": r["known"], "n_new": len(new),
                         "n_paras": n_paras, "n_batch": len(batch),
                         "text": "NEW RISK-FACTOR PARAGRAPHS:\n\n" + body})  # fmt: skip
    return pl.DataFrame(rows)


RF_TOPICS = ["litigation_regulatory", "customer_supplier", "financing_liquidity",
             "product_operations", "cyber_data", "macro_economic", "competition",
             "tax_accounting", "acquisition_integration", "people_governance", "climate_esg",
             "health_pandemic", "other"]  # fmt: skip

RISK_NEW = llm.Task(
    name="risk_new",
    version="v1",
    system=(
        "Below are numbered risk-factor paragraphs that are new in the Company's annual report "
        "this year. For each paragraph give:\n"
        "- i: its number;\n"
        "- specific: true if it is about the Company's own particular situation (a named or "
        "described customer, product, facility, contract, covenant, lawsuit, investigation, "
        "transaction or event), false if it is a general risk that any firm in its industry "
        "could list;\n"
        "- happened: true if it says something adverse has already occurred (not only that it "
        "could occur);\n"
        "- topic: one of the listed topics.\n"
        "Return one entry per paragraph, in order."
    ),
    schema={
        "type": "object",
        "additionalProperties": False,
        "required": ["items"],
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["i", "specific", "happened", "topic"],
                    "properties": {
                        "i": {"type": "integer"},
                        "specific": {"type": "boolean"},
                        "happened": {"type": "boolean"},
                        "topic": {"type": "string", "enum": RF_TOPICS},
                    },
                },
            }
        },
    },  # fmt: skip
    max_tokens=1200,
    note="TX11 typed new risk factors (L15)",
)


# --------------------------------------------------------------------------- plans


def plan_excerpt(t: str) -> str:
    """The paragraphs of an MD&A that mention capital spending, hiring or buybacks, in order,
    at most ``PLAN_WORDS`` words."""
    out, n = [], 0
    for p in (t or "").split("\n"):
        if _PLAN.search(p) and len(p.split()) >= 12:
            w = p.split()
            out.append(" ".join(w[: PLAN_WORDS - n]))
            n += len(w)
            if n >= PLAN_WORDS:
                break
    return "\n\n".join(out)


def plan_units(years=UNIT_YEARS) -> pl.DataFrame:
    """uid, accn, security_id, form, filed, known, text (masked plan excerpt)."""
    parts = [_sections("10-K", "7", years).collect(), _sections("10-Q", "I-2", years).collect()]
    df = _with_securities(pl.concat(parts))
    rows = []
    for r in df.iter_rows(named=True):
        ex = plan_excerpt(r["text"])
        if len(ex.split()) < 30:
            continue
        rows.append({"uid": f"{r['accn']}:{r['security_id']}", "accn": r["accn"],
                     "security_id": r["security_id"], "form": r["form"], "filed": r["filed"],
                     "known": r["known"],
                     "text": "MD&A EXCERPTS:\n\n" + llm.mask(ex, r["security_id"])})  # fmt: skip
    return pl.DataFrame(rows)


LEVELS = ["large_cut", "cut", "flat", "increase", "large_increase", "not_stated"]
LEVEL_VALUE = {"large_cut": -2, "cut": -1, "flat": 0, "increase": 1, "large_increase": 2,
               "not_stated": None}  # fmt: skip
_LEVEL = {"type": "string", "enum": LEVELS}
PLANS = llm.Task(
    name="plans",
    version="v1",
    system=(
        "Below are excerpts of the Company's management discussion (MD&A). From what management "
        "says about the coming year (or the rest of the current fiscal year), rate the planned "
        "change compared with the current or prior year:\n"
        "- capex: capital expenditures: large_cut, cut, flat, increase, large_increase, or "
        "not_stated if the text gives no plan or expectation for capital spending;\n"
        "- hiring: headcount or hiring, same labels; not_stated if no plan is given;\n"
        "- buyback: share repurchases: large_cut (suspended or ended), cut (reduced), flat "
        "(continuing as before), increase, large_increase (a new or much larger authorised "
        "programme), or not_stated.\n"
        "Rate only stated plans or expectations, not past changes."
    ),
    schema={
        "type": "object",
        "additionalProperties": False,
        "required": ["capex", "hiring", "buyback"],
        "properties": {"capex": _LEVEL, "hiring": _LEVEL, "buyback": _LEVEL},
    },  # fmt: skip
    max_tokens=60,
    note="TX9 stated plans (L9)",
)

TASKS = {t.name: t for t in (RELEASE, RISK_NEW, PLANS)}

BUILDERS = {"release": release_units, "risk_new": rf_units, "plans": plan_units}


def units_path(name: str):
    return llm.ROOT / "units" / f"{name}.parquet"


def build_units(name: str, years=UNIT_YEARS) -> pl.DataFrame:
    """Build and store the task's units (one year at a time, to bound memory)."""
    parts = [BUILDERS[name](range(y, y + 1)) for y in years]
    df = pl.concat([x for x in parts if x.height], how="diagonal_relaxed")
    path = units_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    return df


def main(argv: list[str] | None = None) -> None:
    import argparse
    import json
    import logging

    ap = argparse.ArgumentParser(prog="python -m veyra.sec.text_llm")
    ap.add_argument("cmd", choices=("units", "run"))
    ap.add_argument("task", choices=sorted(TASKS))
    ap.add_argument("--budget", type=float, default=0.0, help="dollars for this run")
    ap.add_argument("--workers", type=int, default=16)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.cmd == "units":
        df = build_units(args.task)
        print(f"{args.task}: {df.height} units")
        return
    u = pl.read_parquet(units_path(args.task), columns=["uid", "text"])
    st = llm.run(TASKS[args.task], zip(u["uid"], u["text"], strict=True), args.budget,
                 workers=args.workers, label="full")  # fmt: skip
    print(json.dumps(st))


if __name__ == "__main__":
    main()
