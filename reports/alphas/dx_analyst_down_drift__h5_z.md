# dx_analyst_down_drift__h5_z

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=5, z].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.77 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.71** |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | -0.37% / 0.23% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.08 | 0.16 | -0.07 | 0.07 | -0.01 | 0.39 | -0.09 | 0.28 | -0.17 | -0.18 | -0.17 | -0.17 | -0.13 | 0.14 | 0.27 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.91 | -3.00% | 5.58% | 44.3% |
| 2 | -0.87 | 0.55 | -2.17% | 3.29% | 26.1% |
| 5 | -0.75 | 0.34 | -1.57% | 2.03% | 16.1% |
| 10 | -0.74 | 0.10 | -1.38% | 1.31% | 10.4% |
| 20 | -0.71 | -0.08 | -1.24% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.18 | -0.35 | -0.38 | -0.39 | -0.23 | -0.12 | -0.04 | -0.14 | -0.21 | -0.23 | -0.35 | -0.46 | -0.24 | -0.07 | 0.05 | -0.06 | -0.03 | -0.15 | -0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.73 | 0.43 | -0.27 |
| 2013 | 0.43 | 1.13 | 0.38 |
| 2014 | -0.26 | 0.65 | 0.01 |
| 2015 | -0.71 | 0.76 | 0.21 |
| 2016 | -0.94 | -1.39 | -1.93 |
| 2017 | 0.08 | 0.22 | -0.46 |
| 2018 | -0.61 | -1.82 | -2.48 |
| 2019 | 0.09 | -0.28 | -0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.40 | -0.29 |
