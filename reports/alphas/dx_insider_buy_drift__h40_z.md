# dx_insider_buy_drift__h40_z

Filtered open-market insider purchases (>= $250k, $100k for CEO/CFO; no plan flag; no pure 10% holders), +1 from the Form 4's known session, linear decay over h sessions, summed over events [h=40, z].

Family D, catalogue idea IN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | -0.21% / 0.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.07 | -0.09 | -0.01 | 0.08 | -0.32 | -0.06 | -0.11 | -0.01 | 0.11 | 0.17 | 0.06 | 0.19 | -0.06 | 0.15 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.14 | -1.14% | 1.26% | 10.0% |
| 2 | -0.38 | 0.09 | -0.95% | 0.92% | 7.3% |
| 5 | -0.24 | 0.17 | -0.58% | 0.75% | 6.0% |
| 10 | -0.15 | 0.21 | -0.36% | 0.61% | 4.8% |
| 20 | -0.14 | 0.18 | -0.32% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.47 | 0.46 | 0.40 | 0.38 | 0.40 | 0.47 | 0.45 | 0.47 | 0.47 | 0.54 | 0.51 | 0.56 | 0.54 | 0.52 | 0.51 | 0.45 | 0.45 | 0.39 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | -0.95 | -1.31 |
| 2013 | 0.50 | 1.70 | 1.34 |
| 2014 | 0.83 | -0.23 | -0.57 |
| 2015 | 0.14 | -1.16 | -1.46 |
| 2016 | 0.05 | 1.54 | 1.23 |
| 2017 | 0.52 | -0.02 | -0.32 |
| 2018 | 0.36 | -0.57 | -0.91 |
| 2019 | 0.89 | 1.26 | 0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.63 | 0.50 |
