"""What an idea file may do: read inputs and return a score, nothing else.

Three parts: ``scan`` reads the syntax tree and refuses imports and calls an alpha never needs
(files, processes, network, evaluating itself, results of closed years); ``load`` runs the file
as a private module and hands back its alphas without leaving them in the library's registry;
``fence`` watches the process while the idea's code runs and refuses writes, network and
changes of the environment that the scan could not see.

An idea reads tables one way: ``pl.scan_parquet`` or ``pl.read_parquet`` on files under
``data/``. Those the look-ahead check on real data can cut at a chosen day; ``fence`` refuses
the closed places among them, SQL and every other reader of polars, whatever name it is called
by, and ends every table with the last session of the window (``LAST``). ``again`` runs the file anew for each part of
a look-ahead check: a table the file keeps, in a cache or at module level, would otherwise
come from the full data.

And one idea must not change what the next one gets: ``freeze`` makes arrays read-only and
``Fixed`` lists; ``read_only_memos`` and ``Library`` guard the tables and constants the library
keeps in its modules; ``fence`` starts every run from the same random state and puts numpy's
error state and the warning filters back.

This protects against mistakes, not against attackers: code that wants out of a Python process
finds a way. Ideas come from our own agents.

The scan needs only the standard library, so a client can use it too.
"""

from __future__ import annotations

import ast
import contextlib
import functools
import glob
import hashlib
import os
import re
import sys
import tempfile
import types
import warnings
from dataclasses import replace
from datetime import date
from pathlib import Path

from veyra import config

MODULE = "veyra.lab._idea"  # an idea's module name while its job runs (one job at a time)
FILE = "<idea>"
MAX_ALPHAS = 20  # a file is an idea with its variants, not a grid search
LAST = date(2021, 12, 31)  # later sessions are closed: 2022-23 for later checks, then the holdout

IMPORTS = {
    "__future__", "bisect", "calendar", "collections", "dataclasses", "datetime", "enum",
    "functools", "itertools", "math", "numba", "numpy", "operator", "polars", "re", "scipy",
    "statistics", "typing", "veyra", "warnings",
}  # fmt: skip
CLOSED = (  # evaluation, results, downloads: not an alpha's business
    "veyra.lab", "veyra.cli", "veyra.dashboard", "veyra.ingest", "veyra.massive", "veyra.llm",
    *(f"veyra.research.{m}" for m in (
        "ahead", "backtest", "combine", "composites", "evaluate", "exec1530", "fast_eval",
        "fast_kernels", "grid", "leak", "library", "ph", "precision_check", "real_leak", "report",
        "shared_inputs", "slots", "strategies", "strategy_ml", "strategy_ml_report", "views",
    )),
)  # fmt: skip
CALLS = {"open", "eval", "exec", "compile", "__import__", "input", "breakpoint", "exit", "quit",
         "globals", "vars", "setattr", "delattr"}  # fmt: skip
METHODS = {
    "save", "savez", "savez_compressed", "savetxt", "tofile", "memmap", "to_csv", "to_parquet",
    "to_pickle", "dump", "write_text", "write_bytes", "unlink", "rmtree", "mkdir", "makedirs",
    "touch", "putenv", "environ", "setflags", "seterr", "seterrcall", "set_num_threads", "seed", "set_state",
    "Config", "set_random_seed", "enable_string_cache", "disable_string_cache", "setfirstweekday",
    "use_store", "evict",
}  # fmt: skip
RANDOM = {"default_rng", "Generator", "SeedSequence", "PCG64"}  # of numpy.random: no shared state
COMPILERS = {"njit", "jit", "vectorize", "guvectorize", "cfunc", "stencil"}  # of numba
CLOSED_PATH = re.compile(
    r"holdout|live_trading|data[/\\]live|cf_views|summary_(cf|is)|2022_2023|^registry$|\.env$"
    r"|ho_root|ho_book|strategy1|research[/\\]strategies"
    r"|(^|[/\\])(registry|reports|scores)[/\\]", re.I,
)  # fmt: skip


# results and later years under ``data/``, by path from there
CLOSED_DATA = re.compile(
    r"(live|ho_root|ho_book|dashboard|audit_live[^/]*"
    r"|research/(u\d+/)?(registry|scores|strategies|strategy1|lab)"
    r"|research/intraday/(.*/)?(ph|runs|book|judged|checked|early)([_.][^/]*)?)(/.*)?", re.I,
)  # fmt: skip
# where the idea's own code may read: tables, not what evaluations and other jobs wrote
OPEN_DATA = re.compile(
    r"(clean|raw|universe|research/(dx_ev2|fs88|intraday|llm|news_jev|r2_edgar))(/.*)?", re.I
)
# a closed year in the name of a file or folder, or the file of the holdout
LATER = re.compile(r"(?<!\d)20(2[2-9]|[3-9]\d)(?!\d)|holdout", re.I)


# --------------------------------------------------------------------------- the file as text


def _packages(tree: ast.AST) -> dict[str, str]:
    """The names the file's imports bind, with the package each comes from."""
    out = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            out |= {a.asname or a.name.split(".")[0]: a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            out |= {a.asname or a.name: (n.module or "").split(".")[0] for a in n.names}
    return out


def _reads(package: str, name: str) -> bool:
    """Whether this name of polars, numpy or scipy reads a file in a way no check can see (or is
    the module behind such readers); SQL does by whatever object it is called."""
    if name in ("sql", "SQLContext"):
        return True
    if package == "polars":
        return name in ("deserialize", "io", "plugins", "catalog") or (
            name.startswith(("read_", "scan_")) and name not in ("read_parquet", "scan_parquet")
        )
    if package == "numpy":
        return name in ("load", "loadtxt", "genfromtxt", "fromfile", "DataSource")
    return package == "scipy" and name == "io"


def _root(node: ast.AST) -> str:
    while isinstance(node, (ast.Attribute, ast.Subscript, ast.Call)):
        node = node.func if isinstance(node, ast.Call) else node.value
    return node.id if isinstance(node, ast.Name) else ""


def scan(code: str) -> list[str]:
    """Why this file is refused, one line per reason; empty when it may run."""
    try:
        tree = ast.parse(code)
    except (SyntaxError, ValueError) as e:
        return [f"line {getattr(e, 'lineno', 0) or 0}: not valid Python: {e}"]
    except (RecursionError, MemoryError):  # Python's own limits on nesting
        return ["line 0: an expression is too long or nested too deeply: use a loop or a list"]
    out = []
    if len(ast.get_docstring(tree) or "") < 40:
        out.append("line 1: no thesis: start the file with a docstring (story, data, expected "
                   "sign, horizon; at least 40 characters)")  # fmt: skip
    docs = {id(n.body[0].value) for n in ast.walk(tree)
            if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body
            and isinstance(n.body[0], ast.Expr)}  # fmt: skip
    for n in ast.walk(tree):
        if isinstance(n, ast.FunctionDef):  # descriptions in decorators are text, not paths
            docs |= {id(c) for d in n.decorator_list for c in ast.walk(d)}
    packages = _packages(tree)
    for n in ast.walk(tree):
        bad = _refused(n, docs, packages)
        if bad:
            out.append(f"line {n.lineno}: {bad}")
    return sorted(set(out), key=lambda s: int(re.search(r"\d+", s).group()))


ONE_WAY = ("read tables with pl.scan_parquet or pl.read_parquet, from files under data/: the "
           "look-ahead check sees no others")  # fmt: skip


def _refused(n: ast.AST, docs: set[int], packages: dict[str, str]) -> str | None:
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        if isinstance(n, ast.ImportFrom) and n.level:
            return "relative import"
        names = [a.name for a in n.names]
        if isinstance(n, ast.ImportFrom):
            names = [f"{n.module}.{a}" for a in names]
        for name in names:
            if name.split(".")[0] not in IMPORTS:
                return f"import of {name} (allowed: {', '.join(sorted(IMPORTS))})"
            if any(name == c or name.startswith(c + ".") for c in CLOSED):
                return f"import of {name}: evaluation, results and downloads are closed to ideas"
            last = name.rsplit(".", 1)[-1]
            if isinstance(n, ast.ImportFrom) and _no_use(last):
                return f"import of {name}: an idea writes nothing and changes no setting"
            package, *parts = name.split(".")
            if any(_reads(package, x) for x in parts):
                return f"import of {name}: {ONE_WAY}"
            if (isinstance(n, ast.ImportFrom) and n.module == "numpy.random"
                    and last not in RANDOM):  # fmt: skip
                return (f"import of {name}: take random numbers from "
                        "numpy.random.default_rng(a fixed number), which nobody else draws from")  # fmt: skip
    elif isinstance(n, ast.Call):
        f = n.func
        called = f.id if isinstance(f, ast.Name) else getattr(f, "attr", "")
        if isinstance(f, ast.Name) and called in CALLS:
            return f"call of {called}()"
        if called in COMPILERS and any(k.arg == "cache" for k in n.keywords):
            return (
                f"{called}(cache=...): an idea's compiled loops are not kept on disk; leave it out"
            )
        if called == "getattr" and any(
            isinstance(a, ast.Constant) and isinstance(a.value, str)
            and (a.value.startswith("_") or _no_use(a.value)
                 or _reads(packages.get(_root(n.args[0]), ""), a.value)) for a in n.args[1:2]
        ):  # fmt: skip
            return f"getattr of {n.args[1].value!r}"
    elif isinstance(n, ast.Attribute):
        if isinstance(n.ctx, (ast.Store, ast.Del)) and _root(n) != "self":
            return f"changes the attribute .{n.attr} of an object it does not own"
        if _no_use(n.attr):
            return f"use of .{n.attr}: an idea writes nothing and changes no setting"
        if _reads(packages.get(_root(n), ""), n.attr):
            return f"use of .{n.attr}: {ONE_WAY}"
        helper = isinstance(n.value, ast.Name) and packages.get(n.value.id) == "veyra"
        if n.attr.startswith("__" if helper else "_") and _root(n) != "self":
            return f"use of the private name .{n.attr}"
    elif (isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs
          and CLOSED_PATH.search(n.value)):  # fmt: skip
        return f"names a closed place: {n.value[:60]!r}"
    return None


def _no_use(name: str) -> bool:
    return name in METHODS or name.startswith(("write_", "sink_"))


def uses_library(code: str) -> bool:
    """Whether the file imports more of ours than ``ops`` and ``alpha``: helpers that keep
    tables in memory from one call to the next."""
    plain = {
        "veyra.research.ops",
        "veyra.research.alphas.alpha",
        "veyra.research.alphas.base.alpha",
    }
    for n in ast.walk(ast.parse(code)):
        names = ()
        if isinstance(n, ast.Import):
            names = [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom):
            names = [f"{n.module}.{a.name}" for a in n.names]
        if any(x.split(".")[0] == "veyra" and x not in plain for x in names):
            return True
    return False


def describe(code: str) -> tuple[str, str]:
    """(thesis, data): the file's docstring, and the data it uses: its "Data:" line and the
    inputs its code names (``p.close``, ``ctx.r_1530``, ``fund:mcap``)."""
    try:
        tree = ast.parse(code)
    except (SyntaxError, ValueError):
        return "", ""
    thesis = (ast.get_docstring(tree) or "").strip()
    line = re.search(r"^data\s*:\s*(.+)$", thesis, re.I | re.M)
    used = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
            if n.value.id in ("p", "ctx", "c") and n.attr not in ("get", "fund", "snap", "p"):
                used.add(f"{'p' if n.value.id == 'p' else 'ctx'}.{n.attr}")
        elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
              and n.func.attr in ("fund", "snap") and n.args
              and isinstance(n.args[0], ast.Constant)):  # fmt: skip
            used.add(f"{n.func.attr}:{n.args[0].value}")
    return thesis, "; ".join([*([line[1].strip()] if line else []), " ".join(sorted(used))])


# --------------------------------------------------------------------------- the file as a module


class Refused(Exception):
    """The idea file cannot be tested, for the reason given."""


@contextlib.contextmanager
def private(code: str):
    """The alphas of an idea file, as long as the block runs: the file is executed as the module
    ``MODULE``, and what it registers is taken out of the library's registry again."""
    from veyra.qa import nyse_calendar
    from veyra.research import real_leak
    from veyra.research.alphas.base import REGISTRY

    problems = scan(code)
    if problems:
        raise Refused("; ".join(problems[:8]))
    mod = types.ModuleType(MODULE)
    mod.__file__ = FILE
    before, outer = dict(REGISTRY), sys.modules.get(MODULE)
    if outer is None:
        reads.clear()
    sys.modules[MODULE] = mod
    try:
        try:
            with fence():
                exec(compile(code, FILE, "exec"), mod.__dict__)  # noqa: S102 - the point of it
            alphas = [a for n, a in REGISTRY.items() if n not in before]
        finally:
            REGISTRY.clear()
            REGISTRY.update(before)
        if not alphas:
            raise Refused("no alpha: decorate a function fn(p, ctx) with @alpha(...)")
        if len(alphas) > MAX_ALPHAS:
            raise Refused(f"{len(alphas)} alphas in one file (at most {MAX_ALPHAS})")
        for a in alphas:
            if not re.fullmatch(r"lab_[a-z0-9_]{1,60}", a.name):
                raise Refused(f"alpha name {a.name!r}: use lab_ and lower-case letters, digits, _")
        yield alphas
    finally:
        sys.modules.pop(MODULE, None)
        if outer is not None:  # this was ``again``
            sys.modules[MODULE] = outer
        if uses_library(code):
            real_leak.forget()  # tables a helper keeps, which this file may have changed
            nyse_calendar._early_array.cache_clear()  # (kept by ``forget``: no cut changes it)


def again(a, code: str):
    """The alpha ``a`` of an idea file, whose every run executes the file anew: what its module
    computes or keeps then belongs to the world the run takes place in."""

    def fn(p, ctx):
        with fence(), private(code) as alphas:
            return next(x for x in alphas if x.name == a.name).fn(p, ctx)

    return replace(a, fn=fn)


def fingerprint(a, code: str) -> str:
    """Identity of a tested configuration: code, constants, neutralisation, transform. The
    alpha's name, that of its function, comments, docstrings and the thesis do not count, so
    the same idea sent again is recognised. Everything else at the top level of the file does,
    imports and helpers too: what a compiled or cached helper does cannot be seen from the
    function that calls it. The file's other alphas count only where the code names them, so a
    new variant leaves the earlier ones what they were."""
    from veyra.research import evaluate

    if a.fn.__module__ == MODULE and isinstance(a.fn, types.FunctionType):
        tree = _without_docs(ast.parse(code))
        rest = [n for n in tree.body if not _is_alpha(n)]
        named = {x.id for n in tree.body for x in ast.walk(n) if isinstance(x, ast.Name)}
        rest += [n for n in tree.body if _is_alpha(n) and n.name in named]
        text = "\n".join(map(ast.dump, rest))
        evaluate._MODULE_SRC[MODULE] = hashlib.sha1(text.encode()).hexdigest()
        a = replace(a, fn=_plain(a.fn, compile(tree, FILE, "exec")))
    return evaluate.config_hash(a, evaluate.HALFLIVES)


def _plain(fn, tree: types.CodeType):
    """``fn`` of an idea file as ``evaluate.config_hash`` is to see it: its code as compiled
    without docstrings (``tree``) under a name that is always the same. The file's own helpers
    are not followed, their text counts already; what the file has of the library is."""
    at = (fn.__code__.co_name, fn.__code__.co_firstlineno)
    found, todo = fn.__code__, [tree]
    while todo:
        c = todo.pop()
        if (c.co_name, c.co_firstlineno) == at:
            found = c
        todo += [x for x in c.co_consts if isinstance(x, types.CodeType)]
    library = {
        k: v for k, v in sorted(fn.__globals__.items())
        if getattr(v, "__module__" if callable(v) else "__name__", None) != MODULE
        and isinstance(v, (types.FunctionType, types.ModuleType))
    }  # fmt: skip
    plain = types.FunctionType(found, library, "alpha", (fn.__defaults__, library), fn.__closure__)
    plain.__kwdefaults__, plain.__module__ = fn.__kwdefaults__, MODULE
    plain.__qualname__ = "alpha"
    return plain


def _without_docs(tree: ast.AST) -> ast.AST:
    for n in ast.walk(tree):
        if (isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef))
                and ast.get_docstring(n, clean=False) is not None):  # fmt: skip
            n.body = n.body[1:] or [ast.copy_location(ast.Pass(), n.body[0])]
    return tree


def _is_alpha(n: ast.AST) -> bool:
    """A function under ``@alpha(...)`` and nothing else: ``config_hash`` follows its code.
    Another decorator may hide it, so it counts as text."""
    if not isinstance(n, ast.FunctionDef) or not n.decorator_list:
        return False
    fs = [d.func if isinstance(d, ast.Call) else d for d in n.decorator_list]
    return all(getattr(f, "id", getattr(f, "attr", "")) == "alpha" for f in fs)


def said(e: BaseException) -> str:
    """The text of an error, whatever its class does when asked for it."""
    try:
        return str(e)
    except Exception:  # noqa: BLE001 - an idea's own class of errors
        return "(an error without a readable text)"


def where(e: BaseException, code: str) -> str:
    """The error as one line, with the line of the idea file it came from."""
    if isinstance(e, Refused):
        return str(e)
    line, tb = 0, e.__traceback__
    while tb is not None:
        if tb.tb_frame.f_code.co_filename == FILE:
            line = tb.tb_lineno
        tb = tb.tb_next
    text = f"{type(e).__name__}: {' '.join(said(e).split())}"[:600]
    src = code.splitlines()
    return f"{text} (line {line}: {src[line - 1].strip()[:120]})" if 0 < line <= len(src) else text


# --------------------------------------------------------------------------- the library's memory


def _refuse(self, *a, **kw):
    raise TypeError("this list is read-only: change a copy of it, list(x)")


class Fixed(list):
    """A list every idea reads and none may change. For polars and numpy it is a list."""

    append = extend = insert = remove = pop = clear = sort = reverse = _refuse
    __setitem__ = __delitem__ = __iadd__ = __imul__ = _refuse

    def __reduce_ex__(self, protocol):  # copies are lists that may be changed
        return list, (list(self),)


def freeze(x, depth: int = 0) -> None:
    """Make an array, or the arrays inside a container or one of our objects, read-only."""
    import numpy as np

    if isinstance(x, np.ndarray):
        x.setflags(write=False)
    elif depth < 4:
        if isinstance(x, dict):
            parts = x.values()
        elif isinstance(x, (list, tuple)):
            parts = x
        elif type(x).__module__.startswith("veyra."):
            parts = vars(x).values() if hasattr(x, "__dict__") else ()
        else:
            return
        for v in parts:
            freeze(v, depth + 1)


class _Memo(dict):
    """A module's memo whose arrays are read-only from the moment they are kept: the loader
    hands out the same arrays it keeps."""

    def __setitem__(self, key, value):
        freeze(value)
        super().__setitem__(key, value)

    def setdefault(self, key, default=None):
        freeze(default)
        return super().setdefault(key, default)


def _library():
    """(module, names of its memos) of every loaded module of ours but the lab."""
    from veyra.research import real_leak

    for name, m in list(sys.modules.items()):
        # (what is closed to ideas they cannot change, and it keeps its own accounts)
        if m is not None and name.startswith("veyra.") and not name.startswith(CLOSED):
            yield m, real_leak._state_names(getattr(m, "__file__", None) or "")


def read_only_memos() -> None:
    """An idea that changed a table a helper keeps would change it for every later idea, and
    on the disk when a shared input is computed from it: let it fail instead. The same for the
    arrays among a module's constants."""
    made: dict[int, _Memo] = {}  # a memo two modules share stays shared
    for m, memos in _library():
        for k in memos if m.__name__.startswith("veyra.research.alphas.") else ():
            v = getattr(m, k, None)
            if type(v) is dict:
                freeze(v)
                setattr(m, k, made.setdefault(id(v), _Memo(v)))
        for k, v in vars(m).items():
            if k not in memos and not k.startswith("__"):
                freeze(v)


def _kept(v, depth: int = 0):
    """A copy of a container and of those in it, holding the same objects; anything else as it
    is."""
    if depth > 6 or type(v) not in (dict, list, set, tuple):
        return v
    if type(v) is dict:
        return {k: _kept(x, depth + 1) for k, x in v.items()}
    return type(v)(v if type(v) is set else [_kept(x, depth + 1) for x in v])


def _same(was, now) -> bool:
    if type(was) is not type(now) or type(was) not in (dict, list, set, tuple):
        return was is now
    if type(was) is set:
        return was == now
    if type(was) is dict:
        if list(was) != list(now):
            return False
        was, now = was.values(), now.values()
    return was is now or (len(was) == len(now) and all(map(_same, was, now)))


class Library:
    """The functions and constant containers of the library's modules as they were."""

    def __init__(self):
        self.was = {k: _kept(v) for k, v in self._look().items()}

    def _look(self) -> dict:
        out = {}
        for m, memos in _library():
            for k, v in vars(m).items():
                if k in memos or k.startswith("__"):
                    continue
                if isinstance(v, types.FunctionType) or type(v) in (dict, list, set, tuple):
                    out[m.__name__, k] = v
        return out

    def changed(self) -> list[str]:
        """What is no longer as it was (a module loaded since then is not judged)."""
        now = self._look()
        return [".".join(k) for k, v in self.was.items() if not _same(v, now.get(k))]


# --------------------------------------------------------------------------- the fence

_WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
_CHANGES = {"os.mkdir": 1, "os.remove": 1, "os.rmdir": 1, "os.truncate": 1, "shutil.rmtree": 1,
            "os.rename": 2, "os.link": 2, "os.symlink": 2, "os.chmod": 1}  # fmt: skip
_NEVER = ("socket.", "subprocess.", "os.system", "os.exec", "os.spawn", "os.posix_spawn",
          "os.startfile", "os.putenv", "os.unsetenv", "urllib.", "winreg.SetValue",
          "winreg.CreateKey", "winreg.DeleteKey", "sqlite3.connect")  # fmt: skip
_on = 0
_closed: tuple[str, ...] = ()
_caches: tuple[str, ...] = ()
_code: tuple[str, ...] = ()  # Python, its packages and ours: read by every import
_through = False  # ``_readers`` is at work: polars may open what it asks for
reads: dict[str, str] = {}  # the tables behind the running job: pattern -> ``stamp``


def _norm(path) -> str:
    return os.path.normcase(os.path.abspath(os.fsdecode(path)))


def _by_the_idea() -> bool:
    """Whether the idea's own code asked, not one of the library's loaders it called (which
    keep caches on disk)."""
    f = sys._getframe(2)
    while f is not None:
        name = f.f_globals.get("__name__", "")
        if name == MODULE:
            return True
        if name.startswith("veyra.") and not name.startswith("veyra.lab"):
            return False
        f = f.f_back
    return True


def _data(full: str) -> str | None:
    """A path (absolute) as seen from the data root, None when it is elsewhere."""
    root = _norm(config.DATA_DIR) + os.sep
    return full[len(root) :].replace(os.sep, "/") if full.startswith(root) else None


def _check(path, by_idea: bool) -> None:
    """The one rule about places, for Python's own opens and for polars: no results and no live
    data; and for the idea's own code nothing but ``OPEN_DATA``."""
    full = _norm(path)
    rel = _data(full)
    if CLOSED_DATA.fullmatch(rel or "") or any(
        full == c or full.startswith(c + os.sep) for c in _closed
    ):
        raise PermissionError(f"an idea must not open {path}: results and live data are closed")
    if by_idea and rel is None:
        raise PermissionError(f"an idea must not open {path}: {ONE_WAY}")
    if by_idea and not OPEN_DATA.fullmatch(rel):
        raise PermissionError(f"an idea must not open {path}: tables are in data/clean, data/raw "
                              "and data/universe (docs/lab/README.md)")  # fmt: skip


def _later(file: str) -> bool:
    """Whether a file under ``data/`` is one of the closed years."""
    return bool(LATER.search(_data(_norm(file)) or ""))


@contextlib.contextmanager
def _aside():
    """The guard's own look at the disk, which the fence does not judge."""
    global _on
    on, _on = _on, 0
    try:
        yield
    finally:
        _on = on


def _files(source: str | os.PathLike) -> list[str]:
    """The files a path, a folder or a pattern stands for."""
    x = os.fspath(source)
    with _aside():
        if os.path.isdir(x):
            x = os.path.join(x, "**", "*.parquet")
        return sorted(glob.glob(x, recursive=True)) if glob.has_magic(x) else [x]


def stamp(source: str) -> str:
    """The state of these files: names, sizes and times. Those of closed years don't count: no
    idea gets their rows, and the latest of them changes every day."""
    h = hashlib.sha1()
    for f in _files(source):
        if _later(f):
            continue
        with contextlib.suppress(OSError):
            s = os.stat(f)
            h.update(f"{f}|{s.st_size}|{s.st_mtime_ns}\n".encode())
    return h.hexdigest()[:12]


def _note(sources: list) -> None:
    """Remember what the job read, so that an answer is not given again once it changed."""
    names = [os.fspath(x) for x in sources if isinstance(x, (str, os.PathLike))]
    if len(names) > 20:
        names = {os.path.join(os.path.dirname(x), "*.parquet") for x in names}
    for x in names:
        if x not in reads and _data(_norm(x)) is not None:
            reads[x] = stamp(x)


def _allowed(sources: list) -> list:
    """What of ``sources`` the idea may read: closed places are refused, files of later years
    left out where a pattern or a list takes them in."""
    if not all(isinstance(x, (str, os.PathLike)) for x in sources):
        raise PermissionError(f"an idea must give the path of a file: {ONE_WAY}")
    out = []
    for x in sources:
        _check(x, by_idea=True)
        files = _files(x)
        for f in files:
            _check(f, by_idea=False)
        early = [f for f in files if not _later(f)]
        out += [x] if len(early) == len(files) else early
    if sources and not out:
        raise PermissionError(
            f"an idea must not open {sources[0]}: sessions after {LAST} are closed"
        )
    return out


def _until(lf, rel: str):
    """A table up to ``LAST``, by the date on which its rows are known, or else happened."""
    import polars as pl

    from veyra.research import real_leak

    schema = lf.collect_schema()
    rule = real_leak.rule_of(rel, schema.names())
    names = [rule.col] if rule and rule.col else []
    names += ["known", "avail", "filed", "date", "session_date", "session", "published", "ts"]
    for c in names:
        if schema.get(c) in (pl.Date, pl.Datetime):
            return lf.filter(pl.col(c).cast(pl.Date) <= LAST)
        if schema.get(c) == pl.String:  # an ISO date, or one with a time behind it
            return lf.filter(pl.col(c) <= f"{LAST}~")
    return lf


def _readers(scan, read):
    """``pl.scan_parquet`` and ``pl.read_parquet`` for the time an idea runs, on top of those
    in place (``real_leak`` puts its own there)."""

    def scan_parquet(source, *a, **kw):
        global _through
        sources = list(source) if isinstance(source, (list, tuple)) else [source]
        _note(sources)
        if not _by_the_idea():  # one of the library's loaders
            return scan(source, *a, **kw)
        mine = _allowed(sources)
        first = _data(_norm(_files(mine[0])[0])) if mine and _files(mine[0]) else ""
        through, _through = _through, True
        try:
            return _until(scan(source if mine == sources else mine, *a, **kw), first)
        finally:
            _through = through

    def read_parquet(source, *a, columns=None, **kw):
        if not _by_the_idea():
            _note(list(source) if isinstance(source, (list, tuple)) else [source])
            return read(source, *a, columns=columns, **kw)
        kw = {k: v for k, v in kw.items()
              if k not in ("use_pyarrow", "memory_map", "pyarrow_options")}  # fmt: skip
        lf = scan_parquet(source, *a, **kw)
        if columns is not None:
            names = lf.collect_schema().names()
            lf = lf.select([names[c] if isinstance(c, int) else c for c in columns])
        return lf.collect()

    return scan_parquet, read_parquet


class _Door:
    """Stands for a compiled class of polars through which its modules open files, so that a
    reader the scan did not recognise (``getattr``, another name for ``pl``) is met too."""

    def __init__(self, real):
        self._real = real

    def __getattr__(self, name):
        f = getattr(self._real, name)
        opens = name.startswith(("new_from_", "read_", "deserialize"))
        return functools.partial(_open_file, f) if opens else f

    def __call__(self, *a, **kw):
        return self._real(*a, **kw)

    def __instancecheck__(self, x):
        return isinstance(x, self._real)


def _open_file(f, /, *a, **kw):
    given = [*a[:2], *(kw[k] for k in ("source", "sources", "path", "paths") if k in kw)]
    given = [y for x in given for y in (x if isinstance(x, (list, tuple)) else [x])]
    if (any(isinstance(x, (str, os.PathLike)) for x in given)
            and not _through and _by_the_idea()):  # fmt: skip
        raise PermissionError(f"an idea must not open {given[0]}: {ONE_WAY}")
    return f(*a, **kw)


def _doors() -> list[tuple[object, str, object]]:
    """(object, name, replacement) for polars' ways to a file that go past ``_readers``."""
    import polars as pl

    out = [(m, k, _Door(vars(m)[k])) for name, m in list(sys.modules.items())
           if name == "polars._plr" or name.startswith("polars.io.")
           for k in ("PyLazyFrame", "PyDataFrame") if k in vars(m)]  # fmt: skip
    execute = pl.SQLContext.execute

    def no_sql(self, *a, **kw):
        if _by_the_idea():
            raise PermissionError(f"an idea must not use SQL: {ONE_WAY}")
        return execute(self, *a, **kw)

    return [*out, (pl.SQLContext, "execute", no_sql)]


def _hook(event: str, args: tuple) -> None:
    if not _on:
        return
    if event == "open":
        path, mode, flags = args
        if isinstance(path, int) or path is None:
            return
        write = (any(c in mode for c in "wax+") if isinstance(mode, str)
                 else bool((flags or 0) & _WRITE_FLAGS))  # fmt: skip
        paths = [path]
    elif event in _CHANGES:
        write, paths = True, args[: _CHANGES[event]]
    elif event in ("os.listdir", "os.scandir"):
        write, paths = False, [args[0] or "."]
    elif event.startswith(_NEVER):
        raise PermissionError(f"an idea must not use {event}: no network, processes or settings")
    else:
        return
    for x in paths:
        if isinstance(x, int):
            continue
        full = _norm(x)
        if not write:
            own = event == "open" and not full.startswith(_code) and _by_the_idea()
            if own and _data(full) is not None:
                raise PermissionError(f"an idea must not open {x}: {ONE_WAY}")
            _check(x, own)
            continue
        _check(x, False)
        cache = full.startswith(_caches) or os.sep + "__pycache__" in full
        if write and (not cache or _by_the_idea()):
            raise PermissionError(f"an idea must not write files: {x}")


@contextlib.contextmanager
def quiet():
    """No warnings about empty slices and divisions by zero: NaN is a normal value here. What
    the code inside does to these settings ends with it."""
    import numpy as np

    with warnings.catch_warnings(), np.errstate(all="ignore"):
        warnings.simplefilter("ignore")
        yield


@contextlib.contextmanager
def fence():
    """While it is up, this process writes nothing but the library's own caches, opens no
    closed file and no connection, and starts nothing. An audit hook, as in ``leak``: writes
    made by native code (polars) are not seen, the scan refuses those by name.

    The random state shared by a process starts from the same place each time, so a score does
    not depend on what ran before."""
    global _on, _closed, _caches, _code
    import numpy as np
    import polars as pl

    if not getattr(sys, "_veyra_lab_fence", False):
        sys.addaudithook(_hook)
        sys._veyra_lab_fence = True
    root = config.PROJECT_ROOT
    _closed = tuple(map(_norm, (root / "live_trading", root / "reports")))
    here = Path(__file__).parents[1]
    _code = tuple(_norm(d) + os.sep for d in (sys.prefix, sys.base_prefix, here))
    # the library's caches, compiled loops, the scratch folder of the check on real data
    dirs = (config.DATA_DIR / "research", os.environ.get("NUMBA_CACHE_DIR"), tempfile.gettempdir())
    _caches = tuple(_norm(d) + os.sep for d in dirs if d)
    bytecode, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    np.random.seed(0)
    pl.set_random_seed(0)
    readers = _readers(pl.scan_parquet, pl.read_parquet)
    new = [(pl, "scan_parquet", readers[0]), (pl, "read_parquet", readers[1]), *_doors()]
    old = [(x, k, vars(x)[k]) for x, k, _ in new]
    for x, k, v in new:
        setattr(x, k, v)
    _on += 1
    try:
        with quiet():
            yield
    finally:
        _on -= 1
        for x, k, v in old:
            setattr(x, k, v)
        sys.dont_write_bytecode = bytecode
