# dx_breadth_change__n2_z

Change in 13F breadth (holders among filers present in both quarters) over the last 2 quarter(s), residual on 12-1 momentum [n=2, z].

Family D, catalogue idea O9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.22% / 0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.07 | 0.01 | -0.02 | -0.03 | 0.06 | 0.08 | -0.05 | 0.25 | -0.02 | -0.13 | -0.09 | -0.06 | -0.06 | 0.18 | 0.12 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.45 | -0.36% | 0.83% | 6.6% |
| 2 | 0.00 | 0.49 | 0.01% | 0.53% | 4.2% |
| 5 | 0.02 | 0.46 | 0.03% | 0.45% | 3.6% |
| 10 | 0.01 | 0.42 | 0.01% | 0.40% | 3.1% |
| 20 | 0.02 | 0.41 | 0.04% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.35 | 0.37 | 0.34 | 0.33 | 0.33 | 0.32 | 0.33 | 0.30 | 0.27 | 0.27 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 | 0.27 | 0.25 | 0.24 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | 0.75 | 0.28 |
| 2013 | 0.06 | -1.02 | -1.45 |
| 2014 | 0.46 | 1.11 | 0.67 |
| 2015 | 0.43 | 0.41 | 0.02 |
| 2016 | 0.28 | -0.02 | -0.37 |
| 2017 | 0.62 | 1.60 | 1.20 |
| 2018 | 0.29 | 1.60 | 1.20 |
| 2019 | 0.37 | -0.71 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.16 | 0.89 |
