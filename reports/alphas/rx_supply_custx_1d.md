# rx_supply_custx_1d

Cross-industry customers named in filings (scx): their log return today -> supplier tomorrow (1-day upstream propagation, links outside the industry).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-1.12** |
| Sharpe, net, traded one session later | -1.40 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 20.9% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year | 0.60% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.01 | 0.00 | -0.01 | 0.00 | 0.21 | 0.11 | 0.11 | -0.02 | -0.09 | -0.15 | -0.05 | -0.09 | 0.07 | 0.07 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.85 | 1.01 | -15.29% | 16.99% | 134.9% |
| 2 | -3.81 | 0.71 | -6.30% | 7.23% | 57.4% |
| 5 | -2.46 | 0.59 | -4.15% | 4.91% | 38.9% |
| 10 | -1.72 | 0.51 | -2.95% | 3.58% | 28.4% |
| 20 | -1.12 | 0.51 | -1.98% | 2.63% | 20.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | -0.09 | 0.07 | 0.02 | -0.04 | -0.23 | -0.13 | -0.01 | 0.26 | 0.13 | -0.05 | -0.09 | 0.20 | 0.14 | -0.03 | -0.03 | 0.24 | 0.09 | -0.06 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 1.46 | -0.43 |
| 2013 | 0.91 | -0.95 | -2.65 |
| 2014 | 0.59 | 0.60 | -1.06 |
| 2015 | 0.22 | -0.09 | -1.61 |
| 2016 | 0.04 | 0.26 | -1.31 |
| 2017 | 0.04 | 0.90 | -0.76 |
| 2018 | 0.69 | 1.15 | -0.31 |
| 2019 | 0.87 | 0.97 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.29 | 0.50 |
