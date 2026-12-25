"""What the text of the alphas may not hold: anything that makes a score depend on more than the
panel, the tables and the code. The store of shared inputs (``shared_inputs``) and the caches of
the dx, rx and ix groups cannot see such a thing, and would serve an array of another setting."""

from __future__ import annotations

import ast

import pytest

from veyra.research import shared_inputs as si
from veyra.research import sources

ALPHAS = si._alpha_modules()
# Variables set at run time in the modules the alphas import: each is filled once, with what is
# the same for every caller, or is no part of a computation
KNOWN = {
    ("veyra.macro.known", "global _SESSIONS"),  # the exchange calendar
    ("veyra.research.intraday.alphas.news", "global _CAL"),
    ("veyra.research.intraday.alphas.r2_edgar", "global _PANEL"),
    ("veyra.research.intraday.alphas.r2_edgar", "global _PANEL_OTHER"),
    ("veyra.massive.client", "import random"),  # waits between tries of a download
    ("veyra.sec.client", "import random"),
}
# Names the stamp of the ix group's tables, which is in the store's key by itself
ENV_KNOWN = {("veyra.research.alphas.ix._ix_data", "os.environ")}


def _tree(module: str) -> ast.Module:
    return ast.parse(sources.module_file(module).read_bytes())


def _everything() -> list[str]:
    seen, todo = set(), list(ALPHAS)
    while todo:
        m = todo.pop()
        if m not in seen and m not in si.CUT and m[0] != "?":
            seen.add(m)
            todo += si._imports(_tree(m))
    return sorted(seen)


def _call(n: ast.AST) -> str:
    return ast.unparse(n.func) if isinstance(n, ast.Call) else ""


def state(tree: ast.AST) -> set[str]:
    """Variables set at run time and random numbers without a fixed start."""
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Global):
            out |= {f"global {v}" for v in n.names}
        elif isinstance(n, ast.Import | ast.ImportFrom):
            names = {getattr(n, "module", None), *(a.name for a in n.names)}
            if names & {"random", "secrets", "numpy.random"}:
                out.add("import random")
        elif (f := _call(n)).startswith(("np.random.", "numpy.random.")) and (
            not f.endswith((".default_rng", ".SeedSequence", ".Generator")) or not n.args
        ):
            out.add(f"{f} without a seed")
    return out


def outside(tree: ast.Module) -> set[str]:
    """The environment, the clock, readers the store does not see, and values set on a module
    or on the context."""
    out, modules = set(), {"c", "ctx", "self._c"}
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            modules |= {a.asname or a.name.partition(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            modules |= {a.asname or a.name for a in n.names
                        if sources.module_file(f"{n.module}.{a.name}") is not None}  # fmt: skip
            if n.module in ("polars", "os", "importlib", "builtins"):
                out.add(f"from {n.module} import")
    for n in ast.walk(tree):
        text = ast.unparse(n) if isinstance(n, ast.Attribute) else ""
        if text in ("os.environ", "os.getenv", "importlib.import_module"):
            out.add(text)
        elif _call(n) in ("dt.datetime.now", "datetime.now", "dt.date.today", "date.today",
                          "setattr", "__import__"):  # fmt: skip
            out.add(_call(n))
        elif isinstance(n, ast.Assign | ast.AugAssign | ast.AnnAssign):
            for t in n.targets if isinstance(n, ast.Assign) else [n.target]:
                if isinstance(t, ast.Attribute) and ast.unparse(t.value) in modules:
                    out.add(f"sets {ast.unparse(t)}")
    return out


def nothing_given(tree: ast.AST) -> list[int]:
    """Lines of ``get(key, lambda: None)``: an array that went meanwhile would come back as
    nothing."""
    return [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Call)
            for a in (*n.args[1:], *(k.value for k in n.keywords))
            if isinstance(a, ast.Lambda) and isinstance(a.body, ast.Constant)
            and a.body.value is None]  # fmt: skip


def test_the_checks_find_what_they_look_for():
    bad = """
import os, random, numpy as np
from polars import read_parquet
from veyra.research import ops
K = 1
def f(p, c):
    global K
    K = 2
    np.random.normal(3)
    np.random.default_rng()
    np.random.default_rng(1)
    c.k = 3
    ops.COMPILED = False
    return c.get("x", lambda: None) if os.environ.get("X") else read_parquet("a")
"""
    t = ast.parse(bad)
    assert state(t) == {"global K", "import random", "np.random.normal without a seed",
                        "np.random.default_rng without a seed"}  # fmt: skip
    assert outside(t) == {"from polars import", "os.environ", "sets c.k", "sets ops.COMPILED"}
    assert nothing_given(t) == [14]


@pytest.mark.parametrize("module", ALPHAS)
def test_an_alpha_depends_on_the_panel_the_tables_and_the_code_only(module):
    tree = _tree(module)
    assert not state(tree)
    assert not {(module, s) for s in outside(tree)} - ENV_KNOWN
    assert not nothing_given(tree)


def test_so_do_the_modules_they_import():
    found = {(m, s) for m in _everything() for s in state(_tree(m))}
    assert found <= KNOWN, found - KNOWN
