import json

import pytest

from veyra import llm
from veyra.sec import text_llm as T


@pytest.fixture
def masks(monkeypatch):
    ms = [("ACME", "ticker", True), ("Acme Widgets", "name", False), ("Acme", "name", False),
          ("Target", "name", True), ("WidgetPro", "brand", False), ("Jane Roe", "person", False)]  # fmt: skip
    monkeypatch.setattr(llm, "masks", lambda sid: ms)
    monkeypatch.setattr(llm, "_english", lambda: frozenset({"target", "widgets", "the"}))
    return ms


def test_mask_replaces_variants_longest_first(masks):
    t = ("ACME WIDGETS, Inc. said Acme's WidgetPro sales rose; CEO Jane Roe met Target, our "
         "target customer. See www.acme.com or ir@acme.com.")  # fmt: skip
    out = llm.mask(t, "X")
    assert "Acme" not in out and "ACME" not in out and "WidgetPro" not in out
    assert "the Company said the Company's [a Company brand]" in out
    assert "[a Company executive]" in out
    assert "met the Company, our target customer" in out  # the word stays when not a name
    assert "[web address]" in out and "acme.com" not in out


def test_leaks_counts_distinctive_name_words(masks, monkeypatch):
    monkeypatch.setattr(llm, "masks", lambda sid: masks + [("Acmeco Holdings", "name", False)])
    assert set(llm.leak_words("X")) >= {"ACME", "Acme", "Acmeco"}
    assert llm.leaks("the Company and acmeco and ACME", "X") >= 2
    assert llm.leaks("the Company", "X") == 0


def test_parse_checks_the_schema():
    s = T.PLANS.schema
    assert llm.parse('{"capex": "cut", "hiring": "not_stated", "buyback": "flat"}', s)
    assert llm.parse('{"capex": "down", "hiring": "not_stated", "buyback": "flat"}', s) is None
    assert llm.parse('{"capex": "cut"}', s) is None
    assert llm.parse("no json", s) is None
    r = T.RISK_NEW.schema
    ok = '{"items": [{"i": 1, "specific": true, "happened": false, "topic": "other"}]}'
    assert llm.parse(ok, r)
    assert llm.parse(ok.replace("true", '"yes"'), r) is None


def test_route_pins_the_provider_for_the_default_model():
    assert llm._route(llm.MODEL, None)["order"] == [llm.PROVIDER]
    assert llm._route(llm.MODEL, None)["allow_fallbacks"] is False
    assert "order" not in llm._route("other/model", None)


@pytest.fixture
def fake_api(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "ROOT", tmp_path)
    monkeypatch.setattr(llm, "LEDGER", tmp_path / "ledger.jsonl")
    calls = []

    def ask(task, text, model=llm.MODEL, retries=6, provider=None):
        calls.append(text)
        return {"content": "{}", "parsed": {"capex": "flat", "hiring": "flat", "buyback": "flat"},
                "cost": 0.01, "prompt_tokens": 10, "completion_tokens": 2, "provider": "x"}  # fmt: skip

    monkeypatch.setattr(llm, "ask", ask)
    return calls


def test_run_caches_stops_at_budget_and_books_spend(fake_api):
    units = [(f"u{i}", "text") for i in range(10)]
    st = llm.run(T.PLANS, units, budget=0.05, workers=1)
    assert st["done"] == 5 and st["stopped"]
    st = llm.run(T.PLANS, units, budget=1.0, workers=1)
    assert st["todo"] == 5 and st["done"] == 5  # only the new units are paid for
    assert len(llm.done(T.PLANS)) == 10
    assert llm.ledger_total() == pytest.approx(0.10)
    prompt = json.loads((T.PLANS.path().parent / "prompt.json").read_text())
    assert prompt["system"].startswith(llm.TEXT_ONLY)


def test_run_refuses_past_the_cap(fake_api, monkeypatch):
    monkeypatch.setattr(llm, "CAP", 0.5)
    with pytest.raises(PermissionError):
        llm.run(T.PLANS, [("a", "t")], budget=0.6)


def test_budget_is_booked_before_the_first_call(fake_api, monkeypatch):
    seen = []

    def ask(task, text, model=llm.MODEL, retries=6, provider=None):
        seen.append(llm.ledger_total())  # what a concurrent run would see
        return {"content": "{}", "parsed": None, "cost": 0.01, "prompt_tokens": 1,
                "completion_tokens": 1, "provider": "x"}  # fmt: skip

    monkeypatch.setattr(llm, "ask", ask)
    llm.run(T.PLANS, [("a", "t"), ("b", "t")], budget=0.5, workers=1)
    assert seen == [pytest.approx(0.5)] * 2
    assert llm.ledger_total() == pytest.approx(0.02)
    kinds = [json.loads(x)["kind"] for x in llm.LEDGER.read_text().splitlines()]
    assert kinds == ["reserve", "settle"]


def test_concurrent_runs_cannot_both_pass_the_cap(fake_api, monkeypatch):
    import threading

    monkeypatch.setattr(llm, "CAP", 1.0)
    started, release = threading.Event(), threading.Event()

    def ask(task, text, model=llm.MODEL, retries=6, provider=None):
        started.set()
        release.wait(5)
        return {"content": "{}", "parsed": None, "cost": 0.01, "prompt_tokens": 1,
                "completion_tokens": 1, "provider": "x"}  # fmt: skip

    monkeypatch.setattr(llm, "ask", ask)
    t = threading.Thread(target=llm.run, args=(T.PLANS, [("a", "t")], 0.6), kwargs={"workers": 1})
    t.start()
    assert started.wait(5)
    try:
        with pytest.raises(PermissionError):  # the first run's budget is already booked
            llm.run(T.RISK_NEW, [("b", "t")], budget=0.6)
    finally:
        release.set()
        t.join()
    assert llm.ledger_total() == pytest.approx(0.01)


def test_run_never_starts_a_call_past_the_budget(fake_api):
    st = llm.run(T.PLANS, [(f"u{i}", "t") for i in range(40)], budget=0.05, workers=8)
    assert st["done"] == 5 and st["stopped"] and st["cost"] <= 0.05 + 1e-9
    st = llm.run(T.PLANS, [("x", "t"), ("x", "t")], budget=1.0, workers=2)
    assert st["todo"] == 1 and st["done"] == 1  # a repeated uid is paid for once


def test_failed_calls_book_what_they_were_billed(fake_api, monkeypatch):
    def ask(task, text, model=llm.MODEL, retries=6, provider=None):
        raise llm.AskError("HTTP 400", cost=0.03)  # after two paid, unparseable replies

    monkeypatch.setattr(llm, "ask", ask)
    st = llm.run(T.PLANS, [("a", "t")], budget=1.0, workers=1)
    assert st["failed"] == 1 and st["cost"] == pytest.approx(0.03)
    assert llm.ledger_total() == pytest.approx(0.03)


def test_new_paragraphs_and_plan_excerpt():
    old = "\n".join(["We depend on a few large customers and the loss of any could hurt sales "
                     "and margins materially in any period of the year ahead of us."] * 2)  # fmt: skip
    same = ("We depend on a few large customers and the loss of any could hurt sales and "
            "margins materially in any period of the year ahead of us.")  # fmt: skip
    new = ("In March the FDA issued a warning letter about our main plant, and we halted "
           "shipments of two products while we respond to the agency's findings in full.")  # fmt: skip
    assert T.new_paragraphs(same + "\n" + new, old) == [new]
    assert T.new_paragraphs(same, None) == []
    md = ("Revenue grew.\nWe expect capital expenditures of about 5 percent of sales next year, "
          "up from 3 percent, as we add capacity.\nOther text without the words.")  # fmt: skip
    assert T.plan_excerpt(md).startswith("We expect capital expenditures")
    assert "Other text" not in T.plan_excerpt(md)


def test_a_reply_without_a_cost_stops_the_run_and_keeps_the_budget_booked(fake_api, monkeypatch):
    calls = []

    def ask(task, text, model=llm.MODEL, retries=6, provider=None):
        calls.append(text)
        raise llm.Unpriced("no cost", 0.0)

    monkeypatch.setattr(llm, "ask", ask)
    st = llm.run(T.PLANS, [(f"u{i}", "t") for i in range(20)], budget=0.5, workers=4)
    assert len(calls) == 1 and st["stopped"]  # the first call runs alone
    assert llm.ledger_total() == pytest.approx(0.5)


def _reply(**usage):
    msg = {"content": '{"capex": "flat", "hiring": "flat", "buyback": "flat"}'}
    return 200, {"choices": [{"message": msg}], "usage": usage}


def test_ask_counts_every_billed_attempt(monkeypatch):
    from veyra.news import jev

    answers = [(200, {"choices": [{"message": None}], "usage": {"cost": 0.02}}),
               (599, "broken body"), _reply(cost=0.01)]  # fmt: skip
    monkeypatch.setattr(jev, "_post", lambda *a, **k: answers.pop(0))
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    a = llm.ask(T.PLANS, "t")
    assert a["parsed"]["capex"] == "flat" and a["cost"] == pytest.approx(0.03)
    answers += [(200, {"choices": [{"message": {}}], "usage": {"cost": 0.02}}), _reply()]
    with pytest.raises(llm.Unpriced) as e:
        llm.ask(T.PLANS, "t")
    assert e.value.cost == pytest.approx(0.02)


@pytest.mark.parametrize("budget", [float("nan"), float("inf"), -1.0])
def test_a_meaningless_budget_is_refused(fake_api, budget):
    with pytest.raises(PermissionError):
        llm.run(T.PLANS, [("a", "t")], budget=budget)
    assert not llm.LEDGER.exists()


def test_the_cap_holds_between_processes(tmp_path):
    """Processes that start together book at most ``CAP`` between them."""
    import subprocess
    import sys

    code = (
        "import sys, time, pathlib\n"
        "from veyra import llm\n"
        "from veyra.sec import text_llm as T\n"
        "llm.LEDGER = pathlib.Path(sys.argv[1]) / 'ledger.jsonl'\n"
        "llm.CAP = 1.0\n"
        "total = llm.ledger_total\n"
        "def slow():\n"  # widen the gap between the check and the booking
        "    t = total(); time.sleep(0.3); return t\n"
        "llm.ledger_total = slow\n"
        "(llm.LEDGER.parent / f'ready{sys.argv[2]}').touch()\n"
        "while len(list(llm.LEDGER.parent.glob('ready*'))) < 3: time.sleep(0.01)\n"
        "try:\n"
        "    llm._reserve(T.PLANS, llm.MODEL, 0.6, '')\n"
        "except PermissionError:\n"
        "    sys.exit(3)\n"
    )
    ps = [subprocess.Popen([sys.executable, "-c", code, str(tmp_path), str(i)]) for i in range(3)]
    assert sorted(p.wait(60) for p in ps) == [0, 3, 3]
    lines = (tmp_path / "ledger.jsonl").read_text().splitlines()
    assert [json.loads(x)["cost"] for x in lines] == [0.6]
