# dx_secondary_holder_sale__h120_z

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=120, z].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | -0.09 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.31% / -0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | -0.07 | 0.05 | -0.01 | -0.07 | -0.19 | 0.05 | -0.10 | 0.02 | 0.07 | -0.04 | 0.13 | -0.06 | -0.08 | 0.07 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.14 | -1.38% | 0.61% | 4.8% |
| 2 | -0.34 | -0.14 | -1.24% | 0.48% | 3.8% |
| 5 | -0.35 | -0.16 | -1.27% | 0.43% | 3.4% |
| 10 | -0.35 | -0.17 | -1.23% | 0.39% | 3.1% |
| 20 | -0.27 | -0.09 | -0.94% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.12 | -0.17 | -0.22 | -0.22 | -0.20 | -0.22 | -0.22 | -0.24 | -0.26 | -0.25 | -0.24 | -0.23 | -0.26 | -0.25 | -0.20 | -0.16 | -0.15 | -0.14 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.28 | 0.16 | -0.01 |
| 2013 | -0.32 | -0.18 | -0.40 |
| 2014 | -0.82 | -0.76 | -0.93 |
| 2015 | -0.49 | 0.68 | 0.51 |
| 2016 | -0.62 | -0.96 | -1.15 |
| 2017 | -0.85 | 0.26 | 0.05 |
| 2018 | 0.21 | 0.22 | 0.04 |
| 2019 | 0.84 | -0.21 | -0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.12 | -0.07 |
