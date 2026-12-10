# accruals

Low accruals: minus (TTM net income - TTM operating cash flow) over mean assets.

Family D, catalogue idea D6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **0.54** |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 1.24% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.22 | -0.07 | 0.04 | 0.17 | 0.26 | 0.04 | 0.04 | -0.09 | -0.16 | -0.28 | -0.26 | -0.34 | 0.08 | 0.27 | 0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.91 | 0.92% | 0.40% | 3.2% |
| 2 | 0.51 | 0.84 | 0.87% | 0.32% | 2.5% |
| 5 | 0.49 | 0.81 | 0.85% | 0.30% | 2.3% |
| 10 | 0.49 | 0.80 | 0.85% | 0.28% | 2.2% |
| 20 | 0.48 | 0.79 | 0.83% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 | 0.26 | 0.26 | 0.24 | 0.24 | 0.23 | 0.23 | 0.22 | 0.23 | 0.21 | 0.21 | 0.22 | 0.21 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | 0.86 | 0.47 |
| 2013 | 0.12 | 0.18 | -0.24 |
| 2014 | 0.79 | 1.66 | 1.28 |
| 2015 | 0.21 | 1.16 | 0.76 |
| 2016 | 0.03 | 0.71 | 0.37 |
| 2017 | 0.50 | 1.31 | 0.92 |
| 2018 | 1.18 | 2.13 | 1.79 |
| 2019 | -0.29 | -0.87 | -1.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.08 | 0.35 |
