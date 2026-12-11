"""A minimal reader for R's serialized ``.rda`` / ``.rds`` files (XDR format, versions 2-3).

Only what data frames of atomic vectors need: logical, integer, double and character
vectors, lists, pairlists, symbols, attributes, references and the compact integer
sequence ALTREP class R uses for row names. Enough for the GVKEY-CIK link table shipped in
the ``farr`` R package (MIT licence), so we need neither R nor a new dependency.
"""

from __future__ import annotations

import bz2
import gzip
import lzma
import struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

NA_INT = -(2**31)

NILVALUE, SYM, LIST, CLO, ENV, PROM, LANG = 254, 1, 2, 3, 4, 5, 6
CHAR, LGL, INT, REAL, CPLX, STR, VEC, EXPR, RAW = 9, 10, 13, 14, 15, 16, 19, 20, 24
REF, GLOBALENV, EMPTYENV, BASEENV, MISSINGARG, BASENS, UNBOUND = 255, 253, 242, 241, 251, 247, 252
ALTREP, ATTRLIST, ATTRLANG = 238, 239, 240


@dataclass
class RObj:
    """An R value: ``value`` is a Python list (vectors), a dict (named pairlists) or a str
    (symbols); ``attrs`` holds R attributes such as ``names`` and ``class``."""

    kind: int
    value: Any
    attrs: dict[str, Any] = field(default_factory=dict)


def _decompress(raw: bytes) -> bytes:
    if raw[:2] == b"\x1f\x8b":
        return gzip.decompress(raw)
    if raw[:3] == b"BZh":
        return bz2.decompress(raw)
    if raw[:6] == b"\xfd7zXZ\x00":
        return lzma.decompress(raw)
    return raw


class _Reader:
    def __init__(self, buf: bytes):
        self.b = buf
        self.i = 0
        self.refs: list[Any] = []

    def int(self) -> int:
        (v,) = struct.unpack_from(">i", self.b, self.i)
        self.i += 4
        return v

    def length(self) -> int:
        n = self.int()
        if n == -1:
            hi, lo = self.int(), self.int()
            n = (hi << 32) + lo
        return n

    def ints(self, n: int) -> list[int | None]:
        vals = struct.unpack_from(f">{n}i", self.b, self.i)
        self.i += 4 * n
        return [None if v == NA_INT else v for v in vals]

    def doubles(self, n: int) -> list[float]:
        vals = struct.unpack_from(f">{n}d", self.b, self.i)
        self.i += 8 * n
        return list(vals)

    def header(self) -> None:
        if self.b[:5] in (b"RDX2\n", b"RDX3\n"):
            self.i = 5
        if self.b[self.i : self.i + 2] != b"X\n":
            raise ValueError("only XDR (binary big-endian) R serialization is supported")
        self.i += 2
        version = self.int()
        self.int()  # writer's R version
        self.int()  # minimal reader version
        if version == 3:
            n = self.int()
            self.i += n  # native encoding name

    def item(self) -> Any:
        flags = self.int()
        t = flags & 0xFF
        has_attr, has_tag = bool(flags & (1 << 9)), bool(flags & (1 << 10))
        if t == NILVALUE:
            return None
        if t in (GLOBALENV, EMPTYENV, BASEENV, MISSINGARG, BASENS, UNBOUND):
            return None
        if t == REF:
            idx = flags >> 8
            if idx == 0:
                idx = self.int()
            return self.refs[idx - 1]
        if t == SYM:
            name = self.item()
            self.refs.append(name)
            return name
        if t == CHAR:
            n = self.int()
            if n == -1:
                return None
            s = self.b[self.i : self.i + n].decode("utf-8", errors="replace")
            self.i += n
            return s
        if t in (LIST, LANG, ATTRLIST, ATTRLANG):
            out: dict[str, Any] = {}
            pos = 0
            while True:
                attrs = self.item() if has_attr else None
                tag = self.item() if has_tag else None
                car = self.item()
                out[tag if tag is not None else f"__{pos}"] = car
                pos += 1
                _ = attrs
                nxt = self.int()
                nt = nxt & 0xFF
                if nt != t and nt not in (LIST, ATTRLIST):
                    self.i -= 4
                    if nt == NILVALUE:
                        self.i += 4
                    else:
                        out["__tail"] = self.item()
                    break
                has_attr, has_tag = bool(nxt & (1 << 9)), bool(nxt & (1 << 10))
            return out
        if t == ALTREP:
            info = self.item()
            state = self.item()
            attr = self.item()
            cls = list(info.values())[0] if isinstance(info, dict) else None
            obj = self._altrep(cls, state)
            if isinstance(attr, dict):
                obj.attrs.update(attr)
            return obj
        if t in (LGL, INT):
            obj = RObj(t, self.ints(self.length()))
        elif t == REAL:
            obj = RObj(t, self.doubles(self.length()))
        elif t in (STR, VEC, EXPR):
            n = self.length()
            obj = RObj(t, [self.item() for _ in range(n)])
        elif t == RAW:
            n = self.length()
            obj = RObj(t, self.b[self.i : self.i + n])
            self.i += n
        else:
            raise ValueError(f"unsupported R type {t} at byte {self.i}")
        if has_attr:
            a = self.item()
            if isinstance(a, dict):
                obj.attrs = a
        return obj

    def _altrep(self, cls: str | None, state: Any) -> RObj:
        if cls == "compact_intseq":
            n, start, step = state.value
            return RObj(INT, [int(start + k * step) for k in range(int(n))])
        if cls == "compact_realseq":
            n, start, step = state.value
            return RObj(REAL, [start + k * step for k in range(int(n))])
        if cls and cls.startswith("wrap_"):
            return state.value[0] if isinstance(state, RObj) else state["__0"]
        if cls == "deferred_string":
            arg = state["__0"] if isinstance(state, dict) else state
            return RObj(STR, [None if v is None else str(v) for v in arg.value])
        raise ValueError(f"unsupported ALTREP class {cls}")


def read(path: Path | str) -> dict[str, Any]:
    """Every object of an ``.rda`` file by name (or ``{"value": obj}`` for an ``.rds``)."""
    buf = _decompress(Path(path).read_bytes())
    r = _Reader(buf)
    rda = buf[:5] in (b"RDX2\n", b"RDX3\n")
    r.header()
    obj = r.item()
    return obj if rda else {"value": obj}


def to_columns(df: RObj) -> dict[str, list]:
    """A data frame (or tibble) as {column: values}. Columns with class ``Date`` become
    ``datetime.date`` (NA -> None)."""
    from datetime import date, timedelta

    names = df.attrs["names"].value
    out: dict[str, list] = {}
    for name, col in zip(names, df.value, strict=True):
        vals = col.value
        cls = col.attrs.get("class")
        if cls is not None and "Date" in cls.value:
            epoch = date(1970, 1, 1)
            vals = [None if v is None or v != v else epoch + timedelta(days=int(v)) for v in vals]
        elif col.kind == REAL:
            vals = [None if v != v else v for v in vals]
        out[name] = vals
    return out
