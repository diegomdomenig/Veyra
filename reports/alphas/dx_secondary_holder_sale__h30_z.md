# dx_secondary_holder_sale__h30_z

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=30, z].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0409 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | -0.40 |
| **Sharpe, net of 5 bps/side** | **-0.60** |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -2.47% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | 0.30% / -1.95% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.05 | 0.02 | -0.00 | -0.05 | -0.17 | 0.07 | -0.07 | -0.01 | 0.04 | -0.05 | 0.10 | -0.04 | -0.07 | 0.06 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.30 | -3.65% | 1.66% | 13.2% |
| 2 | -0.69 | -0.42 | -3.80% | 1.20% | 9.5% |
| 5 | -0.72 | -0.49 | -3.67% | 0.93% | 7.4% |
| 10 | -0.71 | -0.50 | -3.26% | 0.73% | 5.8% |
| 20 | -0.60 | -0.40 | -2.47% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.14 | 0.09 | -0.02 | -0.19 | -0.09 | -0.09 | -0.13 | -0.18 | -0.24 | -0.19 | -0.15 | -0.17 | -0.15 | -0.16 | -0.07 | -0.09 | 0.01 | 0.04 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.03 | -0.77 | -0.99 |
| 2013 | 0.04 | -0.63 | -0.86 |
| 2014 | -0.81 | -0.12 | -0.29 |
| 2015 | 1.02 | -0.05 | -0.26 |
| 2016 | -0.26 | -0.88 | -1.08 |
| 2017 | -1.13 | -1.47 | -1.72 |
| 2018 | 1.28 | -0.92 | -1.12 |
| 2019 | 0.79 | 1.13 | 0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.62 | 0.12 |
