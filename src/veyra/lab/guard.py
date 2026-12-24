"""What an idea file may do: read inputs and return a score, nothing else.

Three parts: ``scan`` reads the syntax tree and refuses imports and calls an alpha never needs
(files, processes, network, evaluating itself, results of closed years); ``load`` runs the file
as a private module and hands back its alphas without leaving them in the library's registry;
``fence`` watches the process while the idea's code runs and refuses writes, network and
changes of the environment that the scan could not see.

This protects against mistakes, not against attackers: code that wants out of a Python process
finds a way. Ideas come from our own agents.

The scan needs only the standard library, so a client can use it too.
"""

from __future__ import annotations

import ast
import contextlib
import hashlib
import os
import re
import sys
import tempfile
import types

from veyra import config

MODULE = "veyra.lab._idea"  # an idea's module name while its job runs (one job at a time)
FILE = "<idea>"
MAX_ALPHAS = 20  # a file is an idea with its variants, not a grid search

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
         "globals", "setattr", "delattr"}  # fmt: skip
METHODS = {
    "save", "savez", "savez_compressed", "savetxt", "tofile", "memmap", "to_csv", "to_parquet",
    "to_pickle", "dump", "write_text", "write_bytes", "unlink", "rmtree", "mkdir", "makedirs",
    "touch", "putenv", "environ", "setflags", "seterr", "set_num_threads", "seed",
}  # fmt: skip
CLOSED_PATH = re.compile(
    r"holdout|live_trading|data[/\\]live|cf_views|summary_(cf|is)|2022_2023|^registry$|\.env$"
    r"|(^|[/\\])(registry|reports|scores)[/\\]", re.I,
)  # fmt: skip


# --------------------------------------------------------------------------- the file as text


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
    for n in ast.walk(tree):
        bad = _refused(n, docs)
        if bad:
            out.append(f"line {n.lineno}: {bad}")
    return sorted(set(out), key=lambda s: int(re.search(r"\d+", s).group()))


def _refused(n: ast.AST, docs: set[int]) -> str | None:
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
    elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in CALLS:
        return f"call of {n.func.id}()"
    elif isinstance(n, ast.Attribute):
        if isinstance(n.ctx, (ast.Store, ast.Del)) and _root(n) != "self":
            return f"changes the attribute .{n.attr} of an object it does not own"
        if n.attr in METHODS or n.attr.startswith(("write_", "sink_")):
            return f"use of .{n.attr}: an idea writes nothing and changes no setting"
        if n.attr.startswith("_") and _root(n) != "self":
            return f"use of the private name .{n.attr}"
    elif (isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs
          and CLOSED_PATH.search(n.value)):  # fmt: skip
        return f"names a closed place: {n.value[:60]!r}"
    return None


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
    from veyra.research.alphas.base import REGISTRY

    problems = scan(code)
    if problems:
        raise Refused("; ".join(problems[:8]))
    mod = types.ModuleType(MODULE)
    mod.__file__ = FILE
    before = dict(REGISTRY)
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


def fingerprint(a, code: str) -> str:
    """Identity of a tested configuration: code, constants, neutralisation, transform. Names,
    comments and the thesis do not count, so the same idea sent again is recognised."""
    from veyra.research import evaluate

    if a.fn.__module__ == MODULE:
        # module-level constants are part of the idea; its functions are followed one by one
        body = [n for n in ast.parse(code).body
                if not isinstance(n, (ast.FunctionDef, ast.Import, ast.ImportFrom, ast.Expr))]  # fmt: skip
        text = "\n".join(ast.dump(n) for n in body)
        evaluate._MODULE_SRC[MODULE] = hashlib.sha1(text.encode()).hexdigest()
    return evaluate.config_hash(a, evaluate.HALFLIVES)


def where(e: BaseException, code: str) -> str:
    """The error as one line, with the line of the idea file it came from."""
    if isinstance(e, Refused):
        return str(e)
    line, tb = 0, e.__traceback__
    while tb is not None:
        if tb.tb_frame.f_code.co_filename == FILE:
            line = tb.tb_lineno
        tb = tb.tb_next
    text = f"{type(e).__name__}: {' '.join(str(e).split())}"[:600]
    src = code.splitlines()
    return f"{text} (line {line}: {src[line - 1].strip()[:120]})" if 0 < line <= len(src) else text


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
    elif event.startswith(_NEVER):
        raise PermissionError(f"an idea must not use {event}: no network, processes or settings")
    else:
        return
    for x in paths:
        if isinstance(x, int):
            continue
        full = _norm(x)
        if any(full == c or full.startswith(c + os.sep) for c in _closed):
            raise PermissionError(f"an idea must not open {x}: results and live data are closed")
        cache = full.startswith(_caches) or os.sep + "__pycache__" in full
        if write and (not cache or _by_the_idea()):
            raise PermissionError(f"an idea must not write files: {x}")


@contextlib.contextmanager
def fence():
    """While it is up, this process writes nothing but the library's own caches, opens no
    closed file and no connection, and starts nothing. An audit hook, as in ``leak``: writes
    made by native code (polars) are not seen, the scan refuses those by name."""
    global _on, _closed, _caches
    from veyra.lab.store import lab_dir

    if not getattr(sys, "_veyra_lab_fence", False):
        sys.addaudithook(_hook)
        sys._veyra_lab_fence = True
    root = config.PROJECT_ROOT
    base = lab_dir().parent
    _closed = tuple(map(_norm, (root / "live_trading", root / "reports", config.DATA_DIR / "live",
                                base / "registry", base / "scores", base / "lab")))  # fmt: skip
    # the library's caches, compiled loops, the scratch folder of the check on real data
    dirs = (config.DATA_DIR / "research", os.environ.get("NUMBA_CACHE_DIR"), tempfile.gettempdir())
    _caches = tuple(_norm(d) + os.sep for d in dirs if d)
    bytecode, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    _on += 1
    try:
        yield
    finally:
        _on -= 1
        sys.dont_write_bytecode = bytecode
