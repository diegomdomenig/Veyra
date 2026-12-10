# div_month.barra

Predicted ex-dividend in the next ~10 sessions (an ex-date about 3, 6, 9 or 12 months ago) and none in the last 40 sessions.

Family E, catalogue idea E8; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.00 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **-0.88** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year | 0.26% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.21 | 0.05 | -0.07 | -0.21 | -0.02 | -0.26 | 0.06 | 0.21 | 0.15 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.84 | -0.36 | -3.40% | 2.72% | 21.6% |
| 2 | -1.97 | -0.09 | -2.27% | 1.92% | 15.2% |
| 5 | -1.51 | 0.23 | -1.65% | 1.65% | 13.1% |
| 10 | -1.18 | 0.36 | -1.29% | 1.43% | 11.4% |
| 20 | -0.88 | 0.36 | -1.00% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.29 | -0.29 | -0.22 | -0.22 | -0.15 | -0.14 | -0.10 | -0.01 | 0.09 | 0.07 | 0.10 | 0.11 | 0.04 | 0.02 | -0.06 | -0.10 | -0.08 | -0.09 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | 1.91 | 0.59 |
| 2013 | -0.25 | -1.61 | -2.84 |
| 2014 | -1.05 | -0.83 | -2.20 |
| 2015 | -0.81 | 0.93 | -0.29 |
| 2016 | -0.75 | 1.11 | -0.07 |
| 2017 | 0.09 | 1.05 | -0.37 |
| 2018 | 0.08 | -0.68 | -1.80 |
| 2019 | 0.53 | 1.12 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.40 | -0.11 |
