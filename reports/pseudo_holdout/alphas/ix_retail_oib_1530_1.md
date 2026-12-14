# ix_retail_oib_1530_1

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_retail_oib_1530_1.md](../../alphas/ix_retail_oib_1530_1.md).

Retail (BJZZ) share imbalance from trades before 15:30, 1-session mean.

Family J, catalogue idea J13; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 100% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, frozen half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-1.03** |
| Sharpe, net, traded one session later | -1.10 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 19.2% |
| cost-model cost a year | 4.36% |
| long leg / short leg excess return a year | 0.59% / -0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.08 | -0.06 | -0.01 | 0.03 | 0.08 | -0.18 | 0.08 | -0.28 | -0.01 | 0.22 | 0.13 | 0.03 | 0.19 | -0.19 | 0.19 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.73 | 0.80 | -14.89% | 16.01% | 127.1% |
| 20 | -1.03 | 0.35 | -1.99% | 2.42% | 19.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.13 | 0.09 | 0.06 | -0.13 | 0.01 | 0.00 | -0.15 | 0.07 | -0.09 | -0.10 | 0.06 | -0.12 | -0.10 | -0.03 | -0.24 | -0.24 | -0.37 | 0.22 | -0.11 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 0.31 | -0.41 | -1.80 |
| 2021 | 0.25 | 1.11 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.32 | 0.10 |
