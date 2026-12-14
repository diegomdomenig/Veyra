# dx_secondary_holder_sale__h120_rank

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=120, rank].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.35% / -0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | -0.07 | 0.05 | -0.01 | -0.07 | -0.18 | 0.05 | -0.09 | 0.02 | 0.07 | -0.04 | 0.13 | -0.07 | -0.08 | 0.07 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.15 | -1.40% | 0.61% | 4.8% |
| 2 | -0.33 | -0.14 | -1.22% | 0.48% | 3.8% |
| 5 | -0.35 | -0.16 | -1.26% | 0.43% | 3.4% |
| 10 | -0.35 | -0.17 | -1.25% | 0.39% | 3.1% |
| 20 | -0.28 | -0.10 | -0.97% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.19 | -0.23 | -0.24 | -0.21 | -0.23 | -0.23 | -0.25 | -0.28 | -0.26 | -0.26 | -0.24 | -0.27 | -0.26 | -0.21 | -0.16 | -0.15 | -0.14 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.17 | 0.09 | -0.08 |
| 2013 | -0.33 | -0.20 | -0.42 |
| 2014 | -0.82 | -0.75 | -0.92 |
| 2015 | -0.51 | 0.69 | 0.52 |
| 2016 | -0.63 | -0.97 | -1.15 |
| 2017 | -0.86 | 0.25 | 0.04 |
| 2018 | 0.21 | 0.22 | 0.04 |
| 2019 | 0.84 | -0.21 | -0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.11 | -0.07 |
