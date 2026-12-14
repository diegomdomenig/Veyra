# rx_supply_sib_sprev1

Name vs its co-suppliers (suppliers of a common customer, from filings): minus today's own-minus-peers log return spread (1-day reversion).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 2.71 |
| IC t-stat (Newey-West, 10 lags) | 6.42 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 22.7% |
| cost-model cost a year | 4.91% |
| long leg / short leg excess return a year | 1.58% / 0.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 43% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.24 | 0.06 | -0.13 | -0.02 | 0.11 | -0.38 | -0.37 | -0.10 | -0.14 | 0.13 | 0.18 | 0.07 | 0.19 | -0.05 | 0.34 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.01 | 1.40 | -14.00% | 17.01% | 135.0% |
| 2 | -2.75 | 1.19 | -5.38% | 7.45% | 59.1% |
| 5 | -1.55 | 1.10 | -3.16% | 5.16% | 41.0% |
| 10 | -0.87 | 1.03 | -1.88% | 3.84% | 30.5% |
| 20 | -0.52 | 0.83 | -1.20% | 2.87% | 22.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 0.08 | 0.05 | -0.05 | -0.19 | 0.07 | -0.01 | 0.05 | 0.14 | 0.02 | -0.02 | 0.28 | 0.03 | -0.04 | -0.13 | -0.20 | -0.08 | 0.18 | -0.02 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 2.74 | 1.28 |
| 2013 | 1.62 | 1.40 | -0.27 |
| 2014 | 1.15 | -0.21 | -1.63 |
| 2015 | 1.59 | -0.35 | -1.71 |
| 2016 | 0.87 | 1.96 | 0.78 |
| 2017 | 0.90 | 0.52 | -0.90 |
| 2018 | 1.19 | 0.71 | -0.69 |
| 2019 | 0.87 | -0.23 | -1.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 1.55 | 1.06 |
