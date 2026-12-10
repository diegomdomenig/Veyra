# mom_ind_12_1.barra

Industry 12-1 month return (equal-weighted members).

Family C, catalogue idea C3; neutralisation: market+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.18** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 0.64% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.06 | 0.10 | 0.05 | 0.03 | 0.41 | 0.01 | 0.20 | -0.03 | -0.13 | 0.17 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.30 | -1.21% | 1.73% | 13.8% |
| 2 | -0.18 | 0.28 | -0.44% | 0.90% | 7.1% |
| 5 | -0.18 | 0.22 | -0.46% | 0.77% | 6.1% |
| 10 | -0.25 | 0.15 | -0.61% | 0.73% | 5.8% |
| 20 | -0.33 | 0.07 | -0.80% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.30 | 0.28 | 0.29 | 0.29 | 0.23 | 0.27 | 0.23 | 0.27 | 0.26 | 0.23 | 0.29 | 0.31 | 0.28 | 0.27 | 0.23 | 0.21 | 0.19 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | 1.37 | 0.89 |
| 2013 | 0.53 | 1.20 | 0.63 |
| 2014 | -0.05 | -0.18 | -0.62 |
| 2015 | 0.05 | 0.02 | -0.42 |
| 2016 | 0.10 | -0.03 | -0.46 |
| 2017 | -0.06 | -0.86 | -1.31 |
| 2018 | 0.63 | 0.51 | 0.02 |
| 2019 | 0.73 | 0.73 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.44 |
