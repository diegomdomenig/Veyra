"""For all tests: nothing goes to a phone."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture(autouse=True)
def silent(monkeypatch):
    import veyra_live.__main__ as M

    def secret(name):
        raise RuntimeError("not in tests")

    monkeypatch.setattr(M, "secret", secret)
