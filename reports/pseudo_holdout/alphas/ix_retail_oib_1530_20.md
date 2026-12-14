# ix_retail_oib_1530_20

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 10), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_retail_oib_1530_20.md](../../alphas/ix_retail_oib_1530_20.md).

Retail (BJZZ) share imbalance from trades before 15:30, 20-session mean.

Family J, catalogue idea J13; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 0% |
| smoothing half-life, frozen from in-sample (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, frozen half-life | -0.39 |
| **Sharpe, net of 5 bps/side** | **-1.02** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year | -0.24% / -0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.09 | -0.06 | -0.01 | 0.03 | 0.08 | -0.19 | -0.04 | -0.25 | -0.01 | 0.19 | 0.18 | 0.06 | 0.23 | -0.17 | 0.19 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.07 | -3.07% | 2.93% | 23.3% |
| 10 | -1.02 | -0.39 | -1.78% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.29 | -0.22 | -0.16 | -0.15 | -0.12 | -0.10 | -0.10 | -0.17 | -0.19 | -0.15 | -0.16 | -0.16 | -0.16 | -0.13 | -0.15 | -0.09 | -0.06 | 0.00 | -0.05 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | -0.16 | -1.05 | -1.66 |
| 2021 | -0.19 | 0.32 | -0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.01 | -0.48 |
