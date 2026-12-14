# dx_breadth_change__n1_z

Change in 13F breadth (holders among filers present in both quarters) over the last 1 quarter(s), residual on 12-1 momentum [n=1, z].

Family D, catalogue idea O9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.58% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.05 | 0.02 | 0.00 | -0.01 | 0.05 | 0.12 | -0.01 | 0.15 | 0.04 | -0.17 | -0.02 | -0.09 | -0.03 | 0.11 | 0.08 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.61 | -0.14% | 0.79% | 6.3% |
| 2 | 0.15 | 0.72 | 0.23% | 0.59% | 4.7% |
| 5 | 0.23 | 0.75 | 0.33% | 0.53% | 4.2% |
| 10 | 0.19 | 0.68 | 0.29% | 0.48% | 3.8% |
| 20 | 0.17 | 0.62 | 0.25% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.39 | 0.39 | 0.36 | 0.37 | 0.38 | 0.36 | 0.37 | 0.35 | 0.34 | 0.33 | 0.30 | 0.28 | 0.28 | 0.30 | 0.27 | 0.28 | 0.27 | 0.23 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 0.63 | 0.07 |
| 2013 | 0.15 | 0.15 | -0.50 |
| 2014 | 0.55 | 1.61 | 1.09 |
| 2015 | 0.38 | 0.47 | -0.04 |
| 2016 | 0.33 | 1.17 | 0.69 |
| 2017 | 0.57 | 1.39 | 0.88 |
| 2018 | 0.26 | 0.47 | -0.07 |
| 2019 | 0.27 | 0.06 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.27 | 0.71 |
