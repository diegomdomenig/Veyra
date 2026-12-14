# ix_retail_oib_5

Retail (BJZZ sub-penny TRF) share imbalance, 5-session mean of the daily imbalance, whole session.

Family J, catalogue idea J13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 5.50 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 7.9% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year | 0.05% / 0.59% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.22 | 0.06 | -0.07 | -0.05 | 0.15 | -0.03 | -0.12 | -0.02 | -0.02 | 0.03 | 0.06 | 0.01 | 0.06 | -0.00 | 0.11 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.24 | 1.59 | -4.57% | 6.03% | 47.9% |
| 2 | -1.83 | 1.20 | -2.09% | 3.20% | 25.4% |
| 5 | -1.03 | 1.00 | -1.21% | 2.13% | 16.9% |
| 10 | -0.64 | 0.81 | -0.76% | 1.47% | 11.7% |
| 20 | -0.46 | 0.56 | -0.56% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.32 | 0.26 | 0.26 | 0.23 | 0.19 | 0.17 | 0.18 | 0.17 | 0.20 | 0.25 | 0.23 | 0.23 | 0.23 | 0.26 | 0.19 | 0.22 | 0.17 | 0.16 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.86 | 1.91 | 0.96 |
| 2013 | 0.63 | 1.10 | 0.09 |
| 2014 | 0.47 | -1.28 | -2.31 |
| 2015 | 0.32 | 0.75 | -0.14 |
| 2016 | 0.37 | 0.37 | -0.60 |
| 2017 | 0.29 | 0.75 | -0.35 |
| 2018 | 0.16 | -0.05 | -1.14 |
| 2019 | 0.17 | 0.87 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.39 | 0.24 |
