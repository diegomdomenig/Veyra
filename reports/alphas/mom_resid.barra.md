# mom_resid.barra

12-1 month industry-relative return over its volatility (residual momentum).

Family C, catalogue idea C2; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | 0.41% / -0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | -0.01 | 0.04 | 0.01 | -0.11 | 0.01 | 0.03 | 0.06 | -0.07 | 0.04 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.22 | -2.16% | 1.54% | 12.2% |
| 2 | -0.86 | -0.22 | -1.41% | 0.80% | 6.3% |
| 5 | -0.79 | -0.24 | -1.30% | 0.66% | 5.2% |
| 10 | -0.80 | -0.28 | -1.32% | 0.61% | 4.8% |
| 20 | -0.82 | -0.32 | -1.36% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.29 | 0.27 | 0.27 | 0.27 | 0.28 | 0.28 | 0.27 | 0.25 | 0.24 | 0.23 | 0.24 | 0.25 | 0.25 | 0.23 | 0.23 | 0.23 | 0.22 | 0.21 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.09 | -0.47 |
| 2013 | 0.21 | -1.13 | -1.77 |
| 2014 | 0.06 | -2.05 | -2.67 |
| 2015 | 1.22 | 0.91 | 0.38 |
| 2016 | -0.16 | -0.06 | -0.56 |
| 2017 | 0.54 | -0.32 | -0.92 |
| 2018 | 0.54 | 1.27 | 0.75 |
| 2019 | 0.01 | -1.06 | -1.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.17 | 0.48 |
