# dx_insider_hedge__h240_z

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=240, z].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.11 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0080 / -1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | -0.47% / 1.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | 0.07 | -0.04 | -0.01 | -0.06 | -0.04 | 0.01 | -0.10 | -0.00 | 0.05 | 0.05 | 0.09 | -0.00 | -0.04 | 0.04 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.20 | 0.07% | 0.48% | 3.8% |
| 2 | 0.03 | 0.19 | 0.10% | 0.40% | 3.2% |
| 5 | 0.02 | 0.17 | 0.07% | 0.37% | 2.9% |
| 10 | 0.00 | 0.16 | 0.02% | 0.35% | 2.8% |
| 20 | -0.01 | 0.14 | -0.04% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.37 | -0.35 | -0.32 | -0.32 | -0.32 | -0.31 | -0.28 | -0.32 | -0.30 | -0.26 | -0.24 | -0.25 | -0.29 | -0.26 | -0.28 | -0.23 | -0.30 | -0.31 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | -0.16 | -0.33 |
| 2013 | -0.90 | 1.25 | 1.07 |
| 2014 | -1.06 | 0.15 | 0.01 |
| 2015 | -0.38 | -0.59 | -0.74 |
| 2016 | 0.04 | 1.04 | 0.89 |
| 2017 | -0.08 | 0.93 | 0.71 |
| 2018 | -0.84 | 0.19 | 0.02 |
| 2019 | -0.55 | -1.19 | -1.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.35 | -0.28 |
