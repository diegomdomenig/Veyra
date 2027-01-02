"""What an idea file may do: read inputs and return a score, nothing else.

Three parts: ``scan`` reads the syntax tree and refuses imports and calls an alpha never needs
(files, processes, network, evaluating itself, results of closed years); ``load`` runs the file
as a private module and hands back its alphas without leaving them in the library's registry;
``fence`` watches the process while the idea's code runs and refuses writes, network and
changes of the environment that the scan could not see.

An idea reads tables of events with ``ctx.events``, which knows from which session each row counts;
bars, features by session and lists of names also with ``pl.scan_parquet`` or ``pl.read_parquet`` on files under
``data/``. Those the look-ahead check on real data can cut at a chosen day; ``fence`` refuses
the closed places among them, SQL and every other reader of polars, whatever name it is called
by, and ends every table with the last session of the window (``LAST``). ``again`` runs the
file anew for each part of a look-ahead check: a table the file keeps, in a cache or at module
level, would otherwise come from the full data. What the library's helpers keep on the disk
while an idea runs goes to a folder of the lab (``_kept_at``), never into the research data.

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
import time
import types
import warnings
from collections.abc import Iterator
from dataclasses import replace
from pathlib import Path

from veyra import config

MODULE = "veyra.lab._idea"  # an idea's module name while its job runs (one job at a time)
FILE = "<idea>"
MAX_ALPHAS = 20  # a file is an idea with its variants, not a grid search
# The last day an idea sees: later sessions are the holdout. (A holdout run, ``lab.holdout``, is a
# process of its own in which everything is open.)
LAST = config.RESEARCH_END

IMPORTS = {
    "__future__", "bisect", "calendar", "collections", "dataclasses", "datetime", "enum",
    "functools", "itertools", "math", "numba", "numpy", "operator", "polars", "re", "scipy",
    "statistics", "typing", "veyra", "warnings",
}  # fmt: skip
# modules that ours and others hold as attributes: the way to the settings of the process
# (one text: ``real_leak`` takes a file that names one of them on its own for one that uses it)
SYSTEM = frozenset("os sys builtins importlib ctypes shutil subprocess gc inspect".split())  # noqa: SIM905
CLOSED = (  # evaluation, results, downloads: no idea reaches them, and ``Library`` skips them
    "veyra.lab", "veyra.cli", "veyra.dashboard", "veyra.ingest", "veyra.massive", "veyra.llm",
    *(f"veyra.research.{m}" for m in (
        "ahead", "backtest", "evaluate", "fast_eval", "fast_kernels", "leak", "library", "ph",
        "real_leak", "shared_inputs", "slots", "views",
    )),
)  # fmt: skip
# what an idea may import of ours: what these give ends with the panel (``WHOLE``: is cut)
HELPERS = ("veyra.config", "veyra.macro.asof", "veyra.qa.nyse_calendar", *(f"veyra.research.{m}" for m in (
    "alphas", "factors", "figures", "fund", "ops", "relations", "released", "timing",
)))  # fmt: skip
WHOLE = ("veyra.macro.asof", "veyra.research.timing")  # modules that hand out whole tables, not arrays on the panel
# of ``factors``, ``figures`` and ``fund_ontime``: what fills and clears the disk, and the observations
# of all days with no regard to the decision
INSIDE = {"build", "folder", "observations", "on_disk", "prune", "_rows", "_FOLDERS"}
EVALUATES = {"screen", "log_screen", "session"}  # of ``relations``
CALLS = {"open", "eval", "exec", "compile", "__import__", "input", "breakpoint", "exit", "quit",
         "globals", "vars", "setattr", "delattr"}  # fmt: skip
METHODS = {
    "save", "savez", "savez_compressed", "savetxt", "tofile", "memmap", "to_csv", "to_parquet",
    "to_pickle", "dump", "write_text", "write_bytes", "unlink", "rmtree", "mkdir", "makedirs",
    "touch", "putenv", "environ", "environb", "getenv", "getenvb", "unsetenv", "setflags", "seterr", "seterrcall", "set_num_threads", "seed", "set_state",
    "Config", "set_random_seed", "enable_string_cache", "disable_string_cache", "setfirstweekday",
    "use_store", "evict",
}  # fmt: skip
RANDOM = {"default_rng", "Generator", "SeedSequence", "PCG64"}  # of numpy.random: no shared state
# helpers of the library that keep what a function returns under a bare name, on the disk or in
# memory: two ideas with the same name would share it. (``ctx.get`` keeps them apart.)
KEEPERS = {"cached", "_cached", "disk_cached", "memo", "load_or_build", "cached_graph", "cache_dir",
           "_place", "_laid", "_lay_frame", "_peer", "_kept"}  # fmt: skip
COMPILERS = {"njit", "jit", "vectorize", "guvectorize", "cfunc", "stencil"}  # of numba
CLOSED_PATH = re.compile(
    r"(?<!parts_)holdout|live_trading|data[/\\]live|cf_views|summary_(ex|cf|is|ho)|2022_2023"
    r"|^registry$|\.env$"
    r"|ho_root|ho_book|strategy1|research[/\\]strategies"
    r"|(^|[/\\])(registry|reports|scores)[/\\]", re.I,
)  # fmt: skip
# calls whose texts are paths, whatever they look like; elsewhere only what looks like one
OPENS = {"Path", "joinpath", "with_name", "with_stem", "glob", "rglob", "scan_parquet", "read_parquet",
         "events"}  # fmt: skip
LIKE_A_PATH = re.compile(r"[/\\]|\.(parquet|np[yz]|json|csv|md|txt|sqlite|py|env)$", re.I)
SPECIAL = re.compile(r"(?<!\w)__\w+__(?!\w)")  # Python's own names, which lead everywhere


# results and later years under ``data/``, by path from there
CLOSED_DATA = re.compile(
    r"(live|ho_root|ho_book|dashboard|audit_live[^/]*"
    r"|research/(u\d+/)?(registry|scores|strategies|strategy1|lab|lab_holdout)"
    r"|research/intraday/(?!bars5/)(.*/)?(ph|runs|book|judged|checked|early)([_.][^/]*)?)(/.*)?", re.I,
)  # fmt: skip
# where the idea's own code may read: tables, not what evaluations and other jobs wrote
OPEN_DATA = re.compile(
    r"(clean|raw|universe|research/(dx_ev2|fs88|intraday/r2_earnings|llm|news_jev|r2_edgar))(/.*)?",
    re.I,
)
# what lies there and is no table for an idea: older versions, parts of a build, lists of downloads
NO_TABLE = re.compile(r"_before_|stage/|manifest|_days/", re.I)
# a closed year in the name of a file or folder, or the file of the holdout (the folders
# ``parts_holdout`` begin with 2022, which is open)
# what a helper keeps of a panel that goes on after 2023 says so in its name
KEPT_LATER = re.compile(r"research/.*(20(2[4-9]|[3-9]\d)-\d\d-\d\d|panel_v\d+_[\d-]+_all_)", re.I)
LATER = re.compile(r"(?<!\d)20(2[4-9]|[3-9]\d)(?!\d)|(?<!parts_)holdout", re.I)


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
    paths = {id(c) for n in ast.walk(tree) for c in _paths(n)}
    called = {id(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call)}
    for n in ast.walk(tree):
        bad = _refused(n, docs, packages, paths, called)
        if bad:
            out.append(f"line {n.lineno}: {bad}")
    return sorted(set(out), key=lambda s: int(re.search(r"\d+", s).group()))


ONE_WAY = ("read tables with pl.scan_parquet or pl.read_parquet, from files under data/: the "
           "look-ahead check sees no others")  # fmt: skip

NOT_FOR_IDEAS = "it looks after the files behind the helpers, and is not for ideas"
NO_KEEPER = ("it keeps results under a name all ideas share: use ctx.get(name, lambda: ...), whose "
             "names are your own")  # fmt: skip


def _paths(n: ast.AST) -> Iterator[ast.Constant]:
    """The texts of a path that is put together here: ``a / "b"``, ``Path("a", "b")``."""
    parts = []
    if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
        parts = [n.left, n.right]
    elif isinstance(n, ast.Call):
        f = n.func
        if (f.id if isinstance(f, ast.Name) else getattr(f, "attr", "")) in OPENS:
            parts = list(n.args[:1] if getattr(f, "attr", "") == "events" else n.args)
    while parts:
        x = parts.pop()
        if isinstance(x, ast.Constant) and isinstance(x.value, str):
            yield x
        elif isinstance(x, ast.BinOp):
            parts += [x.left, x.right]
        elif isinstance(x, (ast.JoinedStr, ast.List, ast.Tuple)):
            parts += getattr(x, "values", None) or getattr(x, "elts", [])
        elif isinstance(x, ast.IfExp):
            parts += [x.body, x.orelse]


BY_NAME = ("getattr", "attrgetter", "methodcaller")


def _by_name(n: ast.Call, called: str, packages: dict[str, str]) -> str | None:
    """Why this ``getattr`` (or one of its relatives) is refused: what it asks for must be there to
    read, and be something the file may ask for with a dot."""
    given = n.args[1:2] if called == "getattr" else n.args[:1] if called == "methodcaller" else n.args
    for a in given:
        if not (isinstance(a, ast.Constant) and isinstance(a.value, str)):
            return f"{called} with a name that is made as it runs: write the name itself"
        for name in a.value.split("."):
            package = packages.get(_root(n.args[0]), "") if called == "getattr" else ""
            if (name.startswith("_") or _no_use(name) or name in KEEPERS or name in SYSTEM
                    or _reads(package, name) or (package == "veyra" and name in INSIDE)):  # fmt: skip
                return f"{called} of {a.value!r}"
    return None


def _refused(n: ast.AST, docs: set[int], packages: dict[str, str], paths: set[int],
             calls: set[int]) -> str | None:  # fmt: skip
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        if isinstance(n, ast.ImportFrom) and n.level:
            return "relative import"
        names = [a.name for a in n.names]
        if isinstance(n, ast.ImportFrom):
            names = [f"{n.module}.{a}" for a in names]
        for name in names:
            if name.split(".")[0] not in IMPORTS:
                return f"import of {name} (allowed: {', '.join(sorted(IMPORTS))})"
            last = name.rsplit(".", 1)[-1]
            if isinstance(n, ast.ImportFrom) and _no_use(last):
                return f"import of {name}: an idea writes nothing and changes no setting"
            if isinstance(n, ast.ImportFrom) and name.startswith("veyra.") and last in KEEPERS:
                return f"import of {name}: {NO_KEEPER}"
            if name.startswith("veyra") and (
                not any(name == h or name.startswith(h + ".") for h in HELPERS) or last in EVALUATES
            ):
                return (f"import of {name}: evaluation, results and downloads are closed to ideas; "
                        f"open are {', '.join(HELPERS)}")  # fmt: skip
            if isinstance(n, ast.ImportFrom) and name.startswith("veyra.") and last in INSIDE:
                return f"import of {name}: {NOT_FOR_IDEAS}"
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
        if called in BY_NAME:
            return _by_name(n, called, packages)
    elif isinstance(n, ast.Name):
        if n.id in BY_NAME and id(n) not in calls:
            return f"{n.id} without the name it is to ask for"
    elif isinstance(n, ast.Attribute):
        if isinstance(n.ctx, (ast.Store, ast.Del)) and _root(n) != "self":
            return f"changes the attribute .{n.attr} of an object it does not own"
        if n.attr in BY_NAME and id(n) not in calls:
            return f"{n.attr} without the name it is to ask for"
        if n.attr in SYSTEM:
            return f"use of .{n.attr}: an idea needs nothing of the process it runs in"
        if _no_use(n.attr):
            return f"use of .{n.attr}: an idea writes nothing and changes no setting"
        if _reads(packages.get(_root(n), ""), n.attr):
            return f"use of .{n.attr}: {ONE_WAY}"
        if n.attr in KEEPERS and _root(n) != "self":
            return f"use of .{n.attr}: {NO_KEEPER}"
        if n.attr in INSIDE and packages.get(_root(n)) == "veyra":
            return f"use of .{n.attr}: {NOT_FOR_IDEAS}"
        helper = isinstance(n.value, ast.Name) and packages.get(n.value.id) == "veyra"
        if helper and n.attr in EVALUATES:
            return f"use of .{n.attr}: the lab evaluates"
        if n.attr.startswith("__" if helper else "_") and _root(n) != "self":
            return f"use of the private name .{n.attr}"
    elif isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs:
        if CLOSED_PATH.search(n.value) and (id(n) in paths or LIKE_A_PATH.search(n.value)):
            return f"names a closed place: {n.value[:60]!r}"
        if m := SPECIAL.search(n.value):
            return f"names {m[0]}, a part of Python an idea has no use for"
    return None


def _no_use(name: str) -> bool:
    return name in METHODS or name.startswith(("write_", "sink_"))


def uses_library(code: str) -> bool:
    """Whether the file imports more of ours than ``ops`` and ``alpha``: helpers that keep
    tables in memory from one call to the next."""
    plain = {
        "veyra.config",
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
        if any(x.split(".")[0] == "veyra" and x not in plain and not x.startswith("veyra.config.")
               for x in names):  # fmt: skip
            return True
    return False


def describe(code: str) -> tuple[str, str]:
    """(thesis, data): the file's docstring, and the data it uses: its "Data:" line and the
    inputs its code names (``p.close``, ``ctx.r_now``, ``fund:mcap``)."""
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
    computes or keeps then belongs to the world the run takes place in.

    ``__wrapped__`` shows the check the idea's code, as one function that holds the whole file:
    it looks there for the names of columns that need more than a cut (``real_leak._reaches``)."""

    def fn(p, ctx):
        with fence(), private(code) as alphas:
            return next(x for x in alphas if x.name == a.name).fn(p, ctx)

    fn.__wrapped__ = types.FunctionType(
        compile(_without_docs(ast.parse(code)), FILE, "exec"),
        {"__name__": MODULE} | {k: v for k, v in _names(a).items() if _ours(v)},
    )
    return replace(a, fn=fn)


def _names(a) -> dict:
    """The names of the file of an alpha as ``private`` loaded it."""
    mod = sys.modules.get(MODULE)
    return vars(mod) if mod is not None else getattr(a.fn, "__globals__", {})


def _ours(v) -> bool:
    """Whether a value in an idea's file is a function or a module of somebody else."""
    of = getattr(v, "__module__" if callable(v) else "__name__", None)
    return of != MODULE and isinstance(v, (types.FunctionType, types.ModuleType))


def fingerprint(a, code: str) -> str:
    """Identity of a tested configuration: code, constants, neutralisation, transform.

    For a plain alpha, a function under ``@alpha(...)`` at the top level of the file and without
    defaults, its name, that of its function, comments, docstrings and the thesis do not count,
    so the same idea sent again is recognised. Everything else at the top level of the file
    does, imports and helpers too: what a compiled or cached helper does cannot be seen from the
    function that calls it. The file's other alphas count only where the code names them, so a
    new variant leaves the earlier ones what they were.

    Any other alpha (a lambda, a closure, a method, a ``partial``, a function made in a loop) may
    hold values that no hash of the function shows: it is the whole file, comments and
    docstrings apart, and its name there.

    The auction is part of it: behind the identity of an idea traded at the open stands ``OPEN``,
    and what comes before is that of the same idea at the close (``twin``)."""
    from veyra.research.alphas.base import TWIN

    if a.at == "open":
        return fingerprint(replace(a, name=a.name.removesuffix(TWIN), at="close"), code) + OPEN
    from veyra.research import evaluate

    if not code:  # an alpha of the library
        return evaluate.config_hash(a, evaluate.HALFLIVES)
    tree = _without_docs(ast.parse(code))
    library = {k: v for k, v in sorted(_names(a).items()) if _ours(v)}
    if found := _plain(a.fn, tree):
        rest = [n for n in tree.body if not _is_alpha(n)]
        named = {x.id for n in tree.body for x in ast.walk(n) if isinstance(x, ast.Name)}
        rest += [n for n in tree.body if _is_alpha(n) and n.name in named]
        text = "\n".join(map(ast.dump, rest))
    else:
        found, text = compile("None", FILE, "eval"), f"{a.name}\n{ast.dump(tree)}"
    # what ``config_hash`` is to see: this code under a name that is always the same, the text
    # above as the source of its module, and what the file has of the library
    fn = types.FunctionType(found, library, "alpha", (library,))
    fn.__module__, fn.__qualname__ = MODULE, "alpha"
    evaluate._MODULE_SRC[MODULE] = hashlib.sha1(text.encode()).hexdigest()
    return evaluate.config_hash(replace(a, fn=fn), evaluate.HALFLIVES)


OPEN = "@open"


def twin(conf: str) -> str:
    """The identity (``fingerprint``) of the same idea traded at the other auction."""
    return conf.removesuffix(OPEN) if conf.endswith(OPEN) else conf + OPEN


def _plain(fn, tree: ast.Module) -> types.CodeType | None:
    """The code of a plain alpha of the file (see ``fingerprint``), compiled without docstrings;
    None for any other."""
    if not (isinstance(fn, types.FunctionType) and fn.__module__ == MODULE) or (
        fn.__defaults__ or fn.__kwdefaults__ or fn.__closure__ or vars(fn)
    ):  # fmt: skip
        return None
    at = (fn.__code__.co_name, fn.__code__.co_firstlineno)
    if at not in {(n.name, n.decorator_list[0].lineno) for n in tree.body if _is_alpha(n)}:
        return None
    parts = compile(tree, FILE, "exec").co_consts
    return next((c for c in parts if isinstance(c, types.CodeType)
                 and (c.co_name, c.co_firstlineno) == at), None)  # fmt: skip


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


KEYS = re.compile(r"KEY|SECRET|TOKEN|PASSW|CREDENTIAL|USER_AGENT", re.I)


def no_keys() -> None:
    """Take the keys of the data suppliers out of this process's environment before an idea runs:
    what is not there gets into no error text and no log. Nothing here downloads."""
    for name in [k for k in os.environ if KEYS.search(k)]:
        del os.environ[name]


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


def _switches() -> dict:
    """The constants that say what is open and what counts: plain values in capitals, of the
    settings, of the lab and of all the library's modules, those closed to ideas too."""
    import datetime

    plain = (int, float, str, tuple, frozenset, datetime.date, Path, re.Pattern, type(None))
    return {(name, k): v for name, m in list(sys.modules.items())
            if m is not None and name.startswith("veyra.")
            for k, v in vars(m).items() if k.isupper() and isinstance(v, plain)}  # fmt: skip


class Library:
    """The functions and constants of the library's modules as they were, and the switches
    (``_switches``): an idea that got past the scan and opened the holdout must not be followed
    by another one in the same process."""

    def __init__(self):
        self.was = {k: _kept(v) for k, v in self._look().items()}
        self.switches = _switches()

    def switched(self) -> list[str]:
        """The switches that are no longer as they were."""
        now = _switches()
        return [".".join(k) for k, v in self.switches.items()
                if type(now.get(k)) is not type(v) or now[k] != v]  # fmt: skip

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
        was = [".".join(k) for k, v in self.was.items() if not _same(v, now.get(k))]
        return self.switched() + was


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
_scratch: tuple[str, ...] = ()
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
    if not config.HOLDOUT_OPEN and KEPT_LATER.match(rel or ""):
        raise PermissionError(f"an idea must not open {path}: sessions after {LAST} are closed")
    if by_idea and rel is None:
        raise PermissionError(f"an idea must not open {path}: {ONE_WAY}")
    if by_idea and (not OPEN_DATA.fullmatch(rel) or NO_TABLE.search(rel)):
        raise PermissionError(f"an idea must not open {path}: tables are in data/clean, data/raw "
                              "and data/universe (docs/lab/README.md)")  # fmt: skip


def _later(file: str) -> bool:
    """Whether a file under ``data/`` is one of the closed years."""
    return not config.HOLDOUT_OPEN and bool(LATER.search(_data(_norm(file)) or ""))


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


# Columns that date a row, the best first: when it was known, else when it happened or began.
# Behind the first eight come those of tables that have none of these.
DATED = (
    "known", "avail", "filed", "date", "session_date", "session", "published", "ts",
    "declaration_date", "filing_date", "accepted", "release_date", "first_post_date",
    "execution_date", "rank_day", "meeting_start", "last_filed", "action_date", "signed",
    "first_date", "start_date", "valid_from", "from_period", "first", "start", "on", "day",
    "event_date", "ex_dividend_date",
)  # fmt: skip
# the last patents granted by the end of 2023, by the letters before the number
PATENTS = {"": 11_856_880, "D": 1_009_401, "PP": 35_565, "RE": 49_770}


def _dated(schema, rel: str) -> tuple[object, list[str]]:
    """The look-ahead check's rule for a table, and the columns that date its rows."""
    import polars as pl

    from veyra.research import real_leak

    rule = real_leak.rule_of(rel, schema.names())
    own = [rule.col] if rule and rule.col and rule.kind != "via" else []
    dated = [c for c in (*own, *DATED) if schema.get(c) in (pl.Date, pl.Datetime)
             or (schema.get(c) == pl.String and c not in ("first", "start", "on", "day"))]  # fmt: skip
    return rule, dated[:1] if dated and dated[0] in (*own, *DATED[:8]) else dated


def _early(schema, c: str):
    """Whether column ``c`` says a day up to ``LAST``; null where it says none."""
    import polars as pl

    x = pl.col(c)
    if schema[c] == pl.String:  # 2023-12-31, whatever comes behind it, or 20231231
        x = x.str.replace_all("-", "")
        return pl.when(x != "").then(x <= f"{LAST:%Y%m%d}~")
    return x.cast(pl.Date) <= LAST


def _sealed(scan, source, *a, **kw):
    """A table for one of the library's loaders. They end with the last session of the panel they
    are given, and an idea can give them one with later dates: so the rows after ``LAST`` are not
    there for them either. The rest of a row stays as it is, unlike in ``_until``, and so do lists of
    names: the period of a company's number may begin in 2024 for a stock of 2017."""
    import polars as pl

    sources = list(source) if isinstance(source, (list, tuple)) else [source]
    files = [f for x in sources for f in _files(x)]
    rel = _data(_norm(files[0])) if files else None
    if rel is None:
        return scan(source, *a, **kw)
    early = [f for f in files if not _later(f)]
    lf = scan(source if len(early) == len(files) else early or files, *a, **kw)
    if not early:
        return lf.head(0)
    schema = lf.collect_schema()
    rule, dated = _dated(schema, rel)
    if not dated or (rule and rule.kind == "static"):
        return lf
    return lf.filter(pl.coalesce(_early(schema, c) for c in dated).fill_null(True))


def _until(lf, rel: str):
    """A table up to ``LAST``, by the date on which its rows are known, or else happened. Where
    no column says it, the number of a filing (its year) or of a patent does; a dividend without
    a day of declaration counts from its ex-date.

    Within a row, what belongs to a later day is not told either: ends after ``LAST`` are set to
    it, and values that came later, or that the table holds as they are today, are empty (the
    ``later`` and ``blank`` columns of the look-ahead check's rules)."""
    import polars as pl

    schema = lf.collect_schema()
    rule, dated = _dated(schema, rel)

    def early(c):
        return _early(schema, c)

    told = {}
    alt = ("end", "valid_to", "near_to") if rel.startswith("clean/alt/") else ()
    for c in (*(rule.clip if rule else ()), "known_end", *alt):
        if schema.get(c) == pl.Date:
            told[c] = pl.when(early(c).not_()).then(LAST).otherwise(pl.col(c)).alias(c)
    for c, day, _ in rule.later if rule else ():
        if c in schema and day in schema:
            told[c] = pl.when(early(day)).then(pl.col(c)).alias(c)
    for c in rule.blank if rule else ():
        if c in schema:
            told[c] = pl.lit(None, dtype=schema[c]).alias(c)
    if dated:
        static = rule is not None and rule.kind == "static"  # (no beginning: from the start)
        lf = lf.filter(pl.coalesce(early(c) for c in dated).fill_null(static))
    elif not config.HOLDOUT_OPEN and (  # (by numbers only the end of 2023 can be told)
        number := next((c for c in ("patent_id", "citing_id") if c in schema), None)
    ):
        x = pl.col(number).cast(pl.String)
        n = x.str.extract("([0-9]+)$").cast(pl.Int64)
        lf = lf.filter(n <= x.str.extract("^([A-Z]*)").replace_strict(PATENTS, default=2**40))
    elif "accn" in schema:  # 0001234567-23-000123
        later = pl.lit(f"{LAST.year - 1999:02}")
        lf = lf.filter(pl.col("accn").str.slice(11, 2).is_between(later, pl.lit("89")).not_())
    elif "year" in schema and schema["year"].is_integer():
        lf = lf.filter(pl.col("year") <= LAST.year)
    elif "congress" in schema:  # two years each, the first from 1789
        lf = lf.filter(pl.col("congress") * 2 + 1787 <= LAST.year)
    return lf.with_columns(told.values()) if told else lf


def _not_by_hand(source, files: list[str], names: list[str]) -> None:
    """Refuse a table that says when its rows were known: an idea takes it from ``ctx.events``, which
    gives each row the session that may use it. By its ``known`` or a date of publication an idea is
    easily a day early, and the check on real data sees that only where something came out late on a
    day it looks at. Bars and features by session stay open, they have rows for every day; and so do
    lists of names and calendars that are published ahead."""
    from veyra.research import real_leak, timing

    for rel in files:
        t = timing.table_of(rel, names)
        if t is None or t.rule == "day" or (t.known or t.stamp) not in names:
            continue
        if (rule := real_leak.rule_of(rel, names)) and rule.kind in ("static", "fomc"):
            continue
        own = [c for c in names if c not in (t.known, t.stamp, "security_id", "src_id", "dst_id")][:2]
        raise PermissionError(
            f"an idea must not open {source} by itself: its rows became known at different times. Take "
            f'ctx.events("{_data(_norm(source)) or rel}", {own!r}): each row with the session that may use it '
            "(_t) and its stock (_i); where=pl.col(...) == ... filters while it is read (docs/lab/README.md)")  # fmt: skip


# tables whose rows from 2024 on lie in a file or folder of their own
APART = {"clean/intraday/daily_features.parquet": "daily_features_holdout.parquet",
         "clean/intraday/premarket/*.parquet": "../premarket_holdout/*.parquet",
         "clean/intraday/preclose/*.parquet": "../preclose_holdout/*.parquet"}  # fmt: skip


def _and_later(sources: list) -> list:
    """In a holdout run: with a table that is split at 2024, its second part too."""
    if not config.HOLDOUT_OPEN:
        return sources
    more = [Path(os.path.normpath(Path(x).parent / other)) for x in sources for rel, other in APART.items()
            if Path(x) == config.DATA_DIR / rel]  # fmt: skip
    return [*sources, *(x for x in more if x not in map(Path, sources) and _files(x))]


def _named(source) -> bool:
    """Whether a table is asked for by the path of its file or files."""
    sources = source if isinstance(source, (list, tuple)) else [source]
    return bool(sources) and all(isinstance(x, (str, os.PathLike)) for x in sources)


def _readers(scan, read):
    """``pl.scan_parquet`` and ``pl.read_parquet`` for the time an idea runs, on top of those
    in place (``real_leak`` puts its own there)."""

    def scan_parquet(source, *a, **kw):
        global _through
        sources = list(source) if isinstance(source, (list, tuple)) else [source]
        _note(sources)
        if not _by_the_idea():  # one of the library's loaders
            if sys._getframe(1).f_globals.get("__name__") not in WHOLE:
                return library(source, *a, **kw)
            first = _data(_norm(sources[0])) or ""
            more = _and_later(sources)
            return _until(scan(source if more == sources else more, *a, **kw), first)
        mine = _allowed(_and_later(sources))
        files = [_data(_norm(f)) for x in mine for f in _files(x)]
        through, _through = _through, True
        try:
            lf = scan(source if mine == sources else mine, *a, **kw)
            _not_by_hand(sources[0], files, lf.collect_schema().names())
            return _until(lf, files[0] if files else "")
        finally:
            _through = through

    def read_parquet(source, *a, columns=None, **kw):
        if not _by_the_idea():
            _note(list(source) if isinstance(source, (list, tuple)) else [source])
            if config.HOLDOUT_OPEN or not _named(source):
                return read(_kept_at(source), *a, columns=columns, **kw)
            return chosen(library(source, *a, **plain(kw)), columns)
        return chosen(scan_parquet(source, *a, **plain(kw)), columns)

    def library(source, *a, **kw):
        if config.HOLDOUT_OPEN or not _named(source):
            return scan(_kept_at(source), *a, **kw)
        return _sealed(scan, _kept_at(source), *a, **kw)

    def plain(kw):
        return {k: v for k, v in kw.items()
              if k not in ("use_pyarrow", "memory_map", "pyarrow_options")}  # fmt: skip

    def chosen(lf, columns):
        if columns is not None:
            names = lf.collect_schema().names()
            lf = lf.select([names[c] if isinstance(c, int) else c for c in columns])
        return lf.collect()

    return scan_parquet, read_parquet


# The library's helpers keep what they compute under ``data/research``, for every run. What they
# would write there while a job runs goes to a folder of the lab's own instead, and is found there
# again: an idea leaves no trace outside the lab.
# This folder (``Worker`` sets it); without one nothing may be written. Text and no ``Path``: those it
# finds in our modules the check on real data turns into folders of its own, and would not find here
# the arrays by session that it cuts.
keep: str | None = None
_ELSEWHERE = re.compile(r"research/((u\d+/)?(shared|lab|locks)|numba_cache)(/|$)", re.I)
_stat, _makedirs = os.stat, os.makedirs


def _kept_at(path, write: bool = False):
    """Where a file under ``data/research`` is to be written, or was by an earlier job; every
    other path as it is.

    Not while a look-ahead check runs: what is computed there comes from data that were cut or
    made up, and must not meet the results of real runs under the same name."""
    if keep is None or not isinstance(path, (str, os.PathLike)):
        return path
    from veyra.research import leak, real_leak

    on = real_leak._ACTIVE
    if (on["world"] is not None and not on["own"]) or (write and (
        on["world"] is not None or on["guard"] or leak._GUARD["on"])):  # fmt: skip
        return path
    rel = _data(_norm(path)) or ""
    if not rel.startswith("research/") or _ELSEWHERE.match(rel):
        return path
    mine = Path(keep) / rel.removeprefix("research/")
    if write:
        _makedirs(mine.parent, exist_ok=True)
        return mine
    with contextlib.suppress(OSError):
        _stat(path)
        return path
    with contextlib.suppress(OSError):
        _stat(mine)
        return mine
    return path


def sweep(days: float = 7) -> None:
    """Delete what nobody wrote again for a week: panels, tables and code move on, and names in
    the library's caches with them."""
    for f in Path(keep).rglob("*") if keep else ():
        with contextlib.suppress(OSError):  # in use, or gone
            if f.is_file() and time.time() - f.stat().st_mtime > days * 86400:
                f.unlink()


def _kept_files() -> list[tuple[object, str, object]]:
    """(object, name, replacement): Python's and polars' ways to a file, led by ``_kept_at``."""
    import builtins
    import io

    import polars as pl

    opened, write_parquet = io.open, pl.DataFrame.write_parquet

    def led(f, n: int = 1):
        """``f`` writes to its first ``n`` arguments."""

        @functools.wraps(f)
        def g(*a, **kw):
            return f(*(_kept_at(x, write=True) for x in a[:n]), *a[n:], **kw)

        return g

    def open_(file, mode="r", *a, **kw):
        return opened(_kept_at(file, any(c in mode for c in "wax+")), mode, *a, **kw)

    def stat(path, *a, **kw):
        return _stat(_kept_at(path), *a, **kw)

    def mkdir(path, *a, **kw):
        at = _kept_at(path, write=True)
        return os_mkdir(path, *a, **kw) if at is path else _makedirs(at, exist_ok=True)

    def write(self, file, *a, **kw):
        if isinstance(file, (str, os.PathLike)):
            file = _kept_at(file, write=True)
            if (
                not _may_write(_norm(file)) or _by_the_idea()
            ):  # polars writes past Python's audit hook
                raise PermissionError(f"an idea must not write files: {file}")
        return write_parquet(self, file, *a, **kw)

    os_mkdir = os.mkdir
    return [(builtins, "open", open_), (io, "open", open_), (os, "stat", stat),
            (os, "mkdir", mkdir), (os, "replace", led(os.replace, 2)),
            (os, "rename", led(os.rename, 2)), (os, "unlink", led(os.unlink)),
            (os, "remove", led(os.remove)), (pl.DataFrame, "write_parquet", write)]  # fmt: skip


def _may_write(full: str) -> bool:
    """Whether the library's code may write here while a job runs."""
    inside = _data(full) is not None  # (the data root of a test lies in the temporary folder)
    full += os.sep  # (a folder itself counts too)
    return (full.startswith(_caches if inside else _caches + _scratch)
            or f"{os.sep}__pycache__{os.sep}" in full)  # fmt: skip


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
            if not own and keep is not None and full.startswith(_norm(keep)):
                continue
            if own and _data(full) is not None:
                raise PermissionError(f"an idea must not open {x}: {ONE_WAY}")
            _check(x, own)
            continue
        if not _may_write(full) or _by_the_idea():
            _check(x, False)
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
    """While it is up, this process writes nothing but what the library's helpers keep (into the
    lab's own folder and the shared store: ``_kept_at``), opens no closed file and no connection,
    and starts nothing. An audit hook, as in ``leak``: writes made by native code are not seen,
    so polars' own is led and judged by name.

    The random state shared by a process starts from the same place each time, so a score does
    not depend on what ran before."""
    global _on, _closed, _caches, _scratch, _code
    import numpy as np
    import polars as pl

    from veyra.research import leak, panel, real_leak, slots  # noqa: F401 - (for ``_kept_at``)

    if not getattr(sys, "_veyra_lab_fence", False):
        sys.addaudithook(_hook)
        sys._veyra_lab_fence = True
    root = config.PROJECT_ROOT
    _closed = tuple(map(_norm, (root / "live_trading", root / "reports")))
    here = Path(__file__).parents[1]
    _code = tuple(_norm(d) + os.sep for d in (sys.prefix, sys.base_prefix, here))
    # the lab's folder, the shared store and its lock, compiled loops; and, outside the data, the scratch folder
    # of the check on real data
    dirs = (keep, panel.research_dir() / "shared", slots.LOCK_DIR,
            config.DATA_DIR / "research" / "numba_cache")  # fmt: skip
    _caches = tuple(_norm(d) + os.sep for d in dirs if d)
    dirs = (os.environ.get("NUMBA_CACHE_DIR"), tempfile.gettempdir())
    _scratch = tuple(_norm(d) + os.sep for d in dirs if d)
    bytecode, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    np.random.seed(0)
    pl.set_random_seed(0)
    readers = _readers(pl.scan_parquet, pl.read_parquet)
    new = [(pl, "scan_parquet", readers[0]), (pl, "read_parquet", readers[1]), *_doors()]
    new += [] if _on else _kept_files()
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
