"""Congressional stock trades: periodic transaction reports (PTRs) of Senators and House
members, point in time.

**Legal notice.** Every report is subject to 5 U.S.C. app. 105(c) (Ethics in Government
Act), quoted on the eFD search page and the House Clerk's site: it is unlawful to obtain or
use a report "for any commercial purpose, other than by news and communications media for
dissemination to the general public". Keep this data to private research and check with
counsel before any commercial or fund use.

**Senate** (``efdsearch.senate.gov``). The search requires ticking the statutory notice
above (a form POST, which sets a session cookie); the report list then comes from the
site's DataTables endpoint ``/search/report/data/`` (report type 11 = PTR), 100 rows a
request. Electronic PTRs (``/search/view/ptr/<uuid>/``, from 2012) are HTML with a table:
transaction date, owner (Self/Spouse/Joint/Child), ticker, asset name, asset type, type
(Purchase, Sale (Full), Sale (Partial), Exchange), amount range, comment; and the header
"Filed 12/02/2026 @ 11:32 PM". Paper PTRs (``/search/view/paper/<uuid>/``) are scanned GIF
images and are indexed only. Pages are kept gzipped in ``data/raw/alt/gov/congress/senate/``.
The site keeps a Senator's reports only for six years after they leave office, and a
candidate's for one year, so older history of departed Senators is missing (survivorship).

**House** (``disclosures-clerk.house.gov``). A yearly zip ``financial-pdfs/<year>FD.zip``
indexes every financial disclosure filing (member, state-district, filing type, filing
date, document id); PTRs are type ``P``. Their documents are PDFs
(``ptr-pdfs/<year>/<docid>.pdf``): ids starting with 2 are electronic filings (from 2014
or so) whose text can be read; the others are scans. ``house_text`` decrypts (RC4, the
standard empty-user-password handler these PDFs use), inflates and decodes the text of
electronic PTRs with no PDF library; ``parse_house_text`` reads the transactions from it.

**Point in time.** ``known`` is the session after the disclosure (filing) date, never the
transaction date: Senate electronic PTRs carry a filing timestamp, but the search index can
lag it, so we take the next session even for morning filings; the House index has the
filing date only. PTRs are due within 30 days of notice of the trade and at most 45 days
after it (STOCK Act), and late filing is common.

**Tables** (``data/clean/alt/gov/``): ``congress_filings.parquet`` (one row per PTR:
chamber, member, office/state, filing date, doc id, electronic or paper, amendment, parse
status) and ``congress_trades.parquet`` (one row per transaction: chamber, member, filing
date, known, transaction date, owner, ticker, asset name/type, type, amount_low/high,
``security_id`` via the ticker as of the transaction date, else the asset name).
"""

from __future__ import annotations

import hashlib
import logging
import re
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta

import polars as pl
from selectolax.lexbor import LexborHTMLParser as HTMLParser

from veyra import config
from veyra.alt import names as nm
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

RAW = nm.RAW_DIR / "congress"
SENATE_DIR = RAW / "senate"
SENATE_INDEX = SENATE_DIR / "index.parquet"
HOUSE_DIR = RAW / "house"
FILINGS = nm.CLEAN_DIR / "congress_filings.parquet"
TRADES = nm.CLEAN_DIR / "congress_trades.parquet"

EFD = "https://efdsearch.senate.gov"
HOUSE = "https://disclosures-clerk.house.gov/public_disc"

# --------------------------------------------------------------------------------------
# Senate


class Efd:
    """A session on eFD that has acknowledged the statutory notice."""

    def __init__(self, pause: float = 1.0):
        self.c = nm.client()
        self.pause = pause
        r = nm.get(self.c, EFD + "/search/home/")
        tok = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', r.text)
        if tok is None:
            raise RuntimeError("eFD: no agreement form")
        self.c.headers["Referer"] = EFD + "/search/home/"  # Django checks it on HTTPS
        nm.get(
            self.c,
            EFD + "/search/home/",
            method="POST",
            data={"prohibition_agreement": "1", "csrfmiddlewaretoken": tok.group(1)},
        )
        nm.get(self.c, EFD + "/search/")
        self.csrf = self.c.cookies.get("csrftoken") or ""
        self.c.headers.update({"Referer": EFD + "/search/", "X-CSRFToken": self.csrf})

    def close(self):
        self.c.close()

    def search(self, start: int, length: int = 100, report_types: str = "[11]") -> dict:
        data = {
            "start": str(start), "length": str(length), "report_types": report_types,
            "filer_types": "[]", "submitted_start_date": "01/01/2012 00:00:00",
            "submitted_end_date": "", "candidate_state": "", "senator_state": "",
            "office_id": "", "first_name": "", "last_name": "",
            "csrfmiddlewaretoken": self.csrf,
        }  # fmt: skip
        return nm.get(self.c, EFD + "/search/report/data/", method="POST", data=data,
                      pause=self.pause).json()  # fmt: skip

    def page(self, href: str) -> bytes:
        return nm.get(self.c, EFD + href, pause=self.pause).content


def _row(r: list[str]) -> dict:
    href = re.search(r'href="([^"]+)"', r[3])
    title = re.sub(r"<[^>]+>", "", r[3]).strip()
    h = href.group(1) if href else None
    return {
        "first_name": r[0].strip(),
        "last_name": r[1].strip(),
        "office": r[2].strip(),
        "title": title,
        "href": h,
        "doc_id": h.strip("/").split("/")[-1] if h else None,
        "electronic": bool(h and "/view/ptr/" in h),
        "amendment": "Amendment" in title,
        "filing_date": datetime.strptime(r[4].strip(), "%m/%d/%Y").date(),
    }


def senate_index(refresh: bool = True) -> pl.DataFrame:
    """Every Senate PTR listed on eFD (about 25 requests)."""
    if SENATE_INDEX.exists() and not refresh:
        return pl.read_parquet(SENATE_INDEX)
    efd = Efd()
    try:
        first = efd.search(0)
        total = int(first["recordsTotal"])
        rows = [_row(r) for r in first["data"]]
        for start in range(100, total, 100):
            rows += [_row(r) for r in efd.search(start)["data"]]
    finally:
        efd.close()
    df = pl.DataFrame(rows).unique("doc_id", keep="first").sort("filing_date", "doc_id")
    write_parquet_atomic(df, SENATE_INDEX)
    log.info("senate index: %d PTRs (%d electronic)", df.height, df["electronic"].sum())
    return df


def _senate_path(doc_id: str):
    return SENATE_DIR / "ptr" / f"{doc_id}.html.gz"


def senate_download(limit: int | None = None) -> int:
    """Fetch every electronic PTR page not on disk, one request a second."""
    idx = senate_index(refresh=not SENATE_INDEX.exists())
    todo = [
        (d, h)
        for d, h in idx.filter(pl.col("electronic")).select("doc_id", "href").iter_rows()
        if not _senate_path(d).exists()
    ]
    if limit:
        todo = todo[:limit]
    log.info("senate: %d PTR pages to fetch", len(todo))
    if not todo:
        return 0
    efd = Efd()
    n = 0
    try:
        for i, (d, h) in enumerate(todo, 1):
            body = efd.page(h)
            if b"Periodic Transaction Report" not in body:  # session expired: agree again
                efd.close()
                efd = Efd()
                body = efd.page(h)
            nm.write_gz(_senate_path(d), body)
            n += 1
            if i % 100 == 0:
                log.info("senate: %d/%d", i, len(todo))
    finally:
        efd.close()
    return n


_AMT = re.compile(r"\$([\d,]+)")


def amount_range(s: str | None) -> tuple[float | None, float | None]:
    """'$1,001 - $15,000' -> (1001, 15000); 'Over $50,000,000' -> (50000001, None)."""
    if not s:
        return None, None
    v = [float(x.replace(",", "")) for x in _AMT.findall(s)]
    if not v:
        return None, None
    if "over" in s.lower() and len(v) == 1:
        return v[0] + 1, None
    return v[0], v[1] if len(v) > 1 else v[0]


def _txt(node) -> str:
    return re.sub(r"\s+", " ", node.text(separator=" ")).strip() if node is not None else ""


def parse_senate_ptr(body: bytes | str) -> tuple[datetime | None, list[dict]]:
    """Filing time and transactions of an electronic Senate PTR page."""
    html = nm.decode(body) if isinstance(body, bytes) else body
    tree = HTMLParser(html)
    filed = None
    m = re.search(r"Filed\s+(\d{2}/\d{2}/\d{4})\s*@\s*(\d{1,2}:\d{2}\s*[AP]M)", html)
    if m:
        filed = datetime.strptime(f"{m.group(1)} {m.group(2)}", "%m/%d/%Y %I:%M %p")
    rows = []
    for table in tree.css("table"):
        heads = [_txt(th).lower() for th in table.css("thead th")]
        if "transaction date" not in heads:
            continue
        col = {h: i for i, h in enumerate(heads)}
        for tr in table.css("tbody tr"):
            tds = tr.css("td")
            if len(tds) < len(heads):
                continue

            def get(name: str, tds=tds, col=col) -> str | None:
                i = col.get(name)
                if i is None:
                    return None
                v = _txt(tds[i])
                return None if v in ("", "--") else v

            asset_node = tds[col["asset name"]] if "asset name" in col else None
            asset = None
            if asset_node is not None:
                extra = asset_node.css_first("div")
                full = _txt(asset_node)
                asset = full[: len(full) - len(_txt(extra))].strip() if extra is not None else full
            td = get("transaction date")
            lo, hi = amount_range(get("amount"))
            ticker = get("ticker")
            rows.append(
                {
                    "transaction_date": datetime.strptime(td, "%m/%d/%Y").date() if td else None,
                    "owner": get("owner"),
                    "ticker": ticker.split(" ")[0].strip().upper() if ticker else None,
                    "asset_name": asset or None,
                    "asset_type": get("asset type"),
                    "type": get("type"),
                    "amount": get("amount"),
                    "amount_low": lo,
                    "amount_high": hi,
                    "comment": get("comment"),
                }
            )
    return filed, rows


# --------------------------------------------------------------------------------------
# House


def house_index(years: range | None = None, refresh_last: int = 2) -> pl.DataFrame:
    """Every House financial disclosure filing from the yearly index zips (kept on disk;
    the latest ``refresh_last`` years are re-fetched)."""
    years = years or range(2008, date.today().year + 1)
    rows = []
    with nm.client() as c:
        for y in years:
            path = HOUSE_DIR / "index" / f"{y}FD.zip"
            if not path.exists() or y > date.today().year - refresh_last:
                try:
                    body = nm.get(c, f"{HOUSE}/financial-pdfs/{y}FD.zip", pause=1.0).content
                except nm.Gone:
                    continue
                path.parent.mkdir(parents=True, exist_ok=True)
                tmp = path.with_name(path.name + ".tmp")
                tmp.write_bytes(body)
                tmp.replace(path)
            with zipfile.ZipFile(path) as z:
                xml = z.read(f"{y}FD.xml").decode("utf-8-sig")
            for m in re.finditer(r"<Member>(.*?)</Member>", xml, re.S):
                rec = dict(re.findall(r"<(\w+)>([^<]*)</\1>", m.group(1)))
                rows.append(
                    {
                        "prefix": rec.get("Prefix"),
                        "last_name": rec.get("Last"),
                        "first_name": rec.get("First"),
                        "suffix": rec.get("Suffix"),
                        "filing_type": rec.get("FilingType"),
                        "state_district": rec.get("StateDst"),
                        "year": int(rec.get("Year") or y),
                        "filing_date": datetime.strptime(rec["FilingDate"], "%m/%d/%Y").date()
                        if rec.get("FilingDate")
                        else None,
                        "doc_id": rec.get("DocID"),
                    }
                )
    df = pl.DataFrame(rows).unique("doc_id", keep="last")
    return df.sort("filing_date", "doc_id")


def _house_pdf_path(year: int, doc_id: str):
    return HOUSE_DIR / "ptr" / str(year) / f"{doc_id}.pdf"


def house_text(path) -> str:
    """Extracted text of a stored House PTR PDF ('#MISSING' / '#ERROR ...' on failure)."""
    pdf = path.read_bytes()
    if not pdf.startswith(b"%PDF"):
        return "#MISSING"
    try:
        return pdf_text(pdf)
    except Exception as e:  # noqa: BLE001 - reported as a parse status
        return f"#ERROR {e}"


# ---- minimal PDF text extraction (RC4 Standard security handler, FlateDecode, CID fonts)

_PAD = bytes.fromhex("28BF4E5E4E758A4164004E56FFFA01082E2E00B6D0683E802F0CA9FE6453697A")


def _rc4(key: bytes, data: bytes) -> bytes:
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + key[i % len(key)]) & 0xFF
        s[i], s[j] = s[j], s[i]
    out = bytearray(len(data))
    i = j = 0
    for n, b in enumerate(data):
        i = (i + 1) & 0xFF
        j = (j + s[i]) & 0xFF
        s[i], s[j] = s[j], s[i]
        out[n] = b ^ s[(s[i] + s[j]) & 0xFF]
    return bytes(out)


def _file_key(pdf: bytes) -> bytes | None:
    """RC4 key for the empty user password (Algorithm 2, revisions 2-3), or None if the
    file is not encrypted. Raises ValueError for handlers we do not support (AES)."""
    m = re.search(rb"/Encrypt\s+(\d+)\s+0\s+R", pdf)
    if not m:
        return None
    enc = re.search(rb"\n" + m.group(1) + rb"\s+0\s+obj(.*?)endobj", pdf, re.S)
    if not enc:
        raise ValueError("no encryption dictionary")
    d = enc.group(1)
    v = int(re.search(rb"/V\s+(\d+)", d).group(1))
    r = int(re.search(rb"/R\s+(\d+)", d).group(1))
    if v not in (1, 2) or r not in (2, 3):
        raise ValueError(f"unsupported encryption V{v} R{r}")
    length = int(re.search(rb"/Length\s+(\d+)", d).group(1)) // 8 if v == 2 else 5
    o = bytes.fromhex(re.search(rb"/O\s*<([0-9A-Fa-f]+)>", d).group(1).decode())
    p = int(re.search(rb"/P\s+(-?\d+)", d).group(1))
    fid = bytes.fromhex(re.search(rb"/ID\s*\[\s*<([0-9A-Fa-f]+)>", pdf).group(1).decode())
    h = hashlib.md5(_PAD + o + (p & 0xFFFFFFFF).to_bytes(4, "little") + fid).digest()
    if r >= 3:
        for _ in range(50):
            h = hashlib.md5(h[:length]).digest()
    return h[:length]


def _objects(pdf: bytes, key: bytes | None) -> dict[int, tuple[bytes, bytes | None]]:
    """obj number -> (dictionary text, decoded stream or None; None for embedded fonts, which
    hold no text and are most of the bytes to decrypt)."""
    fonts = {int(n) for n in re.findall(rb"/FontFile\d?\s+(\d+)\s+0\s+R", pdf)}
    out = {}
    for m in re.finditer(rb"(?:^|[\r\n])(\d+)\s+(\d+)\s+obj\b", pdf):
        num, gen = int(m.group(1)), int(m.group(2))
        end = pdf.find(b"endobj", m.end())
        body = pdf[m.end() : end if end > 0 else len(pdf)]
        s = body.find(b"stream")
        if s < 0:
            out[num] = (body, None)
            continue
        head = body[:s]
        if num in fonts:
            out[num] = (head, None)
            continue
        start = s + 6
        if body[start : start + 2] == b"\r\n":
            start += 2
        elif body[start : start + 1] in (b"\n", b"\r"):
            start += 1
        lm = re.search(rb"/Length\s+(\d+)(?!\s+\d+\s+R)", head)
        raw = (
            body[start : start + int(lm.group(1))] if lm else body[start : body.rfind(b"endstream")]
        )
        if key is not None:
            ok = hashlib.md5(key + num.to_bytes(3, "little") + gen.to_bytes(2, "little")).digest()
            raw = _rc4(ok[: min(len(key) + 5, 16)], raw)
        data = raw
        if b"FlateDecode" in head:
            try:
                data = zlib.decompressobj().decompress(raw)
            except zlib.error:
                data = None
        out[num] = (head, data)
    return out


def _cmap(data: bytes) -> dict[int, str]:
    m: dict[int, str] = {}

    def uni(h: bytes) -> str:
        b = bytes.fromhex(h.decode())
        return b.decode("utf-16-be", errors="replace")

    for blk in re.findall(rb"beginbfchar(.*?)endbfchar", data, re.S):
        for a, b in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            m[int(a, 16)] = uni(b)
    for blk in re.findall(rb"beginbfrange(.*?)endbfrange", data, re.S):
        for a, b, rest in re.findall(
            rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(\[[^\]]*\]|<[0-9A-Fa-f]+>)", blk
        ):
            lo, hi = int(a, 16), int(b, 16)
            if rest.startswith(b"["):
                for i, h in enumerate(re.findall(rb"<([0-9A-Fa-f]+)>", rest)):
                    m[lo + i] = uni(h)
            else:
                base = int(rest[1:-1], 16)
                width = len(rest) - 2
                for i in range(hi - lo + 1):
                    m[lo + i] = uni(f"{base + i:0{width}X}".encode())
    return m


def _lit(s: bytes) -> bytes:
    """Decode a PDF literal string body (escapes)."""
    out = bytearray()
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == 0x5C and i + 1 < len(s):  # backslash
            n = s[i + 1]
            if 0x30 <= n <= 0x37:
                j = i + 1
                while j < len(s) and j < i + 4 and 0x30 <= s[j] <= 0x37:
                    j += 1
                out.append(int(s[i + 1 : j], 8) & 0xFF)
                i = j
                continue
            out.append({ord("n"): 10, ord("r"): 13, ord("t"): 9, ord("b"): 8,
                        ord("f"): 12}.get(n, n))  # fmt: skip
            i += 2
            continue
        out.append(ch)
        i += 1
    return bytes(out)


_NUM = rb"(?:-|(?<![\d.-]))[\d.]+"  # a match cannot start inside a number: not tried there
_TOK = re.compile(
    rb"/([A-Za-z0-9_.#+-]+)\s+[\d.]+\s+Tf|<([0-9A-Fa-f\s]*)>|\(((?:\\.|[^\\)])*)\)|"
    rb"(" + _NUM + rb")\s+(-?[\d.]+)\s+T[dD]|(T\*|')|(ET)|"
    rb"(" + _NUM + rb"\s+(?:-?[\d.]+\s+){4})(-?[\d.]+)\s+Tm",
    re.S,
)


def _glyph(cmap: dict[int, str] | None, code: int, cid: bool) -> str:
    """Unicode of a character code. The House PDFs embed TrueType subsets whose ToUnicode
    maps cover only the form's own text; the filled-in values use glyph ids of the standard
    Macintosh glyph order, where glyph 3 is the space and ids 3-97 are ASCII 32-126 (the
    maps present agree: <0033> -> P)."""
    if cmap and code in cmap:
        return cmap[code]
    if cid:
        return chr(code + 29) if 3 <= code <= 97 else ""
    return chr(code) if 32 <= code < 256 else ""


def pdf_text(pdf: bytes) -> str:
    """Text of a simple PDF in content order, one line per text line (new line on
    Td/TD/T*/Tm moves that change the vertical position)."""
    key = _file_key(pdf)
    objs = _objects(pdf, key)
    font_cache: dict[int, tuple[dict[int, str] | None, bool]] = {}

    def font(ref: int) -> tuple[dict[int, str] | None, bool]:
        if ref not in font_cache:
            head = objs.get(ref, (b"", None))[0]
            tu = re.search(rb"/ToUnicode\s+(\d+)\s+0\s+R", head)
            cm = objs.get(int(tu.group(1)), (b"", None))[1] if tu else None
            font_cache[ref] = (_cmap(cm) if cm else None, b"Identity" in head or b"Type0" in head)
        return font_cache[ref]

    def resources(head: bytes) -> dict[str, tuple[dict[int, str] | None, bool]]:
        m = re.search(rb"/Resources\s+(\d+)\s+0\s+R", head)
        res = objs.get(int(m.group(1)), (b"", None))[0] if m else head
        fm = re.search(rb"/Font\s*<<(.*?)>>", res, re.S)
        if fm is None:
            fr = re.search(rb"/Font\s+(\d+)\s+0\s+R", res)
            body = objs.get(int(fr.group(1)), (b"", None))[0] if fr else b""
        else:
            body = fm.group(1)
        return {
            n.decode(): font(int(r))
            for n, r in re.findall(rb"/([^\s/<>\[\]()]+)\s+(\d+)\s+0\s+R", body)
        }

    def forms(head: bytes, content: bytes, depth: int = 0) -> list[tuple[bytes, dict]]:
        """Form XObjects drawn by ``content`` (``/Name Do``), with their own fonts. The
        House PDFs from 2022 put the whole page in one form."""
        m = re.search(rb"/Resources\s+(\d+)\s+0\s+R", head)
        res = objs.get(int(m.group(1)), (b"", None))[0] if m else head
        xm = re.search(rb"/XObject\s*<<(.*?)>>", res, re.S)
        if xm is None or depth > 3:
            return []
        refs = {n: int(r) for n, r in re.findall(rb"/([^\s/<>\[\]()]+)\s+(\d+)\s+0\s+R", xm[1])}
        out = []
        for name in re.findall(rb"/([^\s/<>\[\]()]+)\s+Do\b", content):
            xh, xd = objs.get(refs.get(name, -1), (b"", None))
            if xd and b"/Form" in xh:
                out.append((xd, resources(xh)))
                out += forms(xh, xd, depth + 1)
        return out

    pages: list[tuple[bytes, dict]] = []
    for _num, (head, _data) in sorted(objs.items()):
        if b"/Type /Page" in head and b"/Pages" not in head:
            fonts = resources(head)
            for ref in re.findall(rb"/Contents\s+(?:\[)?\s*((?:\d+\s+0\s+R\s*)+)", head):
                for r in re.findall(rb"(\d+)\s+0\s+R", ref):
                    content = objs.get(int(r), (b"", None))[1] or b""
                    pages.append((content, fonts))
                    pages += forms(head, content)
    lines: list[str] = []
    for content, fonts in pages:
        cur: list[str] = []
        fname = None
        for m in _TOK.finditer(content):
            if m.group(1):
                fname = m.group(1).decode()
            elif m.group(2) is not None or m.group(3) is not None:
                raw = (
                    bytes.fromhex(re.sub(rb"\s", b"", m.group(2)).decode())
                    if m.group(2) is not None
                    else _lit(m.group(3))
                )
                cmap, cid = fonts.get(fname, (None, False)) if fname else (None, False)
                if cid:
                    codes = [
                        int.from_bytes(raw[i : i + 2], "big") for i in range(0, len(raw) - 1, 2)
                    ]
                else:
                    codes = list(raw)
                cur.append("".join(_glyph(cmap, c, cid) for c in codes))
            elif m.group(5) is not None:  # Td: new line when moving vertically
                if float(m.group(5)) != 0:
                    lines.append("".join(cur))
                    cur = []
                else:
                    cur.append(" ")
            elif m.group(6) or m.group(7) or m.group(9) is not None:
                lines.append("".join(cur))
                cur = []
        lines.append("".join(cur))
    return "\n".join(x.strip() for x in lines if x.strip())


def house_download(years: range | None = None, workers: int = 1, limit: int | None = None) -> int:
    """Fetch electronic House PTR PDFs not on disk (kept as is: about 70 KB each). One worker
    with a 1 s pause keeps us under one request a second."""
    idx = house_index(years)
    ptr = idx.filter((pl.col("filing_type") == "P") & pl.col("doc_id").str.starts_with("2"))
    todo = [
        (y, d) for y, d in ptr.select("year", "doc_id").iter_rows()
        if not _house_pdf_path(y, d).exists()
    ]  # fmt: skip
    if limit:
        todo = todo[:limit]
    log.info("house: %d electronic PTRs to fetch", len(todo))

    def one(c, y, d) -> bool:
        try:
            pdf = nm.get(c, f"{HOUSE}/ptr-pdfs/{y}/{d}.pdf", pause=1.0).content
        except nm.Gone:
            pdf = b"#MISSING"
        path = _house_pdf_path(y, d)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(pdf)  # PDFs are compressed already
        tmp.replace(path)
        return pdf.startswith(b"%PDF")

    n = 0
    with nm.client() as c, ThreadPoolExecutor(max_workers=workers) as ex:
        for i, ok in enumerate(ex.map(lambda t: one(c, *t), todo), 1):
            n += ok
            if i % 200 == 0:
                log.info("house: %d/%d", i, len(todo))
    return n


_TYPES = {"P": "Purchase", "S": "Sale", "S (partial)": "Sale (Partial)", "E": "Exchange"}
_DATE1 = re.compile(r"^(\d{1,2}/\d{1,2}/\d{4})(?:\s+(\d{1,2}/\d{1,2}/\d{4}))?$")
_OWNERS = {"SP": "Spouse", "DC": "Dependent Child", "JT": "Joint"}
_TICKER = re.compile(r"\(([A-Za-z][A-Za-z0-9.\-/]{0,6})\)")


def _type_line(s: str) -> tuple[str | None, str]:
    """('P', '') for a bare type line; ('P', '02/27/2015 02/27/2015') when dates follow."""
    m = re.match(r"^(P|S \(partial\)|S|E)(?:\s+(.*))?$", s)
    if not m:
        return None, ""
    rest = (m.group(2) or "").strip()
    if rest and not re.match(r"^\d{1,2}/\d{1,2}/\d{4}", rest):
        return None, ""
    return m.group(1), rest


def parse_house_text(text: str) -> list[dict]:
    """Transactions of an electronic House PTR from ``pdf_text`` output. A row is laid out
    as lines: [owner code SP/DC/JT], asset name ("Apple Inc. (AAPL) [ST]"), type (P, S,
    S (partial), E), transaction date, notification date, amount range (possibly split
    over two lines), then optional filing status / subholding / description lines."""
    if not text or text.startswith("#"):
        return []
    lines = [x.strip() for x in text.split("\n") if x.strip()]
    low = [x.lower() for x in lines]
    try:
        start = max(i for i, x in enumerate(low[:80]) if x == "amount") + 1
    except ValueError:
        start = 0
    out = []
    prev_end = start
    i = start
    n = len(lines)
    while i < n:
        tcode, rest = _type_line(lines[i])
        if tcode is None:
            i += 1
            continue
        j = i + 1
        dates = re.findall(r"\d{1,2}/\d{1,2}/\d{4}", rest)
        while len(dates) < 2 and j < n and _DATE1.match(lines[j]):
            dates += re.findall(r"\d{1,2}/\d{1,2}/\d{4}", lines[j])
            j += 1
        if len(dates) < 2 or j >= n:
            i += 1
            continue
        amt = lines[j]
        if not (amt.startswith("$") or "Over" in amt):
            i += 1
            continue
        if amt.endswith("-") and j + 1 < n:
            j += 1
            amt = amt + " " + lines[j]
        seg = lines[prev_end:i]
        owner = "Self"
        codes = [k for k, x in enumerate(seg) if x in _OWNERS]
        if codes:
            owner = _OWNERS[seg[codes[-1]]]
            asset_lines = seg[codes[-1] + 1 :]
        else:
            # walk back over continuation lines such as "(META)" and "[ST]"
            k = len(seg) - 1
            while k > 0 and len(seg) - k < 4 and seg[k][:1] in "([":
                k -= 1
            asset_lines = seg[max(k, 0) :]
        asset = " ".join(asset_lines)
        tk = _TICKER.findall(asset)
        at = re.search(r"\[([A-Z]{2})\]", asset)
        lo, hi = amount_range(amt)
        try:
            tdate = datetime.strptime(dates[0], "%m/%d/%Y").date()
            ndate = datetime.strptime(dates[1], "%m/%d/%Y").date()
        except ValueError:
            i = j + 1
            continue
        out.append(
            {
                "transaction_date": tdate,
                "notification_date": ndate,
                "owner": owner,
                "ticker": tk[-1].upper() if tk else None,
                "asset_name": re.sub(r"\s*\[[A-Z]{2}\]\s*", " ", asset).strip()[:300] or None,
                "asset_type": at.group(1) if at else None,
                "type": _TYPES[tcode],
                "amount": amt,
                "amount_low": lo,
                "amount_high": hi,
            }
        )
        prev_end = j + 1
        i = j + 1
    return out


# --------------------------------------------------------------------------------------
# Build


def _ticker_map() -> pl.DataFrame:
    return pl.read_parquet(
        config.DATA_DIR / "clean" / "ticker_map.parquet",
        columns=["security_id", "ticker", "start_date", "end_date"],
    )


def map_tickers(df: pl.DataFrame, matcher: nm.NameMatcher | None = None) -> pl.DataFrame:
    """``security_id`` from the ticker held on the transaction date (``ticker``), else the
    asset name through the name matcher."""
    tm = _ticker_map()
    t = df.with_row_index("_r").with_columns(
        pl.col("ticker").str.replace_all(r"[/\-]", ".").alias("_tk"),
        pl.coalesce("transaction_date", "filing_date").alias("_on"),
    )
    hit = (
        t.select("_r", "_tk", "_on")
        .drop_nulls()
        .join(tm, left_on="_tk", right_on="ticker")
        .filter(
            (pl.col("_on") >= pl.col("start_date") - timedelta(days=5))
            & (pl.col("_on") <= pl.col("end_date") + timedelta(days=5))
        )
        .sort("end_date", descending=True)
        .unique("_r", keep="first")
        .select("_r", pl.col("security_id"), pl.lit("ticker").alias("match_how"))
    )
    t = t.join(hit, on="_r", how="left")
    miss = t.filter(pl.col("security_id").is_null() & pl.col("asset_name").is_not_null()
                    & pl.col("_on").is_not_null())  # fmt: skip
    if miss.height:
        matcher = matcher or nm.NameMatcher.load()
        ms = matcher.match_many(miss["asset_name"].to_list(), miss["_on"].to_list())
        fill = pl.DataFrame(
            {
                "_r": miss["_r"],
                "_sid": [m.security_id if m else None for m in ms],
                "_how": [("name_" + m.how) if m else None for m in ms],
            },
            schema={"_r": pl.UInt32, "_sid": pl.String, "_how": pl.String},
        )
        t = (
            t.join(fill, on="_r", how="left")
            .with_columns(
                pl.coalesce("security_id", "_sid").alias("security_id"),
                pl.coalesce("match_how", "_how").alias("match_how"),
            )
            .drop("_sid", "_how")
        )
    return t.drop("_r", "_tk", "_on")


def drop_repeats(t: pl.DataFrame) -> pl.DataFrame:
    """``t`` without the trades a member had already reported: an amendment lists the whole
    report again. The first report keeps its rows (identical lines within it are separate
    trades)."""
    key = ["chamber", "member", "owner", "ticker", "asset_name", "type", "transaction_date",
           "amount"]  # fmt: skip
    report = pl.struct("filing_date", "doc_id").rank("dense")
    return t.with_columns(report.alias("_r")).filter(
        pl.col("_r") == pl.col("_r").min().over(key)
    ).drop("_r")  # fmt: skip


def build(matcher: nm.NameMatcher | None = None) -> tuple[pl.DataFrame, pl.DataFrame]:
    filings = []
    trades = []
    if SENATE_INDEX.exists():
        sidx = pl.read_parquet(SENATE_INDEX)
        for r in sidx.iter_rows(named=True):
            status = "paper"
            filed = None
            if r["electronic"]:
                p = _senate_path(r["doc_id"])
                if p.exists():
                    filed, rows = parse_senate_ptr(nm.read_gz(p))
                    status = "parsed" if rows else "empty"
                    for x in rows:
                        trades.append({"chamber": "senate", "doc_id": r["doc_id"],
                                       "member": f"{r['first_name']} {r['last_name']}",
                                       "filing_date": r["filing_date"], **x})  # fmt: skip
                else:
                    status = "not_downloaded"
            filings.append({
                "chamber": "senate", "doc_id": r["doc_id"],
                "member": f"{r['first_name']} {r['last_name']}", "office": r["office"],
                "filing_date": r["filing_date"], "filed_at": filed,
                "electronic": r["electronic"], "amendment": r["amendment"], "status": status,
            })  # fmt: skip
    hidx = house_index(refresh_last=0) if (HOUSE_DIR / "index").exists() else None
    if hidx is not None:
        for r in hidx.filter(pl.col("filing_type") == "P").iter_rows(named=True):
            elec = (r["doc_id"] or "").startswith("2")
            status = "paper"
            if elec:
                p = _house_pdf_path(r["year"], r["doc_id"])
                if p.exists():
                    rows = parse_house_text(house_text(p))
                    status = "parsed" if rows else "empty"
                    member = " ".join(x for x in (r["first_name"], r["last_name"]) if x)
                    for x in rows:
                        trades.append({"chamber": "house", "doc_id": r["doc_id"],
                                       "member": member, "filing_date": r["filing_date"],
                                       **x})  # fmt: skip
                else:
                    status = "not_downloaded"
            filings.append({
                "chamber": "house", "doc_id": r["doc_id"],
                "member": " ".join(x for x in (r["first_name"], r["last_name"]) if x),
                "office": r["state_district"], "filing_date": r["filing_date"],
                "filed_at": None, "electronic": elec, "amendment": None, "status": status,
            })  # fmt: skip
    fdf = nm.add_known(pl.DataFrame(filings, infer_schema_length=None), "filing_date")
    tdf = pl.DataFrame(trades, infer_schema_length=None)
    if tdf.height:
        tdf = nm.add_known(drop_repeats(tdf), "filing_date")
        tdf = map_tickers(tdf, matcher)
        tdf = tdf.with_columns(
            (pl.col("filing_date") - pl.col("transaction_date")).dt.total_days().alias("lag_days")
        ).sort("filing_date", "doc_id")
    write_parquet_atomic(fdf.sort("filing_date", "doc_id"), FILINGS)
    write_parquet_atomic(tdf, TRADES)
    log.info("congress: %d filings, %d transactions", fdf.height, tdf.height)
    return fdf, tdf
