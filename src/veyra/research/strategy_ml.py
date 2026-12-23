"""Strategy 1: a model on alpha scores, walk-forward, traded two ways (decision 17).

A strategy is a model that takes alpha scores as features and gives one forecast per stock
and session, which is then mapped to positions. This module builds the features and the
target, fits the models walk-forward, trades the forecasts and records every evaluation.

**Features** (``load_features``). The library's stored prepared score of each alpha
(``library.load_score``: ranked and neutralised as the alpha's headline), z-scored per
session over the universe and clipped at +-3. They are held as a (K, R, W) float32 cube in the
universe's packed layout (``ops.Packed``: each session's universe names, about 2,000 columns
instead of the panel's N), so 35 alphas over 2012-2023 take about 0.85 GB. Missing stays NaN
for the tree models; the linear and equal-weight models read it as 0.

**Timing** (decision 1, and the library's own evaluation of these alphas). Row t's score is
decided at 15:30 of t and filled at the close of t; the book earns the returns of the
sessions after it (``backtest``: the P&L of row t+1 is weights[t] * ret[t+1]; the evaluator's
IC pairs x[t] with ret[t+1]). The target of row s is the mean of ret[s+1..s+H], so it is known
at the close of s+H and usable from the decision at 15:30 of s+H+1: a model fitted for session
r0 learns only from rows s <= r0 - H - 1 (``purge`` = H + 1 sessions).

**Target** (``target``). ``combine.target``: the mean daily return over the next H sessions
(suspect bars dropped, never past the last row of the window), industry-demeaned over the
universe and clipped at 3 standard deviations; with ``target_neutral`` "industry+style" or
"market+style", also the residual on the core styles (``evaluate.neutralise``); then z-scored
per session and clipped at +-3.

**Walk-forward** (``fit_predict``). Expanding window from the in-sample start (2012), refit at
the first session of each test year from ``first_test_year`` (default 2016), on a random
``sample`` of the training (session, name) rows (all rows for ``linear``). In-sample only:
nothing after 2023-12-31 is read unless the holdout is opened (``VEYRA_HOLDOUT=open``, its own
data root, and ``allow_ho``), which only ``run_holdout`` does, for strategies frozen in a JSON
file, and every such run is logged.

**Models.** ``ew``: the mean of the feature z-scores (missing as 0). ``linear``: a pooled
cross-sectional ridge regression on every training row. ``xgb``: XGBoost regression (hist,
``NTHREAD`` threads). ``lgbm``: LightGBM (``strategies.GBM_PARAMS`` unless overridden).

**Books.** (a) the library pipeline (``library_books``): ranked, neutralised to industry and
the core styles, EWMA-smoothed at ``HALFLIVES``, re-neutralised, gross 1. (b) the cost-aware
optimiser of ``combine`` (``optimiser_book``) with the forecast put in daily return units by
``combine.forecast`` on the forecast's own z-score (walk-forward, ``UNITS_MIN_OBS``), at a grid
of cost-aversion ``kappa``. Both at ``AUM`` = $10M (the library default stays $100M), with
``combine``'s cost model, no new shorts on threshold-list names and per-name borrow
(``veyra.research.borrow``).

Every evaluated setting is one trial in the registry (``strategy1_<...>``); the results go to
``OUT_DIR`` as parquet and the report to ``reports/strategies/`` (``strategy_ml_report``).
Results and saved forecasts carry the panel and a stamp of the features' score files
(``scores_stamp``): after a rebuilt panel or a re-scored alpha the search starts afresh.

Commands (``uv run python -m veyra.research.strategy_ml <command>``), in order: ``coverage``
(names per session by feature and year), ``plan`` (lists the XGBoost settings), ``search``
(the XGBoost grid, resumable), ``baselines`` (ew, linear, lgbm), ``report``, then ``seeds
--labels ...`` and ``optimise --labels ... --kappas ...`` on the chosen region and baselines,
``report`` again. After the settings are frozen in a JSON file (``run_holdout``), on the
opened holdout's data root only: ``coverage --ho --allow-ho`` (names per month, no returns)
and ``holdout --frozen <file> --allow-ho``; then ``profile --frozen <file> --allow-ho`` (the
daily trade profile of the frozen books for the dashboard, checked equal to the holdout run).
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import time
import warnings
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from functools import cached_property
from itertools import product
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research import (
    backtest,
    borrow,
    combine,
    evaluate,
    ops,
    ph,
    risk,
    slots,
    stats,
    strategies,
)
from veyra.research import panel as P
from veyra.research.alphas import Ctx

log = logging.getLogger(__name__)

OUT_DIR = P.research_dir() / "strategy1"
RESULTS = OUT_DIR / "results.parquet"
RESULTS_LOCK = "strategy1"  # ``slots.registry_lock`` held while the results file is read or written
AUM = 10e6  # strategy 1's fund size (owner, 2026-12-19)
HALFLIVES = (0, 2, 5, 10, 20)
BOOK_NEUTRAL = "industry+style"  # the library headline: industry, market and core styles
NTHREAD = 8
UNITS_MIN_OBS = 21  # daily regressions before a forecast has return units (optimiser)
MARGIN = evaluate.BACKTEST_MARGIN

# The owner's 35 alphas for strategy 1 (docs/alpha_research/strategy1_features.md).
FEATURE_SETS = {
    "strategy1": (
        "r2_fl34_nt_late_filing_drift", "r2_fl73_surprisal_warning_score__z_hard_hl63",
        "r2_fq46_intangible_adj_bp__xbp", "r2_fq89_believable_earnings_composite__xst_vs",
        "r2_fq86_fscore__cont_lvl_vs", "r2_fq29_cash_backing_3y__resid_ni_vs",
        "r2_sh60_ftd_persistence__n126_small_z", "r2_sh3_svr_band_decomposition__slow_large",
        "r2_sh1_svr_level_structural__ew10", "r2_sh14_rally_shorted_divergence__s42",
        "r2_al23_rec_event_surge__flag1", "r2_al32_trial_ph3_start__ls_h126",
        "r2_fc10_cash_vs_accrual_growth__fcf_h2_n50", "r2_fc1_growth_accel_sur__acc2",
        "r2_fc12_expected_sue_next__lag4_w1", "r2_fc6_sue_streak__frac12_state_vs",
        "r2_fc8_profit_trend__lvl_ols", "r2_fc82_early_reporter_nowcast__z_mkt",
        "r2_ma26_aday_beta_spread__h2", "r2_ma31_homebuilt_surprise_index_cyclical__mkt_d15",
        "r2_fs29_cover_vs_bs_gap__dec_cont", "r2_fs90_fourteen_week_quarter__ant_e5",
        "r2_pa7_resid_on_id_split__tri_1530", "r2_ow23_forced_vs_chosen_selling__mf_h21",
        "r2_ow38_cost_basis_overhang__xlt", "r2_xs23_ea_surprise_x_cgo__xlt_o50vs",
        "r2_xs110_hf_pressure_in_funding_stress__main_vix", "r2_pr2_lowrisk_short_leg_kink__xsty",
        "r2_nw4_overnight_news_gap_drift__neg_pre_h21", "r2_nw3_bad_news_drift_asymmetry__1530_neg",
        "r2_pm33_hi52_recency__small_s21", "r2_in1_buy_scaled__ctr1_z",
        "r2_in61_gift_family_transfer__wide", "r2_ea2_surp_in_surprise__ez12_own63_vs",
        "r2_an34_pt_against_price__ug",
    ),
}  # fmt: skip

# XGBoost settings: the centre of the search, the coarse grid around it (the settings that
# matter most) and one-at-a-time moves of the rest (``xgb_plan``).
XGB_FIXED = {"objective": "reg:squarederror", "tree_method": "hist", "max_bin": 256,
             "nthread": NTHREAD, "verbosity": 0}  # fmt: skip
XGB_CENTRE = {"max_depth": 4, "learning_rate": 0.05, "n_estimators": 300,
              "min_child_weight": 4000, "subsample": 0.7, "colsample_bytree": 0.7,
              "reg_lambda": 10.0}  # fmt: skip
XGB_COARSE = {"max_depth": (2, 4, 6), "n_estimators": (100, 300, 900),
              "min_child_weight": (1000, 4000, 16000)}  # fmt: skip
XGB_OAT = (
    {"learning_rate": 0.02, "n_estimators": 750}, {"learning_rate": 0.1, "n_estimators": 150},
    {"subsample": 0.5}, {"subsample": 0.9}, {"colsample_bytree": 0.4},
    {"colsample_bytree": 1.0}, {"reg_lambda": 1.0}, {"reg_lambda": 100.0},
)  # fmt: skip
SHORT = {"max_depth": "d", "learning_rate": "lr", "n_estimators": "n", "min_child_weight": "mcw",
         "subsample": "ss", "colsample_bytree": "cs", "reg_lambda": "l", "ridge": "r"}  # fmt: skip
MODELS = ("ew", "linear", "xgb", "lgbm")


# --------------------------------------------------------------------------- spec


@dataclass(frozen=True)
class Spec:
    """Everything that defines one strategy forecast: the features, the target, the model
    and its settings, the walk-forward and the seed."""

    model: str = "xgb"
    horizon: int = 1
    params: tuple[tuple[str, float], ...] = ()  # sorted (name, value) model settings
    seed: int = 0
    sample: float = 0.25  # share of training rows the tree models learn from
    target_neutral: str = "industry"
    first_test_year: int = 2016
    features: tuple[str, ...] = FEATURE_SETS["strategy1"]

    def __post_init__(self):
        if self.model not in MODELS:
            raise ValueError(f"unknown model {self.model!r}; known: {MODELS}")
        evaluate.parse_neutral(self.target_neutral)
        if self.first_test_year > P.IS_END.year:
            raise PermissionError(f"test years end in {P.IS_END.year}: the holdout is never "
                                  "searched (``run_holdout`` runs frozen strategies on it)")  # fmt: skip

    @classmethod
    def make(cls, model: str = "xgb", params: dict | None = None, **kw) -> Spec:
        return cls(model=model, params=tuple(sorted((params or {}).items())), **kw)

    @property
    def settings(self) -> dict:
        return dict(self.params)

    def features_tag(self) -> str:
        for name, names in FEATURE_SETS.items():
            if tuple(self.features) == names:
                return name
        h = hashlib.sha1("|".join(self.features).encode()).hexdigest()[:6]
        return f"k{len(self.features)}x{h}"

    def label(self) -> str:
        tn = {"industry": "", "industry+style": "_ys", "market+style": "_ms"}.get(
            self.target_neutral, "_" + re.sub(r"\W", "", self.target_neutral)
        )
        ps = "".join(f"_{SHORT.get(k, k)}{v:g}" for k, v in self.params)
        extra = "" if self.sample == 0.25 else f"_f{self.sample:g}"
        extra += "" if self.first_test_year == 2016 else f"_y{self.first_test_year}"
        tag = self.features_tag()
        head = "strategy1" if tag == "strategy1" else f"strategy1_{tag}"
        return f"{head}_{self.model}_h{self.horizon}{tn}{ps}{extra}_s{self.seed}"

    def to_json(self) -> str:
        d = asdict(self)
        d["params"] = dict(self.params)
        return json.dumps(d, sort_keys=True)

    @classmethod
    def from_json(cls, s: str | dict) -> Spec:
        d = dict(json.loads(s) if isinstance(s, str) else s)
        d["params"] = tuple(sorted(d.get("params", {}).items()))
        d["features"] = tuple(d.get("features", FEATURE_SETS["strategy1"]))
        return cls(**d)


# --------------------------------------------------------------------------- data


class Data:
    """The panel, context and feature cube of one run, on panel rows ``lo..hi``: ``lo`` the
    in-sample start, ``hi`` the in-sample end (or the holdout end on an opened holdout).
    Cost model, borrow rates, threshold list and variances are built when first used (tests
    may set them)."""

    def __init__(self, p: P.Panel, ctx: Ctx, names: list[str], lo: int, hi: int,
                 scores_dir: Path | None = None):  # fmt: skip
        self.p, self.ctx, self.names, self.lo, self.hi = p, ctx, list(names), lo, hi
        self.lay = ops.Packed(ctx.univ[lo : hi + 1])
        self.scores = scores_stamp(self.names, scores_dir)  # before the scores are read
        self.Z = load_features(self.names, ctx, self.lay, lo, hi, scores_dir)
        self.targets: dict[tuple[int, str], tuple[np.ndarray, np.ndarray]] = {}
        self.grams: dict[tuple[int, str], tuple[np.ndarray, np.ndarray, np.ndarray]] = {}

    @property
    def dates(self) -> np.ndarray:
        return self.p.dates[self.lo : self.hi + 1]

    @cached_property
    def cm(self) -> dict[str, np.ndarray]:
        from veyra.research import costs

        return costs.model(self.p)

    @cached_property
    def rate(self) -> np.ndarray:
        return borrow.rates(self.p, self.ctx)

    @cached_property
    def listed(self) -> np.ndarray:
        return borrow.listed(self.p)

    @cached_property
    def s2(self) -> np.ndarray:
        return combine.variance(self.ctx)

    def row(self, year: int) -> int:
        """Cube row of the first session of ``year``."""
        r = int(np.searchsorted(self.dates, np.datetime64(f"{year}-01-01", "D")))
        if r >= len(self.dates):
            raise ValueError(f"no session in {year} on rows {self.lo}..{self.hi}")
        return r


def _rows(p: P.Panel, holdout: bool) -> tuple[int, int]:
    """(first in-sample row, last row): the in-sample end unless ``holdout``."""
    lo = int(np.searchsorted(p.dates, np.datetime64(P.IS_START, "D")))
    hi = p.index(P.DEV_END if holdout else P.IS_END)
    ph.guard(p.dates[hi], "last session of the run")
    return lo, hi


def setup(
    names: list[str], holdout: bool = False, allow_ho: bool = False,
    p: P.Panel | None = None, ctx: Ctx | None = None, scores_dir: Path | None = None,
) -> Data:  # fmt: skip
    """``Data`` on the research panel (or ``p`` and ``ctx``, for tests): in-sample rows only,
    or through the holdout with ``holdout`` (opened and allowed only)."""
    if holdout:
        strategies.require_holdout(allow_ho)
    if p is None:
        slots.acquire_slot()
        p = combine._setup()
    lo, hi = _rows(p, holdout)
    if ctx is None:
        ctx = Ctx(p, start_row=lo)
    return Data(p, ctx, names, lo, hi, scores_dir)


def scores_stamp(names, scores_dir: Path | None = None) -> str:
    """Short hash of the stored score files of ``names`` (name, size, modification time): an
    alpha scored again has another stamp, although the panel is the same."""
    from veyra.research import library

    d = library.SCORES_DIR if scores_dir is None else scores_dir
    h = hashlib.blake2b(digest_size=5)
    for n in names:
        path = d / f"{n}.npz"
        if not path.exists():
            path = d / f"{n}.npy"  # as ``library.load_score``
        try:
            st = path.stat()
            h.update(f"{path.name}|{st.st_size}|{st.st_mtime_ns}\n".encode())
        except OSError:
            h.update(f"{n}|missing\n".encode())
    return h.hexdigest()


def load_features(
    names: list[str], ctx: Ctx, lay: ops.Packed, lo: int, hi: int, scores_dir: Path | None = None
) -> np.ndarray:
    """(K, R, W) float32: each alpha's stored prepared score on rows lo..hi, z-scored per
    session over the universe and clipped at +-3, in the packed layout ``lay``; NaN where
    missing."""
    from veyra.research.library import load_score

    p = ctx.p
    u = ctx.univ[lo : hi + 1]
    Z = np.empty((len(names), *lay.valid.shape), dtype=np.float32)
    for k, n in enumerate(names):
        x = load_score(n, slice(lo, hi + 1), scores_dir, ids=p.ids, shape=(p.T, p.N))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            Z[k] = lay.gather(ops.cs_zscore(x, u, clip=3.0))
    return Z


def coverage(d: Data, every: str = "1y") -> pl.DataFrame:
    """Mean number of names with a score per session, by feature and period (``every``:
    "1y" or "1mo"), with the universe's size. Reads scores only, no returns."""
    frame = {"date": d.dates, "universe": d.lay.n.astype(np.float64)}
    for k, n in enumerate(d.names):
        frame[n] = np.isfinite(d.Z[k]).sum(axis=1).astype(np.float64)
    df = pl.DataFrame(frame).with_columns(pl.col("date").cast(pl.Date))
    return df.group_by_dynamic("date", every=every).agg(pl.exclude("date").mean())


# --------------------------------------------------------------------------- target


def target(d: Data, horizon: int, neutral: str = "industry") -> tuple[np.ndarray, np.ndarray]:
    """(z-scored target, target in daily return units), packed (R, W) float32: see the module
    docstring. Never uses returns past row ``hi``."""
    key = (horizon, neutral)
    if key not in d.targets:
        p, ctx = d.p, d.ctx
        rows = slice(d.lo, d.hi + 1)
        univ = ctx.univ[rows]
        y = combine.target(p.ret[rows], p.suspect[rows], univ, ctx.sic[rows], horizon,
                           d.hi - d.lo)  # fmt: skip
        if neutral != "industry":
            y = evaluate.neutralise(y, ctx, neutral, rows=rows)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            z = ops.cs_zscore(y, univ & np.isfinite(y), clip=3.0)
        d.targets[key] = (d.lay.gather(z).astype(np.float32),
                          d.lay.gather(y).astype(np.float32))  # fmt: skip
    return d.targets[key]


# --------------------------------------------------------------------------- models


def refits(d: Data, spec: Spec, once_from: int | None = None) -> list[int]:
    """Cube rows of the refits: the first session of each test year, none after the cube
    row ``once_from`` (frozen from there on) when given."""
    rows = strategies.refit_rows(d.dates, d.row(spec.first_test_year))
    return rows if once_from is None else [r for r in rows if r <= once_from]


def _spans(rows: list[int], R: int):
    return zip(rows, [*rows[1:], R], strict=True)


def _block_predict(d: Data, f: np.ndarray, r0: int, r1: int, predict, block: int = 21) -> None:
    """Fill f[r0:r1] with ``predict(X)`` on each session's universe names, in blocks."""
    K, _, W = d.Z.shape
    for a in range(r0, r1, block):
        b = min(a + block, r1)
        X = np.ascontiguousarray(d.Z[:, a:b].transpose(1, 2, 0).reshape(-1, K))
        f[a:b] = np.asarray(predict(X), dtype=np.float32).reshape(b - a, W)
    f[r0:r1][~d.lay.valid[r0:r1]] = np.nan


def training_rows(d: Data, yz: np.ndarray, frac: float, seed: int):
    """(rows, columns) of the training candidates: universe names with a target and at least
    one feature, a random share ``frac`` of them (``seed``), in row order."""
    ok = d.lay.valid & np.isfinite(yz)
    any_x = np.zeros_like(ok)
    for k in range(d.Z.shape[0]):
        any_x |= np.isfinite(d.Z[k])
    ok &= any_x
    if frac < 1:
        ok &= np.random.default_rng(seed).random(ok.shape, dtype=np.float32) < frac
    return np.nonzero(ok)


def _tree_fit(spec: Spec):
    """(fit(X, y), predict(model, X)) of a tree model."""
    s = spec.settings
    if spec.model == "xgb":
        import xgboost as xgb

        pr = {**XGB_FIXED, **{k: v for k, v in s.items() if k != "n_estimators"},
              "seed": spec.seed}  # fmt: skip
        pr["max_depth"] = int(pr.get("max_depth", 6))
        rounds = int(s.get("n_estimators", XGB_CENTRE["n_estimators"]))

        def fit(X, y):
            dm = xgb.QuantileDMatrix(X, y, max_bin=pr["max_bin"], nthread=NTHREAD)
            return xgb.train(pr, dm, rounds)

        return fit, lambda m, X: m.inplace_predict(X)
    import lightgbm as lgb

    pr = {**strategies.GBM_PARAMS, **{k: v for k, v in s.items() if k != "n_estimators"},
          "seed": spec.seed, "num_threads": min(NTHREAD, strategies.GBM_PARAMS["num_threads"])}  # fmt: skip
    rounds = int(s.get("n_estimators", strategies.GBM_ROUNDS))
    return (lambda X, y: lgb.train(pr, lgb.Dataset(X, y), rounds)), (lambda m, X: m.predict(X))


def tree_forecast(d: Data, spec: Spec, yz: np.ndarray, once_from: int | None = None) -> np.ndarray:
    """(R, W) walk-forward forecast of a tree model, NaN before the first test row. A model
    fitted at row r0 learns from training rows s <= r0 - horizon - 1 only."""
    fit, predict = _tree_fit(spec)
    s_all, i_all = training_rows(d, yz, spec.sample, spec.seed)
    f = np.full(yz.shape, np.nan, dtype=np.float32)
    lag = spec.horizon + 1
    rows = refits(d, spec, once_from)
    for r0, r1 in _spans(rows, len(d.dates)):
        sel = s_all <= r0 - lag
        X = np.ascontiguousarray(d.Z[:, s_all[sel], i_all[sel]].T)
        t0 = time.time()
        model = fit(X, yz[s_all[sel], i_all[sel]])
        del X
        _block_predict(d, f, r0, r1, lambda X, m=model: predict(m, X))
        log.info("%s: fit at %s on %d rows in %.0fs", spec.model, d.dates[r0], sel.sum(),
                 time.time() - t0)  # fmt: skip
    return f


def gram(d: Data, yz: np.ndarray, key) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Per row: X'X (K, K), X'y (K,) and the number of names, features missing as 0."""
    if key not in d.grams:
        K, R, _ = d.Z.shape
        G, c, n = np.zeros((R, K, K)), np.zeros((R, K)), np.zeros(R)
        for t in range(R):
            o = d.lay.valid[t] & np.isfinite(yz[t])
            A = np.nan_to_num(d.Z[:, t, o]).astype(np.float64)
            G[t], c[t], n[t] = A @ A.T, A @ yz[t, o], o.sum()
        d.grams[key] = (G, c, n)
    return d.grams[key]


def linear_forecast(
    d: Data, spec: Spec, yz: np.ndarray, once_from: int | None = None
) -> np.ndarray:
    """(R, W) walk-forward pooled ridge: at each refit row r0, one regression of the target
    on the features over every training row s <= r0 - horizon - 1 (penalty ``ridge`` per
    name, on unit-variance z-scores)."""
    G, c, n = gram(d, yz, (spec.horizon, spec.target_neutral))
    ridge = float(spec.settings.get("ridge", 0.1))
    K = G.shape[1]
    f = np.full(yz.shape, np.nan, dtype=np.float32)
    for r0, r1 in _spans(refits(d, spec, once_from), len(d.dates)):
        m = max(r0 - spec.horizon, 0)  # rows 0 .. r0 - horizon - 1
        b = np.linalg.solve(G[:m].sum(0) + ridge * n[:m].sum() * np.eye(K), c[:m].sum(0))
        _block_predict(d, f, r0, r1, lambda X, b=b: np.nan_to_num(X) @ b)
    return f


def ew_forecast(d: Data) -> np.ndarray:
    """(R, W) mean of the feature z-scores, missing as 0, on every row."""
    K = d.Z.shape[0]
    f = np.empty(d.lay.valid.shape, dtype=np.float32)
    for a in range(0, f.shape[0], 63):
        f[a : a + 63] = np.nansum(d.Z[:, a : a + 63], axis=0) / K
    f[~d.lay.valid] = np.nan
    return f


def fit_predict(d: Data, spec: Spec, once_from: int | None = None) -> np.ndarray:
    """(R, W) forecast of ``spec``, NaN before its first test row (and off the universe)."""
    if tuple(spec.features) != tuple(d.names):
        raise ValueError("the spec's features are not the loaded ones")
    yz = target(d, spec.horizon, spec.target_neutral)[0]
    if spec.model == "ew":
        f = ew_forecast(d)
        f[: d.row(spec.first_test_year)] = np.nan
        return f
    if spec.model == "linear":
        return linear_forecast(d, spec, yz, once_from)
    return tree_forecast(d, spec, yz, once_from)


def return_units(d: Data, f: np.ndarray, horizon: int, neutral: str) -> np.ndarray:
    """(R, W) forecast in daily return units: its cross-sectional z-score times an EWMA of
    the daily regression coefficients of the target (return units) on it, each known
    horizon + 1 sessions later (``combine.forecast``)."""
    y = target(d, horizon, neutral)[1]
    ok = d.lay.valid & np.isfinite(f)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        z = np.nan_to_num(ops.cs_zscore(f, ok, clip=None)).astype(np.float32)
    cfg = combine.Config(horizon=horizon, min_obs=UNITS_MIN_OBS)
    return combine.forecast(z[None], y, ok, cfg)[0]


# --------------------------------------------------------------------------- books


HELD = 1e-6  # a weight above this (of gross 1) counts as a held name
PROFILE_SIZES = (100, 500, 1000, 5000)  # trade sizes counted per session, in dollars at AUM


def _daily(d: Data, W: np.ndarray, bt: slice, profile: bool = False) -> dict[str, np.ndarray]:
    """Daily P&L of target weights ``W`` on panel rows ``bt``: cost model at ``AUM``,
    per-name borrow; with ``profile``, also ``trade_profile``'s columns."""
    p = d.p
    res = backtest.run(W, p.ret[bt], p.dates[bt], suspect=p.suspect[bt],
                       spread=d.cm["spread"][bt], impact=d.cm["impact"][bt], aum=AUM,
                       borrow_bps=0.0)  # fmt: skip
    fee = borrow.charge(W, d.rate[bt])
    held = np.zeros(W.shape[0])
    held[1:] = (np.abs(W[:-1]) > HELD).sum(axis=1)
    out = {"date": res.dates, "gross": res.gross, "net": res.net - fee, "cost": res.cost,
           "borrow": fee, "turnover": res.turnover, "names": held}  # fmt: skip
    if profile:
        out.update(trade_profile(d, W, bt))
    return out


def trade_profile(d: Data, W: np.ndarray, bt: slice) -> dict[str, np.ndarray]:
    """Per session of ``_daily`` (rows ``bt``), on ``backtest.run``'s timing: row t describes
    the book held over session t, i.e. after trading at close t-1, and the trades made at that
    close (as ``turnover`` and ``cost`` do), at ``AUM``. A trade is what ``backtest.run``
    charges: the target less the previous book grown by the session's return. Only
    ``pnl_long`` / ``pnl_short`` (session t's P&L of the longs and shorts held over it; their
    sum is ``gross``) and ``mkt`` are of session t itself.

    ``n_long`` / ``n_short``: names held (|weight| > ``HELD``; their sum is ``names``);
    ``long`` / ``short``: their gross weight; ``traded``: names with a trade of at least $1,
    ``traded_<k>`` at least each of ``PROFILE_SIZES`` dollars; ``trade_p50`` / ``trade_p90``:
    the median and 90th percentile trade in dollars (trades of $1 or more); ``n50`` / ``n90``: the fewest names that make 50% /
    90% of the day's traded value; ``opened`` / ``closed`` / ``flipped``: names entered,
    exited, or switched between long and short; ``max_pos`` the largest |weight|, ``top10``
    the share of gross in the 10 largest; ``htb_short``: short weight in hard-to-borrow names
    (``borrow.HTB_RATE``); ``part_max`` / ``part_w``: a trade over the name's 21-session mean
    dollar volume known at the trade (``borrow.ADV_WINDOW``), largest and trade-weighted mean;
    ``mkt``: the universe's equal-weighted return."""
    p, ctx = d.p, d.ctx
    w = np.nan_to_num(np.asarray(W, dtype=np.float64))
    r = np.nan_to_num(np.asarray(p.ret[bt], dtype=np.float64))
    T = w.shape[0]
    prev = np.zeros_like(w)
    prev[1:] = w[:-1]
    q = np.abs(w - prev * (1.0 + r))
    q[0] = np.abs(w[0])
    usd = q * AUM
    hold, was = np.abs(w) > HELD, np.abs(prev) > HELD
    out: dict[str, np.ndarray] = {
        "n_long": (w > HELD).sum(axis=1).astype(np.float64),
        "n_short": (w < -HELD).sum(axis=1).astype(np.float64),
        "long": np.clip(w, 0, None).sum(axis=1),
        "short": np.clip(-w, 0, None).sum(axis=1),
    }
    pnl = np.zeros_like(w)
    pnl[1:] = w[:-1] * r[1:]
    out["pnl_long"] = np.where(prev > 0, pnl, 0.0).sum(axis=1)
    out["pnl_short"] = np.where(prev < 0, pnl, 0.0).sum(axis=1)
    del pnl
    out["traded"] = (usd >= 1.0).sum(axis=1).astype(np.float64)
    for k in PROFILE_SIZES:
        out[f"traded_{k}"] = (usd >= k).sum(axis=1).astype(np.float64)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # sessions with no trade
        qs = np.nanquantile(np.where(usd >= 1.0, usd, np.nan), (0.5, 0.9), axis=1)
    out["trade_p50"], out["trade_p90"] = np.nan_to_num(qs[0]), np.nan_to_num(qs[1])
    srt = -np.sort(-q, axis=1)
    cum = np.cumsum(srt, axis=1)
    tot = cum[:, -1:]
    with np.errstate(invalid="ignore", divide="ignore"):
        share = np.where(tot > 0, cum / tot, 1.0)
    for lvl in (50, 90):
        out[f"n{lvl}"] = np.where(tot[:, 0] > 0, (share < lvl / 100 - 1e-12).sum(axis=1) + 1, 0)
        out[f"n{lvl}"] = out[f"n{lvl}"].astype(np.float64)
    del srt, cum, share
    out["opened"] = (hold & ~was).sum(axis=1).astype(np.float64)
    out["closed"] = (was & ~hold).sum(axis=1).astype(np.float64)
    out["flipped"] = (hold & was & (np.sign(w) != np.sign(prev))).sum(axis=1).astype(np.float64)
    a = np.abs(w)
    gross = a.sum(axis=1)
    out["max_pos"] = a.max(axis=1)
    top = -np.partition(-a, 9, axis=1)[:, :10].sum(axis=1)  # the 10 largest |weights|
    out["top10"] = np.where(gross > 0, top / np.where(gross > 0, gross, 1.0), 0.0)
    del a
    out["htb_short"] = (np.clip(-w, 0, None) * (d.rate[bt] >= borrow.HTB_RATE)).sum(axis=1)
    lo = max(0, bt.start - borrow.ADV_WINDOW - 1)
    dv = np.asarray(p.dv[lo : bt.stop], dtype=np.float64)
    adv = ops.delay(ops.ts_mean(dv, borrow.ADV_WINDOW, borrow.ADV_WINDOW // 2), 1)[bt.start - lo :]
    with np.errstate(invalid="ignore", divide="ignore"):
        part = np.where((usd >= 1.0) & (adv > 0), usd / adv, np.nan)
    ok = np.isfinite(part)
    part = np.where(ok, part, 0.0)
    out["part_max"] = part.max(axis=1)
    tv = np.where(ok, usd, 0.0).sum(axis=1)
    out["part_w"] = np.where(tv > 0, (part * usd).sum(axis=1) / np.where(tv > 0, tv, 1.0), 0.0)
    for k, v in out.items():  # close t -> row t + 1, as backtest.run books them
        if k not in ("pnl_long", "pnl_short"):
            out[k] = np.concatenate(([0.0], v[:-1]))
    u = np.asarray(ctx.univ[bt], dtype=bool)
    n = u.sum(axis=1)
    out["mkt"] = np.where(n > 0, np.where(u, r, 0.0).sum(axis=1) / np.maximum(n, 1), 0.0)
    assert all(len(v) == T for v in out.values())
    return out


def _bt(d: Data, first: int) -> slice:
    return slice(d.lo + first - MARGIN, d.hi + 1)


def library_books(
    d: Data, f: np.ndarray, first: int, halflives: tuple[float, ...] = HALFLIVES,
    profile: bool = False,
) -> dict[float, dict]:  # fmt: skip
    """Daily P&L of the forecast ``f`` (cube rows; only rows from ``first`` used) through the
    library pipeline at each half-life, threshold-list names never shorted more (with
    ``profile``, also ``trade_profile``'s columns)."""
    p, ctx = d.p, d.ctx
    bt = _bt(d, first)
    raw = np.full(p.ret.shape, np.nan, dtype=np.float32)
    raw[d.lo + first : d.hi + 1] = d.lay.rows(slice(first, None)).scatter(f[first:])
    x = evaluate.neutralise(evaluate.transformed(raw, ctx, "rank"), ctx, BOOK_NEUTRAL, bt.start)
    del raw
    out = {}
    for h in halflives:
        W = evaluate.weights(x, ctx, BOOK_NEUTRAL, h, first_row=bt.start, rows=bt)
        W = borrow.no_new_shorts(W, p.ret[bt], d.listed[bt])
        out[h] = _daily(d, W, bt, profile)
    return out


def optimiser_book(
    d: Data, fu: np.ndarray, first: int, horizon: int, kappa: float, calib_last: int | None = None
) -> dict:
    """Daily P&L of ``combine``'s cost-aware optimiser on the return-unit forecast ``fu``
    (cube rows, from ``first``), at ``AUM``, threshold-list names never shorted more. The
    risk aversion and neutrality scale are calibrated on cube rows ``first..calib_last``
    (default: all)."""
    p, ctx = d.p, d.ctx
    bt = _bt(d, first)
    f = np.full((bt.stop - bt.start, p.N), np.nan)
    f[MARGIN:] = d.lay.rows(slice(first, None)).scatter(fu[first:])
    inp = combine.Inputs(
        lo=bt.start, f=f, s2=d.s2[bt], hs=d.cm["spread"][bt], im=d.cm["impact"][bt],
        ret=p.ret[bt], univ=ctx.univ[bt], sic=ctx.sic[bt],
        X=np.stack([risk.exposure(ctx, s, ctx.style_lag)[bt] for s in combine.NEUTRAL_STYLES]),
        no_short=d.listed[bt],
    )  # fmt: skip
    cfg = combine.Config(horizon=horizon, kappa=kappa, aum=AUM)
    cal = slice(MARGIN, (len(f) if calib_last is None else calib_last - first + MARGIN + 1))
    med = combine.median_s2(replace(inp, s2=inp.s2[: cal.stop], univ=inp.univ[: cal.stop]))
    lam, W = combine.calibrate(inp, cfg, cal, med_s2=med)
    out = _daily(d, W, bt)
    out["lam"] = lam
    return out


# --------------------------------------------------------------------------- statistics


def periods(dates: np.ndarray, first_date) -> list[tuple[str, np.ndarray]]:
    """(name, mask) of every test period: each year, the in-sample test years together
    (``"is"``) and, on an opened holdout, the holdout (``"ho"``)."""
    d = dates.astype("datetime64[D]")
    test = d >= np.datetime64(first_date, "D")
    ho = d >= np.datetime64(P.HOLDOUT_START, "D")
    years = d.astype("datetime64[Y]").astype(int) + 1970
    out = [(str(y), test & (years == y)) for y in np.unique(years[test])]
    out.append(("is", test & ~ho))
    if ho.any():
        out.append(("ho", ho))
    return out


def _sr(x: np.ndarray) -> float:
    return backtest.sharpe(x) if len(x) > 2 else float("nan")


def book_stats(daily: dict, first_date) -> list[dict]:
    """Per period: Sharpe gross and net, turnover, cost and borrow a year, names held."""
    out = []
    for name, m in periods(daily["date"], first_date):
        if not m.any():
            continue
        out.append({
            "period": name, "sr_gross": _sr(daily["gross"][m]), "sr_net": _sr(daily["net"][m]),
            "turnover": float(daily["turnover"][m].mean()),
            "cost_ann": float(daily["cost"][m].mean() * backtest.TRADING_DAYS),
            "borrow_ann": float(daily["borrow"][m].mean() * backtest.TRADING_DAYS),
            "names": float(daily["names"][m].mean()),
        })  # fmt: skip
    return out


def ic_stats(d: Data, f: np.ndarray, yz: np.ndarray, first: int, horizon: int) -> list[dict]:
    """Per period: mean daily rank IC of the forecast against the target and its Newey-West
    t-statistic (10 + horizon lags: the targets of nearby rows overlap)."""
    ic = np.full(len(d.dates), np.nan)
    ic[first:] = evaluate.rank_ic(f[first:], yz[first:], d.lay.valid[first:])
    out = []
    for name, m in periods(d.dates, d.dates[first]):
        v = ic[m]
        if np.isfinite(v).sum() > 2:
            out.append({"period": name, "ic_mean": float(np.nanmean(v)),
                        "ic_t": stats.newey_west_t(v, 10 + horizon)})  # fmt: skip
    return out


# --------------------------------------------------------------------------- runs


def _rows_frame(spec: Spec, book: str, rows: list[dict], **extra) -> pl.DataFrame:
    base = {"label": spec.label(), "model": spec.model, "horizon": spec.horizon,
            "target": spec.target_neutral, "seed": spec.seed, "spec": spec.to_json(),
            "book": book, "panel": evaluate.current_panel(), **extra}  # fmt: skip
    return pl.DataFrame([{**base, **r} for r in rows], infer_schema_length=None)


def append_results(df: pl.DataFrame, path: Path | None = None) -> None:
    path = path or RESULTS
    path.parent.mkdir(parents=True, exist_ok=True)
    # read, extended and written back: two runs at once would lose each other's rows
    with slots.registry_lock(poll=0.05, name=RESULTS_LOCK):
        evaluate.append_rows(path, df)


def load_results(path: Path | None = None) -> pl.DataFrame:
    """The results computed on the current panel (``evaluate.current_panel``) from the score
    files as they are now (``scores_stamp``): a rebuilt panel or a re-scored alpha starts a new
    search. Rows without a stamp (before 2026-12-23) count as old."""
    path = path or RESULTS
    if not path.exists():
        return pl.DataFrame()
    with slots.registry_lock(poll=0.05, name=RESULTS_LOCK):  # not while a run replaces the file
        df = pl.read_parquet(path)
    df = df.filter(pl.col("panel") == evaluate.current_panel())
    if "scores" not in df.columns:
        return df.clear()
    now = {s: scores_stamp(Spec.from_json(s).features) for s in df["spec"].unique()}
    return df.filter(pl.col("scores") == pl.Series([now[s] for s in df["spec"]], dtype=pl.String))


def done(path: Path | None = None) -> set[tuple[str, str]]:
    """(label, book) pairs already in the results of the current panel and scores."""
    df = load_results(path)
    if df.is_empty():
        return set()
    return set(zip(df["label"], df["book"], strict=True))


def _save_pnl(label: str, books: dict[str, dict]) -> None:
    out = OUT_DIR / "pnl" / f"{label}.parquet"
    out.parent.mkdir(parents=True, exist_ok=True)
    first = next(iter(books.values()))
    cols = {"date": first["date"]}
    for b, dl in books.items():
        cols |= {f"{b}_gross": dl["gross"], f"{b}_net": dl["net"]}
    write_parquet_atomic(pl.DataFrame(cols).with_columns(pl.col("date").cast(pl.Date)), out)


def _record(spec: Spec, book: str, s: dict, dates: np.ndarray, halflife: float, extra=None):
    """One registry trial: ``s`` the book's statistics over the in-sample test years."""
    cfg = json.loads(spec.to_json()) | {"book": book, "aum": AUM, **(extra or {})}
    combine._record(f"{spec.label()}_{book}", cfg, "is",
                    {"sharpe_net_model": s["sr_net"], "sharpe_gross": s["sr_gross"],
                     "turnover": s["turnover"], "_pnl": {"date": dates}},
                    family="strategy", neutral=BOOK_NEUTRAL, halflife=halflife)  # fmt: skip


def evaluate_setting(d: Data, spec: Spec, f: np.ndarray | None = None, record: bool = True,
                     keep: bool = False) -> pl.DataFrame:  # fmt: skip
    """Fit (unless ``f`` is given), then the IC and the library books of one setting: one
    results row per (book, period). The best-net half-life over the in-sample test years is
    the trial recorded."""
    t0 = time.time()
    first = d.row(spec.first_test_year)
    if f is None:
        f = fit_predict(d, spec)
    if keep:
        save_forecast(d, spec, f)
    yz = target(d, spec.horizon, spec.target_neutral)[0]
    first_date = d.dates[first]
    frames = [_rows_frame(spec, "ic", ic_stats(d, f, yz, first, spec.horizon))]
    books = library_books(d, f, first)
    best, best_sr = None, -np.inf
    for h, dl in books.items():
        st = book_stats(dl, first_date)
        frames.append(_rows_frame(spec, f"lib_h{h:g}", st, halflife=float(h)))
        s_is = next(s for s in st if s["period"] == "is")
        if np.nan_to_num(s_is["sr_net"], nan=-np.inf) > best_sr:
            best, best_sr = (h, s_is), s_is["sr_net"]
    _save_pnl(spec.label(), {f"lib_h{h:g}": dl for h, dl in books.items()})
    if record and best is not None:
        _record(spec, f"lib_h{best[0]:g}", best[1], books[best[0]]["date"], best[0])
    out = pl.concat(frames, how="diagonal_relaxed").with_columns(
        scores=pl.lit(d.scores),
        seconds=pl.lit(round(time.time() - t0, 1)),
        created=pl.lit(datetime.now(UTC).isoformat(timespec="seconds")))  # fmt: skip
    return out


def forecast_path(d: Data, spec: Spec) -> Path:
    """The saved forecast of ``spec``, in a folder of its own per panel and score files."""
    folder = f"{evaluate.current_panel()}_{d.scores}"
    return OUT_DIR / "forecasts" / folder / f"{spec.label()}.npy"


def save_forecast(d: Data, spec: Spec, f: np.ndarray) -> None:
    path = forecast_path(d, spec)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.stem}.{os.getpid()}.tmp.npy")  # renamed when whole
    np.save(tmp, f)
    os.replace(tmp, path)


def forecast_of(d: Data, spec: Spec) -> np.ndarray:
    """The saved forecast of ``spec`` on this cube, or a new fit (then saved)."""
    path = forecast_path(d, spec)
    if path.exists():
        f = np.load(path)
        if f.shape == d.lay.valid.shape:
            return f
    f = fit_predict(d, spec)
    save_forecast(d, spec, f)
    return f


def evaluate_optimiser(d: Data, spec: Spec, kappas: tuple[float, ...], record: bool = True
                       ) -> pl.DataFrame:  # fmt: skip
    """The optimiser book of ``spec``'s forecast at each ``kappa``: one results row per
    (kappa, period), each kappa a recorded trial."""
    first = d.row(spec.first_test_year)
    fu = return_units(d, forecast_of(d, spec), spec.horizon, spec.target_neutral)
    frames, books = [], {}
    for k in kappas:
        t0 = time.time()
        dl = optimiser_book(d, fu, first, spec.horizon, k)
        books[f"opt_k{k:g}"] = dl
        st = book_stats(dl, d.dates[first])
        frames.append(_rows_frame(spec, f"opt_k{k:g}", st, kappa=float(k), lam=dl["lam"]))
        if record:
            s_is = next(s for s in st if s["period"] == "is")
            _record(spec, f"opt_k{k:g}", s_is, dl["date"], 0.0, {"kappa": k})
        log.info("%s opt k=%g: %.0fs", spec.label(), k, time.time() - t0)
    _save_pnl(spec.label() + "_opt", books)
    return pl.concat(frames, how="diagonal_relaxed").with_columns(
        scores=pl.lit(d.scores),
        created=pl.lit(datetime.now(UTC).isoformat(timespec="seconds")))  # fmt: skip


# --------------------------------------------------------------------------- search


def xgb_plan(
    horizons: tuple[int, ...] = (1, 5), centre: dict = XGB_CENTRE, coarse: dict = XGB_COARSE,
    oat: tuple[dict, ...] = XGB_OAT, **kw,
) -> list[Spec]:  # fmt: skip
    """The coarse grid around ``centre`` and the one-at-a-time moves, for each horizon (no
    duplicates, coarse grid first)."""
    out: list[Spec] = []
    for H in horizons:
        moves = [dict(zip(coarse, v, strict=True)) for v in product(*coarse.values())]
        for m in [*moves, *oat]:
            s = Spec.make("xgb", centre | m, horizon=H, **kw)
            if s not in out:
                out.append(s)
    return out


def baseline_plan(horizons: tuple[int, ...] = (1, 5), **kw) -> list[Spec]:
    return [Spec.make(m, horizon=H, **kw) for H in horizons for m in ("ew", "linear", "lgbm")]


def run_specs(d: Data, specs: list[Spec], keep: bool = False) -> None:
    """Evaluate each spec not yet in the results, appending as each finishes, with the
    projected time left."""
    have = {lab for lab, b in done() if b == "ic"}
    todo = [s for s in specs if s.label() not in have]
    log.info("%d settings to run (%d already done)", len(todo), len(specs) - len(todo))
    t0 = time.time()
    for j, s in enumerate(todo, 1):
        append_results(evaluate_setting(d, s, keep=keep))
        per = (time.time() - t0) / j
        log.info("[%d/%d] %s done; %.1f min per setting, about %.1f h left", j, len(todo),
                 s.label(), per / 60, per * (len(todo) - j) / 3600)  # fmt: skip


def result_specs() -> dict[str, Spec]:
    """Every setting in the results of the current panel and scores, by label."""
    df = load_results().unique("label")
    return {r["label"]: Spec.from_json(r["spec"]) for r in df.iter_rows(named=True)}


def seed_specs(labels: list[str], seeds: tuple[int, ...] = (1, 2)) -> list[Spec]:
    """The settings of ``labels`` (from the results) with other seeds."""
    specs = result_specs()
    missing = [lab for lab in labels if lab not in specs]
    if missing:
        raise KeyError(f"not in the results: {missing}")
    return [replace(specs[lab], seed=s) for lab in labels for s in seeds]


# --------------------------------------------------------------------------- holdout


def run_holdout(frozen: Path, allow_ho: bool = False) -> Path:
    """The frozen strategies of ``frozen`` (JSON: ``{"strategies": [{"name", "spec", "book":
    {"kind": "lib", "halflife": h} | {"kind": "opt", "kappa": k}, "is_sr_net"}], "refit":
    "once" | "yearly"}``) from the in-sample walk-forward on through the holdout. The models
    refit each January of the in-sample test years and at the first holdout session; with
    ``"once"`` (the default) they stay fixed after it. Needs the opened holdout and
    ``allow_ho``; every run is logged in ``strategies.HOLDOUT_LOG``. Its scores must have
    been built on the opened panel first (``veyra alpha run`` there)."""
    strategies.require_holdout(allow_ho)
    cfg = json.loads(Path(frozen).read_text(encoding="utf-8"))
    entries = cfg["strategies"]
    specs = [Spec.from_json(e["spec"]) for e in entries]
    if len({s.features for s in specs}) != 1:
        raise ValueError("every frozen strategy must use the same features")
    d = setup(list(specs[0].features), holdout=True, allow_ho=True)
    ho0 = int(np.searchsorted(d.dates, np.datetime64(P.HOLDOUT_START, "D")))
    once = ho0 if cfg.get("refit", "once") == "once" else None
    frames, daily, fits = [], [], {}
    for e, spec in zip(entries, specs, strict=True):
        if spec not in fits:  # one fit per spec, shared by its books
            fits[spec] = fit_predict(d, spec, once_from=once)
        f = fits[spec]
        first = d.row(spec.first_test_year)
        bk = e["book"]
        if bk["kind"] == "lib":
            dl = library_books(d, f, first, (bk["halflife"],))[bk["halflife"]]
        else:
            fu = return_units(d, f, spec.horizon, spec.target_neutral)
            dl = optimiser_book(d, fu, first, spec.horizon, bk["kappa"], calib_last=ho0 - 1)
        st = book_stats(dl, d.dates[first])
        frames.append(_rows_frame(spec, json.dumps(bk), st, name=e["name"]))
        daily.append(pl.DataFrame({k: dl[k] for k in ("date", "gross", "net", "cost", "borrow",
                                                      "turnover", "names")})
                     .with_columns(pl.col("date").cast(pl.Date), name=pl.lit(e["name"])))  # fmt: skip
        _log_holdout(e["name"], st, e.get("is_sr_net"))
    res = pl.concat(frames, how="diagonal_relaxed")
    out = config.REPORTS_DIR / "strategy1_holdout.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(res, out.with_suffix(".parquet"))
    write_parquet_atomic(pl.concat(daily), out.with_name("strategy1_holdout_daily.parquet"))
    L = ["# Strategy 1 on the holdout", "", f"Frozen strategies: `{frozen}`; refit "
         f"{cfg.get('refit', 'once')}. Net under the cost model at ${AUM / 1e6:.0f}M with "
         "per-name borrow.", "", "| strategy | period | SR gross | SR net | turnover | cost/yr |",
         "|---|---|---|---|---|---|"]  # fmt: skip
    for r in res.iter_rows(named=True):
        L.append(f"| {r['name']} | {r['period']} | {r['sr_gross']:.2f} | {r['sr_net']:.2f} | "
                 f"{100 * r['turnover']:.1f}% | {100 * r['cost_ann']:.1f}% |")  # fmt: skip
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


PROFILE_FILE = "strategy1_profile_daily.parquet"
CHECKED = ("gross", "net", "cost", "borrow", "turnover", "names")


def run_profile(frozen: Path, names: list[str], allow_ho: bool = False) -> Path:
    """Daily ``trade_profile`` of the frozen library-book strategies ``names`` of ``frozen``,
    rebuilt exactly as ``run_holdout`` built them (same fits, refit, books), for the research
    dashboard. Not a new trial: it reproduces a logged holdout run, and its P&L must equal
    that run's saved daily P&L (``strategy1_holdout_daily.parquet``), or nothing is written.
    Needs the opened holdout and ``allow_ho``."""
    strategies.require_holdout(allow_ho)
    saved = pl.read_parquet(config.REPORTS_DIR / "strategy1_holdout_daily.parquet")
    cfg = json.loads(Path(frozen).read_text(encoding="utf-8"))
    entries = [e for e in cfg["strategies"] if e["name"] in set(names)]
    if {e["name"] for e in entries} != set(names):
        raise SystemExit(f"not in {frozen}: {sorted(set(names) - {e['name'] for e in entries})}")
    if any(e["book"]["kind"] != "lib" for e in entries):
        raise SystemExit("the profile covers library books only")
    specs = [Spec.from_json(e["spec"]) for e in entries]
    d = setup(list(specs[0].features), holdout=True, allow_ho=True)
    ho0 = int(np.searchsorted(d.dates, np.datetime64(P.HOLDOUT_START, "D")))
    once = ho0 if cfg.get("refit", "once") == "once" else None
    frames, fits = [], {}
    for e, spec in zip(entries, specs, strict=True):
        if spec not in fits:
            fits[spec] = fit_predict(d, spec, once_from=once)
        hl = e["book"]["halflife"]
        dl = library_books(d, fits[spec], d.row(spec.first_test_year), (hl,), profile=True)[hl]
        frames.append(pl.DataFrame(dl).with_columns(pl.col("date").cast(pl.Date),
                                                    name=pl.lit(e["name"])))  # fmt: skip
        log.info("profiled %s", e["name"])
    out = pl.concat(frames)
    j = out.join(saved, on=["name", "date"], how="left", suffix="_saved")
    if j.height != out.height or j["gross_saved"].null_count():
        raise RuntimeError("the saved holdout run has no row for some profiled sessions")
    diff = {c: float((j[c] - j[f"{c}_saved"]).abs().max()) for c in CHECKED}
    legs = float((out["pnl_long"] + out["pnl_short"] - out["gross"]).abs().max())
    held = float((out["n_long"] + out["n_short"] - out["names"]).abs().max())
    log.info("max abs difference from the saved run: %s; legs vs gross %.3g; longs + shorts "
             "vs names %.0f", diff, legs, held)  # fmt: skip
    if max(diff.values()) > 1e-9:
        raise RuntimeError(f"the rebuilt books differ from the saved holdout run: {diff}")
    if legs > 1e-9 or held > 0:
        raise RuntimeError(f"the profile disagrees with the book: legs {legs}, names {held}")
    path = config.REPORTS_DIR / PROFILE_FILE
    write_parquet_atomic(out, path)
    return path


def _log_holdout(name: str, st: list[dict], frozen_is: float | None) -> None:
    by = {s["period"]: s for s in st}
    ho = by["ho"]
    strategies.log_holdout(
        name, is_net=by["is"]["sr_net"],
        frozen_is=float("nan") if frozen_is is None else frozen_is,
        gross=ho["sr_gross"], net=ho["sr_net"], lag1=None, turnover=ho["turnover"],
        by_year={int(k): v["sr_net"] for k, v in by.items()
                 if k.isdigit() and int(k) >= P.HOLDOUT_START.year},
    )  # fmt: skip


# --------------------------------------------------------------------------- CLI


def _names(args) -> list[str]:
    names = [n for n in FEATURE_SETS[args.features] if n not in set(args.drop)]
    unknown = set(args.drop) - set(FEATURE_SETS[args.features])
    if unknown:
        raise SystemExit(f"--drop names alphas not in {args.features}: {sorted(unknown)}")
    return names


def main(argv: list[str] | None = None) -> None:
    import argparse

    ap = argparse.ArgumentParser(prog="python -m veyra.research.strategy_ml", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    ap.add_argument("command", choices=("coverage", "plan", "search", "baselines", "seeds",
                                        "optimise", "report", "holdout", "profile"))  # fmt: skip
    ap.add_argument("--features", default="strategy1", choices=sorted(FEATURE_SETS))
    ap.add_argument("--drop", nargs="*", default=[], help="alphas left out of the feature set")
    ap.add_argument("--horizons", type=int, nargs="+", default=[1, 5])
    ap.add_argument("--target", default="industry", help="target neutralisation")
    ap.add_argument("--sample", type=float, default=0.25)
    ap.add_argument("--first-test-year", type=int, default=2016)
    ap.add_argument("--labels", nargs="*", default=[], help="settings (results labels)")
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2])
    ap.add_argument("--kappas", type=float, nargs="+", default=[0.1, 0.3, 1.0, 3.0])
    ap.add_argument("--keep", action="store_true", help="save every forecast")
    ap.add_argument("--frozen", type=Path, help="holdout: the frozen strategies (JSON)")
    ap.add_argument("--allow-ho", action="store_true", help="holdout runs (VEYRA_HOLDOUT=open)")
    ap.add_argument("--ho", action="store_true", help="coverage: through the opened holdout")
    ap.add_argument("--names", nargs="*", default=["s1_ew_h10", "s1_linear_h10", "s1_xgb_h10",
                                                    "s1_lgbm_h10"],
                    help="profile: the frozen entries")  # fmt: skip
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.first_test_year > P.IS_END.year:
        raise PermissionError(f"test years end in {P.IS_END.year}: the holdout is not searched")
    names = _names(args)
    kw = {"target_neutral": args.target, "sample": args.sample,
          "first_test_year": args.first_test_year, "features": tuple(names)}  # fmt: skip
    hz = tuple(args.horizons)
    if args.command == "plan":
        specs = xgb_plan(hz, **kw)
        print(f"{len(specs)} XGBoost settings, {len(baseline_plan(hz, **kw))} baselines:")
        for s in specs:
            print(" ", s.label())
        return
    if args.command == "report":
        from veyra.research import strategy_ml_report

        print(f"wrote {strategy_ml_report.write()}")
        return
    if args.command == "holdout":
        print(f"wrote {run_holdout(args.frozen, args.allow_ho)}")
        return
    if args.command == "profile":
        print(f"wrote {run_profile(args.frozen, args.names, args.allow_ho)}")
        return
    d = setup(names, holdout=args.ho, allow_ho=args.allow_ho)
    if args.command == "coverage":
        _write_coverage(d, args.ho)
    elif args.command == "search":
        run_specs(d, xgb_plan(hz, **kw), args.keep)
    elif args.command == "baselines":
        run_specs(d, baseline_plan(hz, **kw), keep=True)
    elif args.command == "seeds":
        run_specs(d, seed_specs(args.labels, tuple(args.seeds)), keep=True)
    elif args.command == "optimise":
        specs = result_specs()
        for lab in args.labels:
            append_results(evaluate_optimiser(d, specs[lab], tuple(args.kappas)))


def _write_coverage(d: Data, ho: bool) -> None:
    """Coverage table (mean names per session) by year, or by month over the opened
    holdout: parquet and markdown."""
    cov = coverage(d, "1mo" if ho else "1y")
    if ho:
        cov = cov.filter(pl.col("date") >= P.HOLDOUT_START)
    fmt = "%Y-%m" if ho else "%Y"
    cols = [str(x) for x in cov["date"].dt.strftime(fmt)]
    L = [f"# Strategy 1 feature coverage{' (holdout, names only)' if ho else ''}", "",
         "Mean names with a score per session; the universe's size first.", "",
         "| alpha | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]  # fmt: skip
    for c in ["universe", *d.names]:
        L.append(f"| {c} | " + " | ".join(f"{v:.0f}" for v in cov[c]) + " |")
    base = config.REPORTS_DIR if ho else config.REPORTS_DIR / "strategies"
    out = base / f"strategy1_coverage{'_ho' if ho else ''}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    write_parquet_atomic(cov, out.with_suffix(".parquet"))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
