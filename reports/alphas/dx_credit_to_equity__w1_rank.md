# dx_credit_to_equity__w1_rank

Credit to equity: beta of the SIC2-relative return on the credit return (HYG minus IEF, residual on SPY) x that credit return over the last 1 sessions x leverage rank (liabilities/assets) [w=1, rank].

Family D, catalogue idea L9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-1.55** |
| Sharpe, net, traded one session later | -1.58 |
| Sharpe, net of the cost model ($100M) | -2.96 |
| annual return, net of 5 bps | -3.57% |
| daily turnover | 27.7% |
| cost-model cost a year | 6.94% |
| long leg / short leg excess return a year | 0.17% / -0.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.16 | 0.06 | 0.04 | -0.00 | -0.01 | 0.24 | 0.09 | 0.15 | -0.04 | -0.06 | -0.18 | -0.09 | -0.15 | 0.10 | 0.12 | -1.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.46 | -0.20 | -13.62% | 12.89% | 102.3% |
| 2 | -4.11 | -0.12 | -10.08% | 9.55% | 75.8% |
| 5 | -3.04 | -0.18 | -7.24% | 6.57% | 52.2% |
| 10 | -2.15 | -0.00 | -5.11% | 4.86% | 38.6% |
| 20 | -1.55 | 0.07 | -3.57% | 3.49% | 27.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.05 | 0.07 | 0.18 | 0.18 | -0.10 | -0.56 | 0.05 | 0.15 | -0.08 | -0.09 | -0.18 | -0.25 | 0.03 | 0.00 | -0.11 | -0.26 | 0.10 | -0.27 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 1.18 | -1.32 |
| 2013 | -0.05 | -0.81 | -3.90 |
| 2014 | 0.08 | 0.09 | -1.68 |
| 2015 | -0.00 | -0.60 | -1.99 |
| 2016 | 0.10 | 0.51 | -1.05 |
| 2017 | -0.19 | -0.64 | -1.88 |
| 2018 | -0.44 | 0.75 | -0.92 |
| 2019 | 0.15 | 0.09 | -0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.06 | -0.03 |
