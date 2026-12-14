# dx_new_exec_first_buy__h120_z

A new chief's first purchase: +1 for h sessions after the first open-market purchase by a CEO/CFO-titled officer within 183 days of their Form 3 [h=120, z].

Family D, catalogue idea IN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.2996 / -7.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year | -1.23% / 1.08% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.01 | -0.04 | 0.04 | 0.02 | -0.09 | -0.00 | -0.02 | -0.06 | 0.09 | 0.10 | 0.04 | 0.10 | -0.04 | 0.04 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | -0.02 | -1.16% | 0.76% | 6.1% |
| 2 | -0.20 | -0.09 | -1.65% | 0.62% | 5.0% |
| 5 | -0.23 | -0.13 | -1.89% | 0.56% | 4.4% |
| 10 | -0.23 | -0.14 | -1.83% | 0.51% | 4.0% |
| 20 | -0.22 | -0.12 | -1.58% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | 0.06 | 0.12 | 0.16 | 0.15 | 0.13 | 0.15 | 0.19 | 0.18 | 0.17 | 0.14 | 0.16 | 0.16 | 0.09 | 0.16 | 0.09 | 0.07 | 0.06 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 1.57 | 1.44 |
| 2013 | -0.06 | 0.32 | 0.14 |
| 2014 | -0.36 | 0.38 | 0.23 |
| 2015 | -1.37 | -0.41 | -0.53 |
| 2016 | -0.09 | -0.44 | -0.53 |
| 2017 | 0.86 | 1.32 | 1.10 |
| 2018 | -0.34 | -1.40 | -1.48 |
| 2019 | 0.54 | 0.57 | 0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.09 | 0.08 |
