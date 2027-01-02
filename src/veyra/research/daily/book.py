"""One score out of many, and three ways to hold it.

**The score.** Each member of the book (``scores.VERSIONS``) is prepared as in the alpha lab: over the universe of the day its rank
(with ``transform="z"`` its z-score cut at 3), divided by its spread of the day, unknown = 0, and made
neutral by least squares to the two-digit industries and the styles ``STYLES`` of the day before.
``Mix`` is their plain mean: no weights, so nothing to fit.

**The books.** A book says each day what it wants to hold in shares of the capital, given what it
holds; who trades it is ``simulate``.

- ``Full`` (P0): the score itself, scaled to 100% of the capital, every day. The yardstick: it shows
  whether the scores still forecast. Nobody trades it: 1,900 orders a day.
- ``Few`` (P5, $100,000): 50 stocks a side, equal weights made neutral.
- ``Band`` (P6, $1 million): all stocks, each moved only when its trade is worth its cost.

A short that is hard to borrow (``Market.hard``) is never opened or added to. ``Few`` takes the next stock
instead. ``Band`` loses many of its shorts and would be long small, disliked stocks: ``repaired``
spreads what is missing over the other stocks, so that the target is neutral again.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

import numpy as np

from veyra.research import fast_kernels, risk
from veyra.research.daily.scores import Member

STYLES = ("beta", "vol", "size")


# --------------------------------------------------------------------------- the score


def _ranks(x: np.ndarray) -> np.ndarray:
    """Mean ranks from -0.5 to 0.5, NaN where ``x`` is."""
    out = np.full(x.shape, np.nan)
    ok = np.isfinite(x)
    if (n := int(ok.sum())) < 2:
        return out
    _, at, count = np.unique(x[ok], return_inverse=True, return_counts=True)
    last = np.cumsum(count)
    out[ok] = ((last - count) + (last - 1))[at] / 2 / (n - 1) - 0.5
    return out


def _zscores(x: np.ndarray) -> np.ndarray:
    out = np.empty((1, x.size), np.float32)
    fast_kernels.z_rows(x[None], np.isfinite(x)[None], 0.01, 3.0, out)
    return out[0].astype(np.float64)


def _demean(x: np.ndarray, group: np.ndarray, count: np.ndarray) -> np.ndarray:
    return x - (np.bincount(group, x, len(count)) / count)[group]


def _codes(industry: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    group = np.unique(industry, return_inverse=True)[1]
    return group, np.bincount(group)


def neutral(x: np.ndarray, industry: np.ndarray, styles: np.ndarray) -> np.ndarray:
    """What industries and ``styles`` (k, n) leave of ``x`` (n,), by least squares."""
    group, count = _codes(industry)
    y = _demean(x, group, count)
    f = np.column_stack([_demean(s, group, count) for s in styles])
    return y - f @ np.linalg.lstsq(f, y, rcond=None)[0]


def prepared(x: np.ndarray, transform: str, industry: np.ndarray, styles: np.ndarray) -> np.ndarray:
    """One score over the universe of a day, ready to be added to others."""
    y = np.nan_to_num(_ranks(x) if transform == "rank" else _zscores(x))
    spread = y.std()
    if not spread > 0:
        return np.zeros(x.size)
    return neutral(y / spread, industry, styles)


@dataclass
class Groups:
    """What the scores are made neutral to, on the rows from ``first`` on; row t is known at the decision
    of t."""

    first: int
    universe: np.ndarray  # (T, N) bool
    industry: np.ndarray  # (T, N) codes
    styles: np.ndarray  # (k, T, N)

    @classmethod
    def of(cls, ctx, first: int) -> Groups:
        rows = slice(first, None)
        sic = np.ascontiguousarray(np.asarray(ctx.sic)[rows]).astype(np.int16)
        styles = np.zeros((len(STYLES), *sic.shape), np.float32)
        for k, name in enumerate(STYLES):
            styles[k] = np.nan_to_num(np.asarray(risk.exposure(ctx, name, ctx.style_lag)[rows]))
        return cls(first, np.ascontiguousarray(ctx.p.primary[rows]), sic, styles)


class Mix:
    """The plain mean of the prepared scores of ``members``, added one by one."""

    def __init__(self, groups: Groups, members: Sequence[Member]):
        self.groups, self.missing = groups, {m.name: m for m in members}
        self.sum = np.zeros(groups.universe.shape, np.float32)
        self.n = len(self.missing)

    def add(self, name: str, score: np.ndarray) -> np.ndarray:
        """``score`` (T, N) of a member, on all rows of the panel; gives it back as prepared."""
        transform = self.missing.pop(name).transform
        g, out = self.groups, np.zeros(self.sum.shape, np.float32)
        for t in range(len(out)):
            u = np.flatnonzero(g.universe[t])
            if u.size:
                x = np.asarray(score[g.first + t, u], np.float32)
                out[t, u] = prepared(x, transform, g.industry[t, u], g.styles[:, t, u])
        self.sum += out
        return out

    def mean(self) -> np.ndarray:
        if self.missing:
            raise ValueError(f"scores are missing: {', '.join(self.missing)}")
        return self.sum / np.float32(self.n)


# --------------------------------------------------------------------------- the books


def scaled(x: np.ndarray, gross: float = 1.0) -> np.ndarray:
    """Rows as shares of the capital that add up to ``gross``."""
    s = np.abs(x).sum(axis=1, keepdims=True)
    return (x / np.where(s > 0, s, 1) * gross).astype(np.float32)


@dataclass
class Full:
    """P0: the whole score, every day."""

    x: np.ndarray

    def __post_init__(self):
        self.target = scaled(self.x)

    def __call__(self, t: int, held: np.ndarray, can: np.ndarray) -> np.ndarray:
        return self.target[t]


@dataclass
class Few:
    """P5: the ``most`` best and the ``most`` worst stocks.

    A stock comes in among the best ``most`` and goes when it is no longer among ``stay`` times as many; not
    more than ``cap`` of a side are of one industry. Each starts at the same weight (half of ``gross`` over
    ``most``); least squares then takes out what the whole has of the market, beta, volatility and size;
    nobody changes side, and every weight ends at half and at twice the equal one. A position is resized
    only when it is a quarter off."""

    x: np.ndarray
    groups: Groups
    hard: np.ndarray | None = None  # (T, N) no new or larger short
    most: int = 50
    stay: int = 3
    cap: float = 0.2
    gross: float = 1.0
    near: float = 0.25
    side: np.ndarray = field(default=None)  # (N,) 1, -1 or 0: what it means to hold

    def __post_init__(self):
        if self.side is None:
            self.side = np.zeros(self.x.shape[1], np.int8)

    def _choose(self, t: int, can: np.ndarray, hard: np.ndarray) -> None:
        g, far = self.groups, np.iinfo(np.int64).max
        u = np.flatnonzero(g.universe[t])
        best = u[np.argsort(-self.x[t, u], kind="stable")]
        industry, limit = g.industry[t], max(int(self.cap * self.most), 1)
        for side, order in ((1, best), (-1, best[::-1])):
            place = np.full(self.side.size, far)
            place[order] = np.arange(order.size)
            keep = (self.side == side) & (place < self.stay * self.most)
            count: dict[int, int] = {}
            for c in industry[keep]:
                count[int(c)] = count.get(int(c), 0) + 1
            room = self.most - int(keep.sum())
            for j in order[: self.stay * self.most]:
                if room <= 0:
                    break
                c = int(industry[j])
                if keep[j] or not can[j] or count.get(c, 0) >= limit or (side < 0 and hard[j]):
                    continue
                keep[j] = True
                count[c] = count.get(c, 0) + 1
                room -= 1
            self.side[(self.side == side) & ~keep] = 0
            self.side[keep] = side

    def __call__(self, t: int, held: np.ndarray, can: np.ndarray) -> np.ndarray:
        hard = np.zeros(held.size, bool) if self.hard is None else self.hard[t]
        self._choose(t, can, hard)
        k = np.flatnonzero(self.side)
        side, base, out = self.side[k], 0.5 * self.gross / self.most, np.zeros(held.size)
        if k.size:
            f = np.column_stack([np.ones(k.size), *self.groups.styles[:, t, k]]).astype(np.float64)
            y = side * base
            y = y - f @ np.linalg.lstsq(f, y, rcond=None)[0]
            out[k] = np.where(y * side > 0, side * np.clip(np.abs(y), 0.5 * base, 2 * base), 0)
        same = (out != 0) & (np.sign(held) == np.sign(out))
        out = np.where(same & (np.abs(held - out) < self.near * np.abs(out)), held, out)
        return np.where(hard & (out < 0), np.maximum(out, np.minimum(held, 0)), out)


def repaired(x: np.ndarray, held: np.ndarray, hard: np.ndarray, universe: np.ndarray,
             industry: np.ndarray, styles: np.ndarray) -> np.ndarray:  # fmt: skip
    """The target ``x`` (N,) without new or larger shorts in the ``hard`` stocks, neutral again: what they
    leave in each industry and style is taken from the other stocks of the universe, in the smallest
    changes (least squares)."""
    out = x.astype(np.float64)
    u = np.flatnonzero(universe)
    no = u[hard[u] & (x[u] < 0)]
    out[no] = np.maximum(x[no], np.minimum(held[no], 0))
    free, gap = u[~hard[u]], out[no] - x[no]
    if not no.size or not gap.any() or not free.size:
        return out
    group, count = _codes(industry[u])
    a = np.zeros((u.size, count.size + len(styles)))
    a[np.arange(u.size), group] = 1
    a[:, count.size :] = styles[:, u].T
    f = a[~hard[u]]
    missing = a[hard[u] & (x[u] < 0)].T @ gap
    out[free] -= f @ np.linalg.lstsq(f.T @ f, missing, rcond=1e-9)[0]
    return out


@dataclass
class Band:
    """P6: the whole score, each stock moved only when its trade pays.

    A trade of a stock costs c per dollar (half spread and impact of this very trade). What is gained by
    being closer to the target by d for the time the target lasts is H L s2 d, with s2 the stock's variance,
    H = 1 / (turnover of the target a day) and L = (gross profit of the target a day) / (sum of s2
    target2), both from the years before. So a stock is moved only when it is more than c / (H L s2)
    from its target, and then to that edge."""

    x: np.ndarray
    groups: Groups
    r: np.ndarray  # (T, N) close-to-close returns
    dates: np.ndarray
    s2: np.ndarray  # (T, N) daily variance known at the decision
    spread: np.ndarray
    impact: np.ndarray
    capital: float
    hard: np.ndarray | None = None

    def __post_init__(self):
        self.target = scaled(self.x)
        self.year = self.dates.astype("datetime64[Y]").astype(int) + 1970
        self.worth = self._worth()

    def _worth(self) -> dict[int, tuple[float, float]]:
        x, T = self.target, len(self.target)
        gain, traded, risk2 = np.zeros(T), np.zeros(T), np.zeros(T)
        for t in range(1, T):
            gain[t] = (x[t - 1] * self.r[t]).sum()
            traded[t] = np.abs(x[t] - x[t - 1]).sum()
            risk2[t] = (self.s2[t] * x[t] ** 2).sum()
        out = {}
        for y in np.unique(self.year):
            before = (self.year < y) & (np.arange(T) > 5)
            if before.sum() < 100:  # nothing known yet: 6 days and 2 bp a day
                out[int(y)] = (6.0, 2e-4 / risk2[6:30].mean())
            else:
                lam = max(gain[before].mean(), 5e-5) / risk2[before].mean()
                out[int(y)] = (1 / traded[before].mean(), lam)
        return out

    def __call__(self, t: int, held: np.ndarray, can: np.ndarray) -> np.ndarray:
        x, g = self.target[t], self.groups
        if self.hard is not None:
            x = repaired(x, held, self.hard[t], g.universe[t], g.industry[t], g.styles[:, t])
        days, lam = self.worth[int(self.year[t])]
        d = x - held
        c = self.spread[t] + self.impact[t] * np.sqrt(np.abs(d) * self.capital)
        edge = np.nan_to_num(c, nan=0.01) / (days * lam * self.s2[t])
        return np.where(np.abs(d) > edge, x - np.sign(d) * edge, held)
