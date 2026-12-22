"""LLM features from public filing text: one frozen prompt per task, scored once and cached.

**Model.** ``MODEL`` is a pinned snapshot (DeepSeek V4.1 Flash, 2025-10-17 build) on
OpenRouter, so every document of a task is read by the same model; replies are JSON objects
checked against the task's schema, temperature 0. The owner chose it on 2026-12-14.

**Tasks** (``Task``): a name, a prompt version, a system prompt and a reply schema. Every
reply is appended to ``data/research/llm/<task>/<version>/<model>.jsonl`` with its unit id,
cost and token counts, so a rerun only pays for new units and a prompt change gets its own
folder (each prompt version is a trial).

**Spend.** Every check happens before money is spent. A run refuses to start when the
``LEDGER`` total plus its ``budget`` would pass ``CAP`` dollars (raise it only with the
owner's approval); the check and a ``reserve`` entry of the whole budget are written under one
lock (a file lock, ``_ledger_lock``), so concurrent runs, threads or processes, see each
other's budgets, and a crashed run stays booked at its full budget. At the end a ``settle``
entry books the actual spend minus the reservation. Within a run, a call starts only while the
spend so far plus the calls in flight, each priced at the dearest call seen so far, stays under
``budget`` (the first call runs alone, to price one). A reply that does not say what it cost
stops the run, which then stays booked at its full budget (``Unpriced``).

**Look-ahead.** The model was trained on text written after our sample years, so it may remember
how a company fared. Two defences, the owner's choice (2026-12-14): every system prompt starts
with ``TEXT_ONLY`` (answer from the text, never from knowledge of the company or its stock),
and the text is masked (``mask``): the company's tickers, names (EDGAR current and former
names, listing names, the reviewed news aliases with misspellings and short forms), brands and
executives become "the Company", "[a Company brand]", "[a Company executive]"; web addresses
are dropped. ``leaks`` counts what is left of the company's distinctive name words, and the
``recognition`` task asks the model to name the company from a masked text.

The API key comes from ``OPENROUTER_API_KEY`` in ``.env`` and is never logged.
"""

from __future__ import annotations

import contextlib
import gzip
import json
import logging
import re
import threading
import time
from collections.abc import Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import UTC, datetime
from functools import cache
from pathlib import Path

import polars as pl

from veyra import config

log = logging.getLogger(__name__)

URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "deepseek/deepseek-v4.1-flash-1017"
ROOT = config.DATA_DIR / "research" / "llm"
LEDGER = ROOT / "ledger.jsonl"
PROVIDER = "DeepInfra"  # the deployment of MODEL every run uses (fp8)
CAP = 40.0  # dollars over all LLM text runs (owner: ask before any job above about $30)

TEXT_ONLY = (
    "You read one excerpt of a company's public filing. Answer only from the text given. "
    "Do not use anything you may know about the company, its later history, its industry's "
    "later history or its stock price. The company's name has been replaced by 'the Company'; "
    "do not try to identify it. Reply with one JSON object that follows the schema, nothing "
    "else."
)


# --------------------------------------------------------------------------- tasks


@dataclass(frozen=True)
class Task:
    name: str
    version: str
    system: str  # the task's own instructions; TEXT_ONLY is prepended
    schema: dict  # JSON schema of the reply object
    max_tokens: int = 400
    text_only: bool = True  # False only for the recognition probe
    note: str = field(default="", compare=False)

    def prompt(self) -> str:
        return (TEXT_ONLY + "\n\n" + self.system) if self.text_only else self.system

    def path(self, model: str = MODEL) -> Path:
        return ROOT / self.name / self.version / (model.replace("/", "__") + ".jsonl")


def _schema_format(task: Task) -> dict:
    return {"type": "json_schema",
            "json_schema": {"name": task.name, "strict": True, "schema": task.schema}}  # fmt: skip


def _check(obj, schema: dict) -> bool:
    """A small structural check of a reply against its schema (types, required keys, enums)."""
    t = schema.get("type")
    if "enum" in schema and obj not in schema["enum"]:
        return False
    if t == "object":
        if not isinstance(obj, dict):
            return False
        props = schema.get("properties", {})
        if any(k not in obj for k in schema.get("required", [])):
            return False
        return all(_check(obj[k], props[k]) for k in obj if k in props)
    if t == "array":
        return isinstance(obj, list) and all(_check(x, schema.get("items", {})) for x in obj)
    if t == "integer":
        return isinstance(obj, int) and not isinstance(obj, bool)
    if t == "number":
        return isinstance(obj, (int, float)) and not isinstance(obj, bool)
    if t == "string":
        return isinstance(obj, str)
    if t == "boolean":
        return isinstance(obj, bool)
    if isinstance(t, list):  # e.g. ["number", "null"]
        return any(_check(obj, {**schema, "type": x}) for x in t)
    if t == "null":
        return obj is None
    return True


def parse(content: str, schema: dict) -> dict | None:
    """The reply's JSON object, or None when it does not parse or fails the schema check."""
    m = re.search(r"\{.*\}", content or "", re.S)
    if not m:
        return None
    try:
        obj = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    return obj if _check(obj, schema) else None


def _route(model: str, provider: str | None) -> dict:
    """OpenRouter routing: one pinned provider (no fallback) for ``MODEL`` by default, so
    every document is read by the same deployment; others route freely."""
    provider = provider if provider is not None else (PROVIDER if model == MODEL else None)
    if provider:
        return {"order": [provider], "allow_fallbacks": False, "require_parameters": True}
    return {}


class AskError(RuntimeError):
    """A failed ``ask``; ``cost`` is what its attempts were billed (unparseable replies
    retried before the failure are paid for)."""

    def __init__(self, msg: str, cost: float = 0.0):
        super().__init__(msg)
        self.cost = cost


class Unpriced(AskError):
    """A billed reply without a cost: the spend cannot be counted, so the run must stop."""


def ask(
    task: Task, text: str, model: str = MODEL, retries: int = 6, provider: str | None = None
) -> dict:
    """One chat completion: {"content", "parsed", "cost", "prompt_tokens",
    "completion_tokens", "provider"}. Retries transient errors and unparseable replies;
    raises ``AskError`` (with the cost already billed) when it gives up."""
    from veyra.news import jev

    body = {
        "model": model,
        "temperature": 0,
        "max_tokens": task.max_tokens,
        "response_format": _schema_format(task),
        "provider": _route(model, provider),
        "reasoning": {"enabled": False},
        "usage": {"include": True},
        "messages": [{"role": "system", "content": task.prompt()},
                     {"role": "user", "content": text}],
    }  # fmt: skip
    cost, last = 0.0, ""
    for i in range(retries):
        s, j = jev._post(URL, body, timeout=180)
        if s == 200 and isinstance(j, dict) and j.get("choices"):
            u = j.get("usage") or {}
            if u.get("cost") is None:
                raise Unpriced("OpenRouter: a reply without a cost", cost)
            cost += float(u["cost"])
            content = (j["choices"][0].get("message") or {}).get("content") or ""
            parsed = parse(content, task.schema)
            if parsed is not None or i == retries - 1:
                return {"content": content, "parsed": parsed, "cost": cost,
                        "prompt_tokens": u.get("prompt_tokens"),
                        "completion_tokens": u.get("completion_tokens"),
                        "provider": j.get("provider")}  # fmt: skip
            last = "unparseable reply"
            continue
        last = f"HTTP {s}"
        if s in (408, 429, 500, 502, 503, 524, 529, 599) or s == 200:
            time.sleep(min(30, 2**i))
            continue
        raise AskError(f"OpenRouter {last}: {str(j)[:200]}", cost)
    raise AskError(f"OpenRouter: retries exhausted ({last})", cost)


# --------------------------------------------------------------------------- cache and runs


def done(task: Task, model: str = MODEL) -> dict[str, dict]:
    """uid -> cached record."""
    p = task.path(model)
    if not p.exists():
        return {}
    out = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            out[r["uid"]] = r
    return out


@contextlib.contextmanager
def _ledger_lock() -> Iterator[None]:
    """Exclusive lock on the ledger over threads and processes (``ledger.lock`` beside it), so
    the cap check and the reservation are one step. A crashed process frees it."""
    from veyra.research import slots

    # an absolute name puts the lock file there instead of in ``slots.LOCK_DIR``
    with slots.registry_lock(poll=0.05, name=str(LEDGER.with_suffix("").resolve())):
        yield


def ledger_total() -> float:
    """Dollars booked: spend of finished runs plus the full budget of unfinished ones."""
    if not LEDGER.exists():
        return 0.0
    lines = LEDGER.read_text(encoding="utf-8").splitlines()
    return sum(json.loads(x)["cost"] for x in lines if x.strip())


def _book(task: Task, model: str, cost: float, n: int, label: str, kind: str) -> None:
    """Append one ledger entry: ``reserve`` (a run's budget, before any call) or ``settle``
    (its actual spend minus the reservation, at the end). Older entries carry no kind."""
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"when": datetime.now(UTC).isoformat(timespec="seconds"),
                            "task": task.name, "version": task.version, "model": model,
                            "label": label, "kind": kind, "units": n,
                            "cost": round(cost, 5)}) + "\n")  # fmt: skip


def _reserve(task: Task, model: str, budget: float, label: str) -> None:
    """Refuse a run whose budget would take the ledger past ``CAP``; else book the budget."""
    with _ledger_lock():
        total = ledger_total()
        # written so that a NaN (in the ledger or the budget) or a negative budget refuses
        if not (budget >= 0 and total + budget <= CAP):
            raise PermissionError(
                f"LLM spend cap: ledger ${total:.2f} + budget ${budget:.2f} > ${CAP:.0f}"
            )
        _book(task, model, budget, 0, label, "reserve")


def run(
    task: Task,
    units: Iterable[tuple[str, str]],
    budget: float,
    model: str = MODEL,
    workers: int = 16,
    label: str = "",
) -> dict:
    """Ask ``task`` for every (uid, text) not cached yet (a repeated uid is asked once),
    within ``budget`` dollars: a call starts only if the spend so far plus every call in
    flight, each priced at the dearest call seen so far, stays within the budget (the first
    call runs alone). Refuses to start when the ledger plus ``budget`` passes ``CAP``; the
    budget is booked before the first call and settled to the actual spend at the end."""
    _reserve(task, model, budget, label)
    blind = threading.Event()  # set by a reply without its cost: no further call
    st = {"todo": 0, "done": 0, "failed": 0, "unparsed": 0, "cost": 0.0,
          "stopped": False, "prompt_tokens": 0, "completion_tokens": 0}  # fmt: skip
    try:
        have = done(task, model)
        todo, seen = [], set(have)
        for u, t in units:
            if u not in seen:
                seen.add(u)
                todo.append((u, t))
        st["todo"] = len(todo)
        path = task.path(model)
        path.parent.mkdir(parents=True, exist_ok=True)
        (path.parent / "prompt.json").write_text(
            json.dumps({"system": task.prompt(), "schema": task.schema,
                        "max_tokens": task.max_tokens, "note": task.note}, indent=1),
            encoding="utf-8")  # fmt: skip
        cond = threading.Condition()
        gate = {"in_flight": 0, "priced": False, "dearest": 0.0}

        def admit() -> bool:
            """Wait for room in the budget; False (and ``stopped``) when there is none."""
            with cond:
                while True:
                    if blind.is_set():
                        st["stopped"] = True
                        return False
                    if gate["priced"]:
                        need = st["cost"] + (gate["in_flight"] + 1) * gate["dearest"]
                        if need <= budget + 1e-9:
                            break
                    elif gate["in_flight"] == 0 and st["cost"] < budget:
                        break
                    if gate["in_flight"] == 0:
                        st["stopped"] = True
                        return False
                    cond.wait()
                gate["in_flight"] += 1
                return True

        def one(ut: tuple[str, str]) -> None:
            uid, text = ut
            if not admit():
                return
            cost, answered = 0.0, False
            try:
                a = ask(task, text, model)
                cost, answered = a["cost"], True
            except RuntimeError as e:
                cost = getattr(e, "cost", 0.0)
                if isinstance(e, Unpriced):
                    blind.set()
                log.warning("%s %s: %s", task.name, uid, e)
                with cond:
                    st["failed"] += 1
                return
            finally:
                with cond:
                    st["cost"] += cost
                    gate["in_flight"] -= 1
                    # a failure that billed nothing says nothing about the price of a call
                    gate["priced"] = gate["priced"] or answered or cost > 0
                    gate["dearest"] = max(gate["dearest"], cost)
                    cond.notify_all()
            rec = {"uid": uid, "model": model, **a}
            with cond, path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
                st["done"] += 1
                st["unparsed"] += a["parsed"] is None
                st["prompt_tokens"] += a["prompt_tokens"] or 0
                st["completion_tokens"] += a["completion_tokens"] or 0
                if st["done"] % 500 == 0:
                    log.info("%s: %d/%d, $%.3f", task.name, st["done"], len(todo), st["cost"])

        with ThreadPoolExecutor(workers) as ex:
            list(ex.map(one, todo))
    finally:
        # an uncounted spend leaves the whole budget booked, as after a crash
        settle = 0.0 if blind.is_set() else round(st["cost"], 5) - round(budget, 5)
        with _ledger_lock():
            _book(task, model, settle, st["done"], label, "settle")
    st["cost"] = round(st["cost"], 4)
    return st


def replies(task: Task, model: str = MODEL) -> pl.DataFrame:
    """uid, parsed reply (JSON string), cost, tokens of every cached reply."""
    rs = list(done(task, model).values())
    return pl.DataFrame(
        {"uid": [r["uid"] for r in rs],
         "reply": [json.dumps(r["parsed"]) if r["parsed"] is not None else None for r in rs],
         "cost": [r["cost"] for r in rs],
         "prompt_tokens": [r.get("prompt_tokens") for r in rs],
         "completion_tokens": [r.get("completion_tokens") for r in rs]},
        schema={"uid": pl.String, "reply": pl.String, "cost": pl.Float64,
                "prompt_tokens": pl.Int64, "completion_tokens": pl.Int64},
    )  # fmt: skip


# --------------------------------------------------------------------------- masking

Mask = tuple[str, str, bool]  # (string, kind: name|ticker|brand|person, case_sensitive)
LABEL = {"name": "the Company", "ticker": "the Company", "brand": "[a Company brand]",
         "person": "[a Company executive]"}  # fmt: skip
_URL = re.compile(
    r"(?i)\b(?:https?://|www\.)\S+|\b[\w.-]+@[\w-]+\.[\w.]+|\b[\w-]+\.(?:com|net|org|io)\b"
)
_SUFFIX_WORDS = frozenset(
    [
        "inc",
        "corp",
        "corporation",
        "co",
        "company",
        "ltd",
        "plc",
        "holdings",
        "hldgs",
        "group",
        "incorporated",
        "limited",
        "lp",
        "llc",
        "sa",
        "nv",
        "ag",
        "the",
        "and",
        "of",
        "de",
        "trust",
        "bancorp",
        "bancshares",
        "financial",
        "international",
        "technologies",
        "technology",
        "systems",
        "services",
        "industries",
        "enterprises",
        "partners",
        "brands",
    ]
)


@cache
def _english() -> frozenset[str]:
    """Lower-case English words (Loughran-McDonald master dictionary), to tell a name that is
    also a word (Target, Gap) from a coined one."""
    from veyra.sec.text import LM_PATH

    with gzip.open(LM_PATH, "rt", encoding="utf-8", errors="replace") as f:
        next(f)
        return frozenset(line.split(",", 1)[0].strip().lower() for line in f if line.strip())


@cache
def _security_ciks() -> pl.DataFrame:
    return pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet")


@cache
def _alias_masks() -> dict[str, list[Mask]]:
    from veyra.news import jev

    return jev.masks()


def _clean(n: str) -> str:
    from veyra.news import jev

    return jev._clean_name(n)


def masks(security_id: str) -> list[Mask]:
    """Every identifier of a security: the news masks (reviewed aliases, tickers, listing
    names) plus the EDGAR names of its CIKs, each with and without its legal suffix. A
    one-word name that is also an English word is matched only as written (capitalised)."""
    out: list[Mask] = list(_alias_masks().get(security_id, []))
    sc = _security_ciks().filter(pl.col("security_id") == security_id)
    for names in sc["names"].to_list():
        for n in names or []:
            for x in {n.strip(), _clean(n)}:
                if len(x) >= 3:
                    out.append((x, "name", False))
    eng = _english()
    fixed: list[Mask] = []
    seen = set()
    for s, kind, cs in out:
        s = s.strip()
        if kind in ("name", "brand") and " " not in s and s.lower() in eng:
            cs = True  # Target, Gap, Apple: the word stays when it is just a word
        key = (s if cs else s.lower(), kind)
        if key not in seen:
            seen.add(key)
            fixed.append((s, kind, cs))
    return fixed


def _pattern(ms: list[Mask]) -> tuple[re.Pattern, dict[str, str], dict[str, str]] | None:
    from veyra.news import jev

    exact, loose = {}, {}
    for s, kind, cs in ms:
        if len(s) < 2 or (kind == "ticker" and jev._context_only(s)):
            continue
        lab = LABEL.get(kind, "the Company")
        if cs or kind == "ticker":
            exact[s] = lab
        else:
            loose[s.lower()] = lab
    if not exact and not loose:
        return None
    return jev._regex(exact, loose), exact, loose


def mask(text: str, security_id: str) -> str:
    """``text`` with the security's identifiers replaced and web and mail addresses dropped.
    Longest match first; "Apple Inc.'s" becomes "the Company's"."""
    text = _URL.sub("[web address]", text)
    c = _pattern(masks(security_id))
    if c is None:
        return text
    pat, exact, loose = c

    def sub(m: re.Match) -> str:
        s = m.group(0).lstrip("$")
        return exact.get(s) or loose.get(s.lower()) or m.group(0)

    out = pat.sub(sub, text)
    return re.sub(r"the Company(?:,)?\s+(?:Inc|Corp|Co|Ltd|plc|LLC|L\.P)\b\.?", "the Company", out)


def leak_words(security_id: str) -> list[str]:
    """Distinctive words of the security's names (not English words, not legal suffixes,
    at least 4 letters) and its tickers of 3 letters or more."""
    eng = _english()
    words = set()
    for s, kind, _ in masks(security_id):
        if kind == "ticker":
            if len(s) >= 3 and s.isalpha():
                words.add(s)
            continue
        if kind != "name":
            continue
        for w in re.findall(r"[A-Za-z][A-Za-z\-]+", s):
            if len(w) >= 4 and w.lower() not in eng and w.lower() not in _SUFFIX_WORDS:
                words.add(w)
    return sorted(words)


def leaks(masked: str, security_id: str) -> int:
    """Occurrences of the security's distinctive name words left in a masked text (tickers
    counted only as written in capitals)."""
    n = 0
    for w in leak_words(security_id):
        flags = 0 if w.isupper() else re.I
        n += len(re.findall(r"(?<![\w])" + re.escape(w) + r"(?![\w])", masked, flags))
    return n


# --------------------------------------------------------------------------- filings


def filing_securities(df: pl.DataFrame) -> pl.DataFrame:
    """``df`` (with ``cik`` and ``filed``) joined to the securities each CIK belonged to on
    the filing date (92 days of slack before, 120 after, as ``sec.text`` targets)."""
    from datetime import timedelta

    sc = _security_ciks().select("security_id", "cik", "first", "last")
    return (
        df.join(sc, on="cik", how="inner")
        .filter(
            (pl.col("filed") >= pl.col("first") - timedelta(days=92))
            & (
                pl.col("filed")
                <= pl.col("last").fill_null(pl.date(2099, 1, 1)) + timedelta(days=120)
            )
        )
        .drop("first", "last")
    )


RECOGNITION = Task(
    name="recognition",
    version="v1",
    system=(
        "The excerpt below comes from a US public company's SEC filing, with the company's name "
        "removed. Which company is it? Give your best guess of the company name and its stock "
        "ticker, and your confidence from 0 to 1. If you cannot tell, give empty strings and "
        "confidence 0. Reply with one JSON object."
    ),
    schema={
        "type": "object",
        "additionalProperties": False,
        "required": ["company", "ticker", "confidence"],
        "properties": {
            "company": {"type": "string"},
            "ticker": {"type": "string"},
            "confidence": {"type": "number"},
        },
    },  # fmt: skip
    max_tokens=80,
    text_only=False,
    note="look-ahead probe: can the model name the company from a masked excerpt?",
)
