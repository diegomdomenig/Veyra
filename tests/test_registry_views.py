"""Review fixes of 2026-12-17 (round 2, harness): registry tables are written atomically and
under a lock, results that show 2022-2023 are logged as confirmation views (decision 9), the
CLI evaluates on ``ex`` by default, and small harness fixes (slot before panel, fund cache
temp names and freshness, h0 by value, a clear error without P&L files). Synthetic data
only."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import textwrap
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra.research import combine, evaluate, fund, library, relations, slots, views
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import Panel

SRC = str(Path(__file__).resolve().parents[1] / "src")


def _panel(start: str = "2021-06-01", T: int = 320, N: int = 80, seed: int = 5) -> Panel:
    rng = np.random.default_rng(seed)
    ret = rng.normal(0, 0.02, (T, N))
    logp = np.cumsum(np.log1p(ret), 0)
    member = np.ones((T, N), bool)
    return Panel(
        dates=(np.datetime64(start) + np.arange(T)).astype("datetime64[D]"),
        ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp,
        dv=np.exp(rng.normal(18, 1, (T, N))), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=np.tile((np.arange(N) % 5 + 20).astype(np.int16), (T, 1)),
        cik=[None] * N, formation=np.zeros(T, bool), close=(50 * np.exp(logp)).astype(np.float32),
        split=np.ones((T, N), np.float32), div=np.zeros((T, N), np.float32),
    )  # fmt: skip


def _alpha(name: str = "t_rev") -> Alpha:
    return Alpha(name, "T", "-", "test reversal", lambda p, c: -p.ret, "market")


@pytest.fixture
def registry(tmp_path, monkeypatch):
    reg = tmp_path / "registry"
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", reg)
    monkeypatch.setattr(evaluate, "RUNS_PATH", reg / "runs.parquet")
    monkeypatch.setattr(evaluate, "_git_rev", lambda: "test")
    return reg


# --------------------------------------------------------------------------- atomic writes


def test_append_rows_keeps_the_table_whole_when_a_write_dies(tmp_path, monkeypatch):
    path = tmp_path / "runs.parquet"
    evaluate.append_rows(path, pl.DataFrame({"alpha": ["a"], "x": [1.0]}))
    evaluate.append_rows(path, pl.DataFrame({"alpha": ["b"], "y": [2.0]}))
    before = pl.read_parquet(path)
    assert before.height == 2 and set(before.columns) == {"alpha", "x", "y"}

    real = pl.DataFrame.write_parquet

    def dies(self, file, *a, **k):  # writes half a file, then the process "is killed"
        Path(file).write_bytes(b"PAR1 half")
        raise KeyboardInterrupt

    monkeypatch.setattr(pl.DataFrame, "write_parquet", dies)
    with pytest.raises(KeyboardInterrupt):
        evaluate.append_rows(path, pl.DataFrame({"alpha": ["c"], "x": [3.0]}))
    monkeypatch.setattr(pl.DataFrame, "write_parquet", real)
    assert pl.read_parquet(path).equals(before)
    assert [f.name for f in tmp_path.iterdir()] == ["runs.parquet"]  # no temp file left


def test_record_writes_every_registry_file_through_a_temp_file(registry, monkeypatch):
    """runs, P&L and summary all go through ``write_parquet_atomic``."""
    p = _panel("2011-06-01")
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 9, 1), date(2012, 3, 1)))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        ev = evaluate.evaluate(_alpha(), p, Ctx(p, fund={}), "is", halflives=(0, 2))
    written = []
    real = evaluate.write_parquet_atomic
    monkeypatch.setattr(evaluate, "write_parquet_atomic",
                        lambda df, path: (written.append(path.name), real(df, path)))  # fmt: skip
    evaluate.record(ev, (0, 2))
    assert sorted(written) == ["runs.parquet", "summary_is.parquet", "t_rev.parquet"]


CHILD = """
import sys
import polars as pl
from veyra.research import evaluate, slots
path = evaluate.REGISTRY_DIR / "runs.parquet"
for i in range(int(sys.argv[2])):
    with slots.registry_lock():
        evaluate.append_rows(path, pl.DataFrame({"who": [sys.argv[1]], "i": [i]}))
"""


def test_concurrent_appends_lose_no_rows(tmp_path):
    env = {k: v for k, v in os.environ.items() if k not in ("VEYRA_HOLDOUT",)}
    env |= {"VEYRA_DATA_DIR": str(tmp_path), "PYTHONPATH": SRC}
    n = 12
    procs = [
        subprocess.Popen(
            [sys.executable, "-c", CHILD, w, str(n)],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )  # fmt: skip
        for w in ("a", "b")
    ]
    for pr in procs:
        _, err = pr.communicate(timeout=300)
        assert pr.returncode == 0, err
    runs = pl.read_parquet(next(tmp_path.rglob("runs.parquet")))
    assert runs.height == 2 * n
    assert runs.group_by("who").len().sort("who")["len"].to_list() == [n, n]


def test_log_screen_appends_atomically(tmp_path, monkeypatch):
    monkeypatch.setattr(relations, "SCREENS_PATH", tmp_path / "screens.parquet")
    calls = []
    real = evaluate.write_parquet_atomic
    monkeypatch.setattr(evaluate, "write_parquet_atomic",
                        lambda df, path: (calls.append(path), real(df, path)))  # fmt: skip
    relations.log_screen([{"alpha": "a", "ic1": 0.01}], {"graph": "g"})
    out = relations.log_screen([{"alpha": "b", "ic1": 0.02}])
    assert out["alpha"].to_list() == ["b"]
    assert pl.read_parquet(relations.SCREENS_PATH)["alpha"].to_list() == ["a", "b"]
    assert len(calls) == 2


def test_combiner_trial_is_appended_atomically_and_logged(registry):
    d = np.arange(np.datetime64("2021-12-01"), np.datetime64("2022-02-01")).astype(
        "datetime64[D]")  # fmt: skip
    s = {"sharpe_net_model": 1.0, "sharpe_gross": 2.0, "turnover": 0.1, "_pnl": {"date": d}}
    combine._record("combiner_opt_h1_k0.2", {"horizon": 1}, "is", s)
    combine._record("combiner_opt_h1_k0.5", {"horizon": 1}, "is", s)
    assert pl.read_parquet(evaluate.RUNS_PATH).height == 2
    v = views.load()
    assert v["source"].to_list() == ["combine", "combine"]
    assert v["cf_years"][0].to_list() == [2022]


# --------------------------------------------------------------------------- cf views


def test_cf_years():
    assert views.cf_years(date(2012, 1, 3), date(2021, 12, 31)) == []
    assert views.cf_years(date(2012, 1, 3), date(2023, 12, 31)) == [2022, 2023]
    assert views.cf_years("2021-06-01", np.datetime64("2022-03-01")) == [2022]
    assert views.window_cf_years("ex") == []
    assert views.window_cf_years("is") == [2022, 2023]
    assert views.window_cf_years("cf") == [2022, 2023]


def test_view_log_is_append_only_and_survives_a_cut_line():
    assert not views.log_view("evaluate", "a", "ex")  # 2012-2021: no view
    assert views.load().is_empty()
    assert views.log_view("evaluate", "a", "is", extra_field=1)
    with open(views.PATH, "ab") as fh:  # a writer killed mid-line
        fh.write(b'{"created": "2026-')
    assert views.log_view("evaluate", "b", "cf")
    v = views.load()
    assert v["name"].to_list() == ["a", "b"]
    assert v["window"].to_list() == ["is", "cf"]
    assert v["cf_years"].to_list() == [[2022, 2023], [2022, 2023]]
    assert v["extra_field"].to_list() == [1, None]
    lines = views.PATH.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 3 and json.loads(lines[0])["name"] == "a"


def test_an_evaluation_that_reaches_2022_is_logged_and_one_before_is_not(registry, monkeypatch):
    p = _panel("2021-06-01")
    ctx = Ctx(p, fund={})
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        monkeypatch.setitem(evaluate.WINDOWS, "ex", (date(2021, 7, 1), date(2021, 12, 31)))
        evaluate.evaluate(_alpha(), p, ctx, "ex", halflives=(0, 2))
        assert views.load().is_empty()
        monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2021, 7, 1), date(2022, 3, 31)))
        ev = evaluate.evaluate(_alpha(), p, ctx, "is", halflives=(0, 2))
    v = views.load()
    assert v.height == 1
    row = v.row(0, named=True)
    assert (row["source"], row["name"], row["window"]) == ("evaluate", "t_rev", "is")
    assert row["cf_years"] == [2022] and row["end"] == ev.end
    assert 2022 in [r["year"] for r in ev.by_year]


def test_relations_screen_is_logged(monkeypatch):
    p = _panel("2021-01-01", T=420)
    monkeypatch.setattr(relations, "IS_START", date(2021, 9, 1))
    monkeypatch.setattr(relations, "IS_END", date(2022, 2, 20))
    ctx = Ctx(p, fund={})
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        relations.screen(-p.ret, ctx, name="peer", horizons=(1,), neutral="market",
                         residual=False, window="is")  # fmt: skip
    v = views.load()
    assert v["source"].to_list() == ["relations.screen"]
    assert v["name"].to_list() == ["peer"] and v["cf_years"][0].to_list() == [2022]


def test_library_report_windows_and_paths():
    assert library.report_path("is").name == "alpha_library.md"
    assert library.report_path("ex").name == "alpha_library_ex.md"
    assert library.report_path("is", "plain").name == "alpha_library_plain.md"
    assert library.report_path("ex", "beta,size").name == "alpha_library_beta-size_ex.md"
    with pytest.raises(PermissionError):
        library.report("cf")


def test_cli_evaluates_on_ex_by_default(monkeypatch):
    from veyra import cli

    calls = []
    monkeypatch.setattr(library, "run", lambda *a, **k: calls.append(("run", a[1])))
    monkeypatch.setattr(library, "report",
                        lambda w, v=None, **k: calls.append(("report", w)) or "x")  # fmt: skip
    cli.main(["alpha", "eval", "x_alpha"])
    assert calls == [("run", "ex"), ("report", "ex")]
    calls.clear()
    cli.main(["alpha", "eval", "x_alpha", "--window", "cf"])
    assert calls == [("run", "cf")]  # no library report on cf alone
    calls.clear()
    cli.main(["alpha", "report"])
    assert calls == [("report", "ex")]


# --------------------------------------------------------------------------- harness items


def test_prepare_takes_the_slot_before_loading_the_panel(monkeypatch):
    from veyra.research import panel

    order = []
    monkeypatch.setattr(slots, "acquire_slot", lambda: order.append("slot"))
    monkeypatch.setattr(panel, "cached", lambda: order.append("panel"))
    monkeypatch.setattr(fund, "build", lambda p: order.append("fund"))
    monkeypatch.setattr(library, "_setup", lambda: (None, None, None))
    monkeypatch.setattr(evaluate, "warm", lambda *a: None)
    library._prepare([], "ex", None, None)
    assert order == ["slot", "panel", "fund"]


def test_fund_ensure_names_the_panel_file_once_and_uses_its_own_temp(tmp_path, monkeypatch):
    from veyra.sec import fundamentals

    p = _panel("2011-06-01", T=5, N=3)
    monkeypatch.setattr(fund, "_dir", lambda p: tmp_path / "fund")
    n = {"sources": 0}

    def sources():
        n["sources"] += 1
        return []

    monkeypatch.setattr(fund, "_sources", sources)
    saved = []
    real_save = np.save
    monkeypatch.setattr(fund.np, "save", lambda f, a: (saved.append(Path(f).name),
                                                       real_save(f, a)))  # fmt: skip
    monkeypatch.setattr(fundamentals, "panel_arrays",
                        lambda p, items: {it: np.zeros((p.T, p.N)) for it in items})  # fmt: skip
    fund.ensure(p, ("equity", "assets", "cash"))
    assert n["sources"] == 1
    assert saved and all(f".{os.getpid()}.tmp.npy" in s for s in saved)
    # beside each array what it was made from (``fund._made_from``), and no temporary file
    assert sorted(f.name for f in (tmp_path / "fund").iterdir()) == [
        "assets.from", "assets.npy", "cash.from", "cash.npy", "equity.from", "equity.npy"]  # fmt: skip
    fund.ensure(p, ("equity", "assets", "cash"))  # all fresh now: nothing rebuilt
    assert n["sources"] == 2 and len(saved) == 3


def test_h0_is_found_by_value_not_position(registry, monkeypatch):
    p = _panel("2011-06-01")
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 9, 1), date(2012, 3, 1)))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        ev = evaluate.evaluate(_alpha(), p, Ctx(p, fund={}), "is", halflives=(5, 0, 2))
        no_h0 = evaluate.evaluate(_alpha(), p, Ctx(p, fund={}), "is", halflives=(5, 2))
    h0 = next(r for r in ev.by_halflife if r["halflife"] == 0)
    assert ev.summary["sharpe_gross_h0"] == h0["sharpe_gross"]
    assert ev.by_halflife[0]["halflife"] == 5
    assert np.isnan(no_h0.summary["sharpe_gross_h0"])


def test_load_pnl_without_files_is_a_clear_error(registry):
    with pytest.raises(FileNotFoundError, match="no recorded P&L"):
        library._load_pnl("ex", ["a", "b"], "net_best")
    d = registry / "pnl" / "ex"
    d.mkdir(parents=True)
    pl.DataFrame({"date": [date(2020, 1, 2)], "net_best": [0.1]}).write_parquet(d / "a.parquet")
    with pytest.raises(FileNotFoundError, match="1 of 2 alphas: b"):
        library._load_pnl("ex", ["a", "b"], "net_best")
    assert library._load_pnl("ex", ["a"], "net_best").columns == ["date", "a"]


# --------------------------------------------------------------------------- holdout at load


PROBE = textwrap.dedent("""
    from datetime import date
    import polars as pl
    from veyra import config
    from veyra.clean import prices
    from veyra.research import panel as P

    def refused(f):
        try:
            f()
            return "read"
        except PermissionError:
            return "refused"
        except Exception:  # an open-mode load gets past the check, then lacks synthetic inputs
            return "other"

    for y, days in ((2023, ["2023-12-28", "2023-12-29"]), (2024, ["2024-01-02", "2024-01-03"])):
        d = prices.BARS_DIR / str(y)
        d.mkdir(parents=True, exist_ok=True)
        pl.DataFrame({"security_id": ["S1"] * 2,
                      "date": [date.fromisoformat(x) for x in days]}).write_parquet(d / "part-0.parquet")
    print(prices.scan_research().select(pl.col("date").max()).collect().item())
    print(prices.scan().select(pl.col("date").max()).collect().item())
    print(refused(lambda: P.load(None)), refused(lambda: P.cached(None)),
          refused(lambda: P.load(date(2024, 6, 28))),
          refused(lambda: P._session_vwap(["S1"], date(2023, 1, 3), date(2024, 1, 3), None)))
""")


def _probe(env_extra: dict) -> list[str]:
    env = {k: v for k, v in os.environ.items() if k not in ("VEYRA_HOLDOUT", "VEYRA_DATA_DIR")}
    r = subprocess.run([sys.executable, "-c", PROBE], env=env | {"PYTHONPATH": SRC} | env_extra,
                       capture_output=True, text=True, timeout=300)  # fmt: skip
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


def test_sealed_loaders_refuse_or_cap_holdout_rows(tmp_path):
    out = _probe({"VEYRA_DATA_DIR": str(tmp_path)})
    # research bars stop at 2023-12-29; the cleaning code still sees 2024; panels past the
    # sealed end (or of all data) and the session VWAP of all data are refused
    assert out == ["2023-12-29", "2024-01-03", "refused", "refused", "refused", "refused"]


def test_open_mode_reads_the_holdout_bars(tmp_path):
    out = _probe({"VEYRA_DATA_DIR": str(tmp_path), "VEYRA_HOLDOUT": "open"})
    assert out[:2] == ["2024-01-03", "2024-01-03"]
    assert "refused" not in out[2:]


def test_leak_gate_keys_on_the_alphas_code_and_records_passes(monkeypatch, tmp_path):
    import polars as pl

    from veyra.research import evaluate, leak, library

    monkeypatch.setattr(evaluate, "REGISTRY_DIR", tmp_path)
    runs = tmp_path / "runs.parquet"
    # evaluated before: no longer a reason to skip the check (an edited alpha, or one
    # evaluated before the gate or the look-back cap, keeps its name)
    pl.DataFrame({"alpha": ["old_leaky"], "config": ["abc"]}).write_parquet(runs)
    monkeypatch.setattr(evaluate, "RUNS_PATH", runs)
    monkeypatch.setattr(library, "get", lambda n: n)
    code = {n: "v1" for n in ("new_ok", "new_leaky", "new_untestable", "new_error", "old_leaky")}
    monkeypatch.setattr(library, "leak_key", lambda a: f"{a}@{code[a]}")
    verdict = {
        "new_ok": [],
        "new_leaky": ["same_day: score moved"],
        "new_untestable": ["same_day: untestable on synthetic data: no finite score"],
        "new_error": ["future: error: boom"],
        "old_leaky": ["same_day: score moved"],
    }
    calls = []
    monkeypatch.setattr(leak, "check_alpha", lambda a: calls.append(a) or verdict[a])
    keep, held = library.leak_gate(list(verdict))
    assert keep == ["new_ok", "new_untestable", "new_error"]
    assert [n for n, _ in held] == ["new_leaky", "old_leaky"]
    assert calls == list(verdict)
    rec = pl.read_parquet(library.leak_checks_path())
    results = dict(rec.select("alpha", "result").iter_rows())  # no leaky one; an error as such
    assert sorted(results) == ["new_error", "new_ok", "new_untestable"]
    assert results["new_error"] == "future: error: boom"
    # a second run checks only what has not passed: the leaky ones and the one that raised
    calls.clear()
    assert library.leak_gate(list(verdict)) == (keep, held)
    assert calls == ["new_leaky", "new_error", "old_leaky"]
    # an edited alpha (new code, same name) is checked again, and held back if it now leaks
    code["new_ok"] = "v2"
    verdict["new_ok"] = ["future: score moved"]
    calls.clear()
    keep2, held2 = library.leak_gate(["new_ok"])
    assert calls == ["new_ok"] and keep2 == [] and [n for n, _ in held2] == ["new_ok"]
    monkeypatch.setenv("VEYRA_SKIP_LEAK_CHECK", "1")
    assert library.leak_gate(["new_leaky"]) == (["new_leaky"], [])


def test_leak_key_follows_the_code_and_closures_not_the_name_only():
    from veyra.research import library

    def make(k):
        return lambda p, c: -p.ret * k

    a = Alpha("t_k", "T", "-", "t", make(1), "market")
    assert library.leak_key(a) == library.leak_key(Alpha("t_k", "T", "-", "t", make(1), "market"))
    assert library.leak_key(a) != library.leak_key(Alpha("t_k", "T", "-", "t", make(2), "market"))
    assert library.leak_key(a) != library.leak_key(
        Alpha("r2_t_k", "T", "-", "t", make(1), "market")
    )


def test_run_returns_early_when_every_alpha_is_held_back(registry, monkeypatch, caplog):
    import logging

    monkeypatch.setattr(library, "get", lambda n: n)
    monkeypatch.setattr(library, "leak_gate",
                        lambda names: ([], [(n, "leak check: same_day: moved") for n in names]))  # fmt: skip

    def boom(*a, **k):
        raise AssertionError("nothing to prepare or evaluate")

    monkeypatch.setattr(library, "_prepare", boom)
    monkeypatch.setattr(library, "_run", boom)
    with caplog.at_level(logging.WARNING, logger=library.log.name):
        assert library.run(["a_leaky", "b_leaky"], "ex", workers=1) == []
        assert library.run(["a_leaky", "b_leaky"], "ex", workers=4) == []
    text = caplog.text
    assert "a_leaky (leak check: same_day: moved)" in text and "b_leaky" in text
    assert "all 2 held back" in text
    said = library.failed_path("ex").read_text(encoding="utf-8").splitlines()  # and why, to look up
    assert said == [f"{n}\tleak check: same_day: moved" for n in ("a_leaky", "b_leaky")]


def test_run_freezes_the_ix_input_stamp_for_its_workers(monkeypatch):
    from veyra.research.alphas.ix import _ix_data

    monkeypatch.delenv(_ix_data.STAMP_ENV, raising=False)
    monkeypatch.setattr(library, "get", lambda n: n)
    monkeypatch.setattr(library, "leak_gate", lambda names: (names, []))
    monkeypatch.setattr(_ix_data.sources, "files", lambda pats: "stamp-at-start")
    seen = []

    def fake_run(names, leaking, window, workers, v, two_way, results, failed):
        # a part rewritten during the run: the files' hash moves, the workers' stamp does not
        monkeypatch.setattr(_ix_data.sources, "files", lambda pats: "stamp-later")
        seen.append((os.environ.get(_ix_data.STAMP_ENV), _ix_data.input_stamp()))
        return ["ev"]

    monkeypatch.setattr(library, "_run", fake_run)
    assert library.run(["a"], "ex") == ["ev"]
    assert seen == [("stamp-at-start", "stamp-at-start")]
    assert _ix_data.STAMP_ENV not in os.environ  # restored after the run
    assert _ix_data.input_stamp() == "stamp-later"
