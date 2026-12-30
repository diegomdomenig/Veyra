"""Cache keys of the dx and rx groups (``research.sources``, ``alphas/dx/_cache``,
``alphas/rx``): a changed input table, builder code or panel gives a new folder, and the old
one is left unread. Synthetic files under tmp_path only."""

from dataclasses import replace

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import sources
from veyra.research.alphas import rx
from veyra.research.alphas.base import Ctx
from veyra.research.alphas.dx import _cache as K
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _fn_data as FN
from veyra.research.alphas.dx import _px_util as U
from veyra.research.alphas.rx import _own_build
from veyra.research.panel import Panel


@pytest.fixture(autouse=True)
def _fresh():
    K.clear()
    yield
    K.clear()


def _panel(seed: int = 0) -> Panel:
    rng = np.random.default_rng(seed)
    T, N = 6, 3
    ret = rng.normal(0, 0.01, (T, N)).astype(np.float32)
    return Panel(
        dates=np.arange("2015-01-05", "2015-01-11", dtype="datetime64[D]"),
        ids=["A@x", "B@x", "C@x"],
        ret=ret,
        logp=np.cumsum(ret, axis=0).astype(np.float64),
        dv=np.full((T, N), 1e6, np.float32),
        suspect=np.zeros((T, N), bool),
        member=np.ones((T, N), bool),
        primary=np.ones((T, N), bool),
        sic2=np.full((T, N), 10, np.int16),
        cik=["1", "2", "3"],
        formation=np.zeros(T, bool),
        close=(10 * np.exp(np.cumsum(ret, axis=0))).astype(np.float32),
    )


def _touch(path, data: bytes = b"x") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


# --------------------------------------------------------------------------- sources


def test_files_follow_size_new_files_and_skip_staging(tmp_path):
    pats = ("clean/sec/*.parquet", "clean/alt/**/*.parquet")
    _touch(tmp_path / "clean/sec/fundamentals.parquet")
    a = sources.files(pats, root=tmp_path)
    assert sources.files(pats, root=tmp_path) == a  # memoised, same answer
    sources.clear()
    _touch(tmp_path / "clean/sec/fundamentals.parquet", b"rebuilt")
    b = sources.files(pats, root=tmp_path)
    assert b != a
    sources.clear()
    _touch(tmp_path / "clean/sec/insider_trades.parquet")
    c = sources.files(pats, root=tmp_path)
    assert c != b
    sources.clear()
    _touch(tmp_path / "clean/alt/fda/u1000/approvals.parquet")  # a backup: not an input
    _touch(tmp_path / "clean/alt/x_stage/part.parquet")  # another job's staging: not either
    assert sources.files(pats, root=tmp_path) == c
    sources.clear()
    _touch(tmp_path / "clean/alt/fda/approvals.parquet")
    assert sources.files(pats, root=tmp_path) != c


def test_code_ignores_comments_docstrings_and_layout():
    a = 'def f(x):\n    """Doc."""\n    return x + 1  # one\n'
    b = "def f(x):\n\n    # a comment\n    return (x +\n            1)\n"
    c = "def f(x):\n    return x + 2\n"
    assert sources.normalised(a) == sources.normalised(b)
    assert sources.normalised(a) != sources.normalised(c)


def test_code_closure_follows_every_import():
    mods = sources.closure(("veyra.research.alphas.dx._fl_own",))
    for m in ("veyra.research.alphas.dx._fl_own", "veyra.research.alphas.dx._fl_data",
              "veyra.research.alphas.rx._own_build", "veyra.research.alphas.rx",
              "veyra.links.ownership", "veyra.research.ops"):  # fmt: skip
        assert m in mods, m
    assert "veyra.config" not in mods and "veyra.research.panel" not in mods
    for m in ("veyra.links.common", "veyra.clean.identity", "veyra.sec.filings"):
        assert m in mods, m  # imported by what the builders import
    comp = sources.closure(("veyra.research.alphas.rx._comp_build",))
    assert "veyra.sec.ciks" in comp and "veyra.links.common" in comp
    assert not set(mods + comp) & sources.CUT


def test_no_alpha_computes_with_a_module_left_out_of_the_keys():
    """``sources.CUT``: ``evaluate`` and the modules that drive a run. ``relations`` imports some of
    them for its screens, which no alpha runs, and the context (``base``) keeps its arrays with two."""
    d = sources.PKG_DIR / "research" / "alphas"
    for f in d.rglob("*.py"):
        name = "veyra.research.alphas." + f.relative_to(d).with_suffix("").as_posix().replace(
            "/", "."
        )
        if not name.endswith(("__init__", ".base")):
            assert not sources._parsed(name)[1] & (sources.CUT - {"veyra.research.views"}), name


def test_the_text_tables_do_not_follow_the_market_caps(tmp_path, monkeypatch):
    """The text builders read nothing in ``clean/links``, where the market caps lie."""
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    _touch(tmp_path / "clean/sec/text/sections/year=2010/10-K.parquet")
    dirs = lambda: [rx.cache_dir(n, f"veyra.research.alphas.rx._{n}_build", rx.TEXT)  # noqa: E731
                    for n in ("sim", "comp", "supply")]  # fmt: skip
    before = dirs()
    _touch(tmp_path / "clean/links/mcap_quarter_end.parquet")
    sources.clear()
    assert dirs() == before
    for n in ("sim", "comp", "supply"):
        assert not set(sources.CAPS) & set(
            sources.closure((f"veyra.research.alphas.rx._{n}_build",))
        )
    _touch(tmp_path / "clean/sec/text/sections/year=2010/10-K.parquet", b"another")
    sources.clear()
    assert not set(dirs()) & set(before)


def test_a_table_is_on_the_disk_before_it_gets_its_name(tmp_path, monkeypatch):
    import os

    done, sync, replace = [], os.fsync, os.replace
    monkeypatch.setattr(os, "fsync", lambda f: (done.append("flushed"), sync(f)))
    monkeypatch.setattr(os, "replace", lambda a, b: (done.append("named"), replace(a, b)))
    sources.write_table(pl.DataFrame({"a": [1]}), tmp_path / "t.parquet")
    assert done[-2:] == ["flushed", "named"]
    assert pl.read_parquet(tmp_path / "t.parquet")["a"].to_list() == [1]


def test_a_table_another_worker_has_open_stays(tmp_path, monkeypatch):
    """Windows refuses to replace an open file (``PermissionError``)."""
    import os

    real, refuse = os.replace, []
    monkeypatch.setattr(os, "replace", lambda a, b: real(a, b) if not refuse else _denied())

    def _denied():
        raise PermissionError(13, "open")

    path = tmp_path / "x" / "t.parquet"
    sources.write_table(pl.DataFrame({"a": [1]}), path)
    refuse.append(1)
    sources.write_table(pl.DataFrame({"a": [2]}), path)
    assert pl.read_parquet(path)["a"].to_list() == [1] and len(list(path.parent.iterdir())) == 1
    with pytest.raises(PermissionError):  # nobody has it: that is another trouble
        sources.write_table(pl.DataFrame({"a": [2]}), tmp_path / "y" / "t.parquet")
    refuse.clear()
    monkeypatch.setattr(config, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(FN, "ROOT", tmp_path / "dx_fn")
    p = _panel()

    def build():  # another worker writes the same table meanwhile and has it open
        out = FN.ROOT / FN._key(p) / "x.npy"
        out.parent.mkdir(parents=True)
        np.save(out, np.ones((p.T, p.N), np.float32))
        refuse.append(1)
        return np.ones((p.T, p.N))

    assert (FN.cached(p, "x", build) == 1).all()
    assert [f.name for f in (FN.ROOT / FN._key(p)).iterdir()] == ["x.npy"]


def test_the_compiled_operators_are_part_of_every_key(tmp_path, monkeypatch):
    """An edit of ``fast_ops`` changes what ``ops`` gives: every key must see it."""
    from types import SimpleNamespace

    from veyra.research import derived, evaluate, library, shared_inputs
    from veyra.research.alphas import get

    ops_, fast = "veyra.research.ops", "veyra.research.fast_ops"
    assert sources.WITH[ops_] == (fast,)
    assert fast in sources._parsed(ops_)[1]  # (found by whatever follows plain imports)
    for g in K.GROUPS:
        assert ops_ not in sources.closure(K.modules(g)) or fast in sources.closure(K.modules(g))
    assert fast in sources.closure(("veyra.research.alphas.rx.sim",))
    p = _panel()
    ctx = SimpleNamespace(p=p, start_row=0)
    a = get("rx_sim_txt_rev1_vs")
    module = frozenset({"veyra.research.alphas.rx.sim"})

    def keys():
        sources.clear()
        evaluate._MODULE_SRC.clear()
        shared_inputs._module.cache_clear()
        shared_inputs._code.cache_clear()
        return (sources.code(("veyra.research.alphas.rx.sim",)), derived.signature(ctx),
                library.leak_key(a), shared_inputs._code(module).hash)  # fmt: skip

    monkeypatch.setattr(shared_inputs, "ROOT", tmp_path / "shared")
    monkeypatch.setattr(shared_inputs, "_START", float("inf"))
    before = keys()
    real, edited = sources.module_file, tmp_path / "fast_ops.py"
    edited.write_text(real(fast).read_text(encoding="utf-8") + "\nX = 1\n", encoding="utf-8")
    monkeypatch.setattr(sources, "module_file", lambda m: edited if m == fast else real(m))
    after = keys()
    monkeypatch.undo()
    keys()
    assert all(x != y for x, y in zip(before, after, strict=True)), (before, after)


def test_every_group_hashes_its_own_modules():
    for g in K.GROUPS:
        mods = K.modules(g)
        assert mods and all(m.rsplit(".", 1)[1].startswith(K.GROUPS[g]) for m in mods)
    assert "veyra.research.alphas.dx.tx_llm" in K.modules("ev")  # writes into dx_ev
    assert not set(K.modules("ev")) & set(K.modules("ev2"))


def test_panel_tag_tells_the_close_and_1530_panels_apart():
    p = _panel()
    same = replace(p, ret=p.ret.copy(), close=p.close.copy())
    q = replace(p, close=p.close * np.float32(1.002), ret=p.ret + np.float32(1e-4))
    assert sources.panel_tag(p) == sources.panel_tag(same)
    assert sources.panel_tag(q) != sources.panel_tag(p)
    assert sources.panel_tag(replace(p, member=~p.member)) != sources.panel_tag(p)
    assert K.key(p, "ev") != K.key(q, "ev")
    assert K.key(p, "ev") != K.key(p, "ev2")
    assert U.panel_key(p, 1) != U.panel_key(p, 2)


# --------------------------------------------------------------------------- dx


def test_dx_cache_rebuilds_when_a_table_changes(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(FN, "ROOT", tmp_path / "dx_fn")
    monkeypatch.setattr(E, "ROOT", tmp_path / "dx_ev")
    _touch(tmp_path / "data/clean/sec/fundamentals.parquet")
    p = _panel()
    calls = []

    def build():
        calls.append(1)
        return np.ones((p.T, p.N))

    FN.cached(p, "x", build)
    FN.cached(p, "x", build)
    assert len(calls) == 1  # read back
    first = FN.ROOT / FN._key(p)
    # a rebuilt fundamentals table: a new folder, built again; the old one is left
    _touch(tmp_path / "data/clean/sec/fundamentals.parquet", b"rebuilt table")
    K.clear()
    FN.cached(p, "x", build)
    assert len(calls) == 2 and first.exists() and FN.ROOT / FN._key(p) != first
    # the 15:30 panel (other prices) never reads the close panel's arrays
    q = replace(p, close=p.close * np.float32(1.01))
    E.cached(p, "y", build)
    E.cached(q, "y", build)
    assert len(calls) == 4


def test_dx_inputs_cover_the_tables_the_review_named():
    pats = sources.research_inputs()
    for want in ("clean/sec/*.parquet", "clean/benzinga/*.parquet", "clean/finra/*.parquet",
                 "clean/ticker_map.parquet", "clean/sec/13f_text/*.parquet"):  # fmt: skip
        assert want in pats
    assert any(p.startswith("universe/top") for p in pats)
    assert not any("intraday/trades" in p for p in pats)  # live download: not an input


# --------------------------------------------------------------------------- rx


def test_rx_cache_dir_follows_identity_and_13f_tables(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    mod = _own_build.__name__
    a = rx.cache_dir("rx_own", mod, _own_build.OWN_INPUTS)
    assert a.name.startswith("rx_own_2023-12-31_")
    sources.clear()
    assert rx.cache_dir("rx_own", mod, _own_build.OWN_INPUTS) == a
    # the identity re-cut rewrites the ticker map and security_ciks: new folder
    _touch(tmp_path / "clean/ticker_map.parquet")
    sources.clear()
    b = rx.cache_dir("rx_own", mod, _own_build.OWN_INPUTS)
    assert b != a
    # a rebuilt universe or 13F table too
    _touch(tmp_path / config.universe_path().relative_to(tmp_path))
    sources.clear()
    c = rx.cache_dir("rx_own", mod, _own_build.OWN_INPUTS)
    _touch(tmp_path / "clean/sec/holdings_13f.parquet")
    sources.clear()
    d = rx.cache_dir("rx_own", mod, _own_build.OWN_INPUTS)
    assert len({a, b, c, d}) == 4
    # another builder's code gives another folder
    assert rx.cache_dir("rx_own", "veyra.research.alphas.rx._sim_build").name != d.name


@pytest.mark.parametrize("name", ["_comp_build", "_supply_build"])
def test_rx_builder_run_as_a_script_writes_the_folder_the_alphas_read(name):
    import importlib
    import runpy

    mod = f"veyra.research.alphas.rx.{name}"
    run = runpy.run_module(mod, run_name="not_the_module")  # as ``python -m``, without its main
    assert run["OUT"] == importlib.import_module(mod).OUT


# --------------------------------------------------------------------------- ix


def test_ix_cache_follows_trades_features_bars_code_and_panel(tmp_path, monkeypatch):
    from veyra.research.alphas.dx import _fl_data as D
    from veyra.research.alphas.ix import _ix_data as X

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(X, "ROOT", tmp_path / "ix")
    X.clear()
    p = _panel()
    _touch(tmp_path / "clean/intraday/trades/parts/2015/2015-01.parquet")
    keys = [X._key(p)]
    calls = []

    def build():
        calls.append(1)
        return np.ones((p.T, p.N))

    X._cached(p, "tr_x", build)
    X._cached(p, "tr_x", build)
    assert len(calls) == 1
    fl = D._key(p)
    # the FL group reads the trade arrays through the ix path, and its own key follows the
    # ix input files (its arrays built from trade columns)
    assert D.trades(p, "x").shape == (p.T, p.N)
    for rel in ("clean/intraday/trades/parts/2015/2015-01.parquet",  # a rebuilt month
                "clean/intraday/trades/parts_holdout/2022/2022-03.parquet",  # research year
                "clean/intraday/daily_features.parquet",
                "clean/intraday/parts/2016/2016-05.parquet",
                "research/intraday/bars5/2015/close.npy"):  # fmt: skip
        _touch(tmp_path / rel, f"rebuilt {rel}".encode())
        X.clear()
        keys.append(X._key(p))
    assert len(set(keys)) == len(keys)
    assert D._key(p) != fl
    frame = pl.DataFrame(
        {"security_id": [p.ids[0]], "session_date": [p.dates[-1].item()], "x": [7.0]}
    )
    with monkeypatch.context() as m:  # not built under the new key yet: built when it is asked for
        m.setattr("veyra.intraday.trades.scan", lambda: frame.lazy())
        assert np.nansum(D.trades(p, "x")) == 7.0
    X._path(p, "tr_x").unlink()
    X._cached(p, "tr_x", build)
    assert len(calls) == 2
    # the sealed holdout years are not read, so they are not hashed
    X.clear()
    k = X._key(p)
    _touch(tmp_path / "clean/intraday/trades/parts_holdout/2024/2024-01.parquet")
    _touch(tmp_path / "clean/intraday/parts/2025/2025-01.parquet")
    X.clear()
    assert X._key(p) == k
    # another panel (the 15:30 prices) or other code: another folder
    q = replace(p, close=p.close * np.float32(1.01))
    assert X._key(q) != k
    X.clear()
    monkeypatch.setattr(X, "VERSION", X.VERSION + 1)
    assert X._key(p) != k
    X.clear()


def test_ix_code_hash_covers_the_builders():
    from veyra.research.alphas.ix import _ix_data as X

    mods = sources.closure((X.__name__,))
    for m in ("veyra.research.alphas.ix._ix_data", "veyra.intraday.trades",
              "veyra.intraday.features", "veyra.research.intraday.bars",
              "veyra.research.intraday.features"):  # fmt: skip
        assert m in mods, m


# --------------------------------------------------------------------------- market caps


def test_a_changed_share_split_renews_the_alphas_that_use_them(tmp_path, monkeypatch):
    """``caps.SHARE_SPLITS`` through ``panel.share_splits``, which imports ``caps`` when it runs: the
    keys of tables and arrays, and the fingerprint of the look-ahead check and of the trials."""
    from veyra.research import evaluate, panel
    from veyra.research import shared_inputs as si

    alphas = "veyra.research.alphas."
    users = [f"{alphas}{f.relative_to(d).with_suffix('').as_posix().replace('/', '.')}"
             for d in [sources.PKG_DIR / "research" / "alphas"] for f in d.rglob("*.py")
             if "share_splits" in f.read_text(encoding="utf-8")]  # fmt: skip
    assert len(users) >= 5
    for m in users:
        assert "veyra.sec.caps" in sources.closure((m,)), m
        assert "veyra.sec.caps" in si._code(frozenset({m})).modules, m
    share_splits = panel.share_splits
    by_name, by_module = lambda p, c: share_splits(p), lambda p, c: panel.share_splits(p)  # noqa: E731

    def prints():
        evaluate._MODULE_SRC.clear()
        return [evaluate.fn_fingerprint(f) for f in (by_name, by_module)]

    before = prints()
    assert prints() == before
    real, caps, edited = sources.module_file, "veyra.sec.caps", tmp_path / "caps.py"
    text = real(caps).read_text(encoding="utf-8")
    assert "SHARE_SPLITS" in text
    edited.write_text(text.replace("SHARE_SPLITS", "SHARE_SPLITS_2"), encoding="utf-8")
    monkeypatch.setattr(sources, "module_file", lambda m: edited if m == caps else real(m))
    after = prints()
    monkeypatch.undo()
    evaluate._MODULE_SRC.clear()
    assert all(a != b for a, b in zip(before, after, strict=True))


def test_a_changed_rule_of_the_market_caps_renews_every_table_with_caps(monkeypatch):
    """``sec.caps``: fund's folder, the derived arrays, the dx, ix and rx folders, the store."""
    from veyra.research import derived, fund
    from veyra.research import shared_inputs as si

    p = _panel()
    ctx = Ctx(p, fund={})
    store = si._code(frozenset({"veyra.research.alphas.fundamental"}))
    assert set(sources.CAPS) <= set(store.modules)
    own = "veyra.research.alphas.rx._own_build"
    names = lambda: {  # noqa: E731
        "fund": fund._dir(p).name, "derived": derived.signature(ctx),
        "own": sources.code((own,)),
        **{g: sources.code(K.modules(g)) for g in ("fn", "ev", "ev2", "fl", "px")},
    }  # fmt: skip
    before = names()
    real = sources._parsed

    def parsed(name):
        tree, deps = real(name)
        return (tree + " changed" if name == "veyra.sec.caps" else tree), deps

    monkeypatch.setattr(sources, "_parsed", parsed)
    sources.own_code.cache_clear()
    sources.code.cache_clear()
    after = names()
    monkeypatch.undo()
    sources.own_code.cache_clear()
    sources.code.cache_clear()
    assert [k for k in before if before[k] == after[k]] == []
