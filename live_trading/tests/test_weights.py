"""The weights of the trades, quarter by quarter."""

import json
from datetime import date

import pytest
from veyra_live import decide, decide_events, decide_market, decide_news
from veyra_live import weights as W
from veyra_live.model import Exit

FILE = {"plan": "half", "quarters": ["2026-07-01", "2026-10-01"], "weights": {"EV39": [1.0, 0.5], "R12": [0.8, 1.2]},
        "next": {"data_to": "2026-12-08", "weights": {"EV39": 0.9, "R12": 1.1}}, "more": "research's own"}  # fmt: skip


@pytest.fixture
def path(tmp_path):
    p = tmp_path / "live" / "weights.json"
    p.parent.mkdir()
    p.write_text(json.dumps(FILE))
    return p


def test_the_quarter_of_the_session(path):
    assert W.load(date(2026, 12, 28), ["EV39", "R12"], path) == ({"EV39": 0.5, "R12": 1.2}, [])
    assert W.load(date(2026, 9, 30), (), path) == ({"EV39": 1.0, "R12": 0.8}, [])


def test_an_old_file_stays_in_use_and_says_so(path):
    w, why = W.load(date(2027, 1, 4), (), path)
    assert w["EV39"] == 0.5 and "2026-10-01" in why[0]


@pytest.mark.parametrize("to, taken", [("2026-12-31", True), ("2026-12-30", False), ("2027-01-04", False)])
def test_before_its_first_session_a_quarter_has_the_weights_solved_from_all_data_before_it(path, to, taken):
    new = FILE["next"] | {"data_to": to}
    path.write_text(json.dumps(FILE | {"next": new}))
    w, why = W.load(date(2027, 1, 4), (), path)
    assert (w, why) == (new["weights"], []) if taken else w["EV39"] == 0.5 and to in why[0]
    assert W.load(date(2026, 12, 31), (), path)[0]["EV39"] == 0.5
    assert W.load(date(2027, 4, 1), (), path)[1]  # a quarter later they are old
    assert ("from 2027-01-01" in W.copy(path, path.with_name("new.json"))) == taken


def test_a_trade_without_a_weight(path):
    w, why = W.load(date(2026, 12, 28), ["EV39", "NEW"], path)
    assert w["NEW"] == 1.0 and "NEW" in why[0]


@pytest.mark.parametrize("change", [{"weights": {"EV39": [1.0]}}, {"weights": {"EV39": [1.0, -1.0]}}, {"weights": {}},
                                    {"weights": {"EV39": [1.0, float("nan")]}}, {"next": {"data_to": "2026-12-31", "weights": {"EV39": -1}}}, {"quarters": ["2026-10-01", "2026-07-01"]}])  # fmt: skip
def test_a_file_that_is_wrong(path, change, tmp_path):
    path.write_text(json.dumps(FILE | change))
    w, why = W.load(date(2026, 12, 28), ["EV39"], path)
    assert w == {"EV39": 1.0} and "no weights" in why[0]
    with pytest.raises(ValueError):
        W.copy(path, tmp_path / "new.json")
    assert not (tmp_path / "new.json").exists()


def test_every_exit_of_the_rules_has_its_weight_by_name():
    from veyra_live import decide_peers

    rules = [getattr(m, k) for m in (decide, decide_events, decide_market, decide_news) for k in vars(m)]
    labels = {e.label for x in rules if isinstance(x, tuple) for e in x if isinstance(e, Exit)}
    assert labels | set(decide_peers.EDGE) | {"L-04"} == set(W.TRADES)


def test_no_file(tmp_path):
    w, why = W.load(date(2026, 12, 28), ["EV39"], tmp_path / "none.json")
    assert w == {"EV39": 1.0} and why


def test_the_copy(path, tmp_path):
    new = tmp_path / "copy" / "weights.json"
    assert "2 trades" in W.copy(path, new)
    d = json.loads(new.read_text())
    assert "more" not in d and d["next"] == FILE["next"]
    path.write_text(json.dumps(FILE | {"weights": {"EV39": [1.0, 0.7]}}))
    said = W.copy(path, new)
    assert "0.5 -> 0.7" in said and "R12" in said and W.load(date(2026, 12, 28), (), new)[0] == {"EV39": 0.7}
