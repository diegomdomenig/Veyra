"""Mistakes the look-ahead check found on 2026-12-24, looked for in the text of the code."""

import re
from pathlib import Path

import veyra


def test_no_daily_alpha_dates_a_release_by_benzingas_date_alone():
    root = Path(veyra.__file__).parent / "research" / "alphas"
    bad = [f.name for f in root.rglob("*.py")
           if re.search(r'coalesce\("known8", "known"\)', f.read_text(encoding="utf-8"))]  # fmt: skip
    assert bad == []


def test_no_alpha_multiplies_an_hour_of_8_bits():
    """``dt.hour() * 60`` wraps around at 127."""
    src = Path(__file__).parents[1] / "src" / "veyra"
    bad = re.compile(r"dt\.(hour|minute|second|month|day)\(\)\s*\*")
    assert [f.name for f in src.rglob("*.py") if bad.search(f.read_text(encoding="utf-8"))] == []


def test_no_rank_over_every_column_of_the_panel():
    """Ranks are taken among members: the panel's other columns joined the universe later."""
    src = Path(__file__).parents[1] / "src" / "veyra" / "research" / "alphas"
    bare = re.compile(r"ops\.cs_rank\(\w+\)")
    found = [f"{f.name}: {m.group()}" for f in sorted(src.rglob("*.py"))
             for m in bare.finditer(f.read_text(encoding="utf-8"))]  # fmt: skip
    assert found == []
