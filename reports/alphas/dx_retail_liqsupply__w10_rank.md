# dx_retail_liqsupply__w10_rank

The 10-session sum of retail imbalance on days with a below-normal retail share and a down move by 15:30 (liquidity-supplying retail buying) [w=10, rank].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 9.8% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | 0.35% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.20 | 0.06 | -0.10 | -0.07 | 0.13 | -0.29 | -0.10 | -0.22 | -0.08 | 0.14 | 0.16 | 0.04 | 0.14 | -0.05 | 0.18 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.30 | 1.27 | -2.56% | 3.73% | 29.6% |
| 2 | -0.98 | 1.19 | -1.13% | 2.25% | 17.9% |
| 5 | -0.59 | 1.02 | -0.70% | 1.66% | 13.1% |
| 10 | -0.46 | 0.75 | -0.56% | 1.23% | 9.8% |
| 20 | -0.47 | 0.42 | -0.60% | 0.89% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.27 | 0.21 | 0.24 | 0.17 | 0.20 | 0.16 | 0.21 | 0.19 | 0.18 | 0.11 | 0.09 | 0.06 | 0.04 | 0.06 | 0.09 | 0.07 | 0.04 | 0.00 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 2.81 | 1.70 |
| 2013 | 0.50 | 1.14 | -0.12 |
| 2014 | 0.53 | -0.47 | -1.69 |
| 2015 | 0.15 | 0.03 | -1.03 |
| 2016 | 0.18 | 0.71 | -0.48 |
| 2017 | 0.05 | -0.16 | -1.71 |
| 2018 | 0.20 | 1.35 | 0.10 |
| 2019 | 0.09 | 0.49 | -0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.25 | 0.10 |
