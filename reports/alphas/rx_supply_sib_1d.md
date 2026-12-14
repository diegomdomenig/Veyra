# rx_supply_sib_1d

Co-suppliers (suppliers of a common customer, from filings): their industry-relative return today -> the name tomorrow (1-day propagation).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **-1.11** |
| Sharpe, net, traded one session later | -1.15 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 21.4% |
| cost-model cost a year | 4.26% |
| long leg / short leg excess return a year | 0.61% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 43% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.04 | -0.04 | 0.04 | 0.01 | 0.08 | 0.11 | 0.08 | -0.02 | -0.03 | -0.07 | -0.07 | -0.05 | 0.08 | 0.03 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.24 | 0.93 | -15.36% | 16.85% | 133.7% |
| 2 | -4.38 | 0.18 | -7.08% | 7.12% | 56.5% |
| 5 | -2.89 | 0.27 | -4.69% | 4.88% | 38.7% |
| 10 | -1.89 | 0.42 | -3.16% | 3.61% | 28.6% |
| 20 | -1.11 | 0.54 | -1.99% | 2.70% | 21.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.02 | -0.11 | 0.02 | -0.01 | -0.05 | -0.10 | 0.01 | 0.25 | 0.16 | 0.09 | -0.03 | 0.03 | 0.04 | 0.19 | 0.14 | -0.16 | 0.10 | 0.07 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.52 | 1.81 | 0.42 |
| 2013 | 0.90 | 0.76 | -1.32 |
| 2014 | -0.08 | 2.25 | 0.38 |
| 2015 | 0.01 | -0.93 | -2.74 |
| 2016 | -0.16 | -0.25 | -1.62 |
| 2017 | 0.82 | -0.17 | -2.11 |
| 2018 | 0.56 | 1.59 | 0.02 |
| 2019 | 0.19 | -1.23 | -2.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.44 | 0.10 |
