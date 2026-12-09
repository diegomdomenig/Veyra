import httpx
import pytest

from veyra.massive import MassiveClient, MassiveError, NotFound
from veyra.massive import client as client_mod

KEY = "secret-key-123"


def make_client(handler) -> MassiveClient:
    return MassiveClient(api_key=KEY, transport=httpx.MockTransport(handler), max_retries=3)


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(client_mod.MassiveClient, "_sleep", staticmethod(lambda *a, **k: None))


def test_sends_bearer_header_and_follows_next_url():
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(req)
        assert req.headers["Authorization"] == f"Bearer {KEY}"
        if "cursor" not in str(req.url):
            return httpx.Response(
                200,
                json={"results": [{"a": 1}], "next_url": "https://api.massive.com/x?cursor=abc"},
            )
        return httpx.Response(200, json={"results": [{"a": 2}]})

    with make_client(handler) as c:
        assert c.fetch_all("/x", {"limit": 1}) == [{"a": 1}, {"a": 2}]
    assert len(seen) == 2


def test_retries_on_429_then_succeeds():
    calls = {"n": 0}

    def handler(req):
        calls["n"] += 1
        if calls["n"] < 3:
            return httpx.Response(429, text="slow down")
        return httpx.Response(200, json={"results": []})

    with make_client(handler) as c:
        assert c.get("/x") == {"results": []}
    assert calls["n"] == 3


def test_404_raises_not_found_and_redacts_key():
    def handler(req):
        return httpx.Response(404, text=f"nothing for apiKey={KEY}")

    with make_client(handler) as c, pytest.raises(NotFound) as exc:
        c.get("/x", {"apiKey": KEY})
    assert KEY not in str(exc.value)


def test_gives_up_after_max_retries():
    def handler(req):
        return httpx.Response(503, text="down")

    with make_client(handler) as c, pytest.raises(MassiveError) as exc:
        c.get("/x")
    assert exc.value.status == 503


def test_single_object_results_are_wrapped():
    def handler(req):
        return httpx.Response(200, json={"results": {"ticker": "AAPL"}})

    with make_client(handler) as c:
        assert c.fetch_all("/x") == [{"ticker": "AAPL"}]
