# rx_fund_pmom12_1_out_k25_xown

Other-SIC fundamental kNN (k=25) peers' 12-1 month residual return, residualised on own 12-1.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.41% / 0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.06 | 0.00 | -0.10 | 0.10 | 0.02 | -0.03 | 0.17 | -0.03 | -0.13 | -0.31 | -0.09 | -0.15 | 0.17 | 0.20 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.26 | -1.07% | 1.27% | 10.1% |
| 2 | -0.20 | 0.32 | -0.34% | 0.63% | 5.0% |
| 5 | -0.09 | 0.33 | -0.15% | 0.47% | 3.7% |
| 10 | -0.04 | 0.33 | -0.07% | 0.39% | 3.1% |
| 20 | -0.01 | 0.32 | -0.03% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.21 | 0.22 | 0.21 | 0.22 | 0.22 | 0.24 | 0.23 | 0.23 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | -0.37 | -0.72 |
| 2013 | 0.08 | -0.20 | -0.62 |
| 2014 | -0.35 | -0.63 | -1.04 |
| 2015 | 0.27 | 0.94 | 0.57 |
| 2016 | -0.09 | -1.20 | -1.49 |
| 2017 | 0.13 | 0.73 | 0.32 |
| 2018 | 0.74 | 1.91 | 1.61 |
| 2019 | 0.58 | 1.15 | 0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.26 | 0.31 |
