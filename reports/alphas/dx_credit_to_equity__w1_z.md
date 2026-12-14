# dx_credit_to_equity__w1_z

Credit to equity: beta of the SIC2-relative return on the credit return (HYG minus IEF, residual on SPY) x that credit return over the last 1 sessions x leverage rank (liabilities/assets) [w=1, z].

Family D, catalogue idea L9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-1.37** |
| Sharpe, net, traded one session later | -1.41 |
| Sharpe, net of the cost model ($100M) | -2.92 |
| annual return, net of 5 bps | -3.94% |
| daily turnover | 28.0% |
| cost-model cost a year | 8.21% |
| long leg / short leg excess return a year | -0.04% / -0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.07 | 0.05 | -0.00 | -0.00 | 0.25 | 0.09 | 0.15 | -0.04 | -0.07 | -0.17 | -0.09 | -0.16 | 0.10 | 0.12 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.39 | -0.16 | -13.65% | 12.91% | 102.5% |
| 2 | -3.32 | -0.10 | -10.12% | 9.58% | 76.0% |
| 5 | -2.50 | -0.19 | -7.41% | 6.62% | 52.5% |
| 10 | -1.83 | -0.09 | -5.42% | 4.90% | 38.9% |
| 20 | -1.37 | -0.05 | -3.94% | 3.53% | 28.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.10 | 0.18 | 0.10 | -0.10 | -0.50 | -0.01 | 0.13 | -0.03 | -0.11 | -0.14 | -0.19 | 0.05 | 0.02 | -0.05 | -0.25 | 0.12 | -0.28 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.00 | 0.90 | -1.09 |
| 2013 | -0.04 | -1.02 | -3.47 |
| 2014 | 0.13 | -0.36 | -1.71 |
| 2015 | 0.08 | -0.42 | -1.56 |
| 2016 | 0.16 | 0.40 | -0.88 |
| 2017 | -0.09 | -0.61 | -1.59 |
| 2018 | -0.35 | 0.27 | -1.12 |
| 2019 | 0.37 | 0.08 | -0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.03 | -0.05 |
