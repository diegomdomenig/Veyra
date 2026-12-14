# dx_insider_hedge__h60_z

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=60, z].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.2641 / -8.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.54% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year | -0.95% / 3.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | 0.07 | -0.03 | -0.02 | -0.06 | -0.04 | 0.03 | -0.08 | -0.02 | 0.01 | 0.06 | 0.03 | 0.02 | 0.02 | 0.02 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.24 | 0.25% | 0.97% | 7.7% |
| 2 | 0.23 | 0.40 | 1.39% | 0.76% | 6.0% |
| 5 | 0.26 | 0.42 | 1.54% | 0.64% | 5.1% |
| 10 | 0.23 | 0.38 | 1.28% | 0.55% | 4.4% |
| 20 | 0.17 | 0.31 | 0.86% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.01 | 0.05 | 0.07 | 0.17 | 0.19 | 0.18 | 0.23 | 0.16 | 0.18 | 0.13 | 0.11 | 0.08 | 0.04 | 0.05 | 0.02 | 0.05 | -0.03 | -0.02 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.63 | -0.82 |
| 2013 | 0.05 | 2.24 | 2.10 |
| 2014 | -1.46 | 0.40 | 0.26 |
| 2015 | -0.25 | -0.86 | -1.02 |
| 2016 | 0.70 | 1.49 | 1.36 |
| 2017 | 0.66 | 0.09 | -0.11 |
| 2018 | 0.14 | -0.58 | -0.73 |
| 2019 | 0.63 | 0.49 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.04 | 0.14 |
