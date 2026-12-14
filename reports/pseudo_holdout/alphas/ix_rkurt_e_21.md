# ix_rkurt_e_21

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_rkurt_e_21.md](../../alphas/ix_rkurt_e_21.md).

21-session mean realised kurtosis of 5-minute returns (to 15:30).

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -1.12 |
| years with positive IC | 0% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, frozen half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year | -0.04% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.17 | -0.09 | 0.00 | -0.02 | -0.02 | -0.35 | -0.08 | -0.00 | -0.02 | 0.06 | 0.16 | 0.16 | 0.06 | -0.15 | 0.22 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | -0.24 | -3.47% | 2.71% | 21.5% |
| 20 | -0.21 | 0.20 | -0.46% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.20 | -0.16 | -0.13 | -0.14 | -0.10 | -0.16 | -0.21 | -0.22 | -0.24 | -0.23 | -0.20 | -0.24 | -0.17 | -0.18 | -0.15 | -0.13 | -0.14 | -0.10 | -0.10 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | -0.12 | 0.18 | -0.21 |
| 2021 | -0.25 | 0.22 | -0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.29 | 0.02 |
