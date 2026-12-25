"""The script that builds the alphas' own tables before a run (``veyra.research.own_tables``)."""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra.research import own_tables as O
from veyra.research import panel, sources
from veyra.research.alphas import REGISTRY


@pytest.fixture
def steps(tmp_path, monkeypatch):
    """Toy steps: each child writes its name to ``ran`` and ends with the code in ``codes``."""
    monkeypatch.setattr(panel, "research_dir", lambda: tmp_path)
    sig = ["one"]
    monkeypatch.setattr(O, "signature", lambda: sig[0])
    monkeypatch.setattr(O, "_free", lambda: 50.0)
    names = ("a", "b", "c", "d")
    monkeypatch.setattr(O, "STEPS", tuple(
        O.Step(n, 1, 1, n, lambda: None, ("b",) if n == "c" else ()) for n in names
    ))  # fmt: skip
    ran, codes = tmp_path / "ran", {}

    def child(name):
        code = codes.get(name, [0])
        code = code.pop(0) if len(code) > 1 else code[0]
        return [sys.executable, "-c",
                f"open({str(ran)!r}, 'a').write({name!r}); raise SystemExit({code})"]  # fmt: skip

    def go(only=None):
        ran.write_text("")
        return O.build(only, child=child), ran.read_text()

    go.codes, go.sig, go.dir = codes, sig, tmp_path
    return go


def test_steps_run_once_and_again_when_an_input_changed(steps):
    assert steps() == ([], "abcd")
    assert steps() == ([], "")
    steps.sig[0] = "two"
    assert steps(["b"]) == ([], "b")
    assert steps() == ([], "acd")


def test_a_failed_step_is_done_again_and_holds_back_only_what_needs_it(steps):
    steps.codes["b"] = [1]
    assert steps() == (["b", "c"], "abd")
    steps.codes["b"] = [0]
    assert steps() == ([], "bc")


def test_a_step_that_asks_for_a_new_process_goes_on(steps):
    steps.codes["a"] = [O.AGAIN, O.AGAIN, 0]
    assert steps(["a"]) == ([], "aaa")


def test_open_steps(steps):
    assert O.open_steps() == ["a", "b", "c", "d"]
    steps(["b"])
    assert O.open_steps() == ["a", "c", "d"]
    steps()
    assert O.open_steps() == []


def test_the_state_of_the_tables_does_not_follow_the_market_caps(tmp_path, monkeypatch):
    """A step writes them, into a folder whose tables are inputs: the steps before it would be open
    again."""
    from veyra import config

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(panel, "cache_path", lambda: tmp_path / "panel_one.npz")
    links = tmp_path / "clean" / "links"
    links.mkdir(parents=True)
    a = O.tables()
    (links / "mcap_quarter_end.parquet").write_bytes(b"x")
    assert O.tables() == a
    (links / "edges_sic.parquet").write_bytes(b"x")
    b = O.tables()
    assert b != a
    monkeypatch.setattr(panel, "cache_path", lambda: tmp_path / "panel_two.npz")
    assert O.tables() not in (a, b)


def test_a_damaged_state_means_not_done(steps):
    steps()
    (steps.dir / "own_tables" / "steps.json").write_text('{"for": "one", "do')
    assert steps() == ([], "abcd")


def test_unknown_step(steps):
    with pytest.raises(ValueError, match="no step x"):
        steps(["x"])


def test_the_guard_stops_a_child_and_all_it_started(monkeypatch, tmp_path):
    """Room at the start, then too little: the child and its own child end."""
    beats = tmp_path / "beats"
    beat = (
        "import time\n"
        "while True:\n"
        f"    open({str(beats)!r}, 'a').write('.')\n"
        "    time.sleep(0.02)\n"
    )
    code = (
        "import subprocess, sys, time\n"
        f"subprocess.Popen([sys.executable, '-c', {beat!r}])\n"
        "time.sleep(60)\n"
    )
    monkeypatch.setattr(O, "_free", lambda: 2.0 if beats.exists() else 50.0)
    assert O._guarded([sys.executable, "-c", code], 1) is None
    time.sleep(0.3)
    n = beats.stat().st_size
    time.sleep(0.5)
    assert beats.stat().st_size == n


def test_the_guard_waits_for_room(monkeypatch):
    monkeypatch.setattr(O, "_free", lambda: 5.0)
    assert O._guarded([sys.executable, "-c", "print()"], 3, wait=0) is None


def test_the_children_run_this_copy_of_the_code(tmp_path, monkeypatch):
    out = tmp_path / "where"
    monkeypatch.setattr(O, "_free", lambda: 50.0)
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    monkeypatch.chdir(tmp_path)
    code = f"import veyra; open({str(out)!r}, 'w').write(veyra.__file__)"
    assert O._guarded([sys.executable, "-c", code], 1) == 0
    assert Path(out.read_text()).parent == sources.PKG_DIR


@pytest.mark.skipif(os.name != "nt", reason="memory is read on Windows only")
def test_a_child_says_how_much_memory_it_took(monkeypatch, caplog):
    def run():
        np.ones(40_000_000)  # 0.3 GB, given back at once

    monkeypatch.setattr(O, "STEPS", (O._step("one", 0, 0, "a step", run),))
    with caplog.at_level("INFO"):
        assert O.main(["--child", "one"]) == 0
    said = caplog.messages[-1]
    assert said.startswith("one: ") and float(said.split()[-2]) >= 0.3


def test_the_cover_names_alphas_of_the_library():
    names = [n for v in O.cover().values() for n in v]
    assert len(names) == len(set(names)) and not set(names) - set(REGISTRY)
    calls = {s.name.removeprefix("calls_") for s in O.STEPS if s.name.startswith("calls_")}
    assert calls == set(O.cover())
    order = [s.name for s in O.STEPS]
    assert len(order) == len(set(order))
    for s in O.STEPS:  # what a step needs comes before it
        assert all(order.index(n) < order.index(s.name) for n in s.needs)


def test_the_cover_reaches_the_insiders_purchases_of_both_groups():
    assert {"dx_insider_buy_drift_sw"} <= set(O.cover()["ev2"])


def test_calls_go_on_after_the_alphas_that_are_done(tmp_path, monkeypatch):
    from veyra.research import library

    monkeypatch.setattr(panel, "research_dir", lambda: tmp_path)
    monkeypatch.setattr(O, "signature", lambda: "s")
    ran, gb = [], [0.0]

    class Ctx:
        cached_keys = staticmethod(set)
        evict = staticmethod(lambda keep: None)

    class Toy:
        def __init__(self, n, bad=False):
            self.n, self.bad = n, bad

        def fn(self, p, c):
            ran.append(self.n)
            if self.bad:
                raise RuntimeError("no input")

    names = sorted(REGISTRY)[:3]
    for n in names:
        monkeypatch.setitem(REGISTRY, n, Toy(n, bad=n == names[1]))
    monkeypatch.setattr(library, "_setup", lambda: (None, Ctx, None))
    monkeypatch.setattr(library, "private_gb", lambda: gb[0])
    monkeypatch.setattr(O, "cover", lambda: {"ev": names})
    gb[0] = O.MAX_GB + 1  # too large after the first: a new process goes on
    with pytest.raises(SystemExit) as e:
        O._calls("ev")
    assert e.value.code == O.AGAIN and ran == names[:1]
    gb[0] = 0.0
    O._calls("ev")  # the one that fails does not hold the others up
    assert ran == names
    done = json.loads((tmp_path / "own_tables" / "calls_ev.json").read_text())["done"]
    assert set(done) == {names[0], names[2]}


def test_write_table_is_whole_or_absent(tmp_path, monkeypatch):
    f = tmp_path / "x" / "t.parquet"
    sources.write_table(pl.DataFrame({"a": [1, 2]}), f)
    assert pl.read_parquet(f)["a"].to_list() == [1, 2]

    class Stopped:
        def write_parquet(self, path):
            path.write_bytes(b"half")
            raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        sources.write_table(Stopped(), f)
    assert pl.read_parquet(f)["a"].to_list() == [1, 2]
    with pytest.raises(KeyboardInterrupt):
        sources.write_table(Stopped(), tmp_path / "new.parquet")
    assert not (tmp_path / "new.parquet").exists()


def test_a_stopped_scan_of_the_filings_counts_nothing_twice(tmp_path, monkeypatch):
    """``rx_supply``: stopped between its files, it goes on and gives the same word counts."""
    from collections import Counter

    from veyra.research.alphas.rx import _supply_build as B

    monkeypatch.setattr(B, "aliases", lambda: pl.DataFrame({"key": ["x"]}))
    monkeypatch.setattr(B, "alias_index", lambda al: ({}, set()))
    stop = [None]

    def scan(path, idx, singles, lowc, secs):
        lowc.update({("word", "lo"): 6, (path.parent.name, "cap"): 1})
        if stop[0] == path.parent.name:
            raise KeyboardInterrupt
        return pl.DataFrame({"n": [1]})

    monkeypatch.setattr(B, "scan_file", scan)

    def words(where, stops=()):
        out = tmp_path / where
        monkeypatch.setattr(B, "OUT", out)
        monkeypatch.setattr(B, "MENTIONS_DIR", out / "mentions")
        for s in stops:
            stop[0] = s
            with pytest.raises(KeyboardInterrupt):
                B.scan_all(range(2004, 2007))
        stop[0] = None
        B.scan_all(range(2004, 2007))
        total: Counter = Counter()
        import pickle

        for f in out.glob("lowc_*.pkl"):
            total.update(pickle.loads(f.read_bytes()))
        return total, B.common_words()

    assert words("whole") == words("stopped", ["year=2005", "year=2006"])
    assert words("whole")[0][("word", "lo")] == 36


def test_supply_aliases_do_not_depend_on_the_order_of_the_names():
    """Two spellings of a name give one key, as one word or as two."""
    from datetime import date

    from veyra.research.alphas.rx import _supply_build as B

    names = [("BE Aerospace", "1"), ("BEAerospace", "1"), ("B.E. Aerospace Systems", "1"),
             ("Bank Financial", "2"), ("BankFinancial Corp", "2"), ("Harborline Freight", "3")]  # fmt: skip
    c = pl.DataFrame({"name": [n for n, _ in names], "company": [k for _, k in names],
                      "security_id": [f"S{k}@1" for _, k in names]}).with_columns(
        first_date=pl.lit(date(2004, 1, 2)), last_date=pl.lit(date(2020, 1, 2)))  # fmt: skip
    a = B.aliases(c)
    assert a.filter(pl.col("key") == "BANKFINANCIAL")["single"].to_list() == [True]
    for seed in range(5):
        assert B.aliases(c.sample(fraction=1.0, shuffle=True, seed=seed)).equals(a)


def test_siblings_add_up_the_same_in_every_order():
    from datetime import date

    from veyra.research.alphas.rx import _supply_build as B

    rng = np.random.default_rng(0)
    e = pl.DataFrame({"src_id": rng.integers(0, 12, 400), "dst_id": rng.integers(0, 60, 400)})
    e = e.unique().sort("src_id", "dst_id").with_columns(
        period=pl.lit(date(2010, 1, 31)), known=pl.lit(date(2010, 1, 31)))  # fmt: skip
    k = ["src_id", "dst_id"]
    a = B.siblings(e).sort(k)
    for seed in range(5):
        assert B.siblings(e.sample(fraction=1.0, shuffle=True, seed=seed)).sort(k).equals(a)


def test_words_counted_in_parts_are_the_same_words(tmp_path, monkeypatch):
    """``rx_sim``: the parts only bound the memory, and the rows come in one order."""
    from veyra.research.alphas.rx import _sim_build as B

    texts = ["The patent law\nand Patent technology", "we sell cars", None, "", "Risk risk RISK"]
    pl.DataFrame({
        "cik": [str(i) for i in range(10)], "accn": [f"a{i}" for i in range(10)],
        "known": ["d"] * 10, "section": ["1"] * 5 + ["1A"] * 5, "text": texts * 2,
    }).write_parquet(tmp_path / "f.parquet")  # fmt: skip

    def tables(docs):
        monkeypatch.setattr(B, "DOCS", docs)
        return B._year_tokens(tmp_path / "f.parquet", 7)

    acc, whole = tables(250)
    assert acc["doc"].to_list() == list(range(7, 17))
    risk = whole["risk"].filter(pl.col("doc") == 16)
    assert risk["cnt"].to_list() == [3]
    assert whole["bus"].filter(pl.col("doc") == 7)["cnt"].sort().to_list() == [1, 1, 1, 1, 2]
    assert whole["rd"]["doc"].unique().to_list() == [7]
    for docs in (1, 3):
        again = tables(docs)
        assert again[0].equals(acc)
        assert all(again[1][k].equals(whole[k]) for k in whole)


def test_a_stopped_competitor_graph_goes_on_with_the_next_year(tmp_path, monkeypatch):
    """``rx_comp``: the years that are done stay, and the table is the same."""
    from datetime import date

    from veyra.links import common, customers
    from veyra.research.alphas.rx import _comp_build as B

    ciks = pl.DataFrame({"cik": ["1", "2"], "security_id": ["s1", "s2"]})
    for y in (2004, 2005, 2006):
        d = tmp_path / f"year={y}"
        d.mkdir()
        pl.DataFrame({
            "cik": ["1", "1", "9"], "accn": [f"{y}a", f"{y}a", f"{y}b"], "form": ["10-K"] * 3,
            "known": [date(y, 3, 1)] * 3, "period": [date(y, 1, 1)] * 3,
            "section": ["1A", "1", "1"], "text": [f"risk {y}", f"business {y}", "other"],
        }).write_parquet(d / "10-K.parquet")  # fmt: skip
    seen, stop = [], [None]

    class Matcher:
        def __init__(self, al):
            pass

        def resolve(self, a, known):
            return "Co", ["s2"]

    def found(text, m):
        if stop[0] and stop[0] in text:
            raise KeyboardInterrupt
        seen.append(text)
        return {text: (1, 2, 3)}

    monkeypatch.setattr(B, "SECTIONS", tmp_path)
    monkeypatch.setattr(B, "Matcher", Matcher)
    monkeypatch.setattr(B, "aliases", lambda refresh: None)
    monkeypatch.setattr(B, "filing_mentions", found)
    monkeypatch.setattr(common, "security_ciks", lambda: ciks)
    monkeypatch.setattr(common, "company_pairs", lambda: pl.DataFrame({"a": ["x"], "b": ["y"]}))
    monkeypatch.setattr(customers, "supplier_ids",
                        lambda d: d.with_columns(pl.lit("s1").alias("src_id")))  # fmt: skip

    def build(where):
        monkeypatch.setattr(B, "OUT", tmp_path / where)
        monkeypatch.setattr(B, "MENTIONS", tmp_path / where / "mentions.parquet")
        return B.build_mentions(range(2004, 2007))

    whole = build("whole")
    assert whole["alias"].to_list() == [f"business {y}\nrisk {y}" for y in (2004, 2005, 2006)]
    seen.clear()
    stop[0] = "2005"
    with pytest.raises(KeyboardInterrupt):
        build("stopped")
    assert not B.MENTIONS.exists()
    stop[0] = None
    assert build("stopped").equals(whole) and B.mentions().equals(whole)
    assert len(seen) == 3  # 2004 only once


def test_word_numbers_follow_the_hashes(tmp_path):
    from veyra.research.alphas.rx import _sim_build as B

    rng = np.random.default_rng(3)
    doc = np.sort(rng.integers(0, 40, 5000)).astype(np.int32)
    h = rng.integers(0, 1 << 63, 300, dtype=np.uint64)[rng.integers(0, 300, 5000)] * 2 + 1
    cnt = rng.integers(1, 9, 5000).astype(np.uint32)
    f = tmp_path / "tok.parquet"
    pl.DataFrame({"doc": doc, "h": h, "cnt": cnt}).write_parquet(f)
    bounds, number, count, n = B._token_arrays(f)
    words, was = np.unique(h, return_inverse=True)
    assert n == words.size and np.array_equal(number, was) and np.array_equal(count, cnt)
    assert all((doc[bounds[d] : bounds[d + 1]] == d).all() for d in range(bounds.size - 1))
    assert bounds[-1] == 5000
    pl.DataFrame({"doc": doc[::-1], "h": h, "cnt": cnt}).write_parquet(f)
    with pytest.raises(ValueError, match="not in the order"):
        B._token_arrays(f)
