# rx_fund_pmom12_1_fm

Fundamental + macro-beta kNN (k=10) peers: propagate their 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, best half-life | 0.80 |
| **Sharpe, net of 5 bps/side** | **0.40** |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | 1.22% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.11 | 0.02 | 0.00 | 0.08 | 0.66 | 0.03 | 0.29 | 0.02 | -0.22 | -0.33 | -0.24 | -0.26 | 0.19 | 0.53 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.85 | 0.07% | 1.54% | 12.2% |
| 2 | 0.36 | 0.85 | 0.80% | 0.86% | 6.9% |
| 5 | 0.40 | 0.80 | 0.92% | 0.67% | 5.3% |
| 10 | 0.39 | 0.72 | 0.92% | 0.54% | 4.3% |
| 20 | 0.34 | 0.61 | 0.84% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.60 | 0.61 | 0.62 | 0.63 | 0.63 | 0.60 | 0.57 | 0.57 | 0.56 | 0.55 | 0.58 | 0.61 | 0.61 | 0.58 | 0.59 | 0.61 | 0.61 | 0.59 | 0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 0.75 | 0.20 |
| 2013 | 0.44 | 1.38 | 0.78 |
| 2014 | 0.26 | 1.49 | 0.83 |
| 2015 | 1.25 | 1.55 | 1.24 |
| 2016 | -0.32 | -0.92 | -1.35 |
| 2017 | 0.69 | 0.65 | 0.19 |
| 2018 | 1.19 | 1.34 | 0.97 |
| 2019 | 0.83 | 0.56 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.79 | 0.74 |
