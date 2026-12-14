# dx_secondary_holder_sale__h60_z

Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h sessions (the remaining-stake condition is not applied) [h=60, z].

Family D, catalogue idea CA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.37% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 37% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.04 | 0.02 | -0.04 | -0.01 | -0.15 | 0.06 | -0.06 | 0.00 | 0.09 | -0.04 | 0.03 | -0.08 | -0.06 | 0.05 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.02 | -0.74% | 0.69% | 5.5% |
| 2 | -0.18 | 0.01 | -0.73% | 0.50% | 3.9% |
| 5 | -0.12 | 0.06 | -0.47% | 0.45% | 3.6% |
| 10 | -0.02 | 0.16 | -0.06% | 0.41% | 3.2% |
| 20 | 0.10 | 0.28 | 0.33% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.09 | 0.05 | -0.19 | -0.12 | -0.10 | -0.42 | -0.34 | -0.30 | -0.41 | -0.37 | -0.41 | -0.16 | -0.14 | -0.20 | -0.04 | -0.12 | -0.25 | -0.11 | -0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.67 | 0.28 | 0.08 |
| 2013 | -0.65 | -0.41 | -0.61 |
| 2014 | -0.87 | 0.45 | 0.29 |
| 2015 | -0.38 | 0.10 | -0.08 |
| 2016 | 3.91 | 0.17 | -0.02 |
| 2017 | -0.90 | 0.96 | 0.74 |
| 2018 | 0.58 | -0.35 | -0.53 |
| 2019 | -0.01 | 1.01 | 0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.59 | -0.05 |
