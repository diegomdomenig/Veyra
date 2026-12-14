# dx_secondary_holder_sale__h60_z

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=60, z].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0045 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.16 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year | 0.27% / -0.82% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.05 | 0.02 | -0.02 | -0.05 | -0.18 | 0.06 | -0.07 | -0.01 | 0.07 | -0.05 | 0.10 | -0.06 | -0.07 | 0.07 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.40 | -2.94% | 0.97% | 7.7% |
| 2 | -0.52 | -0.30 | -2.25% | 0.73% | 5.8% |
| 5 | -0.47 | -0.26 | -2.00% | 0.62% | 4.9% |
| 10 | -0.41 | -0.21 | -1.67% | 0.54% | 4.3% |
| 20 | -0.33 | -0.14 | -1.26% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.13 | 0.07 | -0.06 | -0.13 | -0.08 | -0.10 | -0.11 | -0.11 | -0.18 | -0.14 | -0.14 | -0.16 | -0.07 | -0.10 | -0.05 | -0.09 | -0.02 | 0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.92 | -0.47 | -0.65 |
| 2013 | -0.10 | -0.17 | -0.38 |
| 2014 | -0.78 | -0.12 | -0.26 |
| 2015 | 0.13 | 0.37 | 0.16 |
| 2016 | 1.23 | -1.31 | -1.51 |
| 2017 | -0.91 | -0.17 | -0.39 |
| 2018 | 0.74 | 0.11 | -0.08 |
| 2019 | 0.39 | 0.43 | 0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.52 | 0.19 |
