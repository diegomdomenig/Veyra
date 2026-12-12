# rx_supply_supp_ewm10

Suppliers named in filings (cs): EWM (halflife 10) of their industry-relative daily return -> customer (downstream propagation, 1-4 weeks).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 1.05% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 41% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.06 | 0.01 | -0.01 | -0.02 | 0.23 | 0.05 | 0.14 | -0.01 | -0.07 | -0.14 | -0.08 | -0.15 | 0.07 | 0.08 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.90 | 0.55 | -3.34% | 4.05% | 32.2% |
| 2 | -0.73 | 0.37 | -1.04% | 1.33% | 10.5% |
| 5 | -0.42 | 0.38 | -0.62% | 0.92% | 7.3% |
| 10 | -0.24 | 0.41 | -0.36% | 0.70% | 5.6% |
| 20 | -0.08 | 0.46 | -0.12% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.10 | 0.16 | 0.16 | 0.22 | 0.15 | 0.16 | 0.23 | 0.21 | 0.17 | 0.13 | 0.10 | 0.09 | 0.07 | 0.03 | 0.02 | -0.05 | -0.06 | -0.05 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | -0.09 | -0.62 |
| 2013 | -0.17 | -0.72 | -1.32 |
| 2014 | 0.09 | -0.38 | -0.97 |
| 2015 | 0.44 | 1.31 | 0.84 |
| 2016 | 0.26 | 0.91 | 0.38 |
| 2017 | 0.47 | 0.91 | 0.36 |
| 2018 | -0.15 | 0.98 | 0.44 |
| 2019 | -0.20 | 0.59 | 0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.06 | 0.33 |
