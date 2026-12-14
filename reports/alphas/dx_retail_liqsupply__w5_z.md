# dx_retail_liqsupply__w5_z

The 5-session sum of retail imbalance on days with a below-normal retail share and a down move by 15:30 (liquidity-supplying retail buying) [w=5, z].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.52 |
| Sharpe, gross, best half-life | 0.61 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 8.9% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year | 0.28% / 0.47% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.23 | 0.03 | -0.11 | -0.07 | 0.11 | -0.30 | -0.09 | -0.22 | -0.08 | 0.17 | 0.17 | 0.05 | 0.15 | -0.05 | 0.20 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.67 | 1.52 | -4.76% | 6.47% | 51.3% |
| 2 | -1.59 | 1.54 | -2.01% | 3.70% | 29.4% |
| 5 | -0.79 | 1.33 | -1.00% | 2.42% | 19.2% |
| 10 | -0.49 | 1.01 | -0.63% | 1.66% | 13.2% |
| 20 | -0.44 | 0.61 | -0.58% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.16 | 0.17 | 0.10 | 0.12 | 0.12 | 0.17 | 0.20 | 0.22 | 0.19 | 0.19 | 0.18 | 0.15 | 0.14 | 0.04 | 0.06 | 0.04 | 0.02 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 2.55 | 1.59 |
| 2013 | 0.62 | 1.41 | 0.28 |
| 2014 | 0.41 | -0.16 | -1.21 |
| 2015 | 0.13 | -0.57 | -1.50 |
| 2016 | 0.27 | 0.79 | -0.22 |
| 2017 | 0.08 | -0.36 | -1.64 |
| 2018 | 0.13 | 0.87 | -0.25 |
| 2019 | 0.19 | 0.40 | -0.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.24 | 0.20 |
