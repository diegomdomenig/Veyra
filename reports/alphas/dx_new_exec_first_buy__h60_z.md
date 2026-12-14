# dx_new_exec_first_buy__h60_z

A new chief's first purchase: +1 for h sessions after the first open-market purchase by a CEO/CFO-titled officer within 183 days of their Form 3 [h=60, z].

Family D, catalogue idea IN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | -0.00 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 6.7% |
| cost-model cost a year | 3.59% |
| long leg / short leg excess return a year | -2.74% / 2.71% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | 0.01 | -0.02 | -0.00 | 0.03 | -0.08 | -0.01 | -0.02 | -0.06 | 0.06 | 0.08 | 0.01 | 0.08 | -0.02 | 0.02 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | -0.00 | -1.09% | 0.85% | 6.7% |
| 2 | -0.31 | -0.21 | -3.20% | 0.82% | 6.5% |
| 5 | -0.27 | -0.17 | -2.67% | 0.71% | 5.6% |
| 10 | -0.27 | -0.18 | -2.51% | 0.62% | 4.9% |
| 20 | -0.25 | -0.15 | -2.00% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.22 | 0.26 | 0.22 | 0.30 | 0.33 | 0.27 | 0.22 | 0.24 | 0.35 | 0.38 | 0.43 | 0.40 | 0.34 | 0.20 | 0.30 | 0.32 | 0.32 | 0.27 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.97 | 0.86 | 0.75 |
| 2013 | -0.76 | 0.60 | 0.35 |
| 2014 | 0.09 | -0.47 | -0.61 |
| 2015 | -0.70 | -0.22 | -0.37 |
| 2016 | -0.12 | 0.96 | 0.85 |
| 2017 | 0.58 | 1.19 | 0.95 |
| 2018 | 0.04 | -1.95 | -2.04 |
| 2019 | 0.34 | -0.14 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.31 | 0.16 |
