# dx_secondary_holder_sale__h30_z

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=30, z].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, best half-life | -0.27 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 0.8% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | -0.07% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.02 | 0.00 | -0.02 | 0.01 | -0.04 | -0.01 | -0.01 | -0.03 | -0.01 | 0.01 | 0.00 | -0.02 | -0.01 | 0.01 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.27 | -0.28% | 0.10% | 0.8% |
| 2 | -0.73 | -0.57 | -2.50% | 0.32% | 2.6% |
| 5 | -0.74 | -0.57 | -2.43% | 0.31% | 2.5% |
| 10 | -0.77 | -0.60 | -2.39% | 0.30% | 2.4% |
| 20 | -0.80 | -0.62 | -2.35% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.35 | -0.88 | -0.87 | -1.25 | -1.37 | -0.61 | -1.28 | -0.69 | -1.13 | -1.30 | -0.67 | -0.19 | -0.40 | -0.40 | 0.22 | 0.08 | -0.60 | -0.45 | -1.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 2.12 | -0.73 | -1.05 |
| 2013 | -5.57 | 1.01 | 0.57 |
| 2014 | nan | n/a | n/a |
| 2015 | 0.93 | -0.59 | -0.80 |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.69 | -0.85 | -1.07 |
| 2019 | nan | n/a | n/a |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | 0.68 | -1.39 |
