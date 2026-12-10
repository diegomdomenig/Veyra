"""Statistics for judging alphas: Newey-West t-stats, probabilistic and deflated Sharpe.

Deflated Sharpe (Bailey and Lopez de Prado 2014) is the probability that the true Sharpe of
the best of ``n_trials`` strategies exceeds the Sharpe the best one would show by luck alone,
given the dispersion of Sharpe ratios across the trials, the sample length and the skew and
kurtosis of the returns. All Sharpe ratios here are per period (daily), not annualised.
"""

from __future__ import annotations

import math

import numpy as np

EULER = 0.5772156649015329


def _norm_cdf(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def _norm_ppf(p: float) -> float:
    """Inverse normal CDF (Acklam's rational approximation, |error| < 1.2e-9)."""
    if not 0 < p < 1:
        return math.copysign(math.inf, p - 0.5)
    a = [
        -3.969683028665376e01,
        2.209460984245205e02,
        -2.759285104469687e02,
        1.383577518672690e02,
        -3.066479806614716e01,
        2.506628277459239e00,
    ]
    b = [
        -5.447609879822406e01,
        1.615858368580409e02,
        -1.556989798598866e02,
        6.680131188771972e01,
        -1.328068155288572e01,
    ]
    c = [
        -7.784894002430293e-03,
        -3.223964580411365e-01,
        -2.400758277161838e00,
        -2.549732539343734e00,
        4.374664141464968e00,
        2.938163982698783e00,
    ]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e00,
         3.754408661907416e00]  # fmt: skip
    lo = 0.02425
    if p < lo:
        q = math.sqrt(-2 * math.log(p))
        return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
            (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1
        )
    if p > 1 - lo:
        return -_norm_ppf(1 - p)
    q = p - 0.5
    r = q * q
    return (
        (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5])
        * q
        / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1)
    )


def newey_west_t(x: np.ndarray, lags: int) -> float:
    """t-statistic of the mean of x with a Newey-West (Bartlett) long-run variance."""
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 3:
        return float("nan")
    e = x - x.mean()
    lrv = e @ e / n
    for k in range(1, min(lags, n - 1) + 1):
        lrv += 2 * (1 - k / (lags + 1)) * (e[k:] @ e[:-k]) / n
    return float(x.mean() / math.sqrt(lrv / n)) if lrv > 0 else float("nan")


def _moments(r: np.ndarray) -> tuple[float, float, float, int]:
    r = np.asarray(r, dtype=np.float64)
    r = r[np.isfinite(r)]
    n = len(r)
    sd = r.std(ddof=1)
    sr = r.mean() / sd if sd > 0 else float("nan")
    z = (r - r.mean()) / r.std()
    return sr, float((z**3).mean()), float((z**4).mean()), n


def probabilistic_sharpe(r: np.ndarray, benchmark_sr: float = 0.0) -> float:
    """P(true per-period Sharpe > benchmark_sr) given the sample r."""
    sr, skew, kurt, n = _moments(r)
    denom = math.sqrt(max(1 - skew * sr + (kurt - 1) / 4 * sr * sr, 1e-12))
    return _norm_cdf((sr - benchmark_sr) * math.sqrt(n - 1) / denom)


def expected_max_sharpe(n_trials: int, sr_var: float) -> float:
    """Expected maximum per-period Sharpe of n_trials zero-skill strategies whose Sharpe
    ratios have variance sr_var."""
    if n_trials <= 1:
        return 0.0
    return math.sqrt(sr_var) * (
        (1 - EULER) * _norm_ppf(1 - 1 / n_trials) + EULER * _norm_ppf(1 - 1 / (n_trials * math.e))
    )


def deflated_sharpe(r: np.ndarray, n_trials: int, sr_var: float) -> float:
    """Deflated Sharpe ratio of the chosen strategy's returns r."""
    return probabilistic_sharpe(r, expected_max_sharpe(n_trials, sr_var))
