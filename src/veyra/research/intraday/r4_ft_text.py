"""Round-4 tables read from filing texts and headlines with fixed patterns (families F214, F222, F226, F227).
No language model, no text kept: flags, numbers and counts only. Written to ``r4/ft_*.parquet``, events
(``ft_ev_*``) with kinds that start with ``~`` (see ``r4_features``). Ends in 2021.

- :func:`eightk` -> ``ft_8k``: one row per 8-K on disk (main document and press releases): the phrases of
  :data:`PHRASES` found outside conditional or negated sentences, outlook statements, registration housekeeping.
- :func:`phrases` -> events ``~phrase``: ``tag`` the phrase, ``flag`` the company's first use in 24 months (known
  from 2013: the texts start in 2012), ``side`` the phrase's sign, fixed before any result;
  ``~outlook`` (8-Ks without results): ``tag`` ``raise``/``keep``/``cut``; ``~recast``: housekeeping before a share sale.
- :func:`releases` -> ``ft_release``: one row per results press release: outlook ranges, the quarter's EPS, sales,
  receivables and inventories, statements present, row labels, and the tone of sentences new and dropped
  against the same quarter's release of the year before.
- :func:`bursts` -> events ``~word`` (names exposed to a word that bursts in headlines) and ``~wordtag`` (the
  names tagged): exposure is the word's share of the company's last 10-K.
- :func:`dollars` -> events ``~usd``: headlines with a dollar amount: ``x`` over the last year's sales.
"""

from __future__ import annotations

import gzip
import html
import json
import logging
import re
from collections import Counter, defaultdict, deque
from datetime import date, timedelta
from multiprocessing import Pool

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_events, r4_features
from veyra.research.intraday import r3_events_more as RM

log = logging.getLogger(__name__)
ROOT, HI = r4_features.ROOT, r4_features.HI
RAW = config.RAW_DIR / "sec"
SECTIONS = config.DATA_DIR / "clean" / "sec" / "text" / "sections"
YEARS = range(2012, 2022)
WORKERS = 5

# --------------------------------------------------------------------------- 8-Ks

GO = r"(guidance|outlook|forecasts?|(financial|earnings|sales|revenue) expectations|expectations for (the|its|fiscal|full))"
# phrase -> (sign, pattern). Signs from the meaning of the words, before any result.
PHRASES = {
    "alternatives": (1, r"strategic alternatives"),
    "unsolicited": (1, r"unsolicited\W+(\w+\W+){0,4}(proposal|offer|bid|indication)"),
    "raised": (1, rf"\b(rais(e[sd]?|ing)|increas(e[sd]?|ing))\W+(\w+\W+){{0,8}}{GO}"),
    "special": (1, r"special (cash )?(dividend|distribution)"),
    "doubt": (-1, r"substantial doubt"),
    "weakness": (-1, r"material weakness(es)?"),
    "subpoena": (-1, r"\b(subpoenas?|civil investigative demands?|wells notice)\b"),
    "waiver": (-1, r"\bwaive[drs]?\b[^.]{0,160}(covenant|event of default|defaults?\b|lenders?\b)"),
    "divcut": (-1, r"\b(suspend(s|ed|ing)?|reduc(e[sd]?|ing)|eliminat(e[sd]?|ing)|discontinu(e[sd]?|ing))\W+(\w+\W+){0,6}"
                   r"(dividends?|distributions?)\b"),
    "lowered": (-1, rf"\b(lower(s|ed|ing)|reduc(e[sd]|ing)|withdr[ae]w(s|n|ing)?|suspend(s|ed|ing))\W+(\w+\W+){{0,8}}{GO}"),
    "customer": (-1, r"(terminat|not (to )?renew|non-?renewal|loss of)[^.]{0,120}(largest|major|significant) customer"),
    "breach": (-1, r"(unauthorized access|ransomware|data breach|cyber ?(security)? ?(attack|incident))"),
}  # fmt: skip
KEEP = re.compile(rf"\b(re-?affirm|re-?iterat|re-?confirm|maintain)\w*\W+(\w+\W+){{0,8}}{GO}")
CONDITION = re.compile(r"\b(may|could|might|would|if|unless|risks?|uncertaint\w+|forward-looking|whether|any)\b")
NEGATED = re.compile(r"\b(no|not|without|remediat\w+|nor|never|resolved)\b[^.]{0,60}$")
SHELF = re.compile(r"registration statement")
PAPER = re.compile(r"(consent of (independent|\w+\W+\w+\W+(llp|p\.c))|opinion of|recast|retrospective\w*|pro forma (condensed|combined|financial))")
DEAL = re.compile(r"(underwriting agreement|purchase agreement|sales agreement|prospectus supplement)")
TAGS, SPACE = re.compile(r"<[^>]*>"), re.compile(r"\s+")
STYLE = re.compile(r"<(style|script)[^>]*>.*?</\1>", re.S | re.I)


def plain(body: str) -> str:
    return SPACE.sub(" ", html.unescape(TAGS.sub(" ", STYLE.sub(" ", body)))).lower()


def said(t: str, pat: re.Pattern) -> bool:
    """The pattern occurs in a sentence that is neither conditional nor a denial."""
    for n, m in enumerate(pat.finditer(t)):
        a = max(t.rfind(". ", 0, m.start()) + 1, m.start() - 400)
        b = t.find(". ", m.end())
        b = min(b if b > 0 else len(t), m.end() + 300)
        if not CONDITION.search(t[a:b]) and not NEGATED.search(t[max(a, m.start() - 80) : m.start()]):
            return True
        if n > 20:
            break
    return False


COMPILED = {k: re.compile(p) for k, (_, p) in PHRASES.items()}


def _read(path: str) -> dict | None:
    try:
        with gzip.open(path) as f:
            j = json.loads(f.read())
    except (OSError, ValueError, EOFError):
        return None
    t = " . ".join(plain(d["body"][:600_000]) for d in j["docs"] if not d["type"].startswith("8-K/A"))[:400_000]
    out = {"accn": j["accn"], "chars": len(t), "keep": said(t, KEEP)}
    out |= {k: said(t, p) for k, p in COMPILED.items()}
    out["recast"] = bool(SHELF.search(t) and PAPER.search(t) and not DEAL.search(t))
    return out


def eightk() -> None:
    parts = []
    with Pool(WORKERS) as pool:
        for y in YEARS:
            fs = [str(f) for d in ("eightk", "eightk_overnight/8k") for f in sorted((RAW / d / str(y)).glob("*.json.gz"))]
            x = [r for r in pool.imap_unordered(_read, fs, chunksize=50) if r]
            parts.append(pl.DataFrame(x).unique("accn").sort("accn"))
            log.info("8-K text %d: %d of %d", y, parts[-1].height, len(fs))
    write_parquet_atomic(pl.concat(parts), ROOT / "ft_8k.parquet")


def phrases() -> None:
    f = pl.scan_parquet(RM.SEC / "filings.parquet").filter(pl.col("form") == "8-K", pl.col("accepted").is_not_null())
    f = f.select("cik", "accn", "accepted", "items").collect()
    x = f.join(pl.read_parquet(ROOT / "ft_8k.parquet"), on="accn").unique(["cik", "accn"]).sort("cik", "accepted")
    results = pl.col("items").fill_null("").str.contains("2.02", literal=True)
    out = []
    for k, (side, _) in PHRASES.items():
        q = x.filter(pl.col(k)).select("cik", "accn", "accepted", "items")
        gap = pl.col("accepted") - pl.col("accepted").shift(1).over("cik")
        new = (gap > pl.duration(days=730)).fill_null(True) & (pl.col("accepted").dt.year() >= 2013)
        out.append(q.with_columns(flag=new, tag=pl.lit(k), side=pl.lit(side), value=results.cast(pl.Float64)))
    p = RM._by_security(pl.concat(out), key=("security_id", "accn", "tag"))
    a = RM._cols(p.rename({"accepted": "ts"}), "~phrase", ref=pl.col("accn"))
    plain8 = x.filter(~results)
    word = pl.when("lowered").then(pl.lit("cut")).when("raised").then(pl.lit("raise")).when("keep").then(pl.lit("keep"))
    o = RM._by_security(plain8.with_columns(tag=word).drop_nulls("tag"))
    sg = pl.when(pl.col("tag") == "cut").then(-1).otherwise(1)
    b = RM._cols(o.rename({"accepted": "ts"}), "~outlook", side=sg, ref=pl.col("accn"))
    only = pl.col("items").fill_null("").str.split(",").list.eval(
        pl.element().str.strip_chars().is_in(["8.01", "9.01"])).list.all()  # fmt: skip
    h = RM._by_security(plain8.filter(only & pl.col("recast")))
    c = RM._cols(h.rename({"accepted": "ts"}), "~recast", side=pl.lit(-1), ref=pl.col("accn"))
    r4_features.save_events(pl.concat([a, b, c]), "text")
    log.info("%s", dict(a.group_by("tag").len().iter_rows()))


# --------------------------------------------------------------------------- results releases

LINE = re.compile(r"^[\s$()%\d,.\-\u2013\u2014*]+$")
VALUE = re.compile(r"(\()?\s*\$?\s*(\()?\s*(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+)")
EPSW = r"(earnings|income|eps|ffo|loss|net income)[^.\n]{0,60}(per (diluted |common |basic |fully diluted )*(share|unit)|\beps\b)|\beps\b|per (diluted )?share"
D2 = r"\$?\s?\(?(\d{0,2}\.\d{2})\)?"
TO = r"\s*(?:to|and|through|-|\u2013|\u2014)\s*"
EPSR = re.compile(rf"(?:between|range of|from|of|to be|at|:|in the range of|approximately)?\s*\$\s?{D2}{TO}{D2}(?!\d)")
REVR = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*(million|billion)?" + TO + r"\$?\s?(\d[\d,]*(?:\.\d+)?)\s*(million|billion)")
PERIOD = re.compile(r"(first|second|third|fourth|1st|2nd|3rd|4th)[- ](?:fiscal )?quarter|\bq([1-4])\b|(full[- ]?year|fiscal (?:year )?(?:20)?\d\d|for (?:the )?(?:year|20\d\d)|\b20\d\d\b|\bannual)")
OUTW = re.compile(r"(outlook|guidance|expect|anticipat|forecast|project|estimate[sd]?\b|target)")
OLD = re.compile(r"(previous(ly)?|prior|compared (to|with)|versus|up from|down from|\bfrom (its|our|the)|earlier)[^.]{0,40}$")
SALES = re.compile(r"(revenue|sales)")
QN = {"first": 1, "second": 2, "third": 3, "fourth": 4, "1st": 1, "2nd": 2, "3rd": 3, "4th": 4}
LAB = {
    "eps": re.compile(r"dilut"), "receivable": re.compile(r"^(trade |accounts |net |customer )*(accounts )?receivables?"),
    "inventory": re.compile(r"^(total |net |merchandise )*inventor(y|ies)"),
    "revenue": re.compile(r"^(total |net )*(net |operating )*(revenues?|sales)( and other (income|revenue))?(, net)?( \(.*)?$"),
    "assets": re.compile(r"^total assets"), "cfo": re.compile(r"^net cash (flows? )?(\(?(provided|used|from)\)?)[^\n]*operating activities"),
    "cfi": re.compile(r"^net income"),
}  # fmt: skip
WORDS = re.compile(r"[a-z]{3,}")


def rows(t: str) -> list[tuple[str, list[float]]]:
    """(label, numbers) of the text's table rows: a line with words, then its numbers on the same line or on
    the lines that follow."""
    out, label, nums = [], None, []
    for ln in t.split("\n"):
        if LINE.match(ln) or not ln.strip():
            if label is not None:
                nums += [_num(m) for m in VALUE.finditer(ln)]
            continue
        if label is not None and nums:
            out.append((label, nums))
        m = re.match(r"^(.*?[a-z)%.,:*]\)?)\s+([$(\s]*[\d.].*)$", ln, re.S)
        if m and LINE.match(m[2]):
            label, nums = m[1], [_num(q) for q in VALUE.finditer(m[2])]
        else:
            label, nums = ln, []
        if len(label) > 140:
            label = None
    if label is not None and nums:
        out.append((label, nums))
    return out


def _num(m) -> float:
    v = float(m[3].replace(",", ""))
    return -v if (m[1] or m[2]) else v


def _label(s: str) -> str:
    return " ".join(WORDS.findall(s))


def period(t: str, a: int, b: int) -> str:
    """The period a range is for: the nearest mention before it in the sentence or line block, else after:
    ``Q1``-``Q4``, ``Y`` or empty."""
    near = [*PERIOD.finditer(t, max(0, a - 350), a)]
    hit = near[-1] if near else PERIOD.search(t, b, min(len(t), b + 120))
    if hit is None:
        return ""
    return f"Q{QN[hit[1]]}" if hit[1] else (f"Q{hit[2]}" if hit[2] else "Y")


def ranges(t: str) -> dict:
    """The first outlook range for EPS and for sales (dollars), for a quarter and for a year."""
    out = {}
    for name, pat in (("eps", EPSR), ("rev", REVR)):
        for m in pat.finditer(t):
            a = m.start()
            back = t[max(0, a - 260) : a]
            if not OUTW.search(t[max(0, a - 500) : a]) or OLD.search(back):
                continue
            if name == "eps":
                lo, hi = float(m[1]), float(m[2])
                if not re.search(EPSW, t[max(0, a - 260) : m.end() + 60]) or not 0 < hi - lo <= max(1.0, 0.6 * hi):
                    continue
            else:
                u = {"million": 1e6, "billion": 1e9}
                k = u[m[4]]
                lo, hi = float(m[1].replace(",", "")) * u.get(m[2], k), float(m[3].replace(",", "")) * k
                s = re.split(r"\. |\n", back)[-1] + m[0]
                if not SALES.search(s) or not 0 < hi - lo <= 0.4 * hi or re.search(r"(expenditure|capex|expense|cost of|savings|ebitda|income)", s):
                    continue
            p = period(t, a, m.end())
            key = f"{name}_{'y' if p == 'Y' else 'q'}"
            if p and key not in out:
                out[key] = (p, lo, hi)
    return out


_LM: dict = {}


def _init() -> None:
    from veyra.sec.text import LM_PATH, lm_dictionary

    if not LM_PATH.exists():
        raise FileNotFoundError(LM_PATH)  # nothing is downloaded here
    d = lm_dictionary()
    _LM["neg"], _LM["pos"] = d["negative"], d["positive"]


def _sentences(t: str) -> list[tuple[frozenset, int, int, int, bool]]:
    out, seen = [], set()
    for s in re.split(r"(?<=[.!?])\s+|\n", t):
        w = WORDS.findall(s)
        if not 8 <= len(w) <= 120 or "forward-looking" in s:
            continue
        k = frozenset(w)
        if k in seen:
            continue
        seen.add(k)
        out.append((k, sum(x in _LM["neg"] for x in w), sum(x in _LM["pos"] for x in w), len(w), bool(OUTW.search(s))))
    return out[:220]


def _fresh(a, b) -> tuple[int, int, int, int]:
    """Negative words, positive words, words, and outlook tone of the sentences of ``a`` with no close match in ``b``."""
    n = p = w = o = 0
    for k, neg, pos, m, look in a:
        lk = len(k)
        for q in b:
            r = len(q[0])
            if r >= 0.6 * lk and lk >= 0.6 * r and len(k & q[0]) >= 0.6 * len(k | q[0]):
                break
        else:
            n, p, w = n + neg, p + pos, w + m
            o += (pos - neg) if look else 0
    return n, p, w, o


def _company(job: list) -> list[dict]:
    """A company's releases in order of time."""
    out, past = [], deque(maxlen=6)
    for cik, accn, acc, text in job:
        t = text.lower().replace("\u2019", "'")
        r = {"cik": cik, "accn": accn, "accepted": acc}
        for k, (p, lo, hi) in ranges(t).items():
            r |= {f"{k}_p": p, f"{k}_lo": lo, f"{k}_hi": hi}
        tab = rows(t)
        for k, pat in LAB.items():
            v = next((n for lab, n in tab if pat.search(lab) and len(n) >= 2), None)
            r[k], r[k + "_was"] = (v[0], v[1]) if v else (None, None)
        head = t[:1500]
        q = re.search(r"(first|second|third|fourth|1st|2nd|3rd|4th)[- ](fiscal )?quarter|\bq([1-4])\b", head)
        r["quarter"] = None if q is None else (QN[q[1]] if q[1] else int(q[3]))
        r["year_end"] = r["quarter"] == 4 or bool(re.search(r"(full[- ]year|year[- ]end)", t[:700]))
        r["said"] = sorted({float(m[0]) for m in re.finditer(r"(?<![\d,])\d{0,2}\.\d\d(?!\d)", t[:40_000])})[:500]
        r["cash_flow"] = "operating activities" in t and "cash flow" in t
        r["balance"] = "total assets" in t or "total liabilities" in t
        r["look"] = bool(re.search(r"(outlook|guidance)", t))
        labels = frozenset(x for x in (_label(lab) for lab, n in tab if len(n) >= 2) if 1 <= len(x.split()) <= 8)
        s = _sentences(t)
        r["n_labels"], r["n_sent"], r["chars"] = len(labels), len(s), len(text)
        prev = [q for q in past if (acc - q[0]).days > 20]
        four = prev[-4:]
        if len(four) == 4 and labels:
            c = Counter(x for q in four for x in q[1])
            old = {x for x, n in c.items() if n >= 3}
            r["dropped"] = sum(x not in labels for x in old)
            r["old_labels"] = len(old)
            r["added"] = sum(x not in c for x in labels)
            for k in ("cash_flow", "balance", "look"):
                r[f"{k}_habit"] = sum(q[2][k] for q in four)
        year = next((q for q in prev if 330 <= (acc - q[0]).days <= 400), None)
        if year is not None and s and year[3]:
            a, b = _fresh(s, year[3]), _fresh(year[3], s)
            r |= {"new_neg": a[0], "new_pos": a[1], "new_words": a[2], "new_look": a[3],
                  "old_neg": b[0], "old_pos": b[1], "old_words": b[2], "old_look": b[3]}  # fmt: skip
        past.append((acc, labels, {k: r[k] for k in ("cash_flow", "balance", "look")}, s))
        out.append(r)
    return out


def releases(years=range(2010, 2022), out_path=ROOT / "ft_release.parquet") -> None:
    x = pl.concat([
        pl.scan_parquet(SECTIONS / f"year={y}" / "8-K.parquet")
        .filter((pl.col("section") == "EX-99") & pl.col("accepted").is_not_null())
        .select("cik", "accn", "accepted", "n_words") for y in years]).collect()  # fmt: skip
    # the longest press release of a filing; companies in batches of a few hundred, whole histories
    x = x.sort("n_words", descending=True).unique("accn", keep="first", maintain_order=True)
    ciks = x["cik"].unique().sort().to_list()
    out = []
    with Pool(WORKERS, initializer=_init) as pool:
        for i in range(0, len(ciks), 500):
            some = ciks[i : i + 500]
            q = pl.concat([
                pl.scan_parquet(SECTIONS / f"year={y}" / "8-K.parquet")
                .filter((pl.col("section") == "EX-99") & pl.col("cik").is_in(some) & pl.col("accepted").is_not_null())
                .select("cik", "accn", "accepted", pl.col("text").str.slice(0, 120_000), "n_words")
                .collect() for y in years])  # fmt: skip
            q = q.sort("n_words", descending=True).unique("accn", keep="first", maintain_order=True)
            q = q.sort("cik", "accepted")
            jobs = [g.select("cik", "accn", "accepted", "text").rows() for _, g in q.group_by("cik", maintain_order=True)]
            del q
            for r in pool.imap_unordered(_company, jobs, chunksize=4):
                out += r
            log.info("releases: %d of %d companies, %d texts", min(i + 500, len(ciks)), len(ciks), len(out))
    d = pl.DataFrame(out, infer_schema_length=None).sort("cik", "accepted")
    write_parquet_atomic(d, out_path)


# --------------------------------------------------------------------------- bursting words

WORD5 = re.compile(r"[a-z][a-z\-]{3,}")


def _bursts(year: int) -> list[tuple]:
    """(word, minute it burst, names tagged so far): the fifth headline of the day with the word, four times its
    daily mean of the 20 days before, on at least three companies."""
    lo, hi = date(year - 1, 11, 25), date(year, 12, 31)
    n = _titles(lo, hi)
    past: dict[str, deque] = defaultdict(lambda: deque(maxlen=20))
    out = []
    for i, (_, g) in enumerate(n.group_by("day", maintain_order=True)):
        count: Counter = Counter()
        who: dict[str, set] = defaultdict(set)
        done = set()
        for ts, title, tick in g.select("ts", "title", "ids").iter_rows():
            for w in set(WORD5.findall(title.lower())):
                count[w] += 1
                if tick is not None and len(tick) <= 5:
                    who[w].update(tick)
                if w not in done and count[w] >= 5 and i >= 20 and len(who[w]) >= 3 and count[w] > 4 * max(sum(past[w]) / 20, 0.25):
                    done.add(w)
                    out.append((w, ts, sorted(who[w])))
        for w in set(past) | set(count):
            past[w].append(count.get(w, 0))
    return [r for r in out if r[1].year == year]


def _titles(lo: date, hi: date) -> pl.DataFrame:
    win = pl.col("published").dt.date().is_between(lo, hi)
    late = (pl.col("last_updated") - pl.col("published")) > pl.duration(minutes=30)
    a = pl.scan_parquet(RM.BZ / "news.parquet").filter(win & ~late.fill_null(False) & ~r3_events._has(r3_events.LISTS)
                                                       & ~r3_events._has(r3_events.ANALYST)).select("id", "title", "published")  # fmt: skip
    t = pl.scan_parquet(RM.BZ / "news_tickers.parquet").filter(win & pl.col("security_id").is_not_null())
    t = t.group_by("id").agg(ids=pl.col("security_id").unique())
    x = a.join(t, on="id", how="left").collect().drop_nulls("title").sort("published", "id")
    # a day runs from 16:00 to 16:00, as the sessions do
    ny = pl.col("published").dt.convert_time_zone("America/New_York")
    x = x.with_columns(ts=pl.col("published"), day=(ny + pl.duration(hours=8)).dt.date())
    return x.filter(pl.col("day").dt.weekday() <= 5)


_VOCAB: set = set()


def _vocab(words) -> None:
    _VOCAB.update(words)


def _count(job) -> list[tuple]:
    cik, accn, text = job
    c = Counter(w for w in WORD5.findall(text.lower()) if w in _VOCAB)
    return [(cik, accn, w, n) for w, n in c.items()]


def bursts() -> None:
    b = []
    for y in YEARS:
        b += _bursts(y)
        log.info("bursts %d: %d", y, len(b))
    vocab = {w for w, _, _ in b}
    counts = []
    meta = []
    with Pool(WORKERS, initializer=_vocab, initargs=(vocab,)) as pool:
        for y in range(2010, 2022):
            x = pl.scan_parquet(SECTIONS / f"year={y}" / "10-K.parquet").filter(
                (pl.col("form") == "10-K") & pl.col("section").is_in(["1", "1A", "7"])).select(
                "cik", "accn", "accepted", "n_words", "text").collect()  # fmt: skip
            m = x.group_by("cik", "accn").agg(pl.col("accepted").first(), pl.col("n_words").sum())
            meta.append(m)
            for r in pool.imap_unordered(_count, x.select("cik", "accn", "text").rows(), chunksize=20):
                counts += r
            log.info("10-K words %d: %d rows", y, len(counts))
            del x
    m = pl.concat(meta).drop_nulls("accepted")
    c = pl.DataFrame(counts, schema=["cik", "accn", "word", "n"], orient="row")
    del counts
    c = c.group_by("cik", "accn", "word").agg(pl.col("n").sum()).join(m, on=["cik", "accn"])
    c = c.with_columns(share=pl.col("n") / pl.col("n_words")).sort("accepted")
    m = RM._by_security(m).sort("accepted")
    sid = m.select("security_id", "accn").unique()
    c = c.join(sid, on="accn").select("security_id", "accn", "word", "share", "n")
    by = {w: g for (w,), g in c.partition_by("word", as_dict=True).items()}
    log.info("%d bursts of %d words", len(b), len(vocab))
    ev = []
    for w, ts, tagged in sorted(b, key=lambda r: r[1]):
        g = by.get(w)
        if g is None:
            continue
        live = _live(m, ts.date())
        g = g.join(live, on=["security_id", "accn"], how="semi")
        share = g.height / max(live.height, 1)
        if g.height < 20 or share > 0.15:  # a word everybody uses tells nothing
            continue
        g = g.filter((pl.col("n") >= 3) & ~pl.col("security_id").is_in(tagged)).sort("share", descending=True)
        g = g.head(max(int(0.1 * g.height), 5))
        ev += [(s, "~word", ts, w, x, share) for s, x in g.select("security_id", "share").iter_rows()]
        ev += [(s, "~wordtag", ts, w, None, share) for s in tagged]
    e = pl.DataFrame(ev, schema=["security_id", "kind", "ts", "tag", "value", "x"], orient="row",
                     infer_schema_length=None)  # fmt: skip
    e = pl.concat([RM._cols(e.filter(pl.col("kind") == k), k) for k in ("~word", "~wordtag")])
    r4_features.save_events(e, "words")


_CACHE: dict = {}


def _live(m: pl.DataFrame, day: date) -> pl.DataFrame:
    """Each security's last 10-K accepted before the day's month, at most 14 months old."""
    k = day.replace(day=1)
    if k not in _CACHE:
        q = m.filter(pl.col("accepted").dt.date().is_between(k - timedelta(days=430), k - timedelta(days=1)))
        _CACHE.clear()
        _CACHE[k] = q.sort("accepted").unique("security_id", keep="last").select("security_id", "accn")
    return _CACHE[k]


# --------------------------------------------------------------------------- dollars in headlines


def dollars() -> None:
    n = RM._news().filter((pl.col("n_tickers") <= 3) & ~pl.col("ana") & ~pl.col("lst") & (pl.col("ts").dt.date() <= HI))
    rev = RM._item("revenue_ttm").rename({"value": "rev"}).filter(pl.col("rev") > 1e6)
    n = n.with_columns(value=RM.dollars()).filter(pl.col("value") > 0)
    has, ch = RM.has, r3_events._has
    lost = has(r"terminat|cancel|\blos(t|es|ing)\b|protest|dispute")
    pay = has(r"to pay|pays|agrees to|fine[ds]?\b|penalt|settle")
    get = has(r"receiv|wins|awarded .*(damages|judgment)|collect")
    tag = RM.first(
        ("contract", (ch(["contracts"]) | has(r"contract|\border\b|\bawarded\b")) & ~lost),
        ("buyback", (ch(["buybacks"]) | has("repurchase|buyback")) & ~has("debt|notes|complet")),
        ("sale", ch(["asset sales"]) | has(r"(sells?|sale of|divest)\b.* (unit|business|division|stake|assets?|property)")),
        ("settle", (ch(["legal"]) | has(r"settle|lawsuit|\bfine\b")) & (pay | get)), other="")  # fmt: skip
    n = n.with_columns(tag=tag).filter(pl.col("tag") != "")
    side = pl.when((pl.col("tag") == "settle") & ~get).then(-1).otherwise(1)
    n = n.with_columns(side=side).sort("ts").join_asof(rev, on="ts", by="security_id", check_sortedness=False)
    r4_features.save_events(RM._cols(n, "~usd", x=pl.col("value") / pl.col("rev")), "usd")


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for name in sys.argv[1:]:
        globals()[name]()
