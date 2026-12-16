"""The dashboard's alpha map: every registered idea gets a data source and a thesis."""

import veyra.research.alphas  # noqa: F401 - registers the library
from veyra.dashboard import alpha_map as am
from veyra.research.alphas.base import REGISTRY


def test_idea_name_drops_the_grid_suffix():
    assert am.idea_name("dx_roic_reinvestment__q4_rank") == "dx_roic_reinvestment"
    assert am.idea_name("rev_5d") == "rev_5d"


def test_every_idea_has_known_data_tags():
    files = am._alpha_files()
    keys = set(am.DATA)
    bad = {}
    for name, a in REGISTRY.items():
        if am.idea_name(name) != name:
            continue
        tags = am.data_tags(name, am.defining_file(name, a.fn.__module__, files))
        if not tags or not set(tags) <= keys:
            bad[name] = tags
    assert not bad, bad


def test_theses_come_from_the_catalogues():
    daily, research = am.daily_catalogue(), am.research_catalogue()
    assert len(daily) > 100 and len(research) > 50
    t = am.thesis("dx_roic_reinvestment", "FN13", daily, research)
    assert t["title"] and "capital" in t["thesis"] and t["source"] == "docs/daily_ideas"
    # classic alphas use research_ideas.md, whose letters overlap with the dx groups
    t = am.thesis("abn_trades", "G11", daily, research)
    assert t["source"] == "docs/research_ideas.md" and t["thesis"]
    missing = [
        n for n, a in REGISTRY.items()
        if am.idea_name(n) == n and not am.thesis(n, a.idea, daily, research)["thesis"]
    ]  # fmt: skip
    assert len(missing) <= 5, missing


def test_summarise_takes_the_best_variant_by_gross():
    res = {
        "a": {"alpha": "a", "sharpe_gross_h0": 0.2, "sharpe_net_model": -0.5},
        "a__x": {"alpha": "a__x", "sharpe_gross_h0": 0.9, "sharpe_net_model": 0.1},
        "a__y": {"alpha": "a__y", "sharpe_gross_h0": None, "sharpe_net_model": None},
    }
    s = am.summarise(["a", "a__x", "a__y", "a__z"], res)
    assert s["best_variant"] == "a__x" and s["n"] == 2
    assert s["gross_best"] == 0.9 and s["net_best"] == 0.1
    assert am.summarise(["b"], res) is None
