# dx_credit_to_equity

Credit to equity: beta of the SIC2-relative return on the credit return (HYG minus IEF, residual on SPY) x that credit return over the last 3 sessions x leverage rank (liabilities/assets) [w=3, rank].

Family D, catalogue idea L9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-1.01** |
| Sharpe, net, traded one session later | -1.10 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -2.25% |
| daily turnover | 19.0% |
| cost-model cost a year | 4.28% |
| long leg / short leg excess return a year | 0.33% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.07 | 0.01 | -0.02 | 0.02 | 0.22 | 0.07 | 0.13 | -0.03 | -0.09 | -0.19 | -0.14 | -0.19 | 0.09 | 0.11 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.87 | 0.31 | -7.06% | 7.55% | 59.9% |
| 2 | -2.43 | 0.16 | -5.86% | 5.98% | 47.5% |
| 5 | -2.10 | -0.18 | -5.05% | 4.38% | 34.8% |
| 10 | -1.61 | -0.10 | -3.80% | 3.32% | 26.3% |
| 20 | -1.01 | 0.17 | -2.25% | 2.39% | 19.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.05 | 0.14 | 0.24 | -0.33 | -0.21 | -0.34 | -0.06 | -0.15 | -0.10 | -0.11 | -0.15 | 0.01 | 0.12 | -0.14 | 0.01 | -0.06 | 0.05 | -0.02 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | 0.35 | -1.48 |
| 2013 | -0.05 | 0.10 | -1.55 |
| 2014 | -0.14 | 0.27 | -1.73 |
| 2015 | 0.40 | -0.85 | -1.79 |
| 2016 | -0.41 | 0.16 | -0.79 |
| 2017 | 0.21 | -0.78 | -1.67 |
| 2018 | 0.30 | 1.50 | 0.12 |
| 2019 | 0.65 | 0.96 | 0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.19 |
