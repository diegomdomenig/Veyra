# ix_retail_oib_1530_5

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_retail_oib_1530_5.md](../../alphas/ix_retail_oib_1530_5.md).

Retail (BJZZ) share imbalance from trades before 15:30, 5-session mean.

Family J, catalogue idea J13; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, frozen half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.85** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.55% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year | 0.20% / -0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.09 | -0.07 | 0.02 | 0.02 | 0.06 | -0.23 | -0.01 | -0.27 | -0.01 | 0.23 | 0.19 | 0.04 | 0.21 | -0.20 | 0.22 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.99 | 0.01 | -6.76% | 6.53% | 51.8% |
| 20 | -0.85 | -0.06 | -1.55% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.13 | -0.09 | -0.12 | -0.11 | -0.05 | -0.13 | -0.11 | -0.05 | -0.16 | -0.11 | -0.17 | -0.28 | -0.34 | -0.23 | -0.30 | -0.26 | -0.14 | 0.14 | 0.09 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | -0.14 | -0.59 | -1.38 |
| 2021 | 0.10 | 0.49 | -0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | -0.31 | -0.16 |
