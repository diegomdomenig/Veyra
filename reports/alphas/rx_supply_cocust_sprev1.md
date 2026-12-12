# rx_supply_cocust_sprev1

Name vs its co-customers (customers of a common supplier, from filings): minus today's own-minus-peers log return spread (1-day reversion).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0107 |
| IC information ratio, annualised | 2.67 |
| IC t-stat (Newey-West, 10 lags) | 6.42 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.41 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 22.3% |
| cost-model cost a year | 4.52% |
| long leg / short leg excess return a year | 1.26% / 0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.23 | 0.01 | -0.09 | 0.00 | 0.13 | -0.36 | -0.41 | -0.11 | -0.12 | 0.12 | 0.23 | 0.04 | 0.20 | -0.08 | 0.36 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.90 | 1.41 | -13.88% | 16.95% | 134.5% |
| 2 | -2.38 | 1.52 | -4.85% | 7.70% | 61.1% |
| 5 | -1.34 | 1.25 | -2.84% | 5.24% | 41.6% |
| 10 | -0.85 | 0.99 | -1.88% | 3.81% | 30.3% |
| 20 | -0.64 | 0.66 | -1.50% | 2.81% | 22.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.07 | 0.24 | 0.17 | -0.06 | -0.18 | -0.02 | 0.16 | -0.06 | -0.05 | -0.05 | 0.02 | 0.13 | 0.10 | -0.14 | -0.13 | -0.13 | -0.18 | 0.13 | -0.02 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 2.41 | 1.06 |
| 2013 | 1.45 | 2.10 | 0.40 |
| 2014 | 1.21 | -0.17 | -1.49 |
| 2015 | 2.02 | 0.89 | -0.42 |
| 2016 | 0.81 | 1.32 | 0.14 |
| 2017 | 0.88 | -0.33 | -1.70 |
| 2018 | 0.81 | -0.13 | -1.35 |
| 2019 | 0.69 | -0.89 | -2.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 1.35 | 1.14 |
