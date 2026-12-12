# rx_fund_pmom12_1_in_k25

Fundamental kNN (k=25) peers within the same SIC2: propagate their 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.93 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 1.00% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.11 | -0.05 | -0.03 | 0.02 | 0.18 | -0.00 | 0.04 | -0.03 | 0.01 | -0.15 | -0.11 | -0.11 | 0.04 | 0.07 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.35 | -1.07% | 1.62% | 12.8% |
| 2 | -0.14 | 0.29 | -0.31% | 0.72% | 5.7% |
| 5 | -0.05 | 0.28 | -0.12% | 0.50% | 4.0% |
| 10 | -0.04 | 0.24 | -0.10% | 0.40% | 3.2% |
| 20 | -0.07 | 0.19 | -0.16% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.41 | 0.40 | 0.39 | 0.41 | 0.40 | 0.40 | 0.40 | 0.41 | 0.41 | 0.40 | 0.39 | 0.40 | 0.40 | 0.41 | 0.38 | 0.40 | 0.42 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 0.49 | 0.13 |
| 2013 | -0.01 | -0.13 | -0.46 |
| 2014 | -0.13 | -0.60 | -0.95 |
| 2015 | 0.57 | 0.68 | 0.47 |
| 2016 | 0.60 | -0.22 | -0.45 |
| 2017 | 0.96 | 0.79 | 0.48 |
| 2018 | 0.79 | 1.20 | 0.91 |
| 2019 | 0.32 | -0.49 | -0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.42 | 0.52 |
