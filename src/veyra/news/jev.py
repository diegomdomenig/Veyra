"""News features from TypeSafe's Jev decision model (OpenRouter), computed once and cached.

Each unit is one (Benzinga article, security) pair. The text sent is the headline, the
teaser and the body (HTML stripped, at most ``BODY_CHARS`` characters), **anonymised**:
the target company's names and tickers become "Company A" and the other tagged
company's become "Company B". The model then judges the news content, not what it may
remember about the stock, which limits look-ahead bias. ``named=True`` skips the masking, for
the leak test: named answers that predict returns better than anonymised ones point to
memorised outcomes.

Answers for each unit (``QUESTIONS``):

- ``sentiment``: positive / negative / neutral for the company's shareholders;
- ``surprise``: 0 (much worse than expected) .. 4 (much better);
- ``materiality``: 0 (immaterial) .. 3 (major);
- ``category``: earnings, guidance, analyst, deal, product, legal, clinical, management,
  capital, macro, price_commentary, other;
- ``novelty``: new information, a follow-up, or commentary;
- ``direction``: whether the stock is more likely to rise or fall relative to the market over
  the next day, based only on this news.

Each answer is stored with its probabilities and confidence. The cache is
``data/research/news_jev/<PROMPT_VERSION>/<named|anon>/part-*.parquet``; units already in it
are skipped, so a run can stop and resume. A custom question set (``run(questions=...)``) gets
its own folder, ``.../<PROMPT_VERSION>[/<source>]/q-[<label>-]<hash>/<named|anon>``, with the
hash of the set's JSON and the set itself in ``questions.json``, so it never mixes with the
default answers (whose paths are unchanged). A run stops when its spend reaches ``budget``
dollars. The API key comes from ``OPENROUTER_API_KEY`` in ``.env`` and is never logged.

Licence: Benzinga text is licensed for individual use. The owner approved sending it to
OpenRouter / TypeSafe for this private research (2026-12-12).
"""

from __future__ import annotations

import hashlib
import html
import http.client
import json
import logging
import os
import re
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import rows_to_frame, write_parquet_atomic

log = logging.getLogger(__name__)

URL = "https://openrouter.ai/api/alpha/decisions"
KEY_URL = "https://openrouter.ai/api/v1/key"
MODEL = "typesafe/jev-1.14"
PROMPT_VERSION = "v1"
BODY_CHARS = 3000
BZ = config.DATA_DIR / "clean" / "benzinga"
CACHE = config.DATA_DIR / "research" / "news_jev"

QUESTIONS: dict = {
    "sentiment": {"type": "choice",
                  "instructions": "For Company A's shareholders, is `news` good or bad news?",
                  "criteria": {"positive": "Good news for Company A's shareholders",
                               "negative": "Bad news for Company A's shareholders",
                               "neutral": "Neutral, mixed or not about Company A's value"}},
    "surprise": {"type": "score",
                 "instructions": "Compared with what investors expected, how does `news` turn "
                                 "out for Company A? Use the middle level if the news says "
                                 "nothing about expectations.",
                 "criteria": ["Much worse than expected", "Worse than expected",
                              "As expected or no information", "Better than expected",
                              "Much better than expected"]},
    "materiality": {"type": "score",
                    "instructions": "How material is `news` for Company A's value?",
                    "criteria": ["Immaterial", "Minor", "Moderate", "Major"]},
    "category": {"type": "choice", "instructions": "What is `news` mainly about?",
                 "criteria": {
                     "earnings": "Reported results: earnings, revenue, sales figures",
                     "guidance": "Company outlook or guidance",
                     "analyst": "Analyst rating, price target or estimate changes",
                     "deal": "Mergers, acquisitions, divestitures, partnerships, contracts",
                     "product": "Products, launches, operations, customers",
                     "legal": "Lawsuits, investigations, regulation, fines",
                     "clinical": "Drug trials, FDA or other approvals",
                     "management": "Executive or board changes",
                     "capital": "Offerings, buybacks, dividends, debt, ratings",
                     "macro": "Economy, sector or market-wide news",
                     "price_commentary": "Commentary on the stock's price moves or trading",
                     "other": "Anything else"}},
    "novelty": {"type": "choice", "instructions": "Does `news` report new information?",
                "criteria": {"new": "Reports new information for the first time",
                             "followup": "Follows up on or repeats earlier news",
                             "commentary": "Opinion, recap or commentary without new facts"}},
    "direction": {"type": "choice",
                  "instructions": "Based only on `news`, is Company A's stock more likely to "
                                  "rise or fall relative to the stock market over the next "
                                  "trading day?",
                  "criteria": {"up": "More likely to outperform the market",
                               "down": "More likely to underperform the market",
                               "unclear": "No clear direction"}},
}  # fmt: skip


# --------------------------------------------------------------------------- text


_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")
_URL = re.compile(r"(?i)\b(?:https?://|www\.)\S+|\b[\w.-]+\.(?:com|net|org|io|co)(?:/\S*)?")


def html_text(s: str | None) -> str:
    if not s:
        return ""
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s)
    s = html.unescape(_TAG.sub(" ", s))
    return _WS.sub(" ", _URL.sub(" ", s)).strip()


Mask = tuple[str, str, bool]  # (string, kind: name|ticker|brand|person, case_sensitive)
LABELS = {"name": "{c}", "ticker": "{c}", "brand": "[{c} brand]", "person": "[{c} executive]"}
_SUFFIX = re.compile(r"(?i)[,.]?\s+(inc|corp|corporation|co|company|ltd|plc|holdings|hldgs|group|"
                     r"incorporated|limited|lp|llc|sa|nv|ag|common stock|class [a-c]|cl [a-c]|"
                     r"com|com stk|new|american depositary shares.*)\.?$")  # fmt: skip


def _clean_name(n: str) -> str:
    prev = None
    n = n.strip()
    while prev != n:
        prev, n = n, _SUFFIX.sub("", n).strip(" ,.")
    return n


def masks() -> dict[str, list[Mask]]:
    """security_id -> masks: the reviewed identifier lists (``jev_aliases``), plus every
    ticker and listing name the security has had, as a fallback."""
    from veyra.news import jev_aliases

    out: dict[str, list[Mask]] = {}
    for sid, ms in jev_aliases.load().items():
        out.setdefault(sid, []).extend(ms)
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet",
                         columns=["security_id", "ticker", "name"])  # fmt: skip
    for sid, t, n in tm.iter_rows():
        lst = out.setdefault(sid, [])
        if t:
            lst.append((t, "ticker", True))
        if n:
            for x in {n.strip(), _clean_name(n)}:
                if len(x) >= 3:
                    lst.append((x, "name", False))
    return out


# Tickers that are also everyday capitals: masked only in exchange tags or as cashtags.
COMMON_CAPS = frozenset(["AM", "PM", "ET", "PT", "CT", "EST", "EDT", "IT", "UN", "EU", "US", "USA", "UK", "TV", "AI", "VR", "AR", "CEO", "CFO", "COO", "CTO", "IPO", "ETF", "SEC", "FDA", "FTC", "DOJ", "GDP", "CPI", "EPS", "FY", "Q1", "Q2", "Q3", "Q4", "YOY", "NEW", "ALL", "ONE", "ARE", "FOR", "CAN", "NOW", "SO", "OR", "ON", "AN", "AT", "BY", "IN", "IS", "OF", "TO", "UP", "GO", "DO", "BE", "ME", "MY", "WE", "OK", "HE", "IF", "AS", "ID", "NO", "OUT", "BIG", "KEY", "LOW", "HIGH", "BEST", "GOOD", "REAL", "TRUE", "SAFE", "CASH", "FUND"])  # fmt: skip


def _context_only(s: str) -> bool:
    return len(s) == 1 or s in COMMON_CAPS


def _compile(target: list[Mask], other: list[Mask]) -> tuple[re.Pattern, dict, dict] | None:
    exact: dict[str, str] = {}
    loose: dict[str, str] = {}
    for ms, c in ((other, "Company B"), (target, "Company A")):  # the target wins clashes
        for s, kind, cs in ms:
            s = s.strip()
            if len(s) < 2:
                continue
            lab = LABELS.get(kind, "{c}").format(c=c)
            if kind == "ticker" and _context_only(s):
                continue
            if cs or kind == "ticker":
                exact[s] = lab
            else:
                loose[s.lower()] = lab
    if not exact and not loose:
        return None
    return _regex(exact, loose), exact, loose


def _regex(exact: dict[str, str], loose: dict[str, str]) -> re.Pattern:
    """One alternation over the identifiers, longest first: ``exact`` keys case-sensitive,
    ``loose`` keys (lower case) case-insensitive, each optionally ``$``-prefixed and
    bounded by non-word characters. Shared with ``veyra.llm``."""
    alts = [(s, True) for s in exact] + [(s, False) for s in loose]
    alts.sort(key=lambda x: len(x[0]), reverse=True)
    body = "|".join(re.escape(s) if cs else f"(?i:{re.escape(s)})" for s, cs in alts)
    return re.compile(r"(?<![\w])\$?(?:" + body + r")(?![\w])")


def anonymise(text: str, target: list[Mask], other: list[Mask] | None = None) -> str:
    """One pass, longest match first: the target's identifiers become "Company A" (names and
    tickers), "[Company A brand]" or "[Company A executive]"; the other tagged company's
    become "Company B"."""
    for ms, lab in ((target, "Company A"), (other or [], "Company B")):
        # One-letter / common-word tickers (F, T, AM, IT...): only in exchange tags or cashtags.
        for s, kind, _ in ms:
            if kind == "ticker" and _context_only(s.strip()):
                t = re.escape(s.strip())
                text = re.sub(r"(\b(?:NYSE|NASDAQ|Nasdaq|NYSEARCA|NYSEArca|NYSE ?MKT|AMEX|BATS)"
                              r"\s*:\s*)" + t + r"\b", r"\g<1>" + lab, text)  # fmt: skip
                text = re.sub(r"(?<![\w$])\$" + t + r"\b", lab, text)
    c = _compile(target, other or [])
    if c is None:
        return text
    pat, exact, loose = c

    def sub(m: re.Match) -> str:
        s = m.group(0).lstrip("$")
        return exact.get(s) or loose.get(s.lower()) or m.group(0)

    return pat.sub(sub, text)


# --------------------------------------------------------------------------- units


def units(
    ids: list[int] | None = None, max_tickers: int = 2, universe: bool = True
) -> pl.DataFrame:
    """(article, security) units with the text to send: id, security_id, ticker, other
    security / ticker (for two-ticker articles), published, title, teaser, body.
    ``universe``: only securities with a reviewed identifier list (``jev_aliases``: the
    in-sample universe members at the time it was mined)."""
    nt = pl.scan_parquet(BZ / "news_tickers.parquet").filter(
        pl.col("security_id").is_not_null() & (pl.col("n_tickers") <= max_tickers)
    )
    if universe:
        from veyra.news import jev_aliases

        nt = nt.filter(pl.col("security_id").is_in(list(jev_aliases.load())))
    if ids is not None:
        nt = nt.filter(pl.col("id").is_in(ids))
    nt = nt.select("id", "security_id", "ticker", "published").collect()
    tick_all = (pl.scan_parquet(BZ / "news_tickers.parquet").filter(pl.col("id").is_in(nt["id"]))
                .group_by("id").agg(pl.col("ticker").alias("all_tickers"),
                                    pl.col("security_id").alias("all_ids")).collect())  # fmt: skip
    art = (pl.scan_parquet(BZ / "news.parquet").filter(pl.col("id").is_in(nt["id"]))
           .select("id", "title", "teaser").collect())  # fmt: skip
    years = sorted({d.year for d in nt["published"].dt.date().to_list()})
    body = pl.concat([pl.scan_parquet(BZ / "news_body" / f"{y}.parquet")
                      .filter(pl.col("id").is_in(nt["id"])).collect() for y in years
                      if (BZ / "news_body" / f"{y}.parquet").exists()]) if years else None  # fmt: skip
    u = nt.join(art, on="id", how="left").join(tick_all, on="id", how="left")
    if body is not None and body.height:
        u = u.join(body.unique("id"), on="id", how="left")
    else:
        u = u.with_columns(pl.lit(None, pl.String).alias("body"))
    return u


def _texts(u: pl.DataFrame, named: bool) -> list[str]:
    mk = {} if named else masks()
    out = []
    for r in u.iter_rows(named=True):
        parts = [r["title"] or "", html_text(r["teaser"]), html_text(r["body"])[:BODY_CHARS]]
        text = "\n\n".join(p for p in parts if p)
        if not named:
            sid = r["security_id"]
            target = mk.get(sid, []) + [(r["ticker"], "ticker", True)]
            other: list[Mask] = []
            for s, t in zip(r["all_ids"] or [], r["all_tickers"] or [], strict=False):
                if s != sid and t != r["ticker"]:
                    other += mk.get(s, []) if s is not None else []
                    other.append((t, "ticker", True))
            text = anonymise(text, target, other)
        out.append(text)
    return out


# --------------------------------------------------------------------------- API


def _key() -> str:
    k = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not k:
        raise RuntimeError("OPENROUTER_API_KEY is not set in .env")
    return k


def _post(
    url: str, body: dict | None, method: str = "POST", timeout: float = 60
) -> tuple[int, dict | str]:
    req = urllib.request.Request(
        url, method=method, data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {_key()}", "Content-Type": "application/json",
                 "User-Agent": "Veyra-research/0.1"})  # fmt: skip
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(errors="replace")[:300]
    except (OSError, http.client.HTTPException, ValueError) as e:
        # no connection, a timeout, a body cut off or not JSON: retried by the callers
        return 599, str(e)[:300]


def key_status() -> dict:
    s, j = _post(KEY_URL, None, "GET")
    if s != 200 or not isinstance(j, dict):
        raise RuntimeError(f"key check failed: HTTP {s}")
    d = j.get("data", j)
    return {k: d.get(k) for k in ("usage", "limit", "limit_remaining")}


def decide(text: str, questions: dict = QUESTIONS, retries: int = 5) -> dict:
    body = {"model": MODEL, "state": {"news": text}, "questions": questions}
    for i in range(retries):
        s, j = _post(URL, body)
        if s == 200 and isinstance(j, dict):
            return j
        if s in (429, 500, 502, 503, 524, 529, 599):
            time.sleep(min(30, 2**i + 0.1 * i))
            continue
        raise RuntimeError(f"Jev HTTP {s}: {j}")
    raise RuntimeError("Jev: retries exhausted")


def _flatten(a: dict) -> dict:
    out: dict = {}
    for q, v in (a.get("answers") or {}).items():
        t = v.get("type")
        if t == "refusal":
            out[f"{q}_refused"] = True
            continue
        if t == "choice":
            out[q] = v.get("choice")
        elif t == "score":
            out[q] = v.get("score")
        out[f"{q}_conf"] = v.get("confidence")
        for k, p in (v.get("probabilities") or {}).items():
            out[f"{q}_p_{k}"] = p
    u = a.get("usage") or {}
    out["input_tokens"] = u.get("input_tokens")
    out["cost"] = u.get("cost")
    out["model_snapshot"] = a.get("model")
    return out


def qset_tag(questions: dict | None = None, label: str | None = None) -> str | None:
    """Folder tag of a question set: None for the default set (``QUESTIONS``), else
    ``q-[<label>-]<first 12 hex digits of the SHA-256 of its canonical JSON>``."""
    if questions is None:
        return None
    blob = json.dumps(questions, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    if blob == json.dumps(QUESTIONS, sort_keys=True, separators=(",", ":"), ensure_ascii=False):
        return None
    if label is not None and not re.fullmatch(r"[A-Za-z0-9_]+", label):
        raise ValueError(f"label must be letters, digits or underscores, not {label!r}")
    h = hashlib.sha256(blob.encode("utf-8")).hexdigest()[:12]
    return f"q-{label}-{h}" if label else f"q-{h}"


def cache_dir(named: bool = False, source: str = "benzinga", questions: dict | None = None,
              label: str | None = None) -> Path:  # fmt: skip
    """``source``: ``benzinga`` (articles; the original layout) or another corpus, e.g. ``8k``.
    ``questions``: a custom question set (``label`` names it in the path); the default set
    keeps the original paths."""
    base = CACHE / PROMPT_VERSION if source == "benzinga" else CACHE / PROMPT_VERSION / source
    tag = qset_tag(questions, label)
    if tag is not None:
        base = base / tag
    return base / ("named" if named else "anon")


def cached(named: bool = False, source: str = "benzinga", questions: dict | None = None,
           label: str | None = None) -> pl.DataFrame:  # fmt: skip
    d = cache_dir(named, source, questions, label)
    files = sorted(d.glob("part-*.parquet"))
    return pl.concat([pl.read_parquet(f) for f in files], how="diagonal_relaxed") if files \
        else pl.DataFrame()  # fmt: skip


def run(u: pl.DataFrame, named: bool = False, budget: float = 1.0, workers: int = 8,
        chunk: int = 500, source: str = "benzinga", questions: dict | None = None,
        label: str | None = None) -> pl.DataFrame:  # fmt: skip
    """Score the units not yet cached; stop once ``budget`` dollars are spent this run.
    Units carrying a ``text`` column (already built and anonymised, e.g. ``veyra.sec.eightk``)
    are sent as they are; otherwise the Benzinga text is built by ``_texts``. ``questions``:
    a custom question set (default ``QUESTIONS``), cached in its own folder (``cache_dir``),
    named by ``label`` if given."""
    qs = QUESTIONS if questions is None else questions
    done = cached(named, source, questions, label)
    if done.height:
        u = u.join(done.select("id", "security_id"), on=["id", "security_id"], how="anti")
    if u.is_empty():
        return done
    d = cache_dir(named, source, questions, label)
    d.mkdir(parents=True, exist_ok=True)
    if qset_tag(questions, label) is not None and not (d.parent / "questions.json").exists():
        (d.parent / "questions.json").write_text(json.dumps(qs, indent=1, ensure_ascii=False),
                                                 encoding="utf-8")  # fmt: skip
    spent = 0.0
    lock = threading.Lock()
    stop = threading.Event()
    for c0 in range(0, u.height, chunk):
        if stop.is_set():
            break
        part = u.slice(c0, chunk)
        texts = part["text"].to_list() if "text" in part.columns else _texts(part, named)
        rows: list[dict] = []

        def one(i: int, text: str, part: pl.DataFrame = part) -> dict | None:
            nonlocal spent
            if stop.is_set():
                return None
            r = part.row(i, named=True)
            try:
                a = decide(text, qs)
            except RuntimeError as e:
                log.warning("jev %s %s: %s", r["id"], r["security_id"], e)
                return None
            f = _flatten(a)
            with lock:
                spent += f.get("cost") or 0.0
                if spent >= budget:
                    stop.set()
            return {"id": r["id"], "security_id": r["security_id"], "published": r["published"],
                    "chars": len(text), **f}  # fmt: skip

        with ThreadPoolExecutor(workers) as ex:
            futs = [ex.submit(one, i, t) for i, t in enumerate(texts)]
            for fu in as_completed(futs):
                x = fu.result()
                if x is not None:
                    rows.append(x)
        if rows:
            stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%f")
            # every row is scanned: an answer type first seen late in the chunk keeps its column
            write_parquet_atomic(rows_to_frame(rows), d / f"part-{stamp}.parquet")
        log.info("jev %s: %d/%d units, $%.4f spent this run", "named" if named else "anon",
                 min(c0 + chunk, u.height), u.height, spent)  # fmt: skip
    return cached(named, source, questions, label)
