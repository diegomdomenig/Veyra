"""Parsing of SEC filing text: clean text, sections, word counts, similarity, major customers.

Pure functions, no I/O (``veyra.sec.text`` does the fetching and the tables).

- ``doc_lines``: an EDGAR document (HTML, or the plain text of older filings, with or
  without its SGML ``<DOCUMENT>`` wrapper) -> lines of clean text, one per block (paragraph,
  table row, heading), each flagged when it is emphasised (bold, italic or underlined over
  most of its length: how risk-factor headings are set).
- ``split_10k`` / ``split_10q``: line spans of the sections. A heading is a short line
  starting "Item 7." (or a bare title such as "Management's Discussion and Analysis ...");
  a section runs to the next heading of a later item. The table of contents repeats every
  heading, so of the candidate starts of a section the one giving the longest span wins.
- ``tokens``, ``lm_counts``, ``cosine``, ``jaccard``: bag-of-words features.
- ``customers``: sentences like "Walmart accounted for 21% of our net sales".
"""

from __future__ import annotations

import math
import re
from collections import Counter

from selectolax.lexbor import LexborHTMLParser

# --------------------------------------------------------------------------- clean text

EMPH_ON, EMPH_OFF = "\x01", "\x02"
_MARK = re.compile("([\x01\x02])")
_IS_HTML = re.compile(r"<(html|body|p|div|table|font|br|span)\b", re.I)
_WRAP_START = re.compile(r"<TEXT>", re.I)
_HIDDEN_START = re.compile(r"<(ix:header|script|style|head|xbrl)\b|<!--", re.I)
_PRE = re.compile(r"<pre\b[^>]*>(.*?)</pre\s*>", re.S | re.I)
_BLOCK = re.compile(
    r"<(?=/?(?:p|div|br|tr|li|h[1-6]|table|ul|ol|center|blockquote|dt|dd|hr|title|page)\b)",
    re.I,
)
_CELL = re.compile(r"<(?=(?:td|th)\b)", re.I)
_EMPH_TAGS = "b, strong, i, em, u"
_EMPH_CSS = ", ".join(
    f'[style*="{k}" i]' for k in ("bold", "weight:6", "weight:7", "weight:8", "weight:9",
                                   "weight: 6", "weight: 7", "weight: 8", "weight: 9",
                                   "italic", "underline")
)  # fmt: skip
_EMPH_STYLE = re.compile(r"font-weight:\s*(bold|[6-9]00)|font-style:\s*italic|underline", re.I)
_WS = re.compile(r"[ \t\r\f\v    ​]+")
_PAGE_NO = re.compile(r"^(?:page\s*)?[-–]?\s*(?:\d{1,3}|[ivxl]{1,6})\s*[-–]?$", re.I)
_TOC_LINK = re.compile(r"^(?:table of contents|index|back to (?:table of )?contents)$", re.I)


def unwrap(doc: str) -> str:
    """The body of an SGML-wrapped EDGAR document (``<DOCUMENT><TYPE>... <TEXT>...``)."""
    head = doc[:3000].lstrip()
    if head[:10].upper().startswith("<DOCUMENT>") or head[:6].upper() == "<TYPE>":
        m = _WRAP_START.search(doc, 0, 5000)
        if m:
            end = max(doc.rfind("</TEXT>"), doc.rfind("</text>"))
            return doc[m.end() : end if end > m.end() else len(doc)]
    return doc


def _drop_hidden(doc: str) -> str:
    """Remove script, style, head, hidden inline-XBRL headers and comments (by search,
    not one backtracking regex: inline XBRL documents run to 10 MB)."""
    out, pos = [], 0
    while True:
        m = _HIDDEN_START.search(doc, pos)
        if not m:
            break
        out.append(doc[pos : m.start()])
        if m.group(0) == "<!--":
            end = doc.find("-->", m.end())
            pos = len(doc) if end < 0 else end + 3
            continue
        tag = m.group(1)
        close = re.compile(r"</" + re.escape(tag) + r"\s*>", re.I).search(doc, m.end())
        pos = len(doc) if close is None else close.end()
        out.append(" ")
    out.append(doc[pos:])
    return "".join(out)


def is_html(doc: str) -> bool:
    return bool(_IS_HTML.search(doc[:20000]))


def _html_text(doc: str) -> str:
    doc = _drop_hidden(doc)
    doc = _PRE.sub(lambda m: m.group(1).replace("\n", "<br>"), doc)
    doc = doc.replace("\r", " ").replace("\n", " ")
    doc = _BLOCK.sub("\n<", doc)
    doc = _CELL.sub(" \t<", doc)
    tree = LexborHTMLParser(doc)
    root = tree.body or tree.root
    if root is None:
        return ""
    nodes = list(root.css(_EMPH_TAGS))
    styled = root.css(_EMPH_CSS)  # selected in C; most inline-XBRL spans carry a style
    nodes += [n for n in styled if _EMPH_STYLE.search(n.attributes.get("style") or "")]
    for n in nodes:
        first = n.child
        if first is None:
            continue
        first.insert_before(EMPH_ON)
        n.insert_child(EMPH_OFF)
    return root.text(deep=True, separator="")


def _plain_lines(doc: str) -> list[str]:
    """Plain-text filings: wrapped lines joined into paragraphs at blank lines; heading
    lines (Item ..., Part ...) stay on their own."""
    out: list[str] = []
    cur: list[str] = []
    for raw in doc.replace("\r", "").split("\n"):
        s = _WS.sub(" ", raw).strip()
        if s.upper().startswith("<PAGE>"):
            continue
        if not s:
            if cur:
                out.append(" ".join(cur))
                cur = []
            continue
        if _HEAD_START.match(s) or (len(s) >= 4 and s.isupper()):
            if cur:
                out.append(" ".join(cur))
                cur = []
            out.append(s)
            continue
        cur.append(s)
    if cur:
        out.append(" ".join(cur))
    return out


def doc_lines(doc: str) -> tuple[list[str], list[bool]]:
    """Clean lines of a document and, per line, whether it is emphasised (>= 80% of its
    characters inside bold, italic or underline)."""
    body = unwrap(doc)
    if not is_html(body):
        lines = [x for x in _plain_lines(body) if not _PAGE_NO.match(x)]
        return lines, [False] * len(lines)
    text = _html_text(body)
    lines, emph = [], []
    depth = 0
    for raw in text.split("\n"):
        if EMPH_ON in raw or EMPH_OFF in raw:
            inside = total = 0
            buf = []
            for piece in _MARK.split(raw):
                if piece == EMPH_ON:
                    depth += 1
                elif piece == EMPH_OFF:
                    depth = max(0, depth - 1)
                elif piece:
                    buf.append(piece)
                    k = len(piece) - piece.count(" ")
                    total += k
                    inside += k if depth > 0 else 0
            s = "".join(buf)
        elif not raw or raw.isspace():
            continue
        else:
            s = raw
            total = len(raw) - raw.count(" ")
            inside = total if depth > 0 else 0
        s = _WS.sub(" ", s).strip()
        if not s or _PAGE_NO.match(s) or _TOC_LINK.match(s):
            continue
        lines.append(s)
        emph.append(total > 0 and inside >= 0.8 * total)
    return lines, emph


def lines_of(d: dict) -> tuple[list[str], list[bool]]:
    """Lines and emphasis of a kept document: raw (``body``) or compacted (``lines`` and
    ``emph``, the indices of emphasised lines)."""
    if "lines" in d:
        idx = set(d.get("emph") or ())
        return d["lines"], [i in idx for i in range(len(d["lines"]))]
    return doc_lines(d.get("body") or "")


def compact_doc(d: dict) -> dict:
    """A kept document with its HTML replaced by clean lines (about a tenth of the size)."""
    if "lines" in d:
        return d
    lines, emph = doc_lines(d.get("body") or "")
    out = {k: v for k, v in d.items() if k != "body"}
    return out | {"lines": lines, "emph": [i for i, e in enumerate(emph) if e]}


# --------------------------------------------------------------------------- sections

_HEAD_START = re.compile(r"^\s*(?:part\s+[iv]+\W{0,3}\s*)?items?\b|^\s*part\s+[iv]+\b", re.I)
_ITEM = re.compile(
    r"^\s*(?:part\s+(?P<part>i{1,3}|iv)\s*[\.\:\,\-–—]*\s*)?items?\s*"
    r"(?P<num>\d{1,2})\s*\(?(?P<let>[a-d])?\)?(?![\w])\s*[\.\:\-–—,]?\s*(?P<rest>.*)$",
    re.I,
)
_PART = re.compile(r"^\s*part\s+(?P<part>i{1,3}|iv)\b\s*[\.\:\-–—]?\s*(?P<rest>.*)$", re.I)
_APOS = "['’‘`]?"
TITLES_10K = {
    "1": r"business",
    "1A": r"risk\s+factors",
    "1B": r"unresolved\s+staff\s+comments",
    "1C": r"cybersecurity",
    "2": r"properties",
    "3": r"legal\s+proceedings",
    "4": r"(mine\s+safety|submission\s+of\s+matters|\(?removed\s+(?:and|&)\s+reserved)",
    "5": r"market\s+for\s+(the\s+)?(registrant|company|our)",
    "6": r"(selected\s+(consolidated\s+)?financial\s+data|\[?reserved)",
    "7": rf"management{_APOS}s?\s+discussion\s+(?:and|&)\s+analysis",
    "7A": r"quantitative\s+(?:and|&)\s+qualitative\s+disclosures?",
    "8": r"(consolidated\s+)?financial\s+statements\s+(?:and|&)\s+supplementa",
    "9": r"changes\s+in\s+(?:and|&)\s+disagreements",
    "9A": r"controls\s+(?:and|&)\s+procedures",
    "9B": r"other\s+information",
    "9C": r"disclosure\s+regarding\s+foreign\s+jurisdictions",
    "10": r"directors,?\s+(and\s+)?executive\s+officers",
    "11": r"executive\s+compensation",
    "12": r"security\s+ownership",
    "13": r"certain\s+relationships",
    "14": r"principal\s+account",
    "15": r"exhibits",
    "16": r"form\s+10-k\s+summary",
}
ORDER_10K = list(TITLES_10K)
# bare-title headings (no "Item N"), used where they are unambiguous
BARE_10K = ("1A", "3", "7", "7A", "8", "9A")
_BARE_RX = {k: re.compile(r"[\W_]*" + TITLES_10K[k] + r"[^.]{0,90}", re.I) for k in BARE_10K}
SECTIONS_10K = ("1", "1A", "3", "7", "7A")
SECTIONS_10Q = ("I-2", "II-1A")
MAX_HEAD = 250  # a heading line is at most this long unless it starts with the item's title
_SIGNATURES = re.compile(r"^signatures?$", re.I)


def _title_ok(key: str, rest: str) -> bool:
    t = TITLES_10K.get(key)
    return bool(t and re.match(r"[\W_]*" + t, rest, re.I))


def tag_10k(line: str) -> str | None:
    """The 10-K item a line is the heading of, or None."""
    m = _ITEM.match(line)
    if m:
        key = m["num"].lstrip("0") + (m["let"] or "").upper()
        if key in TITLES_10K and (len(line) <= MAX_HEAD or _title_ok(key, m["rest"])):
            return key
        return None
    if len(line) <= 150:
        if line[:1].isalpha() or not line[:1].isalnum():
            for key, rx in _BARE_RX.items():
                if rx.fullmatch(line):
                    return key
        if _SIGNATURES.match(line):
            return "SIG"
    return None


def best_spans(tags: list[tuple[int, str]], order: list[str], targets: tuple[str, ...],
               n_lines: int, sizes: list[int]) -> dict[str, tuple[int, int]]:  # fmt: skip
    """For each target key, the (start, end) line span of the candidate start giving the
    longest section: from a heading of the key to the next heading of a later key."""
    rank = {k: i for i, k in enumerate(order)}
    cum = [0]
    for s in sizes:
        cum.append(cum[-1] + s)
    out = {}
    for key in targets:
        best = None
        for idx, (i, k) in enumerate(tags):
            if k != key:
                continue
            end = n_lines
            for j, k2 in tags[idx + 1 :]:
                if k2 == "SIG" or rank.get(k2, -1) > rank[key]:
                    end = j
                    break
            size = cum[end] - cum[i + 1]
            if best is None or size > best[0]:
                best = (size, i, end)
        if best is not None:
            out[key] = (best[1], best[2])
    return out


def split_10k(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Spans of items 1, 1A, 3, 7, 7A and 8 of a 10-K (heading line included)."""
    tags = [(i, t) for i, x in enumerate(lines) if (t := tag_10k(x))]
    return best_spans(tags, ORDER_10K + ["SIG"], SECTIONS_10K + ("8",), len(lines),
                      [len(x) for x in lines])  # fmt: skip


_MDA = re.compile(rf"[\W_]*management{_APOS}s?\s+discussion", re.I)
_10Q_TITLES = {
    "I-1": r"(condensed\s+|consolidated\s+|interim\s+|unaudited\s+)*financial\s+statements",
    "I-3": TITLES_10K["7A"],
    "I-4": r"controls\s+and\s+procedures",
    "II-1": r"legal\s+proceedings",
    "II-1A": r"risk\s+factors",
    "II-2": r"unregistered\s+sales|changes\s+in\s+securities|purchases?\s+of\s+equity",
    "II-3": r"defaults",
    "II-4": r"(mine\s+safety|submission\s+of\s+matters|\(?removed|\[?reserved)",
    "II-5": r"other\s+information",
    "II-6": r"exhibits",
}
ORDER_10Q = ["I-1", "I-2", "I-3", "I-4", "II-1", "II-1A", "II-2", "II-3", "II-4", "II-5",
             "II-6", "SIG"]  # fmt: skip


def tag_10q(line: str, part: str | None) -> tuple[str | None, str | None]:
    """(tag, part) of a 10-Q line: tags are 'I-2' (MD&A), 'II-1A' and the other items;
    a 'Part II' line moves the part."""
    m = _ITEM.match(line)
    if m:
        p = (m["part"] or "").upper() or part
        num = m["num"].lstrip("0")
        key = num + (m["let"] or "").upper()
        rest = m["rest"]
        if len(line) > MAX_HEAD and not re.match(r"[\W_]*[A-Z]", rest):
            return None, part
        if key == "2" and _MDA.match(rest):
            return "I-2", "I"
        if key == "1A":
            return "II-1A", "II"
        for k, t in _10Q_TITLES.items():
            if k.split("-")[1] == key and re.match(r"[\W_]*(" + t + ")", rest, re.I):
                return k, k.split("-")[0]
        if p in ("I", "II") and f"{p}-{key}" in ORDER_10Q and len(line) <= 60:
            return f"{p}-{key}", p
        return None, part
    m = _PART.match(line)
    if m and len(line) <= 120:
        p = m["part"].upper()
        return ("II-1" if p == "II" else None), p
    if len(line) <= 150:
        if re.fullmatch(_MDA.pattern + r"[^.]{0,120}", line, re.I):
            return "I-2", "I"
        if re.fullmatch(r"[\W_]*" + TITLES_10K["7A"] + r"[^.]{0,90}", line, re.I):
            return "I-3", "I"
        if _SIGNATURES.match(line):
            return "SIG", part
    return None, part


def split_10q(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Spans of Part I Item 2 (MD&A) and Part II Item 1A of a 10-Q.

    A 'Part II' line is tagged as the start of Part II (so it ends MD&A); a bare 'Item 1A'
    is Part II's (10-Qs have no other)."""
    tags: list[tuple[int, str]] = []
    part = None
    for i, x in enumerate(lines):
        t, part = tag_10q(x, part)
        if t:
            tags.append((i, t))
    return best_spans(tags, ORDER_10Q, SECTIONS_10Q, len(lines), [len(x) for x in lines])


# EX-13 (annual report to shareholders): MD&A by its title, to the auditor's report or the
# statements
_EX13_END = re.compile(
    rf"^[\W_]*(report\s+of\s+independent|independent\s+auditors?|management{_APOS}s?\s+report\s+on"
    r"|consolidated\s+(statements?|balance\s+sheets?)\b|statements?\s+of\s+consolidated"
    r"|quantitative\s+and\s+qualitative|selected\s+financial\s+data|five-year)",
    re.I,
)


def split_ex13(lines: list[str]) -> dict[str, tuple[int, int]]:
    """MD&A ('7') and the notes ('8') of an annual report exhibit."""
    starts = [i for i, x in enumerate(lines) if len(x) <= 200 and _MDA.match(x)]
    ends = [i for i, x in enumerate(lines) if len(x) <= 150 and _EX13_END.match(x)]
    best = None
    for s in starts:
        e = next((j for j in ends if j > s), len(lines))
        size = sum(len(x) for x in lines[s + 1 : e])
        if best is None or size > best[0]:
            best = (size, s, e)
    out = {}
    if best:
        out["7"] = (best[1], best[2])
        out["8"] = (best[2], len(lines))
    return out


# --------------------------------------------------------------------------- words

_TOKEN = re.compile(r"[a-z]+")
LM_CATEGORIES = ("negative", "positive", "uncertainty", "litigious", "strong_modal",
                 "weak_modal", "constraining")  # fmt: skip


_STOP = """a about above after again against all also am an and any are as at be because been
    before being below between both but by can could did do does doing down during each few
    for from further had has have having he her here hers herself him himself his how i if in
    into is it its itself just me more most my myself no nor not now of off on once only or
    other our ours ourselves out over own same she should so some such than that the their
    theirs them themselves then there these they this those through to too under until up
    upon very was we were what when where which while who whom why will with within without
    would you your yours yourself yourselves may might must shall"""
STOPWORDS = frozenset(_STOP.split())


def content(counts: Counter) -> Counter:
    """Word counts without stopwords and one-letter words (for similarity: otherwise 'the'
    and 'of' dominate the cosine and every pair of filings scores 0.99)."""
    return Counter({w: n for w, n in counts.items() if len(w) > 1 and w not in STOPWORDS})


def tokens(text: str) -> list[str]:
    """Lowercase alphabetic words (numbers and punctuation dropped)."""
    return _TOKEN.findall(text.lower())


def n_words(text: str) -> int:
    return len(_TOKEN.findall(text.lower()))


def lm_counts(counts: Counter, lm: dict[str, frozenset[str]]) -> dict[str, int]:
    return {c: sum(n for w, n in counts.items() if w in lm[c]) for c in LM_CATEGORIES}


def cosine(a: Counter, b: Counter) -> float | None:
    if not a or not b:
        return None
    if len(a) > len(b):
        a, b = b, a
    dot = sum(n * b.get(w, 0) for w, n in a.items())
    na = math.sqrt(sum(n * n for n in a.values()))
    nb = math.sqrt(sum(n * n for n in b.values()))
    return dot / (na * nb)


def jaccard(a: Counter, b: Counter) -> float | None:
    if not a or not b:
        return None
    sa, sb = set(a), set(b)
    return len(sa & sb) / len(sa | sb)


def risk_headings(lines: list[str], emph: list[bool]) -> int:
    """Risk factors in an Item 1A span: emphasised lines of 5 to 80 words (the risk-factor
    captions), excluding the item heading and lines starting 'Item'."""
    n = 0
    for x, e in zip(lines, emph, strict=True):
        if not e or _ITEM.match(x):
            continue
        k = len(x.split())
        n += 5 <= k <= 80
    return n


# --------------------------------------------------------------------------- customers

_PCT = r"(?P<pct>\d{1,2}(?:\.\d{1,2})?)\s*(?:%|percent\b|per\s+cent\b)"
_QUAL = r"(?:(?:approximately|about|nearly|roughly|over|more\s+than|less\s+than|almost|some)\s+)?"
_REV = r"(?:\w+\s+){0,6}?(?:net\s+)?(?:revenues?|sales|net\s+sales|turnover)"
_VERB = r"(?:accounted|represented|comprised|constituted|contributed|generated|made\s+up)"
_FORWARD = re.compile(
    rf"\b{_VERB}\s+(?:for\s+)?{_QUAL}{_PCT}(?P<more>[^.;]{{0,80}}?)"
    rf"\s*(?:of|of\s+the)?\s*{_REV}",
    re.I,
)
_BACKWARD = re.compile(
    rf"{_QUAL}{_PCT}\s+of\s+(?:our|its|the\s+company{_APOS}s|the\s+company|total|consolidated"
    rf"|the)\s+{_REV}\s+(?:\w+\s+){{0,6}}?(?:was|were|came|is|are)?\s*(?:derived\s+|generated\s+"
    rf"|attributable\s+)?(?:from|to)\s+(?:sales\s+to\s+)?(?P<name>[A-Z][^;:]{{1,120}})",
)
_CONNECT = {"&", "and", "of", "the", "de", "du", "la", "y", "-"}
_SUFFIX = re.compile(r"^(inc|corp|co|ltd|llc|plc|lp|l\.p|n\.v|s\.a|ag|se|sa|nv|corporation"
                     r"|company|incorporated|limited)\.?,?$", re.I)  # fmt: skip
_GENERIC = re.compile(
    r"^(no|none|one|two|three|four|five|our|we|its|their|the|this|these|those|such|each|any|"
    r"all|sales|revenues?|net|customer|customers|company|the\s+company|registrant|segment|"
    r"product|products|domestic|international|foreign|total|other|approximately|during|in|"
    r"for|fiscal|year|years|as|at|of|on|by|with|a|an|it|largest|top|ten|government)$",
    re.I,
)
_AFFIL = re.compile(
    r",?\s+(?:and|together\s+with)\s+(?:its|their)\s+(?:\w+\s+){0,2}"
    r"(?:subsidiaries|affiliates|affiliated\s+companies|divisions)",
    re.I,
)
_LEADIN = re.compile(r"^(?:net\s+)?(?:sales|revenues?|shipments)\s+(?:to|from)\s+", re.I)


def _cap(w: str) -> bool:
    w = w.strip(",.'\"()")
    return bool(w) and (w[0].isupper() or w[0].isdigit()) and not _GENERIC.match(w)


def _name_back(lead: str) -> str:
    """The proper-noun phrase ending a text (the subject before 'accounted for')."""
    lead = _AFFIL.sub("", lead.rstrip(" ,"))
    lead = re.sub(r"\([^()]*\)\s*$", "", lead).rstrip(" ,")
    words = lead.split()
    keep: list[str] = []
    for w in reversed(words):
        if _cap(w) or _SUFFIX.match(w) or (keep and w.lower() in _CONNECT):
            keep.append(w)
        else:
            break
    while keep and keep[-1].lower() in _CONNECT:
        keep.pop()
    return " ".join(reversed(keep)).strip(" ,;:")


def _name_fwd(text: str) -> str:
    text = _LEADIN.sub("", _AFFIL.sub("", text))
    keep: list[str] = []
    for w in text.split():
        if _cap(w) or _SUFFIX.match(w) or (keep and w.lower() in _CONNECT):
            keep.append(w)
            if w.endswith((",", ";")) and not _SUFFIX.match(w.rstrip(",;")):
                # 'Walmart, Target ...' keeps going; a trailing comma before lowercase ends it
                pass
        else:
            break
    while keep and keep[-1].lower() in _CONNECT:
        keep.pop()
    return " ".join(keep).strip(" ,;:.")


def _clean_name(n: str) -> str | None:
    n = re.sub(r"\s+", " ", n).strip(" ,;:.")
    n = re.sub(r"\s*\([^()]*\)$", "", n).strip(" ,;:.")  # 'Cardinal Health, Inc. (Cardinal)'
    n = re.sub(r"^(?:the\s+)", "", n, flags=re.I) if n.lower().startswith("the ") else n
    if len(n) < 2 or len(n) > 100:
        return None
    if re.fullmatch(r"(?:customer|client|distributor)s?\s*[A-Z0-9]{0,2}", n, re.I):
        return None  # anonymised ("Customer A")
    first = n.split()[0].strip(",.")
    if _GENERIC.match(first) and len(n.split()) == 1:
        return None
    if not any(c.isalpha() for c in n):
        return None
    return n


_SENT_SPLIT = re.compile(r"(?<=[.;])\s+(?=[A-Z(])")
_ABBREV_END = re.compile(r"\b(?:Inc|Corp|Co|Ltd|No|U\.S|L\.P|N\.V|S\.A|Mr|Ms|Dr|St)\.$")


def sentences(line: str) -> list[str]:
    """Sentences of a paragraph, not split after 'Inc.', 'Corp.', 'U.S.' and the like."""
    out: list[str] = []
    for piece in _SENT_SPLIT.split(line):
        if out and _ABBREV_END.search(out[-1]):
            out[-1] += " " + piece
        else:
            out.append(piece)
    return out


_SUFFIX_WORD = r"(?:Inc|Corp|Ltd|LLC|L\.P|LP|plc|PLC|N\.V|S\.A|AG|SE|Co|Company|Corporation)\b"
_GEO = frozenset(
    """united states|u\\.s|us|usa|u\\.s\\.a|america|americas|north america|south america|
    latin america|europe|western europe|eastern europe|asia|asia pacific|pacific|emea|apac|
    japan|china|prc|taiwan|korea|south korea|germany|canada|mexico|brazil|india|france|
    united kingdom|uk|u\\.k|italy|spain|australia|singapore|hong kong|international|
    the united states|outside the united states|domestic|foreign|middle east|africa""".replace(
        "\n", ""
    )
    .replace("\\\\", "\\")
    .split("|")
)
_CUST_CTX = re.compile(
    r"customer|client|sales\s+to|revenues?\s+from|shipments\s+to|purchaser|wholesaler|distributor"
    r"|retailer|licensee|tenant|lessee|operator|government",
    re.I,
)
_GOVT = re.compile(r"\b(?:U\.S\.|United\s+States|U\.\s?S\.|US|federal)\s+(?:federal\s+)?government",
                   re.I)  # fmt: skip


def _split_names(name: str) -> list[str]:
    parts = re.split(
        rf",\s+(?!{_SUFFIX_WORD})(?:and\s+)?|\s+and\s+(?:to\s+)?",
        name,
    )
    return [p.strip(" ,.") for p in parts if p.strip(" ,.")]


def _is_geo(n: str) -> bool:
    return n.lower().strip(" .,").removeprefix("the ") in {g.strip() for g in _GEO} or bool(
        re.fullmatch(r"(?:the\s+)?(?:U\.S|United\s+States)\.?", n, re.I)
    )


def _strip_lead(n: str) -> str:
    """Drop leading years and numbers ('2020, General Electric' -> 'General Electric')."""
    return re.sub(r"^(?:(?:fiscal\s+)?\d[\d,.]*\s*,?\s*)+", "", n, flags=re.I).strip(" ,")


_PCT_ANY = re.compile(r"(\d{1,2}(?:\.\d{1,2})?)\s*(?:%|percent\b|per\s+cent\b)", re.I)


def customers(lines: list[str]) -> list[dict]:
    """Major-customer mentions: [{customer, pct, combined, sentence}].

    Kept only in sentences about customers ('customer', 'sales to', 'revenues from', a
    wholesaler, the government...) or naming a company (Inc., Corp., plc...); regions and
    countries are dropped. The percentage is the first given for the name (the current
    year when a sentence lists several years); 'A, B and C accounted for 20%, 19% and 11%,
    respectively' pairs them up, and without 'respectively' every name gets the joint
    figure with ``combined`` set."""
    out = []
    for line in lines:
        if "%" not in line and "percent" not in line.lower():
            continue
        for s in sentences(line):
            if len(s) > 1200 or not _PCT_ANY.search(s):
                continue
            ctx = bool(_CUST_CTX.search(s))
            resp = "respectively" in s.lower()
            found: list[tuple[str, float, bool]] = []
            for m in _FORWARD.finditer(s):
                lead = s[max(0, m.start() - 200) : m.start()]
                name = _strip_lead(_name_back(lead))
                if not name:
                    continue
                before = lead[: lead.rfind(name.split()[0])].rstrip().lower() if name else ""
                if re.search(r"\b(in|outside|than|within|throughout)$", before):
                    continue  # 'customers in Taiwan', 'outside the U.S.'
                pcts = [float(m["pct"])] + [float(x) for x in _PCT_ANY.findall(m["more"] or "")]
                parts = _split_names(name)
                names = [n for n in parts if not _is_geo(n)]
                if not names:
                    continue
                n_suffix = len(re.findall(_SUFFIX_WORD, name))
                if len(names) == len(parts) and not resp and n_suffix < 2:
                    names = [name]  # 'Southern Wine and Spirits' is one name
                if len(names) == 1:
                    found.append((names[0], pcts[0], False))
                elif resp and len(pcts) >= len(names):
                    found += [(n, p, False) for n, p in zip(names, pcts, strict=False)]
                else:
                    found += [(n, pcts[0], True) for n in names]
            for m in _BACKWARD.finditer(s):
                name = _strip_lead(_name_fwd(m["name"]))
                if _GOVT.match(m["name"]):
                    name = "U.S. Government"
                if name and not _is_geo(name):
                    found.append((name, float(m["pct"]), False))
            seen = set()
            for name, pct, comb in found:
                n = _clean_name(name)
                if n is None or not (0 < pct < 100) or n.lower() in seen:
                    continue
                if not (ctx or re.search(_SUFFIX_WORD, n)):
                    continue
                seen.add(n.lower())
                out.append({"customer": n, "pct": pct, "combined": comb, "sentence": s[:600]})
    return out


# --------------------------------------------------------------------------- one filing

MIN_WORDS = 100  # a section shorter than this is reported as not found (often 'see EX-13')
_BYREF = re.compile(r"incorporated\s+(?:herein\s+)?by\s+reference|is\s+included\s+in\s+(?:the\s+)?"
                    r"(?:annual\s+report|exhibit\s+13)", re.I)  # fmt: skip


def _span_text(lines: list[str], span: tuple[int, int]) -> str:
    return "\n".join(lines[span[0] : span[1]])


def parse_filing(form: str, docs: list[dict]) -> dict:
    """Sections, risk-factor count and major customers of one filing's kept documents.

    Returns {"sections": [{section, source, text, n_words, n_headings}], "customers":
    [{customer, pct, sentence, section}], "status": {section: found|short|by_reference|
    missing}, "n_words_doc": int}."""
    ft = "10-K" if form.startswith("10-K") else ("10-Q" if form.startswith("10-Q") else "8-K")
    sections: list[dict] = []
    status: dict[str, str] = {}
    cust: list[dict] = []
    total = 0
    if ft == "8-K":
        ex = [d for d in docs if (d.get("type") or "").upper().startswith("EX-99")]
        ex.sort(key=lambda d: (not (d.get("type") or "").upper().startswith("EX-99.1"),))
        if ex:
            lines, _ = lines_of(ex[0])
            text = "\n".join(lines)
            nw = n_words(text)
            total = nw
            sections.append({"section": "EX-99", "source": ex[0].get("type"), "text": text,
                             "n_words": nw, "n_headings": None})  # fmt: skip
            status["EX-99"] = "found" if nw >= MIN_WORDS else "short"
        else:
            status["EX-99"] = "missing"
        return {"sections": sections, "customers": cust, "status": status, "n_words_doc": total}

    main = [d for d in docs if not (d.get("type") or "").upper().startswith("EX-")]
    ex13 = [d for d in docs if (d.get("type") or "").upper().startswith("EX-13")]
    lines, emph = lines_of(main[0]) if main else ([], [])
    total = n_words("\n".join(lines))
    spans = split_10k(lines) if ft == "10-K" else split_10q(lines)
    wanted = SECTIONS_10K if ft == "10-K" else SECTIONS_10Q
    found: dict[str, tuple[str, str, list[str], list[bool]]] = {}
    for key in wanted:
        if key not in spans:
            status[key] = "missing"
            continue
        a, b = spans[key]
        text = "\n".join(lines[a:b])
        nw = n_words(text)
        if nw >= MIN_WORDS:
            status[key] = "found"
            found[key] = (text, form, lines[a:b], emph[a:b])
        else:
            status[key] = "by_reference" if _BYREF.search(text) else "short"
            if key in ("3",) and nw > 0:  # 'None.' is a legal-proceedings answer
                found[key] = (text, form, lines[a:b], emph[a:b])
    ex_lines: list[str] = []
    ex_spans: dict[str, tuple[int, int]] = {}
    if ft == "10-K" and ex13:
        ex_lines, ex_emph = [], []
        for d in ex13:
            ll, ee = lines_of(d)
            ex_lines += ll
            ex_emph += ee
        total += n_words("\n".join(ex_lines))
        ex_spans = split_ex13(ex_lines)
        if "7" not in found and "7" in ex_spans:
            a, b = ex_spans["7"]
            text = "\n".join(ex_lines[a:b])
            if n_words(text) >= MIN_WORDS:
                found["7"] = (text, "EX-13", ex_lines[a:b], ex_emph[a:b])
                status["7"] = "found_ex13"
    for key, (text, source, ll, ee) in found.items():
        sections.append({
            "section": key, "source": source, "text": text, "n_words": n_words(text),
            "n_headings": risk_headings(ll, ee) if key in ("1A", "II-1A") else None,
        })  # fmt: skip
    if ft == "10-K":
        for key in ("1", "7", "8"):
            if key in found:
                cust += [c | {"section": key} for c in customers(found[key][2])]
            elif key == "8" and "8" in spans:
                a, b = spans["8"]
                cust += [c | {"section": "8"} for c in customers(lines[a:b])]
        if ex_lines:
            cust += [c | {"section": "EX-13"} for c in customers(ex_lines)]
        if not any(k in spans for k in ("1", "8")):  # no structure: the whole document
            cust += [c | {"section": "doc"} for c in customers(lines)]
        seen, uniq = set(), []
        for c in cust:
            k = (c["customer"].lower(), c["pct"])
            if k not in seen:
                seen.add(k)
                uniq.append(c)
        cust = uniq
    return {"sections": sections, "customers": cust, "status": status, "n_words_doc": total}
