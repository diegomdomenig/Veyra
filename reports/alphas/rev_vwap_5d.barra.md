# rev_vwap_5d.barra

Minus the 5-session VWAP-to-VWAP return.

Family A, catalogue idea A1; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -2.89 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-1.51** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -2.67% |
| daily turnover | 16.1% |
| cost-model cost a year | 3.18% |
| long leg / short leg excess return a year | -0.28% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | -0.09 | -0.03 | 0.03 | 0.06 | 0.15 | 0.05 | -0.00 | 0.02 | 0.04 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.32 | -2.89 | -16.81% | 10.72% | 85.1% |
| 2 | -4.23 | -1.06 | -7.48% | 5.36% | 42.5% |
| 5 | -2.83 | -0.53 | -4.82% | 3.68% | 29.2% |
| 10 | -2.08 | -0.34 | -3.55% | 2.72% | 21.6% |
| 20 | -1.51 | -0.22 | -2.67% | 2.03% | 16.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.31 | 0.17 | 0.32 | 0.23 | 0.08 | 0.05 | 0.15 | -0.05 | 0.02 | 0.18 | -0.05 | -0.01 | -0.05 | 0.00 | -0.10 | -0.14 | -0.07 | -0.11 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.20 | -1.34 |
| 2013 | 0.37 | 0.91 | -0.63 |
| 2014 | 0.13 | 0.05 | -1.12 |
| 2015 | 0.39 | -0.89 | -2.11 |
| 2016 | 0.17 | -0.39 | -1.61 |
| 2017 | 0.39 | -0.50 | -1.78 |
| 2018 | -0.55 | -1.83 | -3.07 |
| 2019 | -0.20 | 0.95 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.10 | 0.17 |
