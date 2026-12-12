# rx_fund_pmom12_1_in_k25_xown

Same-SIC fundamental kNN (k=25) peers' 12-1 month residual return, residualised on own 12-1.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.28 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | -0.07% / -0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.10 | -0.12 | -0.00 | -0.05 | -0.02 | -0.78 | -0.00 | -0.32 | -0.07 | 0.24 | 0.21 | 0.16 | 0.23 | -0.14 | 0.65 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.20 | -2.22% | 1.40% | 11.1% |
| 2 | -0.55 | -0.23 | -1.57% | 0.66% | 5.2% |
| 5 | -0.49 | -0.23 | -1.40% | 0.48% | 3.8% |
| 10 | -0.47 | -0.24 | -1.33% | 0.40% | 3.2% |
| 20 | -0.42 | -0.21 | -1.20% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.30 | -0.29 | -0.28 | -0.30 | -0.30 | -0.29 | -0.27 | -0.27 | -0.27 | -0.24 | -0.24 | -0.26 | -0.25 | -0.24 | -0.25 | -0.25 | -0.24 | -0.23 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.50 | -0.39 | -0.59 |
| 2013 | -0.34 | -0.19 | -0.44 |
| 2014 | -0.50 | -0.61 | -0.91 |
| 2015 | -1.24 | -1.18 | -1.38 |
| 2016 | 0.39 | 0.42 | 0.24 |
| 2017 | -0.26 | -0.89 | -1.09 |
| 2018 | -0.14 | 0.66 | 0.43 |
| 2019 | 0.01 | 0.27 | 0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.38 | -0.35 |
