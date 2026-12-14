"""Merger terms extracted by an LLM from public 8-K text (item 1.01, merger agreements).

**Which filings** (``candidates``). Every 8-K whose items include 1.01 (``event_type ==
"8k_1.01"`` in ``data/clean/sec/events.parquet``) and whose text is already on disk from the
8-K fetchers (``data/raw/sec/eightk`` and ``data/raw/sec/eightk_overnight/8k``; only universe
securities, 2012-2021, so far). Kept when the item 1.01 text names a merger agreement
(``_MERGER``) and describes per-share consideration (``_CONSIDERATION``). Only public SEC
filing text is used (the 8-K and its EX-99 press release), never vendor news.

**Text** (``excerpt``). The item 1.01 section (from its heading to the next other item, at
most ``ITEM_CHARS``) and the start of EX-99.1 (``PR_CHARS``).

**Extraction** (``extract``). One OpenRouter chat call per filing (``MODEL``, JSON output,
temperature 0) with ``PROMPT``; the reply's fields are in ``FIELDS``. Every reply is cached in
``data/raw/sec/merger_terms/responses.jsonl`` (one line per accession with model, cost and
the parsed JSON), so a rerun only pays for new filings. Spend comes from OpenRouter's
reported ``usage.cost``; a run stops before it would pass its ``budget``.

**Table** (``build``). ``data/clean/sec/merger_terms.parquet``: one row per (filing,
security) with the extracted fields; ``known`` is the events table's ``known`` (the first
session whose 15:30 decision can use the filing). The values are as stated in the filing:
``price_per_share`` is the headline value per target share (for stock deals, at the
reference price the filing gives), ``premium_pct`` only when the text states one.
"""

from __future__ import annotations

import gzip
import json
import logging
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import polars as pl

from veyra import config
from veyra.news import jev
from veyra.sec import eightk

log = logging.getLogger(__name__)

EVENTS = config.DATA_DIR / "clean" / "sec" / "events.parquet"
RAW_DIRS = (config.RAW_DIR / "sec" / "eightk", config.RAW_DIR / "sec" / "eightk_overnight" / "8k")
OUT_RAW = config.RAW_DIR / "sec" / "merger_terms"
RESPONSES = OUT_RAW / "responses.jsonl"
CLEAN = config.DATA_DIR / "clean" / "sec" / "merger_terms.parquet"
URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-4.1-mini"
ITEM_CHARS = 12_000
PR_CHARS = 5_000
PROMPT_VERSION = "v1"

_MERGER = re.compile(r"(?i)agreement and plan of (?:merger|reorganization)|merger agreement")
_CONSIDERATION = re.compile(
    r"(?i)right to receive|exchange ratio|merger consideration|per share in cash|"
    r"offer price|\$\s?\d+(?:\.\d+)? per share"
)
_ITEM = re.compile(r"(?i)\bItem\s+(\d{1,2}\.\d{2})\b")

FIELDS = {
    "is_merger_agreement": pl.Boolean,
    "filer_role": pl.String,
    "target": pl.String,
    "acquirer": pl.String,
    "structure": pl.String,
    "consideration": pl.String,
    "cash_per_share": pl.Float64,
    "exchange_ratio": pl.Float64,
    "ratio_fixed": pl.Boolean,
    "price_per_share": pl.Float64,
    "premium_pct": pl.Float64,
    "deal_value_usd_m": pl.Float64,
    "expected_close": pl.String,
    "termination_fee_usd_m": pl.Float64,
    "reverse_termination_fee_usd_m": pl.Float64,
}

PROMPT = """You read the text of a US public company's SEC Form 8-K (item 1.01) and, if present,
the start of its press release. Extract the terms of the merger or acquisition agreement it
announces. Answer with one JSON object with exactly these keys (null when the text does not say):

- "is_merger_agreement": true if the filing announces a definitive agreement under which one
  company acquires (or merges with) another company or business; false otherwise (credit
  agreements, amendments that change no terms, asset purchases of a few properties, etc.).
- "filer_role": "target", "acquirer", "merger_of_equals" or "other" - the role of the company
  that filed this 8-K (the registrant).
- "target": name of the company being acquired. "acquirer": name of the buyer (the ultimate
  parent if the text names it, not a merger sub).
- "structure": "merger", "tender_offer" (tender or exchange offer followed by a merger),
  "asset_purchase" or "other".
- "consideration": "cash", "stock", "mixed" (cash and stock, or a cash/stock election) or
  "other", for what target shareholders receive.
- "cash_per_share": cash in US dollars per target share (for an election, the per-share cash
  amount offered).
- "exchange_ratio": acquirer shares per target share (null for all-cash deals).
- "ratio_fixed": true for a fixed exchange ratio, false when it floats with a collar or price.
- "price_per_share": headline value in US dollars per target share as stated (cash plus stock
  value at the reference price the text gives); null if not stated or computable from the text.
- "premium_pct": premium over the target's share price in percent, only if the text states
  one (use the premium over the last close before the announcement if several are given).
- "deal_value_usd_m": total transaction value in millions of US dollars, as stated.
- "expected_close": expected closing timing as stated, e.g. "second half of 2016".
- "termination_fee_usd_m": fee the target pays on termination, millions of US dollars (the
  largest one if several).
- "reverse_termination_fee_usd_m": fee the acquirer pays on termination, millions of US dollars.

Numbers are plain numbers (no $, commas or %). Do not guess: use null when the text does not
give a value."""


# --------------------------------------------------------------------------- candidates


def raw_index() -> dict[str, Path]:
    """Accession -> raw 8-K file on disk (the intraday fetch wins over the overnight one)."""
    out: dict[str, Path] = {}
    for d in reversed(RAW_DIRS):
        for p in d.glob("*/*.json.gz"):
            out[p.name[: -len(".json.gz")]] = p
    return out


def item_section(t: str, item: str = "1.01", min_chars: int = 1500) -> str:
    """The section of ``t`` (an 8-K's item text) from the first ``item`` heading to the next
    heading of another item that starts at least ``min_chars`` later."""
    heads = list(_ITEM.finditer(t))
    start = next((m.start() for m in heads if m.group(1) == item), None)
    if start is None:
        return t
    end = next(
        (m.start() for m in heads if m.start() >= start + min_chars and m.group(1) != item),
        len(t),
    )
    return t[start:end].strip()


def excerpt(raw: dict) -> tuple[str, str]:
    """(item 1.01 text, press release start) of one raw 8-K."""
    docs = raw.get("docs") or []
    main = next((d for d in docs if (d.get("type") or "").upper().startswith("8-K")),
                docs[0] if docs else None)  # fmt: skip
    ex = sorted((d for d in docs if (d.get("type") or "").upper().startswith("EX-99")),
                key=lambda d: d.get("type") or "")  # fmt: skip
    item = item_section(eightk.item_text(main.get("body") or "")) if main else ""
    pr = jev.html_text(ex[0].get("body") or "") if ex else ""
    return item[:ITEM_CHARS], pr[:PR_CHARS]


def is_candidate(item: str) -> bool:
    return bool(_MERGER.search(item)) and bool(_CONSIDERATION.search(item))


def candidates() -> pl.DataFrame:
    """Item 1.01 8-Ks on disk that describe a merger agreement with per-share terms: one row per
    filing (accn, cik, accepted, known, security_ids, item, pr)."""
    ev = (
        pl.scan_parquet(EVENTS)
        .filter(pl.col("event_type") == "8k_1.01")
        .group_by("accn")
        .agg(
            pl.col("cik").first(),
            pl.col("accepted").min(),
            pl.col("known").min(),
            pl.col("security_id").drop_nulls().unique().sort().alias("security_ids"),
        )  # fmt: skip
        .collect()
    )
    idx = raw_index()
    rows = []
    for r in ev.filter(pl.col("accn").is_in(list(idx))).sort("accepted").iter_rows(named=True):
        raw = json.loads(gzip.decompress(idx[r["accn"]].read_bytes()))
        item, pr = excerpt(raw)
        if is_candidate(item):
            rows.append({**r, "item": item, "pr": pr})
    return pl.DataFrame(rows, schema={**ev.schema, "item": pl.String, "pr": pl.String})


# --------------------------------------------------------------------------- extraction


def message(item: str, pr: str) -> str:
    out = "8-K ITEM 1.01 TEXT:\n" + item
    if pr:
        out += "\n\nPRESS RELEASE (EX-99.1, start):\n" + pr
    return out


def parse_reply(content: str) -> dict:
    """The reply's JSON object restricted to ``FIELDS`` with values coerced to their types
    (unparseable values become None)."""
    m = re.search(r"\{.*\}", content or "", re.S)
    try:
        d = json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        d = {}
    out: dict = {}
    for k, t in FIELDS.items():
        v = d.get(k)
        if v is None or v == "":
            out[k] = None
        elif t == pl.Float64:
            try:
                out[k] = float(str(v).replace(",", "").replace("$", "").replace("%", "").strip())
            except ValueError:
                out[k] = None
        elif t == pl.Boolean:
            out[k] = v if isinstance(v, bool) else str(v).strip().lower() in ("true", "yes")
        else:
            out[k] = str(v).strip()
    return out


def ask(text: str, model: str = MODEL, retries: int = 5) -> dict:
    """One chat completion; returns {"content", "cost", "prompt_tokens", "completion_tokens"}."""
    body = {
        "model": model,
        "temperature": 0,
        "max_tokens": 600,
        "response_format": {"type": "json_object"},
        "usage": {"include": True},
        "messages": [{"role": "system", "content": PROMPT}, {"role": "user", "content": text}],
    }
    for i in range(retries):
        s, j = jev._post(URL, body, timeout=120)
        if s == 200 and isinstance(j, dict) and j.get("choices"):
            u = j.get("usage") or {}
            return {"content": j["choices"][0]["message"].get("content") or "",
                    "cost": float(u.get("cost") or 0.0),
                    "prompt_tokens": u.get("prompt_tokens"),
                    "completion_tokens": u.get("completion_tokens")}  # fmt: skip
        if s in (408, 429, 500, 502, 503, 524, 529, 599) or (s == 200):
            time.sleep(min(30, 2**i))
            continue
        raise RuntimeError(f"OpenRouter HTTP {s}")
    raise RuntimeError("OpenRouter: retries exhausted")


def responses(path: Path = RESPONSES) -> dict[str, dict]:
    if not path.exists():
        return {}
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            out[r["accn"]] = r
    return out


def spent(path: Path = RESPONSES) -> float:
    return sum(r.get("cost") or 0.0 for r in responses(path).values())


def extract(cands: pl.DataFrame, budget: float, model: str = MODEL, workers: int = 4,
            path: Path = RESPONSES) -> dict:  # fmt: skip
    """Ask for every candidate not yet in ``path``; stop once this run's spend reaches
    ``budget`` dollars (each worker checks before its call, so the overshoot is at most
    ``workers`` calls)."""
    done = responses(path)
    todo = [r for r in cands.iter_rows(named=True) if r["accn"] not in done]
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()
    stats = {"todo": len(todo), "done": 0, "failed": 0, "cost": 0.0, "stopped": False}

    def one(r: dict) -> None:
        with lock:
            if stats["cost"] >= budget:
                stats["stopped"] = True
                return
        try:
            a = ask(message(r["item"], r["pr"]), model)
        except RuntimeError as e:
            log.warning("merger terms %s: %s", r["accn"], e)
            with lock:
                stats["failed"] += 1
            return
        rec = {"accn": r["accn"], "model": model, "prompt": PROMPT_VERSION, **a,
               "parsed": parse_reply(a["content"])}  # fmt: skip
        with lock, path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
            stats["done"] += 1
            stats["cost"] += a["cost"]
            if stats["done"] % 200 == 0:
                log.info("merger terms: %d/%d, $%.3f", stats["done"], len(todo), stats["cost"])

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, todo))
    stats["cost"] = round(stats["cost"], 4)
    return stats


def build(
    cands: pl.DataFrame | None = None, path: Path = RESPONSES, out: Path = CLEAN
) -> pl.DataFrame:
    """The clean table from the cached replies: one row per (filing, security)."""
    if cands is None:
        cands = candidates()
    rs = responses(path)
    rows = [{"accn": a, "model": r["model"], **r["parsed"]} for a, r in rs.items()]
    if not rows:
        return pl.DataFrame()
    x = pl.DataFrame(rows, schema={"accn": pl.String, "model": pl.String, **FIELDS})
    df = (
        cands.select("accn", "cik", "accepted", "known", "security_ids")
        .join(x, on="accn", how="inner")
        .explode("security_ids")
        .rename({"security_ids": "security_id"})
        .sort("accepted", "accn")
    )
    from veyra.ingest.storage import write_parquet_atomic

    write_parquet_atomic(df, out)
    return df
