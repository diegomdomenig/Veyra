"""Every r2 alpha runs: one call each on a synthetic panel, the disk tables cut to their first
rows.

``test_alpha_registry_leak`` skips the theses whose tables have no rows for the synthetic ids
(``UNTESTABLE``: their score is constant, so a leak check would test nothing), and a skipped
alpha was never called: AN78 and AN79 raised a TypeError in every variant for days without a
failing test. This file only asks that an alpha returns a (T, N) array.

The work runs in a subprocess, because the modules memoise tables they load and a cut-down one
must not reach another test. The child writes nothing under the data root: the groups' disk
caches go to a temporary directory and polars writes into the root are dropped.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from veyra import config
from veyra.research.alphas import REGISTRY

ROWS = 2000  # rows kept of each table; the small macro, ETF and identity tables stay whole
WHOLE = ("macro", "etf", "ticker_map", "security_master")
T, N = 400, 40

# families that raise only because no table row is left for the synthetic ids
NO_ROWS = {
    "r2_ow80_activist_sub5": "SchemaError",
    "r2_sh60_ftd_persistence": "IndexError",
    "r2_sh76_constraint_x_disagreement": "IndexError",
    "r2_sh77_short_constraint_index": "IndexError",
    "r2_sh79_flow_in_constrained_names": "IndexError",
}


def _family(name: str) -> str:
    return name.split("__")[0]


R2 = sorted(n for n in REGISTRY if n.startswith("r2_"))
BASES = sorted({_family(n): n for n in reversed(R2)}.values())  # the first name of each family


def _child(which: str, tmp: Path) -> dict[str, str]:
    """Run the alphas; name -> error type and message of those that failed."""
    import os
    import warnings

    import conftest  # noqa: F401  (the write guard on the data root)
    import numpy as np
    import polars as pl

    from veyra.research import leak
    from veyra.research.alphas.dx import (
        _ev2_common,
        _ev2_filing,
        _ev_common,
        _fl_data,
        _fn_data,
        _px_util,
    )

    for m in (_ev_common, _ev2_common, _fl_data, _fn_data, _px_util):
        m.ROOT = tmp / m.__name__.rsplit(".", 1)[-1]
    # else the first run after a data rebuild parses every company-facts file (9 minutes)
    _ev2_filing.CACHE = _ev2_filing.FACTS_DIR = tmp

    scan, write = pl.scan_parquet, pl.DataFrame.write_parquet

    def cut(source, *a, **k):
        first = source[0] if isinstance(source, (list, tuple)) else source
        name = str(first).replace("\\", "/").lower()
        lf = scan(source)
        return lf if any(w in name for w in WHOLE) else lf.limit(ROWS)

    def read(source, *a, columns=None, **k):
        lf = cut(source)
        return (lf.select(columns) if columns else lf).collect()

    def write_outside(df, file, *a, **k):
        if isinstance(file, (str, os.PathLike)) and conftest._inside(file):
            return None
        return write(df, file, *a, **k)

    pl.scan_parquet, pl.read_parquet = cut, read
    pl.DataFrame.write_parquet = write_outside

    p, snap, fd = leak.synthetic(T=T, N=N, seed=0)
    post, known = leak.disk_inputs(p)
    errors, ctx, family = {}, None, None
    for n in BASES if which == "bases" else R2:
        if _family(n) != family:  # one context per family: its variants share the inputs
            family, ctx = _family(n), leak._ctx(p, snap, fd, 0, post | known)
        try:
            with np.errstate(all="ignore"), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                x = np.asarray(REGISTRY[n].fn(p, ctx))
            if x.shape != (T, N):
                errors[n] = f"shape {x.shape}"
        except Exception as e:  # every failure is reported, not only the first
            errors[n] = f"{type(e).__name__}: {str(e)[:200]}"
    return errors


@pytest.mark.skipif(
    not (config.DATA_DIR / "clean" / "sec" / "facts.parquet").exists(),
    reason="needs the tables on disk (their schemas and first rows)",
)
@pytest.mark.parametrize("which", ["bases", pytest.param("all", marks=pytest.mark.slow)])
def test_every_r2_alpha_runs(which, tmp_path):
    out = tmp_path / "errors.json"
    r = subprocess.run(
        [sys.executable, __file__, which, str(tmp_path), str(out)],
        cwd=Path(__file__).parent, capture_output=True, text=True, timeout=1200,
    )  # fmt: skip
    assert r.returncode == 0, r.stderr[-3000:]
    errors = json.loads(out.read_text(encoding="utf-8"))
    bad = {n: e for n, e in errors.items() if not e.startswith(NO_ROWS.get(_family(n), "\0"))}
    assert not bad, "\n".join(f"{n}: {e}" for n, e in bad.items())


def test_the_allow_list_names_r2_families():
    assert set(NO_ROWS) <= {_family(n) for n in R2}


if __name__ == "__main__":
    which_, tmp_, out_ = sys.argv[1:]
    Path(out_).write_text(json.dumps(_child(which_, Path(tmp_))), encoding="utf-8")
