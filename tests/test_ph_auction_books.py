"""Pseudo-holdout ports of the group-A auction books (A1-A4, N7/N8) and the PH auction
dataset: the PH path needs ``allow_ph``, nothing reaches 2022, PH data never lands in (or is
built into) in-sample roots, and the in-sample numbers of ``reports/intraday/finalists.md``
are reproduced (when the in-sample caches are present)."""

from __future__ import annotations

import json
from datetime import date

import numpy as np
import pytest

from veyra import config
from veyra.research import ph
from veyra.research.intraday import ph_auction_books as PB
from veyra.research.intraday.alphas import _auction_data as AD
from veyra.research.intraday.alphas import auction as A
from veyra.research.intraday.alphas import r2_auction_orders as O
from veyra.research.intraday.alphas import r2_earnings as RE
from veyra.research.intraday.alphas import r2_flows as R

HAVE_IS = (AD.ROOT / "meta.json").exists()


# --------------------------------------------------------------------------- the PH dataset


@pytest.fixture
def ph_data(tmp_path, monkeypatch):
    """``config.DATA_DIR`` in a temporary folder, so ``ph.root()`` is too."""
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    return tmp_path


def test_ph_root_is_apart():
    assert AD.root_for("is") == AD.ROOT
    assert AD.root_for("ph") == config.DATA_DIR / "research" / "intraday" / "ph" / "auction" / "v2"
    assert O.Ctx.__init__.__defaults__[-2:] == ("is", False)


def test_load_never_builds_outside_the_in_sample_root(ph_data, monkeypatch):
    built = []
    monkeypatch.setattr(AD, "build", lambda *a, **k: built.append(a))
    with pytest.raises(FileNotFoundError):
        AD.load(AD.root_for("ph"))  # build_missing=True by default: still no build
    with pytest.raises(FileNotFoundError):
        AD.load(ph_data / "elsewhere")
    assert built == []


def test_build_guards(ph_data, monkeypatch):
    monkeypatch.setattr(AD, "_build", lambda *a, **k: pytest.fail("must not build"))
    with pytest.raises(PermissionError):  # the in-sample root takes only the in-sample build
        AD.build(AD.ROOT, AD.PH_FIRST, AD.PH_LAST)
    with pytest.raises(PermissionError):
        AD.build(AD.ROOT, AD.FIRST, AD.LAST, members=(date(2019, 7, 1), AD.LAST))
    with pytest.raises(PermissionError):  # 2020+ only under the PH root
        AD.build(ph_data / "x", AD.PH_FIRST, AD.PH_LAST)
    with pytest.raises(PermissionError):  # the in-sample build never goes to the PH root
        AD.build(AD.root_for("ph"))
    with pytest.raises(PermissionError):  # 2022 is sealed
        AD.build(AD.root_for("ph"), AD.PH_FIRST, date(2022, 1, 3))
    with pytest.raises(PermissionError):
        AD.build(AD.root_for("ph"), AD.PH_FIRST, AD.PH_LAST, members=(date(2019, 1, 1),
                                                                      date(2022, 6, 30)))  # fmt: skip


def _fake_dataset(root, last: str, dates: np.ndarray) -> None:
    root.mkdir(parents=True)
    np.save(root / "dates.npy", dates)
    np.save(root / "early.npy", np.zeros(dates.size, bool))
    np.save(root / "member.npy", np.ones((dates.size, 1), np.float32))
    np.save(root / "spy_close.npy", np.ones(dates.size))
    (root / "meta.json").write_text(json.dumps({
        "version": AD.VERSION, "ids": ["A"], "pcol": [0], "fields": ["member"],
        "spy": ["close"], "first": str(dates[0]), "last": last}))  # fmt: skip


def test_load_refuses_a_dataset_reaching_2022(ph_data):
    root = AD.root_for("ph")
    d = np.array(["2021-12-31", "2022-01-03"], dtype="datetime64[D]")
    _fake_dataset(root, "2022-01-03", d)
    with pytest.raises(PermissionError):
        AD.load(root, build_missing=False)


def test_load_window(ph_data):
    with pytest.raises(PermissionError):
        AD.load_window("ph")  # no allow_ph
    with pytest.raises(FileNotFoundError):
        AD.load_window("ph", allow_ph=True)  # not built: never built here
    short = np.arange(np.datetime64("2019-12-02"), np.datetime64("2022-01-01"))
    _fake_dataset(AD.root_for("ph"), "2021-12-31", short)
    with pytest.raises(ValueError):  # under 253 sessions of look-back before 2020
        AD.load_window("ph", allow_ph=True)


# --------------------------------------------------------------------------- evaluators


class _V:
    def __init__(self, window: str, first: str, last: str):
        self.window = window
        self.dates = np.arange(np.datetime64(first), np.datetime64(last) + np.timedelta64(1, "D"))


def test_auction_window_checks():
    with pytest.raises(PermissionError):
        A._check_window(_V("ph", "2018-01-02", "2021-12-31"), "ph")  # no allow_ph
    A._check_window(_V("ph", "2018-01-02", "2021-12-31"), "ph", allow_ph=True)
    with pytest.raises(ValueError):  # an in-sample view on the PH
        A._check_window(_V("is", "2010-01-04", "2019-12-31"), "ph", allow_ph=True)
    with pytest.raises(ValueError):  # the PH view evaluated in-sample
        A._check_window(_V("ph", "2018-01-02", "2021-12-31"), "is")
    with pytest.raises(ValueError):  # an in-sample window on data reaching 2020
        A._check_window(_V("is", "2010-01-04", "2020-06-30"), "is")
    with pytest.raises(ValueError):  # a PH view without look-back before 2020
        A._check_window(_V("ph", "2020-01-02", "2021-12-31"), "ph", allow_ph=True)
    with pytest.raises(PermissionError):
        A.View(window="ph")


@pytest.mark.parametrize("fn", [PB.a1, PB.a2, PB.a3, PB.a4, PB.n7_n8])
def test_books_need_allow_ph(fn):
    with pytest.raises(PermissionError):
        fn("ph")


def test_in_sample_roots_refuse_ph_builds(tmp_path):
    with pytest.raises(ValueError):
        O.build(months=[(2020, 1)])  # the in-sample root (unchanged)
    with pytest.raises(ValueError):  # 2020+ months only under the PH root
        O.build(tmp_path, months=[(2020, 1)], ad=object())
    with pytest.raises(PermissionError):
        O.build(ph.path("r2_auction_orders"), months=[(2022, 1)], ad=object())
    with pytest.raises(PermissionError):
        RE.build_paths([2020, 2021], RE.ROOT)
    with pytest.raises(PermissionError):
        RE.earnings_events([2021, 2022])


def test_window_sessions():
    d = np.array(["2019-12-31", "2020-01-02", "2021-12-31"], dtype="datetime64[D]")
    assert R.window_sessions(d, "ph").tolist() == list(d[1:])
    assert R.window_sessions(d, "is").tolist() == [d[0]]


def test_clip_refuses_trades_outside_the_window():
    import polars as pl

    class _Res:
        name = "x"
        trades = pl.DataFrame({"session": [date(2019, 12, 31)], "gross": [0.0]})

    with pytest.raises(ValueError):
        PB._clip(_Res(), "ph")
    _Res.trades = pl.DataFrame({"session": [date(2022, 1, 3)], "gross": [0.0]})
    with pytest.raises(PermissionError):
        PB._clip(_Res(), "ph")


# --------------------------------------------------------------------------- in-sample pins


@pytest.mark.skipif(not HAVE_IS, reason="in-sample auction dataset not built")
def test_in_sample_reproduces_finalists_n7_n8_a1():
    v = PB.view("is")
    out = {**PB.n7_n8("is", v=v), **PB.a1("is", v=v)}
    got = {k: (round(r.summary["gross_bps"], 1), round(r.summary["t_gross"], 1),
               round(r.summary["net_bps"], 1)) for k, r in out.items()}  # fmt: skip
    assert got == {
        "N7 earnings_gap_z4": (23.8, 3.8, 21.2),
        "N8 c_tape30": (45.1, 5.8, 42.3),
        "M13A_retail_q5_moc_moo_payday": (12.5, 8.2, 8.5),
    }
