# rev_resid_5d.barra

Minus the 5-session industry-relative return over its 63-session volatility.

Family A, catalogue idea A5; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-1.09** |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 14.5% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year | 0.58% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.09 | 0.02 | 0.01 | 0.01 | 0.07 | -0.03 | 0.08 | 0.03 | 0.02 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.22 | 0.52 | -8.19% | 8.76% | 69.5% |
| 2 | -2.66 | 0.51 | -4.09% | 4.63% | 36.7% |
| 5 | -1.91 | 0.37 | -2.93% | 3.25% | 25.8% |
| 10 | -1.47 | 0.25 | -2.28% | 2.43% | 19.3% |
| 20 | -1.09 | 0.20 | -1.75% | 1.83% | 14.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.25 | 0.22 | 0.23 | 0.20 | 0.17 | 0.11 | 0.18 | 0.12 | 0.07 | 0.15 | 0.06 | 0.05 | 0.04 | 0.05 | 0.02 | -0.03 | -0.05 | -0.16 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.73 | 0.08 | -1.24 |
| 2013 | 0.77 | 2.25 | 0.69 |
| 2014 | 0.55 | -0.23 | -1.50 |
| 2015 | 0.69 | -0.93 | -2.17 |
| 2016 | 0.01 | -0.91 | -2.19 |
| 2017 | 0.35 | -1.59 | -2.98 |
| 2018 | -0.17 | 0.40 | -0.75 |
| 2019 | 0.56 | 2.75 | 1.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.20 | 0.69 |
