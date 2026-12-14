# dx_credit_to_equity__w3_z

Credit to equity: beta of the SIC2-relative return on the credit return (HYG minus IEF, residual on SPY) x that credit return over the last 3 sessions x leverage rank (liabilities/assets) [w=3, z].

Family D, catalogue idea L9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.71** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -2.00% |
| daily turnover | 19.2% |
| cost-model cost a year | 5.00% |
| long leg / short leg excess return a year | 0.29% / 0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | 0.07 | 0.02 | -0.01 | 0.03 | 0.22 | 0.08 | 0.14 | -0.03 | -0.09 | -0.18 | -0.13 | -0.21 | 0.10 | 0.12 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | 0.43 | -6.55% | 7.58% | 60.1% |
| 2 | -1.85 | 0.21 | -5.63% | 6.01% | 47.7% |
| 5 | -1.60 | -0.06 | -4.85% | 4.41% | 35.0% |
| 10 | -1.19 | 0.02 | -3.53% | 3.34% | 26.5% |
| 20 | -0.71 | 0.24 | -2.00% | 2.42% | 19.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.07 | 0.11 | 0.13 | -0.33 | -0.23 | -0.33 | -0.07 | -0.11 | -0.09 | -0.07 | -0.11 | 0.03 | 0.16 | -0.09 | 0.07 | -0.02 | 0.05 | -0.09 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 0.18 | -1.25 |
| 2013 | -0.06 | 0.46 | -0.91 |
| 2014 | -0.30 | 0.30 | -1.27 |
| 2015 | 0.47 | -0.80 | -1.53 |
| 2016 | -0.27 | 0.37 | -0.42 |
| 2017 | 0.20 | -0.72 | -1.42 |
| 2018 | 0.23 | 1.67 | 0.57 |
| 2019 | 0.77 | 0.93 | 0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.15 | 0.20 |
