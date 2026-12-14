# rx_fund_revmom_k25_xown

Fundamental kNN (k=25): 2-day peer-spread reversal rank plus 126-day peer momentum rank residualised on own 126-day residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 2.38 |
| IC t-stat (Newey-West, 10 lags) | 5.46 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.73 |
| Sharpe, gross, best half-life | 1.09 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year | 1.30% / 0.52% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.23 | 0.08 | -0.12 | -0.08 | 0.10 | -0.24 | -0.26 | -0.07 | -0.09 | 0.04 | -0.03 | -0.01 | 0.12 | -0.03 | 0.19 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.58 | 1.73 | -6.27% | 9.05% | 71.8% |
| 2 | -0.62 | 1.67 | -1.08% | 3.71% | 29.5% |
| 5 | 0.12 | 1.40 | 0.21% | 1.91% | 15.2% |
| 10 | 0.26 | 1.09 | 0.45% | 1.14% | 9.0% |
| 20 | 0.20 | 0.77 | 0.34% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.26 | 0.23 | 0.18 | 0.11 | 0.22 | 0.29 | 0.29 | 0.12 | 0.12 | 0.23 | 0.17 | 0.13 | -0.01 | -0.03 | 0.12 | 0.18 | 0.13 | 0.08 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.04 | 2.68 | 1.80 |
| 2013 | 0.76 | 1.63 | 0.73 |
| 2014 | 0.90 | 0.80 | -0.19 |
| 2015 | 0.80 | 0.19 | -0.56 |
| 2016 | 0.45 | 1.02 | 0.38 |
| 2017 | 0.39 | -1.05 | -2.03 |
| 2018 | 1.32 | 1.78 | 0.93 |
| 2019 | 0.32 | 1.57 | 0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.73 | 1.05 |
