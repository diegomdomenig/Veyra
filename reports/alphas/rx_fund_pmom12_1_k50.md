# rx_fund_pmom12_1_k50

Fundamental kNN (k=50, all SICs) peers: propagate their 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.62 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.81% / 0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | 0.16 | -0.04 | -0.03 | 0.11 | 0.63 | -0.01 | 0.32 | -0.00 | -0.20 | -0.39 | -0.27 | -0.31 | 0.20 | 0.55 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.57 | 0.07% | 1.21% | 9.6% |
| 2 | 0.24 | 0.55 | 0.64% | 0.60% | 4.7% |
| 5 | 0.26 | 0.52 | 0.70% | 0.44% | 3.5% |
| 10 | 0.24 | 0.47 | 0.64% | 0.37% | 2.9% |
| 20 | 0.20 | 0.41 | 0.53% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.59 | 0.57 | 0.58 | 0.59 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.59 | 0.58 | 0.59 | 0.57 | 0.56 | 0.54 | 0.55 | 0.56 | 0.55 | 0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.71 | 0.25 | -0.12 |
| 2013 | 0.07 | -0.22 | -0.63 |
| 2014 | 0.08 | -0.16 | -0.52 |
| 2015 | 1.23 | 1.12 | 0.93 |
| 2016 | -0.02 | -0.78 | -1.06 |
| 2017 | 0.67 | 1.19 | 0.86 |
| 2018 | 1.44 | 1.61 | 1.40 |
| 2019 | 0.78 | 0.46 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.83 | 0.58 |
