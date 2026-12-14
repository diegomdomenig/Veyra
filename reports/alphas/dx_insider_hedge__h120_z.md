# dx_insider_hedge__h120_z

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=120, z].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0294 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | -0.82% / 1.68% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | 0.07 | -0.05 | -0.03 | -0.07 | -0.06 | 0.02 | -0.09 | -0.01 | 0.03 | 0.08 | 0.07 | 0.01 | -0.02 | 0.04 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.10 | -0.42% | 0.68% | 5.4% |
| 2 | -0.05 | 0.11 | -0.25% | 0.55% | 4.4% |
| 5 | -0.00 | 0.15 | -0.02% | 0.49% | 3.9% |
| 10 | 0.03 | 0.18 | 0.17% | 0.45% | 3.5% |
| 20 | -0.02 | 0.12 | -0.11% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.15 | -0.16 | -0.15 | -0.10 | -0.11 | -0.09 | -0.11 | -0.12 | -0.19 | -0.17 | -0.22 | -0.24 | -0.26 | -0.32 | -0.27 | -0.31 | -0.32 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | -0.04 | -0.19 |
| 2013 | -0.99 | 1.26 | 1.12 |
| 2014 | -1.14 | 0.72 | 0.57 |
| 2015 | 0.05 | -1.36 | -1.51 |
| 2016 | 0.33 | 1.46 | 1.34 |
| 2017 | 0.11 | -0.39 | -0.58 |
| 2018 | 0.19 | -0.07 | -0.23 |
| 2019 | -0.02 | -0.94 | -1.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.17 | 0.03 |
