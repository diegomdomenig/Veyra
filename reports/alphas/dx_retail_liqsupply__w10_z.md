# dx_retail_liqsupply__w10_z

The 10-session sum of retail imbalance on days with a below-normal retail share and a down move by 15:30 (liquidity-supplying retail buying) [w=10, z].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.40 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.43 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 9.5% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year | 0.33% / 0.63% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.21 | 0.05 | -0.10 | -0.07 | 0.11 | -0.26 | -0.10 | -0.20 | -0.08 | 0.15 | 0.15 | 0.03 | 0.13 | -0.05 | 0.17 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 1.43 | -2.60% | 4.15% | 32.9% |
| 2 | -0.73 | 1.33 | -0.92% | 2.35% | 18.6% |
| 5 | -0.43 | 1.08 | -0.54% | 1.65% | 13.1% |
| 10 | -0.35 | 0.79 | -0.44% | 1.19% | 9.5% |
| 20 | -0.37 | 0.46 | -0.49% | 0.84% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.27 | 0.21 | 0.25 | 0.19 | 0.21 | 0.18 | 0.25 | 0.21 | 0.22 | 0.15 | 0.13 | 0.12 | 0.09 | 0.10 | 0.11 | 0.08 | 0.04 | 0.01 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 2.93 | 1.88 |
| 2013 | 0.53 | 1.27 | 0.05 |
| 2014 | 0.53 | -0.48 | -1.67 |
| 2015 | 0.17 | 0.08 | -0.90 |
| 2016 | 0.18 | 0.65 | -0.45 |
| 2017 | -0.01 | -0.32 | -1.72 |
| 2018 | 0.14 | 1.23 | 0.08 |
| 2019 | 0.17 | 0.75 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.25 | 0.12 |
