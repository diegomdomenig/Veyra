"""Minimal .xlsx reader on the standard library (zipfile + ElementTree), so the survey files
need no Excel dependency. Reads cell values only (numbers, shared and inline strings,
booleans); formulas come back as their cached values, styles and dates as raw numbers.
"""

from __future__ import annotations

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pr": "http://schemas.openxmlformats.org/package/2006/relationships",
}

Cell = str | float | None


def _col_index(ref: str) -> int:
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1


def _shared_strings(z: zipfile.ZipFile) -> list[str]:
    if "xl/sharedStrings.xml" not in z.namelist():
        return []
    root = ET.fromstring(z.read("xl/sharedStrings.xml"))
    return ["".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")) for si in root]


def sheet_paths(z: zipfile.ZipFile) -> dict[str, str]:
    """Sheet name -> path inside the archive, in workbook order."""
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    target = {r.get("Id"): r.get("Target") for r in rels.findall("pr:Relationship", NS)}
    out = {}
    for s in wb.find("m:sheets", NS):
        t = target[s.get(f"{{{NS['r']}}}id")].lstrip("/")
        out[s.get("name")] = t if t.startswith("xl/") else f"xl/{t}"
    return out


def read_sheets(path: Path, names: list[str] | None = None) -> dict[str, list[list[Cell]]]:
    """Rows of each sheet (all sheets, or ``names``) as lists of cell values."""
    out: dict[str, list[list[Cell]]] = {}
    with zipfile.ZipFile(path) as z:
        sst = _shared_strings(z)
        for name, p in sheet_paths(z).items():
            if names is not None and name not in names:
                continue
            root = ET.fromstring(z.read(p))
            rows = []
            for row in root.iter(f"{{{NS['m']}}}row"):
                vals: dict[int, Cell] = {}
                for c in row.findall("m:c", NS):
                    t = c.get("t")
                    v = c.find("m:v", NS)
                    if t == "inlineStr":
                        val: Cell = "".join(x.text or "" for x in c.iter(f"{{{NS['m']}}}t"))
                    elif v is None or v.text is None:
                        val = None
                    elif t == "s":
                        val = sst[int(v.text)]
                    elif t in ("str", "e"):
                        val = v.text
                    elif t == "b":
                        val = float(v.text)
                    else:
                        try:
                            val = float(v.text)
                        except ValueError:
                            val = v.text
                    vals[_col_index(c.get("r"))] = val
                width = max(vals) + 1 if vals else 0
                rows.append([vals.get(i) for i in range(width)])
            out[name] = rows
    return out
