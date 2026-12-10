# seasonality

Mean return of the coming 21 sessions in years 2-10 ago (same calendar window).

Family C, catalogue idea C9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.11 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, best half-life | 0.95 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 10.2% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year | 0.64% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.03 | 0.01 | -0.02 | 0.05 | 0.07 | 0.20 | -0.01 | -0.15 | 0.06 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 1.30 | -2.14% | 3.85% | 30.6% |
| 2 | -0.19 | 1.12 | -0.30% | 1.76% | 14.0% |
| 5 | -0.02 | 0.95 | -0.04% | 1.28% | 10.2% |
| 10 | -0.12 | 0.68 | -0.19% | 1.03% | 8.2% |
| 20 | -0.32 | 0.34 | -0.52% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.38 | 0.33 | 0.24 | 0.20 | 0.17 | 0.19 | 0.16 | 0.18 | 0.17 | 0.13 | 0.10 | 0.04 | -0.01 | 0.01 | -0.04 | -0.12 | -0.21 | -0.22 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.27 | 0.25 |
| 2013 | 0.63 | 0.37 | -0.91 |
| 2014 | 0.70 | 2.48 | 1.38 |
| 2015 | 0.57 | 1.60 | 0.57 |
| 2016 | 0.52 | 0.75 | -0.05 |
| 2017 | 1.03 | 0.84 | -0.22 |
| 2018 | -0.04 | -1.01 | -1.89 |
| 2019 | 0.31 | 1.60 | 0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.56 | 0.29 |
