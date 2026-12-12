# rx_fund_pmom126_k50

Fundamental kNN (k=50, all SICs) peers: propagate their 126-day residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.75% / 0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.14 | -0.01 | -0.01 | 0.03 | 0.52 | 0.04 | 0.21 | 0.05 | -0.17 | -0.32 | -0.27 | -0.19 | 0.10 | 0.39 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.68 | -0.36% | 1.69% | 13.4% |
| 2 | 0.17 | 0.61 | 0.39% | 0.78% | 6.2% |
| 5 | 0.22 | 0.56 | 0.51% | 0.55% | 4.4% |
| 10 | 0.22 | 0.51 | 0.52% | 0.44% | 3.5% |
| 20 | 0.21 | 0.46 | 0.50% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.50 | 0.47 | 0.47 | 0.46 | 0.48 | 0.48 | 0.49 | 0.50 | 0.47 | 0.46 | 0.45 | 0.47 | 0.46 | 0.47 | 0.44 | 0.45 | 0.49 | 0.49 | 0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.60 | 0.44 | 0.06 |
| 2013 | 0.29 | 1.13 | 0.72 |
| 2014 | 0.71 | 1.00 | 0.63 |
| 2015 | 0.94 | 0.85 | 0.63 |
| 2016 | -0.06 | -0.99 | -1.30 |
| 2017 | 0.32 | -0.03 | -0.34 |
| 2018 | 1.07 | 1.15 | 0.91 |
| 2019 | 0.31 | 0.52 | 0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.65 | 0.55 |
