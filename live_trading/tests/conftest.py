"""For all tests: nothing goes to a phone, and no session asks for prices at its end."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture(autouse=True)
def silent(monkeypatch):
    import veyra_live.__main__ as M
    from veyra_live import compare

    def secret(name):
        raise RuntimeError("not in tests")

    monkeypatch.setattr(M, "secret", secret)
    monkeypatch.setenv("VEYRA_NO_ALERTS", "1")  # ``track.py``
    # the end of a session asks Massive for the prices of its trades
    monkeypatch.setattr(compare, "summary", lambda *a, **k: secret("MASSIVE_API_KEY"))
