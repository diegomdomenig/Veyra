# dx_def_rev_growth__q4_z

Deferred-revenue growth: (change in current + non-current deferred revenue / contract liabilities over q quarters) / TTM revenue, minus TTM revenue growth over the same q quarters; comparisons straddling 2018-01-01 (ASC 606) dropped [q=4, z].

Family D, catalogue idea FN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year | 1.71% / -0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 31% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.10 | 0.07 | -0.07 | -0.20 | -0.27 | 0.01 | -0.21 | 0.06 | 0.12 | 0.19 | 0.14 | 0.20 | -0.43 | 0.30 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.30 | -2.61% | 0.67% | 5.3% |
| 2 | 0.03 | 0.19 | 0.10% | 0.42% | 3.3% |
| 5 | 0.02 | 0.18 | 0.09% | 0.39% | 3.1% |
| 10 | 0.02 | 0.18 | 0.10% | 0.37% | 3.0% |
| 20 | 0.04 | 0.19 | 0.15% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.43 | -0.37 | -0.35 | -0.33 | -0.28 | -0.28 | -0.26 | -0.28 | -0.27 | -0.27 | -0.28 | -0.33 | -0.31 | -0.35 | -0.33 | -0.35 | -0.30 | -0.30 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.16 | 2.53 | 2.37 |
| 2013 | 0.41 | -1.12 | -1.26 |
| 2014 | -0.41 | -0.35 | -0.50 |
| 2015 | -0.70 | 0.97 | 0.82 |
| 2016 | 0.33 | 1.19 | 1.05 |
| 2017 | -1.43 | -1.22 | -1.41 |
| 2018 | -1.09 | -0.94 | -1.09 |
| 2019 | -0.68 | 0.12 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.83 | -0.01 | -0.25 |
