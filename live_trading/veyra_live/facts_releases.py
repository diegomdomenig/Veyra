"""What the press release of an 8-K with results says about two things: when the call starts (LW-01) and whether it has a cash
flow statement (FI-13).

:func:`read` takes the whole submission as EDGAR serves it (``<accession number>.txt``) and returns times and flags. No text is
kept. The text is made as research makes it (``split_submission`` in ``veyra.sec.text``, ``doc_lines`` in ``text_parse.py``: one
line a paragraph, the cells of a row in one line) from the filing's first EX-99, EX-99.1 if there is one. The patterns are research's,
moved and not rewritten: ``clock`` and ``_day`` in ``r4_calls.py``, ``rows`` and ``cash_flow`` in ``r4_ft_text.py``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime, timedelta

from selectolax.lexbor import LexborHTMLParser

from .settings import NY

LEAST_CHARS = 606  # ``words > 100`` in research, which counts six characters a word: less is no release
TABLE_CHARS, TABLE_LABELS = 119_000, 5  # research reads this far; a text with fewer rows of numbers cannot say what is missing


@dataclass(frozen=True)
class Release:
    """One 8-K with results."""

    accn: str
    cik: str  # 10 digits
    at: datetime  # accepted, UTC
    start: datetime | None  # of the call, New York wall clock without a zone; None: no time found
    sure: bool  # its time zone and its day are printed, not guessed
    table: bool | None  # a cash flow statement; None: the text cannot tell


# --------------------------------------------------------------------------- text of a submission

_DOC = re.compile(rb"<DOCUMENT>(.*?)</DOCUMENT>", re.S | re.I)
_TYPE = re.compile(rb"<TYPE>([^\r\n<]*)", re.I)
_TEXT = re.compile(rb"<TEXT>(.*)</TEXT>", re.S | re.I)
_IS_HTML = re.compile(r"<(html|body|p|div|table|font|br|span)\b", re.I)
_HIDDEN = re.compile(r"<(ix:header|script|style|head|xbrl)\b|<!--", re.I)
_PRE = re.compile(r"<pre\b[^>]*>(.*?)</pre\s*>", re.S | re.I)
_BLOCK = re.compile(r"<(?=/?(?:p|div|br|tr|li|h[1-6]|table|ul|ol|center|blockquote|dt|dd|hr|title|page)\b)", re.I)
_CELL = re.compile(r"<(?=(?:td|th)\b)", re.I)
_WS = re.compile("[ \\t\\r\\f\\v\u00a0\u2002\u2003\u2009\u200b]+")
_PAGE_NO = re.compile(r"^(?:page\s*)?[-–]?\s*(?:\d{1,3}|[ivxl]{1,6})\s*[-–]?$", re.I)
_CONTENTS = re.compile(r"^(?:table of contents|index|back to (?:table of )?contents)$", re.I)
_HEAD = re.compile(r"^\s*(?:part\s+[iv]+\W{0,3}\s*)?items?\b|^\s*part\s+[iv]+\b", re.I)


def exhibit(submission: bytes) -> str | None:
    """The press release as it was filed, None without one."""
    docs = []
    for d in _DOC.finditer(submission):
        kind = _TYPE.search(d[1][:2000])
        if kind and (k := kind[1].strip().decode("latin-1").upper()).startswith("EX-99"):
            t = _TEXT.search(d[1])
            docs.append((not k.startswith("EX-99.1"), t[1] if t else d[1]))
    if not docs:
        return None
    body = min(docs, key=lambda d: d[0])[1]
    try:
        return body.decode("utf-8")
    except UnicodeDecodeError:
        return body.decode("cp1252", errors="replace")


def _visible(doc: str) -> str:
    """Without script, style, head, the hidden header of inline XBRL and comments."""
    out, pos = [], 0
    while m := _HIDDEN.search(doc, pos):
        out.append(doc[pos : m.start()])
        if m[0] == "<!--":
            end = doc.find("-->", m.end())
            pos = len(doc) if end < 0 else end + 3
            continue
        close = re.compile(r"</" + re.escape(m[1]) + r"\s*>", re.I).search(doc, m.end())
        pos = len(doc) if close is None else close.end()
        out.append(" ")
    return "".join(out) + doc[pos:]


def _html_lines(doc: str) -> list[str]:
    doc = _PRE.sub(lambda m: m[1].replace("\n", "<br>"), _visible(doc)).replace("\r", " ").replace("\n", " ")
    tree = LexborHTMLParser(_CELL.sub(" \t<", _BLOCK.sub("\n<", doc)))
    root = tree.body or tree.root
    lines = (_WS.sub(" ", x).strip() for x in (root.text(deep=True, separator="") if root else "").split("\n"))
    return [x for x in lines if x and not _PAGE_NO.match(x) and not _CONTENTS.match(x)]


def _plain_lines(doc: str) -> list[str]:
    """Of a release without HTML: wrapped lines joined up to the next empty one; headings stay alone."""
    out, cur = [], []
    for raw in [*doc.replace("\r", "").split("\n"), ""]:
        s = _WS.sub(" ", raw).strip()
        if s.upper().startswith("<PAGE>"):
            continue
        alone = bool(_HEAD.match(s)) or (len(s) >= 4 and s.isupper())
        if (not s or alone) and cur:
            out.append(" ".join(cur))
            cur = []
        if alone:
            out.append(s)
        elif s:
            cur.append(s)
    return [x for x in out if not _PAGE_NO.match(x)]


def text(doc: str) -> str:
    return "\n".join(_html_lines(doc) if _IS_HTML.search(doc[:20000]) else _plain_lines(doc))


# --------------------------------------------------------------------------- the call

_ZONE = (r"eastern|new\s?york|e\.?[sd]?\.?t\b|central|c\.?[sd]?\.?t\b|mountain|m\.?[sd]?\.?t\b|"
         r"pacific|p\.?[sd]?\.?t\b")  # fmt: skip
CLOCK = re.compile(
    r"(?:\b(\d{1,2})(?:[:.](\d\d))?\s?([ap])\.?\s?m\b\.?|\b(12:00\s)?(noon)\b)"
    rf"(?:[\s,(\[]{{0,3}}(?:u\.?s\.?\s*)?({_ZONE}))?", re.I)  # fmt: skip
CALL = re.compile(r"conference[\s-]call|webcast|teleconference|earnings call|investor call|"
                  r"\bcall\b|simulcast", re.I)  # fmt: skip
REPLAY = re.compile(r"replay|re-?broadcast|playback|archiv|recording|until|through|expire|"
                    r"\bended\b|office hours|between|available (?:from|for|beginning|starting|after)", re.I)  # fmt: skip
MONTH = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
DATE = re.compile(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?\b", re.I)
WORD = re.compile(r"\b(tomorrow)\b|\btoday\b|this (?:morning|afternoon|evening)|same day", re.I)
SHIFT = {"e": 0, "n": 0, "c": 60, "m": 120, "p": 180}


def clock(text: str) -> tuple[int, bool, int, int] | None:
    """Minutes after midnight in New York, whether the zone is printed, and where the time stands."""
    for m in CLOCK.finditer(text):
        a = text[max(m.start() - 260, 0) : m.start()]
        if not CALL.search(a) or REPLAY.search(a[-90:]):
            continue
        if m[5]:
            h, mn = 12, 0
        else:
            h, mn = int(m[1]), int(m[2] or 0)
            if not 1 <= h <= 12 or mn > 59:
                continue
            h = h % 12 + (12 if m[3].lower() == "p" else 0)
        z = (m[6] or "")[:1].lower()
        t = h * 60 + mn + SHIFT.get(z, 0)
        if 6 * 60 <= t <= 21 * 60:
            return t, bool(z), m.start(), m.end()
    return None


def _day(text: str, a: int, z: int, filed: datetime) -> date | None:
    """The day nearest to the time in the text, by date or by word; None: neither."""
    near, at, best = text[max(a - 200, 0) : z + 150], min(a, 200), []
    for m in DATE.finditer(near):
        for y in (filed.year, filed.year + 1):
            try:
                d = date(y, MONTH.index(m[1].lower()[:3]) + 1, int(m[2]))
            except ValueError:
                continue
            if -3 <= (d - filed.date()).days <= 60:
                best.append((abs(m.start() - at), d, "date"))
    for m in WORD.finditer(near):
        best.append((abs(m.start() - at), filed.date() + timedelta(days=bool(m[1])), "word"))
    return min(best)[1] if best else None


def call(text: str, at: datetime) -> tuple[datetime | None, bool]:
    """When the call of a release accepted ``at`` starts, and whether zone and day are printed."""
    if not (c := clock(text)):
        return None, False
    filed = at.astimezone(NY).replace(tzinfo=None)
    day = _day(text, c[2], c[3], filed)
    guess = day is None
    if guess:  # the next such time
        day = filed.date() + timedelta(days=0 if c[0] > filed.hour * 60 + filed.minute else 1)
        while day.weekday() > 4:
            day += timedelta(days=1)
    return datetime(day.year, day.month, day.day) + timedelta(minutes=c[0]), c[1] and not guess


# --------------------------------------------------------------------------- the cash flow statement

LINE = re.compile(r"^[\s$()%\d,.\-\u2013\u2014*]+$")
VALUE = re.compile(r"(\()?\s*\$?\s*(\()?\s*(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+)")
ROW = re.compile(r"^(.*?[a-z)%.,:*]\)?)\s+([$(\s]*[\d.].*)$", re.S)
WORDS = re.compile(r"[a-z]{3,}")


def _labels(t: str) -> int:
    """How many different rows with two numbers and more the text's tables have. The numbers follow on the same line or on the
    next ones."""
    out, label, n = set(), None, 0

    def done() -> None:
        if label is not None and n >= 2 and 1 <= len(w := WORDS.findall(label)) <= 8:
            out.add(" ".join(w))

    for ln in t.split("\n"):
        if LINE.match(ln) or not ln.strip():
            n += len(VALUE.findall(ln)) if label is not None else 0
            continue
        done()
        m = ROW.match(ln)
        label, n = (m[1], len(VALUE.findall(m[2]))) if m and LINE.match(m[2]) else (ln, 0)
        if len(label) > 140:
            label = None
    done()
    return len(out)


def table(text: str) -> bool | None:
    """Whether a release has a cash flow statement; None if it is cut off or has hardly any table."""
    text = text[:120_000]
    t = text.lower().replace("\u2019", "'")
    if "operating activities" in t and "cash flow" in t:
        return True
    return False if len(text) < TABLE_CHARS and _labels(t) >= TABLE_LABELS else None


def read(accn: str, cik: str, at: datetime, submission: bytes) -> Release:
    """``at``: when it was accepted. A filing without a release says nothing."""
    doc = exhibit(submission)
    return of_text(accn, cik, at, text(doc) if doc else "")


def of_text(accn: str, cik: str, at: datetime, t: str) -> Release:
    start, sure = call(t, at) if len(t) >= LEAST_CHARS else (None, False)
    return Release(accn, cik, at, start, sure, table(t) if t else None)
