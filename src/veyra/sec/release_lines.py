"""The figures printed in earnings releases: one row per table line and pair of columns.

A release (EX-99 of an 8-K with item 2.02) is public up to 16 sessions before the 10-Q, and its last
pages hold the balance sheet, the cash flow statement, segments and other tables. ``sec.text`` keeps
its text; reading that text takes minutes for twelve years, and every idea that wants one line of it
would read all of it again. Here it is read once into ``clean/sec/text/release_lines/<year>.parquet``
(year of filing).

**A row** is two neighbouring numbers of a line, mostly this year's and last year's: ``Inventories 40,440
39,271`` is ``item`` inventory, ``value`` 40440, ``prior`` 39271. A line with four numbers (quarter, year
to date) gives three pairs, ``pair`` 0 to 2; the middle one compares nothing. Numbers in percent are
paired among themselves (``percent``). A dash is 0. Values are **as printed**: ``unit`` is what the headings say they are
in (1000 for "in thousands"), null when nothing does; counts of shares and amounts per share often have another.

**Everything comes from the text of the one release**, so a row holds nothing that was not public when
the release was, and no later knowledge: no number is compared here with what was filed before or after. What the
headings above say is in ``quarters`` (months covered / 3; 0 for a balance), ``period`` and ``prior_period``
(the ends of the two columns) and ``unit``. ``checked`` says how far to trust that:

- ``headings``: the headings give the periods of both columns, a year apart (flows) or at least two
  months (balances), and the unit;
- ``periods``: the same without the unit;
- ``no``: the headings do not settle which columns these are.

A line can still be another one than its name says (operating cash flow "before changes in working
capital"), or the wrong columns. So **check when you use it**: ``research.released`` takes a number only when the
one beside it is the number known for the earlier period, from the 10-Q or the release of a year ago.

**Items**: ``ITEMS`` (by the line's name), ``segment`` (every line of a table of segments) and
``guidance`` (of a table of the company's outlook: the two numbers are then mostly a range), both with the
line's name in ``label``. ``table`` is the kind of table it stands in, by the last heading that names one.

**Dates**: ``filed``, ``accepted`` and ``known`` as in the table of texts; the rule is that of EDGAR's acceptance
(``research.timing``).

**Daily use**: ``parse(text)`` reads one release in about 12 ms, the 300 of a busy
morning in 4 seconds; ``frame`` makes the table of any rows of
``sec.text.sections``; ``build`` adds to a year's file the releases that are not in it yet.
"""

from __future__ import annotations

import logging
import re
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

import polars as pl

from veyra.sec import text as T

log = logging.getLogger(__name__)

FOLDER = T.CLEAN / "release_lines"
SCHEMA = {
    "cik": pl.String, "accn": pl.String, "filed": pl.Date, "accepted": pl.Datetime("us", "UTC"),
    "known": pl.Date, "item": pl.String, "table": pl.String, "label": pl.String, "line": pl.Int32,
    "pair": pl.Int8, "percent": pl.Boolean, "value": pl.Float64, "prior": pl.Float64, "decimals": pl.Int8,
    "digits": pl.Int8, "unit": pl.Float64, "quarters": pl.Int8, "period": pl.Date, "prior_period": pl.Date,
    "checked": pl.String,
}  # fmt: skip
OWN = tuple(SCHEMA)[5:]  # what ``parse`` gives
SORTED = ("item", "cik", "accepted", "accn", "line", "percent", "pair")  # (an item is read by itself)
MAX_LINES = 60  # of a release's segment and guidance tables each
MAX_LABEL = 160  # a longer line is a sentence
MAX_PAIRS = 5

# --------------------------------------------------------------------------- names of lines

_NET_CASH = r"(net )?cash( flows?| and cash equivalents)?( (?!investing|financing|operating)\w+){0,7} "
_END = r"( \w+){0,5}"
# on the label in small letters without signs; the first that fits gives the name
ITEMS: list[tuple[str, str]] = [
    # cash flow statement
    ("cfo", rf"(?!net (income|earnings|loss)|.*(non cash|discontinued operations|adjustments? to)).*\b{_NET_CASH}operating activities( \w+){{0,6}}"
            r"|(net )?cash( flows?)?( provided| generated| used| from| by| in| for){1,4} operations( \w+){0,2}"),
    ("cfi", rf"{_NET_CASH}investing activities{_END}"),
    ("cff", rf"{_NET_CASH}financing activities{_END}"),
    ("free_cash_flow", r"(adjusted |non gaap )?free cash flow( non gaap)?"),
    ("capex", r"(less |net )?((purchases?|acquisitions?|additions?|payments?|investments?|expenditures?)"
              r"( of| to| for| in)? )?(capital expenditures?|property( and| plant| equipment| premises).*|fixed assets"
              r"|premises and equipment.*|capital spending)"),
    ("buybacks", r"(payments? for |cash paid for )?(the )?(share |stock )?(repurchases?|purchases?|acquisitions?|buybacks?)"
                 r" of( the company s| our| company)?( class a)?( common| treasury| ordinary| capital)?( stock| shares).*|(share|stock) (repurchases?|buybacks?)"),
    ("dividends", r"(cash |common |payments? of )*(stock )?dividends? paid.*|payments? of .{0,20}dividends?.*|dividends to .*(share|stock)holders"),
    ("debt_repaid", r"(principal )?(repayments?|payments?|retirement|redemption)( of| on| under)? .{0,40}(debt|borrowings?|notes?|term loans?|credit facility|revolver|credit agreement).*"),
    ("debt_raised", r"(net )?(proceeds|borrowings?)( from| of| on| under)? .{0,40}(debt|borrowings?|notes?|term loans?|credit facility|revolver|credit agreement).*"),
    ("stock_comp", r"(non cash )?(stock|share|equity) based (compensation|payments?)( \w+){0,2}"),
    ("depreciation", r"depreciation( depletion)?( and)?( amortization)?( \w+){0,3}"),
    ("taxes_paid", r"(cash paid for |net cash paid for )?income tax(es)?( paid| payments)( \w+){0,4}|cash (paid for )?(income )?taxes( paid)?|cash paid.{0,20}taxes.*"),
    ("interest_paid", r"cash paid.{0,20}interest.*|(cash )?interest paid( \w+){0,4}"),
    ("acquisitions", r"(payments? for |cash paid for |purchases? of )?(business(es)? )?(acquisitions?|business combinations?|acquisition of business(es)?)( net of cash acquired| of businesses?)*( \w+){0,4}"),
    # balance sheet
    ("cash", r"(total )?cash( and)?( cash)? (and )?equivalents?( and (short term investments|marketable securities|restricted cash))?|(total )?cash and (short term )?investments"),
    ("receivables", r"(net )?(trade |accounts |customer |other |notes |and )*receivables?( net| trade| less| allowance)*( \w+){0,5}"),
    ("inventory", r"(total |net )?(merchandise )?inventor(y|ies)( net)?( \w+){0,3}"),
    ("contract_assets", r"(total )?(contract assets|(costs and estimated earnings|unbilled) .*|unbilled receivables?)( \w+){0,2}"),
    ("current_assets", r"total current assets"),
    ("assets", r"total( consolidated)? assets"),
    ("goodwill", r"goodwill( net)?"),
    ("payables", r"(total )?(trade )?accounts payable( trade| and accrued .*)?( \w+){0,2}"),
    ("accrued", r"(other )?accrued (expenses|liabilities|compensation.*)( and other.*)?"),
    ("deferred_revenue", r"(total |current |short term |long term |non ?current )*(deferred (revenues?|income|maintenance.*)|unearned (revenues?|income|premiums)|contract liabilit(y|ies)|customer (deposits|advances))( net| current| non ?current| long term| less| portion| of| and| customer| deposits| advances| other)*"),
    ("current_liabilities", r"total current liabilities"),
    ("debt", r"total debt|(total )?long term debt( net| less| excluding| including| current| portion| of| maturities| and| obligations)*"),
    ("liabilities", r"total liabilities"),
    ("equity", r"total .{0,40}(share|stock)holders?( s)? (equity|deficit|investment)( \w+){0,2}|total (equity|shareowners equity)"),
    # income statement
    ("revenue", r"(total )?(net )?(operating )?(revenues?|sales)( net)?|total net (revenues?|sales)|net sales and revenues?"),
    ("gross_profit", r"(gaap )?gross (profit|margin)( gaap)?"),
    ("adj_gross_margin", r"(non gaap|adjusted) gross (profit|margin)( \w+){0,2}"),
    ("rnd", r"research( and| product)* development( \w+){0,3}"),
    ("sga", r"selling( general)?( and)?( marketing)?( general)?( and)? administrative( \w+){0,2}"),
    ("op_income", r"(gaap )?(operating (income|profit|earnings|loss)|(income|earnings|loss|profit)( loss| income)? from operations)( loss| income)?( gaap)?"),
    ("adj_op_income", r"(non gaap|adjusted) (operating (income|profit|earnings)|(income|earnings) from operations)( \w+){0,2}"),
    ("adj_ebitda", r"(consolidated |total )?adjusted ebitda( \w+){0,2}"),
    ("net_income", r"(gaap |consolidated )?net (income|earnings|loss)( loss| income| earnings)?( gaap)?( attributable to .*| available to .*)?"),
    ("adj_net_income", r"(non gaap|adjusted) net (income|earnings)( loss)?( \w+){0,3}"),
    ("restructuring", r"restructuring.*"),
    ("impairment", r".{0,40}impairments?( of .*| charges?)?"),
    ("tax_rate", r"effective (income )?tax rate( \w+){0,2}"),
    ("eps", r"(gaap )?(diluted (net )?(earnings|income|loss|eps).*|(net )?(income|earnings|loss)( loss)? per (common |ordinary )?(share|stock).{0,10} diluted.*|diluted)"),
    ("shares", r"(weighted average .*|average .*)?(diluted|assuming dilution|fully diluted).*shares.*|(weighted average|average) .*shares.*(diluted|assuming dilution).*"),
    ("shares_basic", r"(basic .*(weighted )?average .*shares.*|(weighted )?average .*shares.*basic.*)"),
    # measures of the business
    ("backlog", r".{0,40}\b(backlog|remaining performance obligations?|rpo)\b.{0,40}"),
    ("orders", r"(total |net |new )*(orders|bookings|new awards|net new orders|order intake|net bookings)( received| \w+){0,2}"),
    ("book_to_bill", r"book to bill.*"),
    ("comparable_sales", r".{0,30}(comparable|same) (store|restaurant|club|company|center|property|facility)?.{0,12}(sales|revenues?|noi).{0,30}"),
    ("stores", r".{0,30}(number of )?(stores|restaurants|locations|clubs|branches|centers)( open)?( at)?( the)?( end)?( of)?( the)?( period| year| quarter)?"),
    ("headcount", r"(total |number of |full time |full time equivalent )*(employees|headcount|associates|ftes?)( \w+){0,4}"),
    ("customers", r"(total |number of |active |end of period |ending )*(customers|subscribers|members|memberships|accounts)( \w+){0,4}"),
    # banks and insurers
    ("net_interest_margin", r"net (interest margin|yield on .*)( \w+){0,5}"),
    ("nonperforming", r"(total )?non ?performing (assets|loans)( \w+){0,2}"),
    ("charge_offs", r"(total )?net (loan )?(charge ?offs?|recoveries)( \w+){0,2}"),
    ("loss_provision", r"provision( reversal| benefit| recovery| credit)* for (loan|credit|loan and lease|loan and credit)( and \w+)? losses.*"),
    ("loss_allowance", r"(total )?allowance for (loan|credit|loan and lease).{0,10} losses( \w+){0,2}"),
    ("loans", r"(total |net |gross )*loans( and leases)?( net| gross| held for investment)*( of .*)?"),
    ("deposits", r"total deposits"),
    ("combined_ratio", r"(gaap |consolidated |total )?combined ratio( \w+){0,2}"),
]  # fmt: skip
_ITEMS = [(name, re.compile(rx)) for name, rx in ITEMS]
NAMES = (*(n for n, _ in ITEMS), "segment", "guidance")
# kinds of tables, by a heading
_TABLES = [
    ("balance", re.compile(r"balance sheet|statements? of (financial )?(position|condition)|financial position", re.I)),
    ("cash_flow", re.compile(r"(statements?|summary|reconciliation) of .{0,40}cash flows?|cash flows? statements?|^cash flows?|cash flows from operating", re.I)),
    ("segment", re.compile(r"\bsegments?\b|by (business|division|geograph)", re.I)),
    ("guidance", re.compile(r"\b(guidance|outlook)\b", re.I)),
    ("bank", re.compile(r"asset quality|credit quality|average balances?|loan portfolio|nonperforming", re.I)),
    ("income", re.compile(r"statements? of .{0,40}(income|operations|earnings|loss)|income statements?", re.I)),
    ("other", re.compile(r"reconciliation|non.?gaap|(selected|supplement|key|operating|statistical) .{0,30}(data|information|metrics|statistics|highlights)", re.I)),
]  # fmt: skip


@lru_cache(maxsize=200_000)
def item_of(label: str) -> str | None:
    """The item a line's name stands for."""
    x = re.sub(r"\([\divx,]*\)", " ", label.lower()).replace("&", " and ")
    x = " ".join(re.sub(r"[^a-z]+", " ", x).split())
    if not x or len(x) > MAX_LABEL:
        return None
    return next((name for name, rx in _ITEMS if rx.fullmatch(x)), None)


# --------------------------------------------------------------------------- numbers and headings

_SIGNS = re.compile(r"[\d.,()$%—–−*\-€£¥]+|n/?[am]|nmf?|bps|to|us\$", re.I)
_DIGIT = re.compile(r"\d")
_VALUE = re.compile(r"\d[\d,]*(?:\.\d+)?|\.\d+")
_DASH = frozenset("—–−-")
_UNIT = re.compile(r"\bin\s+(?:[a-z.$]+\s+)?(thousands|millions|billions)|\((?:000.?s?|\$000.?s?)(?: omitted)?\)|\b(thousands|millions) of\b|000.?s omitted", re.I)
UNITS = {"thousands": 1e3, "millions": 1e6, "billions": 1e9}
_MONTHS = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}
_MONTH = r"\b(jan|feb|mar|apr|may|june?|july?|aug|sept?|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b"
_WHEN = re.compile(_MONTH, re.I)
_YEAR = re.compile(r"(?<![\d,.$])((?:19|20)\d\d)(?![\d,.]\d)")
# a day (with its year or not), 9/30/2022, or a year alone
_DATED = re.compile(_MONTH + r"(?:\s*,?\s*((?:19|20)\d\d)\b)?|\b(\d{1,2})/(\d{1,2})/((?:20)?\d\d)\b|" + _YEAR.pattern, re.I)
_COUNT = {w: n for n, ws in {1: ("three", "3", "thirteen", "13", "twelve weeks", "12 weeks", "fourteen", "14"),
                             2: ("six", "6", "twenty-six", "26", "twenty six"), 3: ("nine", "9", "thirty-nine", "39", "thirty nine"),
                             4: ("twelve", "12", "fifty-two", "52", "fifty two", "fifty-three", "53")}.items() for w in ws}  # fmt: skip
_SPAN = re.compile(r"\b(three|six|nine|twelve|3|6|9|12|thirteen|fourteen|13|14|twenty[- ]six|26|thirty[- ]nine|39|fifty[- ](?:two|three)|52|53)"
                   r"[- ]+(months?|weeks?)|\b(quarters?)\b|\b(?:fiscal |full |for the )?(years?) (?:ended|ending)\b|\b(year[- ]to[- ]date)\b", re.I)  # fmt: skip


def numbers(words: list[str]) -> list[tuple[float | None, int, int, bool]]:
    """(value, decimals, digits, in percent) of the numbers in the words behind a line's name.
    Brackets and a minus are a negative number, a dash is 0, n/a is None."""
    out: list[tuple[float | None, int, int, bool]] = []
    minus = False
    for w in words:
        m = _VALUE.search(w)
        if m:
            x = m.group().replace(",", "")
            whole, _, part = x.partition(".")
            v = float(x)
            if minus or "(" in w[: m.start()] or _DASH & set(w[: m.start()]):
                v = -v
            out.append((v, len(part), len(whole) + len(part), "%" in w or "bps" in w.lower()))
            minus = False
        elif "%" in w or w.lower() == "bps":
            if out:
                out[-1] = (*out[-1][:3], True)
        elif _DASH & set(w):
            out.append((0.0, 0, 1, False))
            minus = False
        elif "(" in w:
            minus = True
        elif w[0] in "nN":
            out.append((None, 0, 0, False))
    return out


class Headings:
    """What the lines above a table say about its columns."""

    def __init__(self) -> None:
        self.table: str | None = None
        self.unit: float | None = None
        self.spans: list[int] = []
        self.days: list[tuple[int, int]] = []  # (month, day), in the order they stand
        self.years: list[int] = []
        self._new: dict = {}

    def row(self) -> None:
        """A line of the table came: the block of headings above it is complete."""
        new = self._new
        if not new:
            return
        if "days" in new or "years" in new:
            # (the years may stand over the months, each in a block of its own)
            self.days, self.years = new.get("days", []), new.get("years", [])
            self.spans = new.get("spans", [])
        else:
            self.spans = new["spans"]
        self._new = {}

    def read(self, line: str) -> None:
        for name, rx in _TABLES:
            if rx.search(line):
                self.table = name
                break
        if m := _UNIT.search(line):
            self.unit = UNITS.get((m.group(1) or m.group(2) or "thousands").lower(), 1e3)
        if len(line) > 140:
            return
        new = self._new
        for m in _DATED.finditer(line):
            if m.group(1):
                new.setdefault("days", []).append((_MONTHS[m.group(1)[:3].lower()], int(m.group(2))))
            elif m.group(4):
                new.setdefault("days", []).append((int(m.group(4)), int(m.group(5))))
            if y := m.group(3) or m.group(6) or m.group(7):
                new.setdefault("years", []).append(int(y) + (2000 if len(y) == 2 else 0))
        for m in _SPAN.finditer(line):
            n = 1 if m.group(3) else 4 if m.group(4) else 0
            if m.group(1):
                w = m.group(1).lower()
                n = _COUNT.get(f"{w} weeks") if m.group(2).lower().startswith("week") and w in ("12", "twelve") else _COUNT.get(w)
            if n:  # (the year to date: how many quarters is not said)
                new.setdefault("spans", []).append(n)

    def column(self, k: int, n: int) -> tuple[date | None, int | None]:
        """(period's end, quarters) of column ``k`` of ``n``; None where the headings do not say."""
        span = None
        if self.spans:
            s = self.spans
            if len(s) == 1:
                span = s[0]
            elif n % len(s) == 0:
                span = s[k * len(s) // n]
        days = self.days
        if len(self.years) != n or not days or n % len(days):
            return None, span
        return _day(*days[k * len(days) // n], self.years[k]), span


def _day(m: int, d: int, y: int) -> date | None:
    try:
        return date(y, m, d)
    except ValueError:
        return None


# --------------------------------------------------------------------------- one release


def _split(line: str) -> tuple[str, list[str]]:
    """(name, the words of its numbers) of a line: what stands at its end and is number or sign."""
    words = line.split()
    i = len(words)
    while i and _SIGNS.fullmatch(words[i - 1]):
        i -= 1
    tail = words[i:]
    while tail and tail[0].lower() == "to":  # ("compared to 12 11")
        tail, i = tail[1:], i + 1
    return " ".join(words[:i]), tail


def _count(words: list[str]) -> int:
    return sum(1 for w in words if _DIGIT.search(w) or _DASH & set(w))


def rows(text: str):
    """(number of the line, name, words of the numbers) of each line of a table, and (number, line,
    None) of each other line. Numbers that follow on lines of their own belong to the name above."""
    lines = text.split("\n")
    i, n = 0, len(lines)
    while i < n:
        line = lines[i].strip()
        at, i = i, i + 1
        if not line:
            continue
        if len(line) > 400:
            yield at, line, None
            continue
        name, words = _split(line)
        while i < n and len(words) < 60:  # cells on lines of their own
            more, tail = _split(lines[i]) if len(lines[i]) < 120 else ("x", [])
            if more or not tail:
                break
            words = words + tail
            i += 1
        if name and _count(words) >= 1 and not _is_heading(name, words):
            yield at, name, words
        else:
            yield at, " ".join([name, *words]), None


def _is_heading(name: str, words: list[str]) -> bool:
    """Whether the numbers are years or days: ``December 31, 2022 2021``."""
    got = [w.strip("(),*$") for w in words if _DIGIT.search(w)]
    if got and all(_YEAR.fullmatch(w) or (len(w) <= 2 and w.isdigit()) for w in got):
        return any(_YEAR.fullmatch(w) for w in got) or bool(_WHEN.search(f"{name} {got[0]}"))
    return bool(_WHEN.match(name)) and len(name) < 40


def parse(text: str) -> list[tuple]:
    """The rows of one release, in the order of ``OWN``."""
    head, out, above, taken = Headings(), [], "", {"segment": 0, "guidance": 0}
    for at, name, words in rows(text or ""):
        if words is None:
            head.read(name)
            above = name
            continue
        head.row()
        label = name.strip(" :•*-–—.")
        item = item_of(label)
        if item is None and above and len(above) < 80:  # a name over two lines
            both = item_of(f"{above} {label}")
            item = both if both in ("cfo", "cfi", "cff") else None
        above = ""
        if item is None and head.table in taken and taken[head.table] < MAX_LINES:
            item = head.table
        if item is None or len(label) > MAX_LABEL:
            continue
        if item in taken:
            taken[item] += 1
        vals = numbers(words)
        n = len(vals)
        for percent in (False, True):
            cols = [k for k in range(n) if vals[k][3] == percent]
            for q, (a, b) in enumerate(zip(cols, cols[1:], strict=False)):
                if q >= MAX_PAIRS or vals[a][0] is None or vals[b][0] is None:
                    continue
                out.append((item, head.table, label, at, q, percent, vals[a][0], vals[b][0], vals[b][1], vals[b][2],
                            *_columns(head, a, b, n, cols)))  # fmt: skip
    return out


def _columns(head: Headings, a: int, b: int, n: int, cols: list[int]) -> tuple:
    """(unit, quarters, period, prior period, checked) of the columns ``a`` and ``b``."""
    one, two = head.column(a, n), head.column(b, n)
    if one[0] is None and len(cols) < n:  # (columns of changes in percent have no date)
        one, two = head.column(cols.index(a), len(cols)), head.column(cols.index(b), len(cols))
    span = one[1] if one[1] == two[1] else None
    if head.table == "balance":
        span = 0
    ok = False
    if one[0] and two[0]:
        gap = (one[0] - two[0]).days
        ok = 55 < gap < 400 if span == 0 else span is not None and 350 < gap < 380
    how = ("headings" if head.unit else "periods") if ok else "no"
    return head.unit, span, one[0], two[0], how


# --------------------------------------------------------------------------- tables


def frame(releases: pl.DataFrame) -> pl.DataFrame:
    """The table of some rows of ``sec.text.sections`` (``cik``, ``accn``, ``filed``, ``accepted``,
    ``known``, ``text``): a day's new ones, or a year's."""
    got = {c: [] for c in ("accn", *OWN)}
    for accn, text in zip(releases["accn"], releases["text"], strict=True):
        for r in parse(text):
            got["accn"].append(accn)
            for c, v in zip(OWN, r, strict=True):
                got[c].append(v)
    x = pl.DataFrame(got, schema={c: SCHEMA[c] for c in got})
    who = releases.select("cik", "accn", "filed", "accepted", "known").unique("accn")
    return x.join(who, on="accn").select(list(SCHEMA)).sort(*SORTED)


def path(year: int) -> Path:
    return FOLDER / f"{year}.parquet"


def _done(year: int) -> pl.DataFrame | None:
    return pl.read_parquet(path(year)) if path(year).exists() else None


def _part(args: tuple[str, list[str]]) -> pl.DataFrame:
    """A worker's share: the releases of some companies of one file of texts."""
    f, accns = args
    x = pl.scan_parquet(f).filter(pl.col("accn").is_in(accns) & (pl.col("section") == "EX-99"))
    return frame(x.select("cik", "accn", "filed", "accepted", "known", "text").collect())


def build(years: list[int], rebuild: bool = False, workers: int = 4, chunk: int = 600) -> dict[int, int]:
    """The files of ``years``: every release of ``sec.text.sections`` that is not in them yet, or all
    with ``rebuild``. A release without a single line that is known here is read again each time,
    which costs nothing. Returns the number of releases read for each year."""
    out, t0 = {}, time.monotonic()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for year in years:
            f = T._part_path("sections", year, "8-K")
            if not f.exists():
                continue
            old = None if rebuild else _done(year)
            accns = pl.scan_parquet(f).filter(pl.col("section") == "EX-99").select("accn").collect()["accn"]
            if old is not None:
                accns = accns.filter(~accns.is_in(old["accn"].unique().implode()))
            parts = [(str(f), accns[i : i + chunk].to_list()) for i in range(0, len(accns), chunk)]
            new = list(ex.map(_part, parts))
            x = pl.concat([*([old] if old is not None else []), *new]) if new or old is not None else pl.DataFrame(schema=SCHEMA)
            T._write(x.sort(*SORTED), path(year), row_group_size=50_000)
            out[year] = len(accns)
            log.info("release lines: %d: %d releases read, %d rows (%.0fs)", year, len(accns), x.height, time.monotonic() - t0)
    return out


def of_day(day: date) -> pl.DataFrame:
    """The rows of the releases filed on ``day`` or the day before, from the table of texts, without
    a file: for the morning."""
    f = T._part_path("sections", day.year, "8-K")
    files = [f] if day.month > 1 or day.day > 1 else [T._part_path("sections", day.year - 1, "8-K"), f]
    x = pl.scan_parquet([g for g in files if g.exists()]).filter(
        pl.col("filed").is_between(day - timedelta(days=1), day) & (pl.col("section") == "EX-99"))  # fmt: skip
    return frame(x.select("cik", "accn", "filed", "accepted", "known", "text").collect())
