# rx_fund_pmom12_1_fm_xown

Fundamental + macro-beta kNN (k=10) peers' 12-1 month residual return, residualised on the name's own 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.87 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | 0.90% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.02 | 0.02 | -0.05 | 0.08 | -0.11 | 0.02 | 0.03 | -0.03 | -0.05 | -0.14 | -0.07 | -0.04 | 0.08 | 0.08 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.87 | -0.50% | 1.55% | 12.3% |
| 2 | 0.19 | 0.94 | 0.29% | 0.87% | 6.9% |
| 5 | 0.26 | 0.87 | 0.39% | 0.67% | 5.3% |
| 10 | 0.23 | 0.74 | 0.35% | 0.54% | 4.3% |
| 20 | 0.15 | 0.58 | 0.23% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.26 | 0.26 | 0.25 | 0.26 | 0.24 | 0.22 | 0.22 | 0.22 | 0.23 | 0.25 | 0.28 | 0.28 | 0.25 | 0.27 | 0.27 | 0.28 | 0.25 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 1.31 | 0.66 |
| 2013 | 0.31 | 1.44 | 0.69 |
| 2014 | 0.05 | 1.03 | 0.27 |
| 2015 | -0.05 | 0.86 | 0.26 |
| 2016 | -0.21 | 0.26 | -0.25 |
| 2017 | -0.04 | -1.14 | -1.80 |
| 2018 | 0.78 | 1.60 | 1.05 |
| 2019 | 0.67 | 1.55 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.36 | 0.26 |
