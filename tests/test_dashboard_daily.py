"""The choice of daily alphas (``veyra.lab.pages``) and the Daily tab (``veyra.dashboard.daily``), on a small lab of made-up tests."""

from __future__ import annotations

import json

import numpy as np
import polars as pl
import pytest

from veyra.dashboard import daily
from veyra.lab import pages
from veyra.lab.store import Store

DAYS = np.array([d for d in np.arange("2016-01-01", "2024-01-01", dtype="datetime64[D]") if np.is_busday(d)])
PASS = {"real": "pass", "synthetic": "pass"}
WAIT = {"real": "not checked", "synthetic": "not checked", "pending": True}


def add(st, name, pnl, net, at="close", look=PASS, config=None, sharpe=1.0, **more):
    result = {"net_model": net, "lookahead": dict(look), "net_halflife": 5, "neutral": "industry+style", "spread_part": 1.2} | more
    row = {"job": 0, "idea": None, "author": "x", "name": name, "at": at, "source": "lab", "family": "", "data": "", "thesis": f"short {name}\nlong text",
           "status": "ok", "config": config or name + at, "panel": "p", "sharpe": sharpe, "t": 3.0, "sharpe_best": 1.0, "result": json.dumps(result)}  # fmt: skip
    return st.add_test(row, DAYS, pnl, pnl)


@pytest.fixture
def lab(tmp_path):
    st, rng = Store(tmp_path / "lab.sqlite"), np.random.default_rng(0)
    a, b, c = (rng.normal(1e-4, 1e-3, len(DAYS)) for _ in range(3))
    ids = {
        "best": add(st, "best", a, 1.5),
        "close_to_best": add(st, "close_to_best", a + b / 10, 1.2),
        "other": add(st, "other", b, 0.8, look=WAIT),
        "at_open": add(st, "at_open", a, 0.6, at="open"),
        "weak": add(st, "weak", c, 0.4),
        "faulty": add(st, "faulty", c, 2.0),
        "sees": add(st, "sees", c, 3.0, look={"real": "found: look-ahead", "synthetic": "pass"}),
    }
    return st, ids


class Made:
    """Stands in for the engines: every test earns a little each day."""

    made: list = []

    def __init__(self, st):
        pass

    def days(self, t):
        self.made.append(t["name"])
        if t["name"] == "other":
            raise ValueError("no data")
        x = np.random.default_rng(t["id"]).normal(2e-4, 1e-3, len(DAYS))
        one = {"gross": x, "cost": x * 0 + 5e-5, "borrow": x * 0 + 1e-5, "net": x - 6e-5, "turnover": x * 0 + 0.1, "long": x / 2, "short": x / 2, "names": np.full(len(x), 1900)}
        return pl.DataFrame({"date": DAYS, **one}), {"positions": 1900, "largest": 0.001, "exposure": 1.0, "names": [], "size": [], "sides": {}}


def chosen(st, said):
    good, pnl, _ = pages.candidates(st)
    return pages.choose(good, pnl, said.get("first", []), pages.faults(st, said))


def test_the_choice(lab):
    st, ids = lab
    got, out = chosen(st, {"out": {str(ids["faulty"]): "a known fault"}})
    assert [t["name"] for t in got] == ["best", "other", "at_open"]  # by net; the other auction is compared with its own kind only
    assert [x["name"] for x in got[0]["like"]] == ["close_to_best"] and got[0]["like"][0]["corr"] > 0.9
    assert {t["name"]: t["why"] for t in out} == {"faulty": "a known fault", "sees": "It may have seen the future"}


def test_old_costs_at_the_open_do_not_count(lab):
    st, _ = lab
    add(st, "cheap", np.random.default_rng(9).normal(1e-4, 1e-3, len(DAYS)), 2.5, at="open", spread_part=None)
    assert "cheap" not in [t["name"] for t in chosen(st, {})[0]]


def test_a_simpler_form_goes_first(lab):
    got, _ = chosen(lab[0], {"first": ["close_to_best"]})
    names = [t["name"] for t in got]
    assert "close_to_best" in names and "best" not in names


def test_a_repeat_replaces_the_run_and_keeps_its_fault(lab):
    st, ids = lab
    x = np.random.default_rng(5).normal(1e-4, 1e-3, len(DAYS))
    new = add(st, "best", x, 1.4, look=WAIT)
    again = add(st, "faulty", x[::-1], 2.1)
    got, out = chosen(st, {"out": {str(ids["faulty"]): "a known fault"}})
    assert new in [t["id"] for t in got] and ids["best"] not in [t["id"] for t in got]
    assert again in [t["id"] for t in out]


def test_build_and_read(lab, monkeypatch):
    st, ids = lab
    Made.made = []
    said = {"out": {str(ids["faulty"]): "a known fault"}, "alphas": {"best": {"title": "The best", "idea": "Why.", "signal": "How.", "data": "What."}}}
    got = pages.build(st, Made, said)
    assert got["chosen"] == 3 and got["new"] == 2 and list(got["failed"]) == [ids["other"]] and got["no_words"] == ["other", "at_open"]
    pages.build(st, Made, said)
    assert Made.made == ["best", "other", "at_open", "other"]  # only what is missing is computed again
    monkeypatch.setattr(daily, "ROOT", pages.folder(st))
    daily._cache.clear()
    o = daily.overview()
    json.dumps(o, allow_nan=False)
    a = {x["name"]: x for x in o["alphas"]}
    assert a["best"]["title"] == "The best" and a["at_open"]["title"] == "short at_open" and a["other"]["missing"]
    assert o["tested"] == {"close": 6, "open": 1} and o["good"] == 6 and len(o["out"]) == 2 and a["other"]["check"] == "waiting"
    p = daily.alpha_page(str(ids["best"]))
    json.dumps(p, allow_nan=False)
    s, net = p["stats"], np.array(p["daily"]["net"])
    assert s["all"]["days"] == len(net) == len(DAYS) and s["all"]["ret_net"] == pytest.approx(net.mean() * 252, rel=1e-3)
    assert s["all"]["sr_net"] == pytest.approx(net.mean() / net.std(ddof=1) * 252**0.5, abs=0.01)
    assert s["all"]["ret_gross"] - s["all"]["ret_cost"] - s["all"]["ret_borrow"] == pytest.approx(s["all"]["ret_net"], abs=1e-5)
    assert s["early"]["days"] + s["late"]["days"] == s["all"]["days"] and "2023" in s
    assert [c["id"] for c in p["corr"]] == [ids["at_open"]] and p["like"][0]["name"] == "close_to_best"
    assert "no data" in daily.alpha_page(str(ids["other"]))["trouble"] and "error" not in daily.alpha_page(str(ids["other"])) and daily.alpha_page("nope") is None
    daily._cache.clear()


def test_a_pass_of_the_same_code_still_counts(lab):
    st, _ = lab
    a = np.random.default_rng(0).normal(1e-4, 1e-3, len(DAYS))
    add(st, "best", a, 1.5, look=WAIT)
    pages.build(st, Made, {})
    got = json.loads((pages.folder(st) / "list.json").read_text(encoding="utf-8"))
    assert {x["name"]: x["check"] for x in got["alphas"]}["best"] == "passed"


def test_every_description_is_whole():
    said = pages.words()
    for name, w in said["alphas"].items():
        assert {"title", "idea", "signal", "data"} <= set(w) and len(w["title"]) < 75, name
    assert all(k.isdigit() for k in said["out"])


def test_no_list_yet(tmp_path, monkeypatch):
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    with pytest.raises(FileNotFoundError, match="veyra lab pages"):
        daily.overview()
