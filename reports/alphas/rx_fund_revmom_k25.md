# rx_fund_revmom_k25

Fundamental kNN (k=25): rank of 2-day peer-spread reversal plus rank of 126-day peer momentum.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 6.12 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, best half-life | 1.21 |
| **Sharpe, net of 5 bps/side** | **0.42** |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year | 1.50% / 0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | 0.17 | -0.07 | -0.04 | 0.07 | 0.39 | -0.19 | 0.14 | 0.01 | -0.14 | -0.24 | -0.22 | -0.10 | 0.07 | 0.29 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.53 | 1.59 | -6.64% | 9.38% | 74.4% |
| 2 | -0.59 | 1.61 | -1.13% | 3.96% | 31.4% |
| 5 | 0.22 | 1.44 | 0.41% | 2.06% | 16.4% |
| 10 | 0.42 | 1.21 | 0.79% | 1.23% | 9.7% |
| 20 | 0.42 | 0.96 | 0.78% | 0.76% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.40 | 0.37 | 0.32 | 0.25 | 0.39 | 0.45 | 0.45 | 0.28 | 0.30 | 0.41 | 0.36 | 0.32 | 0.15 | 0.13 | 0.29 | 0.36 | 0.32 | 0.28 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.09 | 2.08 | 1.14 |
| 2013 | 0.81 | 2.06 | 1.13 |
| 2014 | 1.02 | 1.29 | 0.25 |
| 2015 | 1.22 | 0.92 | 0.27 |
| 2016 | 0.39 | 0.73 | -0.06 |
| 2017 | 0.71 | 0.56 | -0.30 |
| 2018 | 1.55 | 1.74 | 1.09 |
| 2019 | 0.23 | 0.73 | 0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.92 | 1.19 |
