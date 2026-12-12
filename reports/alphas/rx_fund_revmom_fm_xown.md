# rx_fund_revmom_fm_xown

Fundamental + macro-beta kNN (k=10): 2-day peer-spread reversal rank plus own-residualised 12-1 month peer momentum rank.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 5.15 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, best half-life | 1.26 |
| **Sharpe, net of 5 bps/side** | **0.33** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | 1.23% / 0.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.11 | 0.02 | -0.04 | -0.07 | 0.12 | -0.23 | -0.25 | -0.02 | -0.08 | -0.01 | -0.05 | -0.02 | 0.05 | 0.04 | 0.16 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.93 | 1.59 | -6.51% | 8.90% | 70.7% |
| 2 | -0.70 | 1.74 | -1.12% | 3.66% | 29.1% |
| 5 | 0.15 | 1.55 | 0.23% | 1.93% | 15.3% |
| 10 | 0.33 | 1.26 | 0.51% | 1.18% | 9.3% |
| 20 | 0.26 | 0.90 | 0.40% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.21 | 0.28 | 0.21 | 0.12 | 0.22 | 0.32 | 0.30 | 0.15 | 0.11 | 0.24 | 0.23 | 0.17 | 0.05 | 0.03 | 0.19 | 0.22 | 0.24 | 0.17 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.92 | 2.02 | 1.06 |
| 2013 | 0.57 | 2.17 | 1.08 |
| 2014 | 0.65 | 0.79 | -0.25 |
| 2015 | 0.55 | 0.39 | -0.46 |
| 2016 | 0.23 | 1.14 | 0.36 |
| 2017 | 0.45 | -0.23 | -1.28 |
| 2018 | 1.24 | 1.95 | 1.05 |
| 2019 | 0.59 | 1.85 | 0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.73 | 0.95 |
