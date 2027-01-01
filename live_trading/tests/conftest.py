"""For all tests: nothing goes to a phone, no session asks for prices at its end, and none keeps the texts of the news."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture(autouse=True)
def silent(monkeypatch):
    import veyra_live.__main__ as M
    from veyra_live import compare, newstext

    def secret(name):
        raise RuntimeError("not in tests")

    monkeypatch.setattr(M, "secret", secret)
    monkeypatch.setenv("VEYRA_NO_ALERTS", "1")  # ``track.py``
    # the end of a session asks Massive for the prices of its trades
    monkeypatch.setattr(compare, "summary", lambda *a, **k: secret("MASSIVE_API_KEY"))
    # it would read Massive's list into the real folder
    monkeypatch.setattr(newstext, "start", lambda: None)
    monkeypatch.setattr(newstext, "stop", lambda: None)
    monkeypatch.setattr(newstext, "check", lambda: None)
