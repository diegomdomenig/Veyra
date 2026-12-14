# dx_gm_surprise__h40_z

Gross-margin surprise: seasonal difference of quarterly gross margin over the std of the previous 8 such differences, from availability, held h sessions [h=40, z].

Family D, catalogue idea EA17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year | 0.65% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | 0.06 | 0.04 | -0.01 | -0.02 | 0.44 | -0.01 | 0.16 | 0.12 | -0.17 | -0.11 | -0.08 | -0.05 | 0.15 | 0.25 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.03 | -1.79% | 1.60% | 12.7% |
| 2 | -0.74 | -0.01 | -1.34% | 1.08% | 8.5% |
| 5 | -0.57 | 0.03 | -1.02% | 0.82% | 6.5% |
| 10 | -0.50 | -0.02 | -0.89% | 0.61% | 4.8% |
| 20 | -0.51 | -0.12 | -0.90% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.03 | -0.00 | 0.04 | 0.02 | 0.01 | 0.04 | 0.08 | 0.11 | 0.10 | 0.11 | 0.13 | 0.13 | 0.12 | 0.06 | 0.06 | 0.08 | 0.13 | 0.13 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | 0.99 | 0.53 |
| 2013 | -0.13 | -1.00 | -1.57 |
| 2014 | -0.13 | -1.07 | -1.61 |
| 2015 | 0.22 | 0.34 | -0.19 |
| 2016 | 0.14 | -1.07 | -1.53 |
| 2017 | 0.32 | 1.75 | 1.28 |
| 2018 | 0.17 | 0.83 | 0.38 |
| 2019 | -0.29 | -1.12 | -1.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.09 | 0.07 |
