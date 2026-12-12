# rx_fund_pmom12_1_fm_k25

Fundamental + macro-beta kNN (k=25) peers: propagate their 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.03 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **0.33** |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 1.03% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.12 | 0.01 | -0.02 | 0.09 | 0.65 | 0.02 | 0.30 | 0.03 | -0.21 | -0.33 | -0.23 | -0.27 | 0.19 | 0.52 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.67 | -0.18% | 1.47% | 11.7% |
| 2 | 0.25 | 0.69 | 0.58% | 0.80% | 6.4% |
| 5 | 0.31 | 0.67 | 0.75% | 0.61% | 4.9% |
| 10 | 0.33 | 0.63 | 0.81% | 0.50% | 3.9% |
| 20 | 0.30 | 0.55 | 0.77% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.66 | 0.64 | 0.61 | 0.61 | 0.62 | 0.60 | 0.60 | 0.60 | 0.61 | 0.59 | 0.62 | 0.65 | 0.65 | 0.61 | 0.62 | 0.62 | 0.65 | 0.63 | 0.63 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 0.02 | -0.41 |
| 2013 | 0.29 | 0.86 | 0.41 |
| 2014 | 0.37 | 1.07 | 0.59 |
| 2015 | 1.38 | 1.81 | 1.56 |
| 2016 | -0.20 | -0.93 | -1.23 |
| 2017 | 0.50 | 0.14 | -0.23 |
| 2018 | 1.32 | 1.41 | 1.14 |
| 2019 | 0.93 | 0.51 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.87 | 0.73 |
