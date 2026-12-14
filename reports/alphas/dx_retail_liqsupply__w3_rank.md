# dx_retail_liqsupply__w3_rank

The 3-session sum of retail imbalance on days with a below-normal retail share and a down move by 15:30 (liquidity-supplying retail buying) [w=3, rank].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 12.4% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year | 0.40% / 0.48% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.21 | 0.05 | -0.11 | -0.06 | 0.15 | -0.31 | -0.10 | -0.23 | -0.09 | 0.15 | 0.19 | 0.03 | 0.16 | -0.04 | 0.21 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.30 | 0.96 | -7.66% | 8.55% | 67.9% |
| 2 | -3.06 | 1.50 | -3.60% | 5.11% | 40.6% |
| 5 | -1.58 | 1.40 | -1.91% | 3.35% | 26.6% |
| 10 | -0.93 | 1.11 | -1.17% | 2.31% | 18.4% |
| 20 | -0.69 | 0.69 | -0.90% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.26 | 0.22 | 0.23 | 0.07 | 0.06 | 0.07 | 0.16 | 0.15 | 0.10 | 0.10 | 0.18 | 0.16 | 0.11 | 0.09 | 0.09 | 0.09 | -0.03 | 0.03 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 2.65 | 1.39 |
| 2013 | 0.60 | 1.57 | 0.16 |
| 2014 | 0.22 | -0.29 | -1.60 |
| 2015 | 0.04 | -0.76 | -1.97 |
| 2016 | 0.28 | 1.29 | -0.08 |
| 2017 | 0.10 | 0.02 | -1.66 |
| 2018 | 0.06 | 0.86 | -0.67 |
| 2019 | 0.29 | 0.37 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.19 | 0.19 |
