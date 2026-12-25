"""One copy on disk of what slow ``Ctx.get(key, fn)`` calls compute, memory-mapped read-only by
every process that asks for the same thing (docs/lab/design.md).

``enable(ctx)`` switches it on for one context: ``library._setup`` and the lab's workers do it.
Everything else (tests, ``exec1530``, the look-ahead checks, the open holdout) computes as before.
``VEYRA_SHARED_INPUTS=0`` switches it off everywhere.

**What is stored.** A result of plain arrays (an array, or tuples, lists and dicts of them) whose
own computation took ``MIN_SECONDS`` or more: the time of parts that are stored themselves does
not count. An entry is a folder ``<panel.research_dir()>/shared/<2 letters>/<key>/`` with one data
file and ``meta.json``, which is written last. Over ``BUDGET`` bytes the least recently used
entries go first.

**The key** says what the computation is:

- the panel (every field, by content), the context's first row, the settings (``config``), the
  versions of python and the libraries that compute;
- the state (size, modification time) of every table the builders are known to read
  (``sources.research_inputs`` and the intraday files of the ix group), as it was when the store
  was enabled, before any of them was read;
- the name given to ``Ctx.get`` and the function: its bytecode, defaults and closure values
  (arrays by their full content);
- the source of the module it is written in and of every module of ours that this one imports,
  directly or not. ``CUT`` lists the modules that only drive a run. Of the alphas looked up by
  name (``alphas.get``) only those count that the module's text names.

Two functions under one name therefore never share an entry, and an edit, a rebuilt table or
another panel starts a new one. The old one goes when the new one is written.

**Files.** Files read under the data folder are recorded as they are opened (an audit hook sees
python's, wrappers around polars' readers see its own), with their size and time. An entry lists
those its computation opened, those opened earlier in the process by a module it uses (they may
sit in a memo) and those behind the cached arrays it read. It is only served while they are all
unchanged. The files of a large download count as one (``FOLDERS``).

**Damage.** An entry whose ``meta.json`` cannot be read or whose data file is short or fails a
checksum of some blocks (``_sample``) is computed again.

**Never stored** (and so never served): a computation whose key cannot be made (a closure value of
unknown type, a function from outside ``veyra``, a module edited after this process started),
that changed one of its own inputs, or during which a table changed. ``stats()`` says how often
and why.
"""

from __future__ import annotations

import ast
import contextlib
import ctypes
import dataclasses
import datetime as dt
import functools
import hashlib
import importlib
import inspect
import json
import logging
import os
import platform
import re
import shutil
import sys
import threading
import time
import types
import zlib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from importlib import metadata
from pathlib import Path

import numpy as np

from veyra import config
from veyra.research import sources
from veyra.research.panel import Panel, research_dir

log = logging.getLogger(__name__)

VERSION = 1  # bump when the way entries are keyed or written changes
ENV = "VEYRA_SHARED_INPUTS"
ROOT = research_dir() / "shared"
MIN_SECONDS = 2.0  # (less gains little, and every entry costs disk)
CTX_BYTES = 1 << 30  # private memory of the arrays a context keeps (``Ctx.max_bytes``)
BUDGET = 60 << 30
DISK_FREE = 40 << 30  # nothing is stored below this much free disk
PACKAGE = "veyra"  # functions from other packages have no key
ALPHAS = "veyra.research.alphas"
# Modules that drive a run and compute no input: not part of a computation's code
CUT = frozenset({
    "veyra.research.shared_inputs", "veyra.research.derived", "veyra.research.library",
    "veyra.research.views", "veyra.research.slots",
})  # fmt: skip
# Folders of thousands of files, all written by one download that then writes the given table: the
# state of the table and the time of the folder (every file written into it changes that) stand
# for the files, which are not looked at one by one
FOLDERS = {"raw/sec/companyfacts": "raw/sec/companyfacts_manifest.parquet"}


class NoKey(Exception):
    """A computation that cannot be identified safely: it is not stored."""


def on() -> bool:
    return os.environ.get(ENV, "1") != "0" and not config.HOLDOUT_OPEN


# --------------------------------------------------------------------------- files read


@dataclasses.dataclass
class _Read:
    state: object  # (size, mtime) of a file, the digest of a pattern's matches
    readers: set[str]  # modules of ours that opened it


@dataclasses.dataclass
class _Frame:
    """One running computation."""

    files: set[str] = dataclasses.field(default_factory=set)
    alphas: set[str] = dataclasses.field(default_factory=set)  # looked up by name
    stored: float = 0.0  # seconds spent in parts that are stored themselves
    bad: str = ""  # why its inputs are not known


READS: dict[str, _Read] = {}  # every read of the process under the data folder, by name
FRAMES: list[_Frame] = []
_DATA = os.path.normcase(os.path.abspath(config.DATA_DIR)) + os.sep
# Not inputs of a computation: this store, what runs write, and the derived panels (functions of
# the panel, the fundamentals' tables and the code, all in the key)
_SKIP = tuple(
    os.path.normcase(os.path.abspath(d)) + os.sep
    for d in (ROOT, *(b / n for b in (research_dir(), config.DATA_DIR / "research") for n in (
        "numba_cache", "locks", "lab", "registry", "scores", "derived")))
)  # fmt: skip
_FOLDERS = {
    os.path.normcase(os.path.abspath(config.DATA_DIR / d)) + os.sep:
        os.path.normcase(os.path.abspath(config.DATA_DIR / f)) for d, f in FOLDERS.items()
}  # fmt: skip
_hooked = False


class _Mine(threading.local):
    busy = False  # this thread looks at files for the store itself: those are no reads


_mine = _Mine()
_GLOB = "*?["


def _state(name: str) -> object:
    """What a read depends on now: a file's size and time, or for a pattern or a folder
    (``name`` ending in ``*``) those of all it matches."""
    busy, _mine.busy = _mine.busy, True
    try:
        return _look(name)
    finally:
        _mine.busy = busy


def _look(name: str) -> object:
    if not any(c in name for c in _GLOB):
        try:
            st = os.stat(name)
        except OSError:
            return None
        return [st.st_size, st.st_mtime_ns]
    h = hashlib.blake2b(digest_size=8)
    base = Path(name)
    parts = base.parts
    k = next(i for i, c in enumerate(parts) if any(g in c for g in _GLOB))
    for f in sorted(Path(*parts[:k]).glob("/".join(parts[k:]))):
        if ".tmp" in f.name:
            continue
        try:
            st = f.stat()
        except OSError:
            continue
        size = (st.st_size, st.st_mtime_ns) if f.is_file() else ()
        h.update(f"{f}|{size}\n".encode())
    return h.hexdigest()


def _reader() -> str:
    """The module of ours nearest to the read."""
    f = sys._getframe(2)
    while f is not None:
        m = f.f_globals.get("__name__", "")
        if m.startswith(PACKAGE) and m != __name__:
            return m
        f = f.f_back
    return ""


def _note(path) -> None:
    if _mine.busy:
        return
    name = os.path.normcase(os.path.abspath(os.fspath(path)))
    if not name.startswith(_DATA) or name.startswith(_SKIP):
        return
    who = _reader()
    for d, table in _FOLDERS.items():
        if name.startswith(d):
            names = (table, d[:-1])
            break
    else:
        names = (name,)
    for n in names:
        r = READS.get(n)
        if r is None:  # (threads: whoever is first, all add to one record)
            r = READS.setdefault(n, _Read(_state(n), set()))
        r.readers.add(who)
        for f in FRAMES:
            f.files.add(n)


def _asked(alpha: str) -> None:
    for f in FRAMES:
        f.alphas.add(alpha)


def _bad(why: str) -> None:
    for f in FRAMES:
        f.bad = f.bad or why


def _hook(event: str, args: tuple) -> None:
    if _mine.busy:
        return
    if event == "open":
        path, mode, flags = args
        if isinstance(path, (str, os.PathLike)):
            if isinstance(mode, str):
                read = not any(c in mode for c in "wxa+")
            else:
                read = not (flags or 0) & (os.O_WRONLY | os.O_RDWR)
            if read:
                _note(path)
    elif event in ("os.scandir", "os.listdir"):
        if isinstance(args[0], (str, os.PathLike)) and _reader() != sources.__name__:
            _note(os.path.join(args[0], "*"))
    elif event in ("subprocess.Popen", "socket.connect", "sqlite3.connect"):
        _bad(f"uses {event}")


def _wrap_reader(fn, known: bool = True):
    @functools.wraps(fn)
    def reader(*a, **k):
        if not known:
            _bad(f"uses polars {fn.__name__}")
            return fn(*a, **k)
        src = a[0] if a else k.get("source")
        for s in src if isinstance(src, (list, tuple)) else (src,):
            if isinstance(s, (str, os.PathLike)):
                _note(os.path.join(s, "**", "*") if os.path.isdir(s) else s)
            elif not isinstance(s, (bytes, type(None))) and not hasattr(s, "read"):
                _bad(f"polars reads a {type(s).__name__}")
        return fn(*a, **k)

    return reader


_READERS = frozenset(
    ("parquet", "csv", "ipc", "ipc_stream", "ndjson", "json", "avro", "lines", "excel", "ods",
     "csv_batched", "parquet_schema", "parquet_metadata", "ipc_schema")
)  # fmt: skip


def _watch() -> None:
    """Record reads from now on, for the life of the process (a hook cannot be taken away)."""
    global _hooked
    import polars as pl

    for n in dir(pl):
        kind, _, what = n.partition("_")
        f = getattr(pl, n)
        if kind in ("read", "scan") and not hasattr(f, "_watched"):
            f = _wrap_reader(f, what in _READERS)
            f._watched = True
            setattr(pl, n, f)
    if not hasattr(sources.files, "_watched"):
        known, files = frozenset(_patterns()), sources.files

        @functools.wraps(files)
        def stamped(patterns, root=None):  # names a cache folder by files that are not read then
            for q in patterns:
                if q not in known:
                    _note(Path(root or config.DATA_DIR) / q)
            return files(patterns, root)

        stamped._watched = True
        sources.files = stamped
    importlib.import_module(f"{ALPHAS}.base").on_get = _asked
    if not _hooked:
        _hooked = True
        sys.addaudithook(_hook)


# --------------------------------------------------------------------------- code


def _process_start() -> float:
    """When this process started (epoch seconds)."""
    if sys.platform == "win32":
        k = ctypes.WinDLL("kernel32")
        k.GetCurrentProcess.restype = ctypes.c_void_p
        t = [ctypes.c_uint64() for _ in range(4)]
        if k.GetProcessTimes(ctypes.c_void_p(k.GetCurrentProcess()), *map(ctypes.byref, t)):
            return t[0].value / 1e7 - 11644473600.0
    try:
        return os.stat("/proc/self").st_ctime
    except OSError:
        return time.time() - 60.0  # (an edit within the last minute counts as after the start)


_START = _process_start()


_NAME = re.compile(r"[a-z][a-z0-9_]*")
_RULES = 2  # of ``_imports``: bump when it changes (its answers are kept on disk)


def _imports(tree: ast.AST) -> set[str]:
    """What a module uses of ours, at the top or inside functions: modules; ``?<name>`` for each
    name in its text that may be an alpha it looks up with ``alphas.get`` (``_code`` knows which
    are; a computation that looked up another one is not stored); the whole alpha package
    (``ALPHAS.*``) when it uses the registry in another way."""
    out: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out |= {f"{ALPHAS}.*" if a.name == ALPHAS else a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.level:
                raise NoKey("a relative import")
            for a in node.names:
                sub = f"{node.module}.{a.name}"
                if sub == ALPHAS or (node.module in _REGISTRY and a.name in ("REGISTRY", "*")):
                    out.add(f"{ALPHAS}.*")
                elif node.module in _REGISTRY and a.name == "get":
                    out |= {f"?{s.value}" for s in ast.walk(tree) if isinstance(s, ast.Constant)
                            and isinstance(s.value, str) and _NAME.fullmatch(s.value)}  # fmt: skip
                if sources.module_file(sub) is not None:
                    out.add(sub)
                else:  # (the package itself only imports the others)
                    out.add(f"{ALPHAS}.base" if node.module == ALPHAS else node.module)
    return {m for m in out - {ALPHAS} if m[0] == "?" or m == f"{ALPHAS}.*"
            or sources.module_file(m) is not None}  # fmt: skip


_REGISTRY = (ALPHAS, f"{ALPHAS}.base")


@functools.cache
def _module(name: str) -> tuple[str, frozenset[str], Path]:
    """(hash of the code of a module without comments and layout, what it imports, its file). The
    syntax tree is read once per version of the file: the answer is kept on disk."""
    f = sources.module_file(name)
    if f.stat().st_mtime >= _START:
        raise NoKey(f"{name} was edited after this process started")
    raw = f.read_bytes()
    memo = hashlib.blake2b(raw, digest_size=12).hexdigest()
    memo = ROOT / "code" / f"{name}.{memo}.{_RULES}.json"
    try:
        got = json.loads(memo.read_text())
        return got["hash"], frozenset(got["imports"]), f
    except (OSError, ValueError, KeyError, TypeError):
        pass
    tree = ast.parse(raw)
    deps = frozenset(_imports(tree))
    h = hashlib.blake2b(sources.normalised(raw).encode(), digest_size=12).hexdigest()
    with contextlib.suppress(OSError):  # (a look-ahead check refuses writes)
        memo.parent.mkdir(parents=True, exist_ok=True)
        tmp = memo.with_name(f"{memo.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps({"hash": h, "imports": sorted(deps)}))
        _replace(tmp, memo)
    return h, deps, f


def _replace(tmp: Path, path: Path) -> bool:
    try:
        os.replace(tmp, path)
        return True
    except OSError:  # another process holds it open, or wrote it first
        tmp.unlink(missing_ok=True)
        return False


def _alpha_modules() -> list[str]:
    d = sources.PKG_DIR / "research" / "alphas"
    names = (f.relative_to(d).with_suffix("").as_posix() for f in d.rglob("*.py"))
    return [f"{ALPHAS}.{n.replace('/', '.')}" for n in names if not n.endswith("__init__")]


def _alpha_code(name: str) -> set[str]:
    """The modules an alpha's function is made of: its own, and those of the functions it holds
    (a builder handed to ``register``)."""
    out: set[str] = set()
    seen: dict[int, object] = {}
    todo = [importlib.import_module(f"{ALPHAS}.base").REGISTRY[name].fn]
    while todo:
        v = todo.pop()
        if id(v) in seen:
            continue
        seen[id(v)] = v
        if isinstance(v, functools.partial):
            todo += [v.func, *v.args, *v.keywords.values()]
        elif isinstance(v, types.FunctionType):
            out.add(v.__module__)
            todo += [*(v.__defaults__ or ()), *(v.__kwdefaults__ or {}).values()]
            for cell in v.__closure__ or ():
                with contextlib.suppress(ValueError):  # an empty cell
                    todo.append(cell.cell_contents)
        elif type(v) in (list, tuple):
            todo += v
        elif type(v) is dict:
            todo += v.values()
        elif hasattr(v, "__wrapped__") or hasattr(v, "py_func"):
            todo.append(getattr(v, "__wrapped__", None) or v.py_func)
    if not all(m and sources.module_file(m) is not None for m in out):
        raise NoKey(f"the alpha {name} is made elsewhere")
    return out


@dataclasses.dataclass(frozen=True)
class _Code:
    hash: str
    modules: frozenset[str]
    newest: float  # time of the newest file
    alphas: frozenset[str]  # that it may look up by name


@functools.cache
def _code(modules: frozenset[str]) -> _Code:
    """``modules``, the context's own module (they use its arrays, whether they import it or
    not) and everything of ours they import."""
    known = importlib.import_module(f"{ALPHAS}.base").REGISTRY
    seen: dict[str, str] = {}
    alphas: set[str] = set()
    newest = 0.0
    todo = [*modules, *(m for m in _REGISTRY[1:] if sources.module_file(m) is not None)]
    while todo:
        m = todo.pop()
        if m[0] == "?":
            if m[1:] in known and m[1:] not in alphas:
                alphas.add(m[1:])
                todo += _alpha_code(m[1:])
            continue
        if m == f"{ALPHAS}.*":
            alphas |= set(known)
            todo += _alpha_modules()
            continue
        if m in seen or m in CUT:
            continue
        seen[m], deps, f = _module(m)
        newest = max(newest, f.stat().st_mtime)
        todo += deps
    blob = "\n".join(f"{m} {h}" for m, h in sorted(seen.items()))
    return _Code(hashlib.blake2b(blob.encode(), digest_size=12).hexdigest(), frozenset(seen),
                 newest, frozenset(alphas))  # fmt: skip


# --------------------------------------------------------------------------- the key

_PLAIN = (str, bytes, int, float, complex, bool, type(None), dt.date, dt.time, dt.timedelta,
          dt.tzinfo, Path, slice, range)  # fmt: skip


def _hash_array(h, a: np.ndarray) -> None:
    if a.dtype.hasobject:
        raise NoKey("an array of objects")
    h.update(f"nd:{a.dtype.str}:{a.shape}:{a.flags.f_contiguous and a.ndim > 1};".encode())
    a = np.ascontiguousarray(a)
    h.update(memoryview(a.reshape(-1).view(np.uint8)) if a.size else b"")


class _Describer:
    """Feeds a function and everything it holds into a hash; collects the modules it uses."""

    def __init__(self, h, ctx):
        self.h, self.ctx, self.modules = h, ctx, set()
        self.seen: dict[int, tuple[int, object]] = {}
        self.fields = {id(v): f"<panel.{n}>" for n, v in vars(ctx.p).items()
                       if isinstance(v, (np.ndarray, list))}  # fmt: skip

    def _put(self, s: str) -> None:
        self.h.update(s.encode())

    def _of(self, module: str) -> None:
        if sources.module_file(module) is None:
            raise NoKey(f"code from {module or 'nowhere'}")
        self.modules.add(module)

    def __call__(self, v) -> None:
        if isinstance(v, _PLAIN):
            if isinstance(v, slice):
                v = (v.start, v.stop, v.step)
            self._put(f"{type(v).__name__}:{v!r};")
            return
        if v is self.ctx or v is self.ctx.p:
            self._put("<ctx>" if v is self.ctx else "<panel>")
            return
        if id(v) in self.fields:
            self._put(self.fields[id(v)])
            return
        if id(v) in self.seen:
            self._put(f"<seen {self.seen[id(v)][0]}>")
            return
        self.seen[id(v)] = (len(self.seen), v)
        self._put(f"{type(v).__module__}.{type(v).__qualname__}(")
        if isinstance(v, types.FunctionType):
            self.function(v)
        elif isinstance(v, types.MethodType):
            self(v.__func__)
            self(v.__self__)
        elif isinstance(v, functools._lru_cache_wrapper) or hasattr(v, "py_func"):  # numba
            self(getattr(v, "__wrapped__", None) or v.py_func)
        elif isinstance(v, functools.partial):
            self((v.func, v.args, v.keywords))
        elif isinstance(v, types.ModuleType):
            self._put(v.__name__)
            if v.__name__.partition(".")[0] == PACKAGE:
                self._of(v.__name__)
        elif isinstance(v, np.ndarray):
            _hash_array(self.h, v)
        elif isinstance(v, (np.generic, np.dtype, np.ufunc)):
            self._put(repr(v))
        elif type(v) in (list, tuple):
            for x in v:
                self(x)
        elif type(v) in (dict, set, frozenset):
            if not all(isinstance(k, (*_PLAIN, tuple, np.generic)) for k in v):
                raise NoKey(f"a {type(v).__name__} with keys of unknown type")
            for k in v if type(v) is dict else sorted(v, key=repr):
                self(k)
                if type(v) is dict:
                    self(v[k])
        elif isinstance(v, type | types.BuiltinFunctionType):
            of = None if isinstance(v, type) else getattr(v, "__self__", None)
            if of is not None and not isinstance(of, types.ModuleType | type):
                raise NoKey(f"{v.__qualname__} of a value")  # (which is not seen)
            m = getattr(v, "__module__", None) or ""
            self._put(f"{m}.{v.__qualname__}")
            if m.partition(".")[0] == PACKAGE:
                self._of(m)
            elif isinstance(v, type) and m.partition(".")[0] not in ("builtins", "numpy", "polars",
                                                                      "datetime"):  # fmt: skip
                raise NoKey(f"the class {m}.{v.__qualname__}")
        elif dataclasses.is_dataclass(v) and not isinstance(v, Panel):
            self._of(type(v).__module__)
            for f in dataclasses.fields(v):
                self(f.name)
                self(getattr(v, f.name))
        else:
            raise NoKey(f"a {type(v).__module__}.{type(v).__qualname__}")
        self._put(")")

    def function(self, fn) -> None:
        self._of(fn.__module__ or "")
        self._put(f"{fn.__module__}.{fn.__qualname__}")
        self.code(fn.__code__)
        self(fn.__defaults__)
        self(fn.__kwdefaults__)
        for cell in fn.__closure__ or ():
            try:
                v = cell.cell_contents
            except ValueError:
                self._put("<empty>")
                continue
            self(v)
        for op in _stores(fn.__code__):
            raise NoKey(f"it sets {op} of the function around it")

    def code(self, c) -> None:
        self._put(f"{c.co_names}{c.co_varnames}{c.co_freevars}{c.co_flags}")
        self.h.update(c.co_code)
        for k in c.co_consts:
            if inspect.iscode(k):
                self.code(k)
            elif isinstance(k, (tuple, frozenset)):
                self._put(repr(sorted(k, key=repr) if isinstance(k, frozenset) else k))
            else:
                self._put(f"{type(k).__name__}:{k!r};")


@functools.cache
def _stores(code) -> tuple[str, ...]:
    """Variables of the enclosing functions that the code (or a function in it) assigns: a
    loaded result would leave them unset."""
    import dis

    free = set(code.co_freevars)
    out = [i.argval for i in dis.get_instructions(code)
           if i.opname in ("STORE_DEREF", "DELETE_DEREF") and i.argval in free]  # fmt: skip
    for k in code.co_consts:
        if inspect.iscode(k):
            out += [n for n in _stores(k) if n in free]
    return tuple(out)


def _panel_hash(p: Panel) -> str:
    """Every field of the panel, by content."""
    fields = [(f.name, getattr(p, f.name)) for f in dataclasses.fields(p)]

    def one(item) -> str:
        name, v = item
        h = hashlib.blake2b(name.encode(), digest_size=12)
        if isinstance(v, np.ndarray):
            _hash_array(h, v)
        else:
            h.update(repr(v).encode())
        return h.hexdigest()

    with ThreadPoolExecutor(8) as ex:
        return "|".join(ex.map(one, fields))


@functools.cache
def _libraries() -> str:
    out = []
    for n in ("numpy", "polars", "numba", "scipy"):
        try:
            out.append(f"{n} {metadata.version(n)}")
        except metadata.PackageNotFoundError:
            out.append(n)
    return " ".join(out)


def _patterns() -> tuple[str, ...]:
    """Every table the builders are known to read, as patterns under the data folder."""
    from veyra.research.alphas.ix import _ix_data

    return (*sources.research_inputs(), *_ix_data.input_patterns(),
            "clean/benzinga/news_body/*.parquet", "research/r2_edgar/*.parquet")  # fmt: skip


def _tables() -> tuple[str, float]:
    """(state of those tables now, the newest file's time)."""
    h, newest = hashlib.blake2b(digest_size=12), 0.0
    busy, _mine.busy = _mine.busy, True
    try:
        for q in _patterns():
            h.update(f"{q}\n".encode())
            for f in sorted(config.DATA_DIR.glob(q)):
                rel = f.relative_to(config.DATA_DIR)
                if sources._skipped(rel) or ".tmp" in f.name:
                    continue
                try:
                    st = f.stat()
                except OSError:
                    continue
                h.update(f"{rel}|{st.st_size}|{st.st_mtime_ns}\n".encode())
                newest = max(newest, st.st_mtime)
    finally:
        _mine.busy = busy
    return h.hexdigest(), newest


# --------------------------------------------------------------------------- values on disk

_ALIGN = 64


def _plan(v, arrays: list[np.ndarray], depth: int = 0):
    """``v`` as JSON, with its arrays put aside in ``arrays``; None if it holds anything else."""
    if isinstance(v, np.ndarray):
        if type(v) is not np.ndarray and not isinstance(v, np.memmap):
            return None
        if v.dtype.hasobject or v.dtype.fields is not None:
            return None
        arrays.append(v)
        return ["a", len(arrays) - 1]
    if isinstance(v, np.generic):
        arrays.append(np.asarray(v))
        return ["g", len(arrays) - 1]
    if v is None or type(v) in (str, bool, int, float):
        return ["s", v]
    if depth > 6:
        return None
    if type(v) in (tuple, list):
        parts = [_plan(x, arrays, depth + 1) for x in v]
        return None if None in parts else ["t" if type(v) is tuple else "l", parts]
    if type(v) is dict:
        ks = [_key_plan(k) for k in v]
        if None in ks:
            return None
        parts = [_plan(x, arrays, depth + 1) for x in v.values()]
        return None if None in parts else ["d", ks, parts]
    if _plain_object(v):
        parts = [_plan(x, arrays, depth + 1) for x in vars(v).values()]
        return None if None in parts else [
            "o", type(v).__module__, type(v).__name__, list(vars(v)), parts]  # fmt: skip
    return None


def _plain_object(v) -> bool:
    """An instance of a dataclass at the top of one of our modules (a graph of
    ``relations``) that holds its fields and nothing else."""
    t = type(v)
    return (
        dataclasses.is_dataclass(t)
        and t.__module__.startswith(f"{PACKAGE}.")
        and getattr(sys.modules.get(t.__module__), t.__name__, None) is t
        and not isinstance(v, Panel)
        and list(getattr(v, "__dict__", ())) != []
        and set(vars(v)) == {f.name for f in dataclasses.fields(t)}
    )


def _key_plan(k):
    if isinstance(k, np.integer):  # a row or column number out of an array
        return ["n", k.dtype.str, int(k)]
    if type(k) is tuple:
        parts = [_key_plan(x) for x in k]
        return None if None in parts else ["t", parts]
    return ["s", k] if k is None or type(k) in (str, bool, int, float) else None


def _build(plan, arrays: list[np.ndarray]):
    kind = plan[0]
    if kind == "n":
        return np.dtype(plan[1]).type(plan[2])
    if kind == "a":
        return arrays[plan[1]]
    if kind == "g":
        return arrays[plan[1]][()]
    if kind == "s":
        return plan[1]
    if kind == "d":
        return {_build(k, arrays): _build(x, arrays) for k, x in zip(*plan[1:], strict=True)}
    if kind == "o":  # its fields as they were: ``__init__`` might change them
        v = object.__new__(getattr(importlib.import_module(plan[1]), plan[2]))
        vars(v).update(zip(plan[3], (_build(x, arrays) for x in plan[4]), strict=True))
        return v
    parts = [_build(x, arrays) for x in plan[1]]
    return tuple(parts) if kind == "t" else parts


def _write(path: Path, arrays: list[np.ndarray]) -> tuple[list, int]:
    """All arrays in one file; (dtype, shape, order, offset) of each, and the file's size."""
    head = []
    with open(path, "wb") as fh:
        for a in arrays:
            order = "F" if a.flags.f_contiguous and not a.flags.c_contiguous else "C"
            fh.write(b"\0" * (-fh.tell() % _ALIGN))
            head.append([a.dtype.str, list(a.shape), order, fh.tell()])
            flat = a.T if order == "F" else np.ascontiguousarray(a)
            if a.size:
                fh.write(memoryview(flat.reshape(-1).view(np.uint8)))
        fh.flush()
        os.fsync(fh.fileno())  # the file before the meta that vouches for it
        return head, fh.tell()


def _sample(path: Path) -> int:
    """A checksum of 64 blocks of 4 KB spread over the file, its last one included. It finds a
    file cut short, or left empty in part, by a crash for under a millisecond a load. All
    bytes would cost 25-70 ms per array of the panel's size, on every load."""
    size, block, out = path.stat().st_size, 4096, 0
    with open(path, "rb") as fh:
        for at in sorted({int(x) for x in np.linspace(0, max(size - block, 0), 64)}):
            fh.seek(at)
            out = zlib.crc32(fh.read(block), out)
    return out


def _map(path: Path, head: list) -> list[np.ndarray]:
    size = path.stat().st_size
    buf = np.asarray(np.memmap(path, dtype=np.uint8, mode="r")) if size else np.zeros(0, np.uint8)
    out = []
    for dtype, shape, order, at in head:
        t = np.dtype(dtype)
        n = int(np.prod(shape, dtype=np.int64)) * t.itemsize
        a = buf[at : at + n].view(t) if n else np.zeros(0, t)
        a = a.reshape(shape, order=order)
        a.flags.writeable = False
        out.append(a)
    return out


# --------------------------------------------------------------------------- the store


class Store:
    """The entries as one context sees them: ``get`` is called by ``Ctx.get``."""

    def __init__(self, ctx):
        t0 = time.perf_counter()
        self.ctx = ctx
        self.tables, newest = _tables()  # before anything is read
        _watch()
        self.base = "\n".join([
            f"v{VERSION}|{ctx.start_row}|{ctx.style_lag}|{ctx.float_dtype}|{config.DATA_DIR}"
            f"|{config.UNIVERSE_SIZE}|{platform.python_version()}|{_libraries()}",
            _panel_hash(ctx.p), self.tables,
        ])  # fmt: skip
        # why nothing is stored (or, from the start, served) any more
        self.closed = "a table was rebuilt since the process started" if newest >= _START else ""
        self.off = bool(self.closed)
        self.files: dict[str, frozenset[str]] = {}  # reads behind each cached key
        self.count: Counter = Counter()
        self.seconds: Counter = Counter()
        self.why: Counter = Counter()  # seconds of slow computations that were not stored
        self.room = 0  # bytes that may be written before the size is looked at again
        self.seconds["enable"] = time.perf_counter() - t0

    # ---- what a computation read

    def used(self, key: str) -> None:
        """``key`` was read from the context's cache: its files are inputs of what is running."""
        if FRAMES and key in self.files:
            for f in FRAMES:
                f.files |= self.files[key]

    def placed(self, key: str) -> None:
        """``key`` was put into the cache by hand: any file read so far may be behind it."""
        self.files[key] = frozenset(READS)

    # ---- one computation

    def key(self, key: str, fn, double: bool) -> tuple[str, _Describer]:
        h = hashlib.blake2b(self.base.encode(), digest_size=16)
        h.update(f"{key}|{double}|".encode())
        d = _Describer(h, self.ctx)
        d(fn)
        h.update(_code(frozenset(d.modules)).hash.encode())
        return h.hexdigest(), d

    def get(self, key: str, fn, build, double: bool = False):
        """``build()`` (``fn()`` in the context's precision), from disk when it is there."""
        t0 = time.perf_counter()
        why, k = "", None
        try:
            if self.off:
                raise NoKey(self.closed)
            k, d = self.key(key, fn, double)
        except NoKey as e:
            why = str(e)
        t1 = time.perf_counter()
        self.seconds["keys"] += t1 - t0
        if k is not None:
            hit = self._load(key, k)
            if hit is not None:
                self.count["loaded"] += 1
                dt_ = time.perf_counter() - t0
                self.seconds["loading"] += dt_
                if FRAMES:
                    FRAMES[-1].stored += dt_
                return hit[0]
        frame = _Frame()
        FRAMES.append(frame)
        try:
            value = build()
        finally:
            FRAMES.pop()
        took = time.perf_counter() - t0
        own = took - frame.stored
        self.files[key] = frozenset(frame.files)
        if FRAMES:  # what it read was read for the one that asked, too
            FRAMES[-1].files |= frame.files
            FRAMES[-1].bad = FRAMES[-1].bad or frame.bad
            FRAMES[-1].alphas |= frame.alphas
        self.count["computed"] += 1
        stored = False
        if own >= MIN_SECONDS:
            if k is not None:
                try:
                    value = self._save(key, k, d, value, frame, own, fn, double)
                    stored = True
                    self.count["stored"] += 1
                except NoKey as e:
                    why = str(e)
                except OSError as e:
                    why = f"could not write: {type(e).__name__}"
                    log.info("shared inputs: %s not stored: %s", key, e)
            if why:
                self.why[why] += own
                log.debug("shared inputs: %s (%.1f s) not stored: %s", key, own, why)
        if FRAMES:
            FRAMES[-1].stored += time.perf_counter() - t0 if stored else frame.stored
        return value

    def _dir(self, k: str) -> Path:
        return ROOT / k[:2] / k

    def _load(self, key: str, k: str):
        d = self._dir(k)
        try:
            text = (d / "meta.json").read_text()
        except OSError:
            return None
        try:
            meta = json.loads(text)
            for name, state in meta["files"].items():
                if _now(name) != state:
                    self.count["outdated"] += 1
                    return None
            data = d / meta["data"]
            if data.stat().st_size != meta["bytes"] or _sample(data) != meta["sample"]:
                self.count["damaged"] += 1
                return None
            value = _build(meta["plan"], _map(data, meta["arrays"]))
        except OSError:  # an entry on its way out
            return None
        except Exception:  # noqa: BLE001 - damaged in whatever way: compute it again
            self.count["damaged"] += 1
            return None
        self.files[key] = frozenset(meta["files"])
        for name, state in meta["files"].items():  # as if read now: a memo may follow from it
            READS.setdefault(name, _Read(state, set()))
        for f in FRAMES:
            f.files |= self.files[key]
        try:
            if time.time() - (d / "meta.json").stat().st_mtime > 3600:  # when it was last used
                os.utime(d / "meta.json")
        except OSError:
            pass
        return (value,)

    def _save(self, key, k, d: _Describer, value, frame: _Frame, own: float, fn, double):
        if self.closed:
            raise NoKey(self.closed)
        if frame.bad:
            raise NoKey(frame.bad)
        arrays: list[np.ndarray] = []
        plan = _plan(value, arrays)
        if plan is None or not arrays:
            raise NoKey(f"the result is no plain array ({type(value).__name__})")
        from veyra.research.alphas.base import private_bytes

        if not private_bytes(arrays):
            raise NoKey("it is a memory map already")
        size = sum(a.nbytes for a in arrays)
        if size > BUDGET // 10:
            raise NoKey("the result is too large")
        code = _code(frozenset(d.modules))
        if other := frame.alphas - code.alphas:
            raise NoKey(f"it looks up {min(other)}, a name its code does not show")
        names = frame.files | {n for n, r in list(READS.items()) if r.readers & code.modules}
        files = {n: READS[n].state for n in sorted(names)}
        if any(_state(n) != s for n, s in files.items()):
            raise NoKey("a file it read has changed since")
        if self.key(key, fn, double)[0] != k:
            raise NoKey("it changes a value it holds")
        if any(sources.module_file(m).stat().st_mtime > code.newest for m in code.modules):
            raise NoKey("its code was edited meanwhile")
        if _tables()[0] != self.tables:
            self.closed = "a table was rebuilt since the process started"
            raise NoKey(self.closed)
        self._make_room(size)
        name = f"{getattr(fn, '__module__', '')}.{getattr(fn, '__qualname__', type(fn).__name__)}"
        folder = self._dir(k)
        folder.mkdir(parents=True, exist_ok=True)
        data = folder / f"{os.getpid()}_{time.time_ns()}.bin"
        try:
            head, total = _write(data, arrays)
            meta = {
                "key": key, "fn": name, "seconds": round(own, 2),
                "data": data.name, "bytes": total, "arrays": head, "plan": plan, "files": files,
                "sample": _sample(data),
            }  # fmt: skip
            tmp = folder / f"{data.stem}.tmp"
            tmp.write_text(json.dumps(meta))
            mapped = _build(plan, _map(data, head))
        except OSError:
            data.unlink(missing_ok=True)
            raise
        # another process may have put its own there and be reading it: then ours stays unlisted
        # and is cleared later
        _replace(tmp, folder / "meta.json")
        for f in folder.glob("*.bin"):
            if f != data and time.time() - f.stat().st_mtime > 3600:
                _unlink(f)
        self.room -= total
        with contextlib.suppress(OSError):
            self._replace_old(
                f"{key}|{double}|{name}|{self.ctx.start_row}", k, f"{code.hash}|{self.base}"
            )
        return mapped

    def _replace_old(self, what: str, k: str, state: str) -> None:
        """Remove the entries of the same function under the same name that other code, tables or
        another panel gave: nothing asks for them any more. ``names/<what>/<entry>`` says what
        each was made with (a function holding other values has its own entry: that stays)."""
        d = ROOT / "names" / hashlib.blake2b(what.encode(), digest_size=16).hexdigest()
        d.mkdir(parents=True, exist_ok=True)
        now = hashlib.blake2b(state.encode(), digest_size=16).hexdigest()
        (d / k).write_text(now)
        for f in d.iterdir():
            if f.name != k and f.read_text() != now:
                old = self._dir(f.name)
                if _unlink(old / "meta.json"):  # (a file still mapped goes with a later ``prune``)
                    if all([_unlink(g) for g in old.glob("*")]):
                        shutil.rmtree(old, ignore_errors=True)
                    _unlink(f)
                    self.count["replaced"] += 1

    # ---- room

    def _make_room(self, size: int) -> None:
        if self.room >= size:
            return
        ROOT.mkdir(parents=True, exist_ok=True)
        from veyra.research import slots

        with slots.registry_lock(name="shared_inputs"):
            total = prune(BUDGET - size)
        self.room = min(BUDGET - total, 4 << 30)  # other processes write too
        if shutil.disk_usage(ROOT).free < DISK_FREE + size:
            raise NoKey("the disk is nearly full")

    def stats(self) -> dict:
        """How often entries were loaded, computed, stored; seconds; and what kept slow
        computations out of the store, by the seconds they took."""
        return {"count": dict(self.count), "seconds": {k: round(v, 2) for k, v in self.seconds.items()},
                "not stored": {k: round(v, 1) for k, v in self.why.most_common(20)}}  # fmt: skip


class Tracked(dict):
    """A context's cache that tells the store what is read from it and what is put into it by
    hand (many alphas use ``ctx._cache`` directly)."""

    def __init__(self, store: Store, cache: dict):
        super().__init__(cache)
        self.store = store

    def __getitem__(self, key):
        v = super().__getitem__(key)
        self.store.used(key)
        return v

    def __setitem__(self, key, value):
        self.store.placed(key)
        super().__setitem__(key, value)

    def setdefault(self, key, default=None):
        if key not in self:
            self[key] = default
        return self[key]

    def update(self, *a, **k):
        for key, value in dict(*a, **k).items():
            self[key] = value


_SEEN: dict[str, tuple[float, object]] = {}


def _now(name: str) -> object:
    """``_state``, looked at again after 5 s."""
    t = time.monotonic()
    hit = _SEEN.get(name)
    if hit is None or t - hit[0] > 5.0:
        hit = _SEEN[name] = (t, _state(name))
    return hit[1]


def _unlink(f: Path) -> bool:
    try:
        f.unlink(missing_ok=True)
        return True
    except OSError:  # mapped by a running process
        return False


def prune(budget: int = BUDGET) -> int:
    """Remove the least recently used entries until the rest fit in ``budget`` bytes, and what
    broken writers left. Returns the bytes left."""
    found, now = [], time.time()
    for d in ROOT.glob("[0-9a-f][0-9a-f]/*"):
        try:
            files = [(f, f.stat()) for f in d.iterdir()]
            used = max((st.st_mtime for f, st in files if f.name == "meta.json"), default=0.0)
            if not used and any(now - st.st_mtime < 3600 for _, st in files):
                used = now  # being written
            found.append((used, sum(st.st_size for _, st in files), d))
        except OSError:
            continue
    total = sum(s for _, s, _ in found)
    for used, size, d in sorted(found, key=lambda e: e[0]):
        if total <= budget and used:
            break
        if not _unlink(d / "meta.json"):
            continue
        # A data file still mapped by a process stays until a later call. It counts as gone:
        # else every other entry would go in its place.
        total -= size
        if all([_unlink(f) for f in d.iterdir()]):
            shutil.rmtree(d, ignore_errors=True)
    return total


def enable(ctx) -> Store | None:
    """Let ``ctx.get`` use the store. Call it before anything is read through the context.
    A context without a bound on its memory gets one (``CTX_BYTES``): what goes is mapped or
    computed again when asked for. None (and nothing changes) when it is switched off, the holdout is open or the context is
    not the plain one of the cached panel (given fundamentals or snapshot, ``exec1530``)."""
    if not on() or ctx._fund is not None or ctx._snapshot is not None or ctx.style_lag != 1:
        return None
    if ctx.max_bytes is None:
        ctx.max_bytes = CTX_BYTES
    ctx.use_store(Store(ctx))
    return ctx._store
