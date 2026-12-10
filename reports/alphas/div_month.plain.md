# div_month.plain

Predicted ex-dividend in the next ~10 sessions (an ex-date about 3, 6, 9 or 12 months ago) and none in the last 40 sessions.

Family E, catalogue idea E8; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 6.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | 0.31% / 0.38% |
| beta to the equal-weighted market | -0.09 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.55 | -0.69 | -0.62 | 0.20 | -0.13 | -0.15 | 0.20 | -0.22 | 0.26 | 0.37 | 0.79 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | -0.21 | -3.06% | 2.43% | 19.3% |
| 2 | -1.10 | -0.00 | -1.97% | 1.72% | 13.7% |
| 5 | -0.69 | 0.19 | -1.31% | 1.41% | 11.2% |
| 10 | -0.38 | 0.27 | -0.81% | 1.15% | 9.1% |
| 20 | -0.16 | 0.28 | -0.39% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | 0.01 | 0.10 | 0.13 | 0.23 | 0.20 | 0.23 | 0.36 | 0.41 | 0.36 | 0.37 | 0.45 | 0.38 | 0.35 | 0.28 | 0.18 | 0.21 | 0.26 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | 0.31 | -0.19 |
| 2013 | -0.02 | -1.04 | -1.59 |
| 2014 | -0.18 | 0.31 | -0.09 |
| 2015 | -0.43 | 0.90 | 0.45 |
| 2016 | -0.61 | 1.06 | 0.71 |
| 2017 | 0.27 | 0.06 | -0.45 |
| 2018 | 0.02 | 0.02 | -0.35 |
| 2019 | 0.79 | 0.12 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.07 | 0.01 |
