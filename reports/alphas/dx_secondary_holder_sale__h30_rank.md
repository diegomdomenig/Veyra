# dx_secondary_holder_sale__h30_rank

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=30, rank].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -3.65% |
| daily turnover | 13.2% |
| cost-model cost a year | 5.76% |
| long leg / short leg excess return a year | 0.78% / -2.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.04 | 0.00 | 0.00 | -0.03 | -0.14 | 0.09 | -0.05 | -0.05 | 0.01 | -0.07 | 0.07 | -0.06 | -0.05 | 0.05 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.30 | -3.65% | 1.66% | 13.2% |
| 2 | -0.70 | -0.43 | -3.88% | 1.21% | 9.6% |
| 5 | -0.70 | -0.47 | -3.61% | 0.95% | 7.5% |
| 10 | -0.73 | -0.51 | -3.36% | 0.75% | 5.9% |
| 20 | -0.63 | -0.43 | -2.59% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.14 | 0.10 | -0.02 | -0.19 | -0.09 | -0.08 | -0.13 | -0.17 | -0.23 | -0.19 | -0.15 | -0.17 | -0.15 | -0.16 | -0.07 | -0.09 | 0.01 | 0.04 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.03 | -0.72 | -1.15 |
| 2013 | 0.04 | -0.30 | -0.68 |
| 2014 | -0.81 | -0.65 | -1.00 |
| 2015 | 1.02 | 0.05 | -0.24 |
| 2016 | -0.26 | -0.59 | -0.89 |
| 2017 | -1.13 | -1.41 | -1.75 |
| 2018 | 1.28 | -0.57 | -0.97 |
| 2019 | 0.79 | 0.99 | 0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.62 | 0.12 |
