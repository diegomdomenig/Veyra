# div_month

Predicted ex-dividend in the next ~10 sessions (an ex-date about 3, 6, 9 or 12 months ago) and none in the last 40 sessions.

Family E, catalogue idea E8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.77 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 7.2% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.30% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.23 | 0.10 | -0.11 | -0.20 | -0.43 | -0.01 | -0.39 | 0.12 | 0.51 | 0.24 | 0.31 | 0.30 | -0.22 | 0.54 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.29 | -0.26 | -3.10% | 2.50% | 19.8% |
| 2 | -1.54 | -0.02 | -2.04% | 1.76% | 14.0% |
| 5 | -1.06 | 0.24 | -1.39% | 1.46% | 11.6% |
| 10 | -0.67 | 0.37 | -0.94% | 1.21% | 9.6% |
| 20 | -0.36 | 0.37 | -0.57% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.28 | -0.27 | -0.19 | -0.17 | -0.09 | -0.11 | -0.08 | 0.00 | 0.11 | 0.09 | 0.09 | 0.10 | 0.02 | -0.03 | -0.10 | -0.13 | -0.09 | -0.11 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | 1.22 | 0.32 |
| 2013 | -0.23 | -0.83 | -1.67 |
| 2014 | -1.17 | -0.85 | -1.79 |
| 2015 | -1.06 | -0.02 | -0.76 |
| 2016 | -0.44 | 2.49 | 1.89 |
| 2017 | 0.08 | 0.08 | -0.77 |
| 2018 | 0.02 | -0.59 | -1.27 |
| 2019 | 0.82 | 0.76 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.37 | -0.14 |
