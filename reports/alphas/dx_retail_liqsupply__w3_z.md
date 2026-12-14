# dx_retail_liqsupply__w3_z

The 3-session sum of retail imbalance on days with a below-normal retail share and a down move by 15:30 (liquidity-supplying retail buying) [w=3, z].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 10.9% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year | 0.33% / 0.54% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.24 | 0.03 | -0.11 | -0.07 | 0.12 | -0.30 | -0.09 | -0.22 | -0.08 | 0.17 | 0.18 | 0.05 | 0.15 | -0.04 | 0.21 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.83 | 0.95 | -8.17% | 9.24% | 73.3% |
| 2 | -2.54 | 1.52 | -3.29% | 5.00% | 39.7% |
| 5 | -1.21 | 1.42 | -1.54% | 3.09% | 24.5% |
| 10 | -0.69 | 1.11 | -0.89% | 2.07% | 16.4% |
| 20 | -0.53 | 0.70 | -0.70% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.24 | 0.20 | 0.20 | 0.01 | 0.04 | 0.01 | 0.19 | 0.20 | 0.14 | 0.17 | 0.21 | 0.23 | 0.19 | 0.11 | 0.08 | 0.09 | 0.01 | 0.09 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 2.67 | 1.55 |
| 2013 | 0.48 | 1.66 | 0.35 |
| 2014 | 0.30 | -0.04 | -1.25 |
| 2015 | 0.09 | -0.47 | -1.55 |
| 2016 | 0.19 | 1.05 | -0.12 |
| 2017 | 0.10 | -0.28 | -1.77 |
| 2018 | -0.08 | 0.72 | -0.62 |
| 2019 | 0.22 | 0.37 | -0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.16 | 0.17 |
