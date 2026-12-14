# dx_secondary_holder_sale__h120_z

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=120, z].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.29% / -0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | -0.07 | 0.05 | -0.02 | -0.07 | -0.19 | 0.05 | -0.10 | 0.02 | 0.07 | -0.04 | 0.13 | -0.06 | -0.08 | 0.07 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.12 | -1.35% | 0.70% | 5.6% |
| 2 | -0.42 | -0.22 | -1.53% | 0.47% | 3.7% |
| 5 | -0.41 | -0.22 | -1.48% | 0.42% | 3.3% |
| 10 | -0.39 | -0.21 | -1.38% | 0.39% | 3.1% |
| 20 | -0.31 | -0.13 | -1.04% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.11 | -0.14 | -0.17 | -0.20 | -0.18 | -0.19 | -0.21 | -0.26 | -0.29 | -0.26 | -0.25 | -0.24 | -0.27 | -0.25 | -0.19 | -0.14 | -0.14 | -0.09 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.20 | 0.12 | -0.05 |
| 2013 | -0.21 | -0.18 | -0.40 |
| 2014 | -0.76 | -0.77 | -0.94 |
| 2015 | -0.44 | 0.55 | 0.37 |
| 2016 | -0.73 | -1.10 | -1.29 |
| 2017 | -0.85 | 0.26 | 0.05 |
| 2018 | 0.18 | 0.21 | 0.03 |
| 2019 | 0.98 | -0.13 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.16 | -0.01 |
