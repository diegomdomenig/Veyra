# ix_rskew_e_21

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 5), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_rskew_e_21.md](../../alphas/ix_rskew_e_21.md).

Minus the 21-session mean realised skewness of 5-minute returns (to 15:30).

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 0% |
| smoothing half-life, frozen from in-sample (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, frozen half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year | 0.72% / 0.84% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.35 | 0.08 | -0.27 | 0.01 | 0.12 | -0.21 | -0.43 | -0.01 | -0.05 | 0.17 | 0.16 | 0.20 | 0.10 | -0.03 | 0.38 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.35 | -2.59% | 3.51% | 27.9% |
| 5 | 0.05 | 0.53 | 0.14% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.13 | -0.12 | -0.08 | -0.08 | -0.04 | -0.28 | -0.20 | -0.24 | -0.12 | 0.01 | 0.02 | -0.08 | -0.14 | -0.26 | -0.17 | -0.10 | -0.14 | -0.21 | -0.28 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | -0.33 | 0.61 | 0.20 |
| 2021 | -0.08 | 0.43 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.49 | -0.23 |
