"""Clean "flow without retail": the fields replaced, the old rules' names kept."""

from dataclasses import dataclass, field

import numpy as np
import pytest

from veyra.research.intraday import r3_run
from veyra.research.intraday.rules import _flow_clean as F
from veyra.research.intraday.rules import f311_flow_without_retail as M


@dataclass
class _D:
    year: int = 2015
    flow: dict = field(default_factory=dict)


def _rest(D):
    f = D.flow
    return f["buy"] - f["rbuy"] - f["odd_b"]


def test_rules_see_the_clean_fields_only():
    one = np.ones((2, 78, 3), np.float32)
    D = _D(flow={"buy": 10 * one, "sell": one, "rbuy": 4 * one, "rsell": one, "odd_b": 2 * one,
                 "odd_s": one, "tbuy": 3 * one, "tsell": one})  # fmt: skip
    assert (_rest(D) == 4).all()  # the old measure: takes off odd lots that ``buy`` never held
    assert (F.without_retail(_rest)(D) == 7).all()
    assert (D.flow["rbuy"] == 4).all()  # the data itself is untouched
    with pytest.raises(FileNotFoundError, match="2015"):
        F.clean(_D(flow={"buy": one}))


def test_every_variant_is_a_rule_of_its_own():
    keys = {r3_run._key(v.fn) for v in M.VARIANTS}
    assert len(keys) == len(M.VARIANTS)
    names = {f"{v.thesis} {v.name}" for v in M.VARIANTS}
    assert all(a in names and b in names for a, b in M.DIFFS)


def test_sealed_years():
    with pytest.raises(PermissionError):
        F.build([2022])
