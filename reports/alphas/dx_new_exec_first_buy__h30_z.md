# dx_new_exec_first_buy__h30_z

A new chief's first purchase: +1 for h sessions after the first open-market purchase by a CEO/CFO-titled officer within 183 days of their Form 3 [h=30, z].

Family D, catalogue idea IN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.38 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -2.77% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year | -3.47% / 1.49% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 56% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | 0.02 | -0.06 | 0.03 | 0.03 | -0.10 | -0.01 | -0.03 | -0.08 | 0.09 | 0.12 | 0.01 | 0.10 | -0.01 | 0.04 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.46 | -3.83% | 0.83% | 6.6% |
| 2 | -0.51 | -0.41 | -5.45% | 0.87% | 6.9% |
| 5 | -0.45 | -0.35 | -4.59% | 0.75% | 6.0% |
| 10 | -0.40 | -0.30 | -3.72% | 0.65% | 5.2% |
| 20 | -0.35 | -0.25 | -2.77% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.09 | 0.07 | 0.11 | 0.15 | 0.15 | 0.11 | 0.12 | 0.38 | 0.18 | 0.18 | 0.31 | 0.55 | 0.54 | 0.41 | 0.36 | 0.39 | 0.36 | 0.45 | 0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.19 | 0.90 | 0.79 |
| 2013 | -0.25 | 0.54 | 0.43 |
| 2014 | 0.57 | 0.14 | -0.00 |
| 2015 | 1.58 | -0.72 | -0.83 |
| 2016 | -1.50 | -0.30 | -0.38 |
| 2017 | 0.02 | 0.12 | -0.06 |
| 2018 | -0.79 | -1.75 | -1.82 |
| 2019 | -0.29 | 0.36 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.06 | 0.00 |
