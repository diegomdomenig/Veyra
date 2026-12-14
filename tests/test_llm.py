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
